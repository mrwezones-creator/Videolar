import sys, json, asyncio, subprocess, functools, threading, http.server, base64
from playwright.async_api import async_playwright
C=json.load(open('cues.json'))
H=functools.partial(http.server.SimpleHTTPRequestHandler, directory='.')
H.func.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
async def page_(p):
    b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=await b.new_page(viewport={'width':1080,'height':1920})
    pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:print('LOG',m.text) if m.type=='error' else None)
    await pg.goto(f'http://127.0.0.1:{srv.server_port}/scene.html'); await pg.wait_for_function('window.ready'); await pg.evaluate('window.ready')
    return b,pg
async def main():
    async with async_playwright() as p:
        if sys.argv[1]=='stills':
            b,pg=await page_(p)
            for i,t in enumerate(map(float,sys.argv[2:])):
                await pg.evaluate('([t,C])=>renderFrame(t,C)',[t,C]); await pg.screenshot(path=f'still{i:02d}.jpg',type='jpeg',quality=90)
            await b.close()
        else:
            a,z=int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]
            ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
            b,pg=await page_(p)
            for n in range(a,z):
                await pg.evaluate('([t,C])=>renderFrame(t,C)',[n/30,C]); ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); assert ff.wait()==0; await b.close()
asyncio.run(main())
