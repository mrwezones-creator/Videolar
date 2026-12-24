import json,subprocess,sys,asyncio
from playwright.async_api import async_playwright
# word timings from ElevenLabs
raw="""Siz .08 .4|«Press» .56 .96|dedingiz! 1.04 1.72
Temur 1.92 2.24|gilamchaga 2.32 2.8|yotdi: 2.85 3.52
«Bugun 3.56 3.92|yuzta 4 4.4|press 4.56 4.72|qilaman!» 4.75 5.2
Bir... 5.87 6.64|Ikki... 6.76 7.76|Uch... 7.84 8.72
«Voy, 8.78 9.12|qornim! 9.2 9.92|Bo'ldi, 10 10.48|tamom!» 10.56 11.16
Shu 11.5 11.56|payt 11.6 11.92|Timur 12 12.24|yozdi: 12.32 13.04
«Nechta 13.07 13.36|bo'ldi?» 13.4 13.92
«Ellikta!» 14.15 15.01|dedi 15.07 15.2|Temur. 15.28 15.76
Timur 16 16.24|kamerani 16.32 16.8|yoqdi: 16.88 17.44
«Qani, 17.47 17.84|ko'rsat!» 17.92 18.56
Temur 18.91 19.04|uyalib 19.2 19.52|ketdi... 19.6 20.4
va 20.52 20.64|qaytadan 20.88 21.28|boshladi. 21.32 21.84
To'rt! 22.29 22.76|Besh! 22.96 23.56|O'n! 23.76 24.24|Yigirma! 24.4 24.96
Progress 25.28 25.68|o'ttiz 25.76 26|olti 26.08 26.28|foizdan 26.32 26.72|qirq 26.8 27.04|foizga! 27.12 27.6
Keyingisi 27.84 28.24|nima? 28.32 28.68
Bir: 28.88 29.36|krossovka. 29.4 30.24
Ikki: 30.36 30.88|to'g'ri 30.92 31.12|ovqat. 31.2 31.76
Izohga 31.8 32.16|yozing! 32.2 32.8"""
P=[]
for line in raw.split('\n'):
    ws=[[a,float(b),float(c)] for a,b,c in (x.split() for x in line.split('|'))]
    rows=[[]]
    for w in ws:
        if rows[-1] and len(' '.join(x[0] for x in rows[-1]+[w]))>26: rows.append([])
        rows[-1].append(w)
    P.append([ws[0][1],rows])
W=[w for p in P for r in p[1] for w in r]
END=33.5
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        pg.on('pageerror',lambda e:print('ERR',e))
        await pg.goto('file:///home/claude/b10/scene.html'); await pg.evaluate("document.fonts.load('800 40px Poppins')")
        await pg.evaluate('P=>window.PHRASES=P',P)
        if sys.argv[1]=='stills':
            for i,t in enumerate(map(float,sys.argv[2:])):
                await pg.evaluate('([t,W])=>render(t,W)',[t,W]); await pg.screenshot(path=f'still{i:02d}.jpg',type='jpeg')
        else:
            ff=subprocess.Popen('ffmpeg -v error -y -f image2pipe -framerate 30 -i - -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p video.mp4'.split(),stdin=subprocess.PIPE)
            for n in range(int(END*30)):
                await pg.evaluate('([t,W])=>render(t,W)',[n/30,W]); ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); assert ff.wait()==0
        await b.close()
asyncio.run(main())
