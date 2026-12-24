#!/usr/bin/env python3
"""python3 render.py scene.json out.mp4 [--audio voice.mp3] [--stills DIR]"""
import argparse, base64, functools, http.server, json, os, shutil, subprocess, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

p = argparse.ArgumentParser()
p.add_argument("scene"); p.add_argument("out"); p.add_argument("--audio"); p.add_argument("--stills")
a = p.parse_args()
here = Path(__file__).resolve().parent
cache = Path.home() / ".cache" / "video3d"
if not (cache / "node_modules/three").exists():
    cache.mkdir(parents=True, exist_ok=True)
    subprocess.run(["npm", "i", "three@0.160"], cwd=cache, check=True)
files = {"/": here / "engine.html", "/scene.json": Path(a.scene).resolve()}

class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript", "": "text/html"}
    def translate_path(self, path):
        if path in files: return str(files[path])
        if path.startswith("/three/"): return super().translate_path(path)
        return str(here / "missing")
    def log_message(self, *x): pass
    def guess_type(self, path):
        return "text/html" if str(path).endswith(".html") else super().guess_type(path)

srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(cache / "node_modules")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
fps = json.loads(Path(a.scene).read_text()).get("fps", 30)
with sync_playwright() as pw:
    chrome = shutil.which("google-chrome")
    b = pw.chromium.launch(executable_path=chrome, args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    pg = b.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{srv.server_port}/")
    try: pg.wait_for_function("window.ready", timeout=120000)
    except Exception: sys.exit("engine error: " + "; ".join(errs))
    dur = pg.evaluate("window.duration")
    grab = lambda t: base64.b64decode(pg.evaluate("t=>window.frame(t)", t).split(",")[1])
    if a.stills:
        os.makedirs(a.stills, exist_ok=True)
        t = 0.0
        for i, s in enumerate(json.loads(Path(a.scene).read_text())["shots"]):
            Path(a.stills, f"{i:03}.jpg").write_bytes(grab(t + s["dur"] * 0.6)); t += s["dur"]
    else:
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(fps), "-i", "-"]
        if a.audio: cmd += ["-i", a.audio, "-c:a", "aac", "-af", "apad", "-shortest"]
        cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart", a.out]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for n in range(int(dur * fps)):
            ff.stdin.write(grab(n / fps))
        ff.stdin.close()
        if ff.wait(): sys.exit("ffmpeg failed")
    b.close()
print("ok", dur, "s")
