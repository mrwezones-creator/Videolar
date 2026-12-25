import asyncio,subprocess,sys,os,functools,threading,http.server,base64
from playwright.async_api import async_playwright
H=functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory='.')
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:m.type=='error' and print(m.text))
        await pg.goto(f'http://127.0.0.1:{srv.server_port}/'+os.environ.get('SCENE','scene.html'));await pg.wait_for_function('window.ready',timeout=90000)
        if sys.argv[1]=='test':
            for t in map(float,sys.argv[2:]):
                await pg.evaluate('t=>renderFrame(t)',t);await pg.screenshot(path=f't_{t}.jpg',quality=85,type='jpeg')
        else:
            a,z,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
            ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -framerate 30 -i - -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p tmp_{out}'.split(),stdin=subprocess.PIPE)
            for i in range(a,z):
                await pg.evaluate('t=>renderFrame(t)',i/30);ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close()
            if ff.wait()==0: subprocess.run(['mv','tmp_'+out,out])
        await b.close()
asyncio.run(main())
