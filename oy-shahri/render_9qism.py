import json, math, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,SPEED=1080,1920,30,1.08
AUD=32.16; DUR=AUD/SPEED+0.25
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
cache={}
def font(s):
    if s not in cache: cache[s]=ImageFont.truetype(F,s)
    return cache[s]
def text(d,x,y,s,size,fill='white',maxw=1000,stroke=0,sf='#140c33'):
    while font(size).getlength(s)>maxw: size-=2
    d.text((x,y),s,font=font(size),fill=fill,anchor='mm',stroke_width=stroke,stroke_fill=sf)
def pop(t):  # 0..1 overshoot
    t=max(0,min(1,t/0.25)); return 1+2.7*(t-1)**3+1.7*(t-1)**2
rnd=random.Random(7)
STARS=[(rnd.randrange(W),rnd.randrange(H),rnd.choice([1,2,2,3]),rnd.random()*6) for _ in range(170)]
def bg(t,a='#1b1440',b='#2a1b52'):
    im=Image.new('RGB',(W,H),a); d=ImageDraw.Draw(im)
    for i in range(0,360,30):
        g=i+t*6
        d.pieslice([-900,-500,1980,2380],g,g+15,fill=b)
    for x,y,r,p in STARS:
        r2=r*(1+0.4*math.sin(t*3+p)); d.ellipse([x-r2,y-r2,x+r2,y+r2],fill='#ffffff')
    return im,d
def moon(d,top=1560):
    d.ellipse([-500,top,1580,top+1500],fill='#c9c9da')
    for x,y,r in [(110,130,45),(900,110,60),(620,250,35),(300,290,55),(820,300,28)]:
        d.ellipse([x-r,top+y-r*.45,x+r,top+y+r*.45],fill='#a9a9c0')
def astro(d,x,y,s=1.0,t=0):
    def R(a,b,c,e,r,**k): d.rounded_rectangle([x+a*s,y+b*s,x+c*s,y+e*s],r*s,**k)
    o=dict(fill='white',outline='#140c33',width=int(5*s))
    wv=math.sin(t*8)*18
    d.line([(x+55*s,y+30*s),(x+125*s,y+(-40+wv)*s)],fill='white',width=int(38*s))
    d.line([(x-55*s,y+30*s),(x-100*s,y+95*s)],fill='white',width=int(38*s))
    R(-55,90,-8,190,20,**o); R(8,90,55,190,20,**o); R(-68,0,68,125,35,**o)
    R(-28,40,28,78,10,fill='#5fd6a8')
    d.ellipse([x-82*s,y-140*s,x+82*s,y+18*s],**o)
    d.ellipse([x-55*s,y-108*s,x+55*s,y-5*s],fill='#ffd9b0')
    for e in (-20,20): d.ellipse([x+(e-7)*s,y-68*s,x+(e+7)*s,y-54*s],fill='#140c33')
    d.arc([x-25*s,y-60*s,x+25*s,y-25*s],20,160,fill='#140c33',width=int(5*s))
def rocket(d,x,y,s,t):
    fl=1+0.25*math.sin(t*40)
    for c,k in [('#ff5a1f',1),('#ffb21f',.68),('#fff3a0',.38)]:
        d.polygon([(x-55*k*s,y+150*s),(x+55*k*s,y+150*s),(x,y+(150+230*k*fl)*s)],fill=c)
    o=dict(outline='#140c33',width=int(6*s))
    d.polygon([(x-75*s,y+30*s),(x-150*s,y+170*s),(x-60*s,y+130*s)],fill='#e6273c',**o)
    d.polygon([(x+75*s,y+30*s),(x+150*s,y+170*s),(x+60*s,y+130*s)],fill='#e6273c',**o)
    d.ellipse([x-90*s,y-210*s,x+90*s,y+170*s],fill='white',**o)
    d.chord([x-90*s,y-210*s,x+90*s,y+170*s],232,308,fill='#e6273c')
    d.ellipse([x-55*s,y-95*s,x+55*s,y+15*s],fill='#56c2ff',**o)
    d.ellipse([x-30*s,y-65*s,x+30*s,y-5*s],fill='#ffd9b0')
    for e in (-11,11): d.ellipse([x+(e-4)*s,y-42*s,x+(e+4)*s,y-34*s],fill='#140c33')
    d.arc([x-14*s,y-38*s,x+14*s,y-18*s],20,160,fill='#140c33',width=max(2,int(3*s)))
    d.rectangle([x-55*s,y+135*s,x+55*s,y+162*s],fill='#555a70',**o)
def pill(d,cx,cy,s,size,fill,fg='white',w=860,h=110,outline='white'):
    d.rounded_rectangle([cx-w/2,cy-h/2,cx+w/2,cy+h/2],h/2.6,fill=fill,outline=outline,width=6)
    text(d,cx,cy,s,size,fg,w-50)
def confetti(d,t):
    r=random.Random(3)
    for i in range(90):
        x=r.randrange(W); v=r.randrange(350,800); y0=r.randrange(-700,500)
        y=y0+v*t; c=r.choice(['#ffd23f','#2ecc71','#ff4d6d','#3aa0ff','#ffffff'])
        if 0<y<1800: d.rectangle([x,y,x+12,y+26],fill=c)
def house(d,x,y,s,col):
    d.polygon([(x-s,y),(x,y-s*.85),(x+s,y)],fill=col)
    d.rectangle([x-s*.72,y,x+s*.72,y+s*.95],fill='#f4f4ff')
    d.rectangle([x-s*.18,y+s*.4,x+s*.18,y+s*.95],fill='#53407a')
disc=lambda d: text(d,540,1870,"Virtual o'yin, haqiqiy yer emas.",32,'#2a2350')

def hook(t):
    im,d=bg(t,'#120b33','#241452')
    d.ellipse([720,520,1000,800],fill='#e8e8f4')
    for x,y,r in [(800,600,32),(910,690,45),(860,580,18)]: d.ellipse([x-r,y-r,x+r,y+r],fill='#b9b9d0')
    # phone launch pad
    d.rounded_rectangle([300,1440,780,2050],60,fill='#0d0a1f',outline='white',width=8)
    for i in range(440):
        k=i/440; d.line([(322,1470+i),(758,1470+i)],fill=(int(120+135*k),int(50+40*k),int(200-90*k)))
    text(d,540,1560,'INSTAGRAM',50); text(d,540,1640,'@blogiino.ai',44)
    e=min(1,t/4.0); y=1150-520*e*e; x=540+90*e
    sh=math.sin(t*60)*5
    for i in range(9):
        r=random.Random(i); px=540+r.randrange(-190,190); py=1430+r.randrange(-25,35); rr=55+r.randrange(45)+18*math.sin(t*5+i)
        d.ellipse([px-rr,py-rr*.6,px+rr,py+rr*.6],fill='#d8d5ea')
    rocket(d,x+sh,y,1.15,t)
    text(d,540,170,'DIQQAT!',int(130+8*math.sin(t*9)),'#ff4d6d',stroke=10)
    text(d,540,320,'OYGA RAKETA!',118,'#ffd23f',stroke=10)
    if t>=3.16/SPEED:
        k=pop(t-3.16/SPEED)
        pill(d,540,460,'SIZ ICHIDAMISIZ?',int(64*k)+1,'#e6273c',w=880,h=130)
    return im

def lock(d,x,y):
    d.arc([x-55,y-90,x+55,y+30],180,360,fill='white',width=24); d.rounded_rectangle([x-80,y-30,x+80,y+90],22,fill='white')
PEOPLE=[(5.80,'ADLIYA VAZIRI','@kxalilov110','#e6273c','scale'),(7.88,'RAQAMLI TEXNOLOGIYALAR VAZIRI','@uchqur_burgut','#2b7de0','chip'),
        (11.28,'GENERAL','@xllx_pubgm_07','#22a05a','star'),(14.43,"KIBERXAVFSIZLIK BOSHLIG'I",'@uwmvp','#7a4ad0','lock')]
def icon(d,kind,x,y,col):
    if kind=='scale':
        d.line([(x,y-85),(x,y+75)],fill='white',width=16); d.line([(x-95,y-60),(x+95,y-60)],fill='white',width=16)
        d.line([(x-55,y+80),(x+55,y+80)],fill='white',width=18)
        for s in (-95,95):
            d.line([(x+s,y-60),(x+s-35,y+10),(x+s+35,y+10),(x+s,y-60)],fill='white',width=7); d.chord([x+s-42,y-20,x+s+42,y+40],0,180,fill='white')
    elif kind=='chip':
        for i in (-45,0,45):
            d.line([(x+i,y-105),(x+i,y+105)],fill='white',width=12); d.line([(x-105,y+i),(x+105,y+i)],fill='white',width=12)
        d.rounded_rectangle([x-75,y-75,x+75,y+75],16,fill='white'); text(d,x,y,'IT',66,col)
    elif kind=='star':
        d.polygon([(x+(105 if i%2==0 else 44)*math.sin(i*math.pi/5),y-(105 if i%2==0 else 44)*math.cos(i*math.pi/5)) for i in range(10)],fill='#ffd23f')
    else: lock(d,x,y)
def people(t):
    T=t*SPEED
    idx=-1
    for i,p in enumerate(PEOPLE):
        if T>=p[0]-0.1: idx=i
    im,d=bg(t)
    moon(d); disc(d)
    if idx<0:
        text(d,540,300,'YANGI',120,stroke=8); text(d,540,450,"YO'LOVCHILAR!",110,'#ffd23f',stroke=8)
        rocket(d,540,1000+25*math.sin(t*7),1.3,t)
        return im
    st,title,nick,col,kind=PEOPLE[idx]; u=t-(st-0.1)/SPEED; k=max(.05,pop(u))
    text(d,540,170,f'{idx+1}/4 · OY SHAHRIDA YANGI',48,stroke=5)
    words=title.split()
    if len(title)>18:
        text(d,540,300,' '.join(words[:-1]),82,'#ffd23f',stroke=7); text(d,540,405,words[-1]+'!',82,'#ffd23f',stroke=7)
    else: text(d,540,340,title+'!',110,'#ffd23f',stroke=8)
    r=190*k
    d.ellipse([540-r,720-r,540+r,720+r],fill=col,outline='white',width=12)
    if k>.8: icon(d,kind,540,720,col)
    pill(d,540,1040,nick,int(80*k)+1,'white','#140c33',w=940,h=160,outline=col)
    astro(d,540,1380,1.2,t)
    confetti(d,u)
    return im

BIG=['@kxalilov110','@uchqur_burgut','@xllx_pubgm_07','@uwmvp','sardorbek__245','maftuna.9863','ssodikzhonkhaiitov','abdullayeva0181','esm_stalin','masturaxon799']
people_db=[a['username'] for a in json.load(open('/home/claude/videolar/oy-shahri/aholi.json'))['aholi']]
SMALL=[n for n in people_db if '@'+n not in BIG and n not in BIG and n!='blogiino.ai']
COLS=['#e6273c','#2b7de0','#22a05a','#7a4ad0','#f08a24']
def city(t):
    u=t-17.40/SPEED
    im,d=bg(t)
    text(d,540,85,'MANA OY SHAHRI!',84,'#ffd23f',stroke=7)
    # villa
    pill(d,540,185,"@blogiino.ai — men shu yerda yashayman",40,'#ffd23f','#140c33',w=900,h=74)
    house(d,540,285,75,'#ffb21f')
    text(d,540,390,'YANGI 10 KISHI',40,'#5dffa0')
    for i,n in enumerate(BIG):
        x=285 if i%2==0 else 795; y=455+(i//2)*122
        if u<i*0.05: continue
        pill(d,x,y,n,38,'white','#140c33',w=480,h=60,outline=COLS[i%5])
        house(d,x,y+57,30,COLS[i%5])
    cols=5; rows=math.ceil(len(SMALL)/cols); top=1055; step=min(36,780//rows)
    for i,n in enumerate(SMALL):
        x=120+(i%cols)*210; y=top+(i//cols)*step
        if u<0.4+i*0.008: continue
        house(d,x-92,y-3,8,COLS[i%5]); text(d,x+10,y,n,21,'white',184)
    text(d,540,1885,"Aholi: %d kishi · Virtual o'yin, haqiqiy yer emas."%len(people_db),28,'#c9c9da')
    return im

def nextt(t):
    T=t*SPEED; u=t-22.60/SPEED
    im,d=bg(t)
    moon(d); disc(d)
    text(d,540,170,'KEYINGI REYSDA',76,stroke=6)
    text(d,540,300,'SIZNING ISMINGIZ',96,'#ffd23f',stroke=8)
    text(d,540,420,"HAM KO'RINADI!",96,'#ffd23f',stroke=8)
    pill(d,540,590,'@ SIZNING ISMINGIZ ?',int(58+4*math.sin(t*9)),'white','#e6273c',w=880,h=130,outline='#e6273c')
    if T>=25.1:
        text(d,540,760,"KIM BO'LIB UCHASIZ?",70,stroke=6)
        for i,(s,c) in enumerate([('Elchi','#2b7de0'),('Muftiy','#22a05a'),("Yoki o'zingizniki...",'#d6336c')]):
            if u>2.3+i*0.15: pill(d,540,880+i*130,s,52,c,w=720,h=104)
    if T>=26.1: pill(d,540,1290,"IZOHGA YOZING  ↓",54,'#ffd23f','#140c33',w=760,h=110)
    rocket(d,890+10*math.sin(t*5),1470+20*math.sin(t*6),0.55,t); astro(d,260,1500,0.95,t)
    return im

def thumb(d,x,y,s):
    d.rounded_rectangle([x-95*s,y-10*s,x-45*s,y+100*s],10*s,fill='white')
    d.rounded_rectangle([x-30*s,y-15*s,x+85*s,y+100*s],30*s,fill='white')
    d.line([(x-5*s,y+10*s),(x+25*s,y-90*s)],fill='white',width=int(46*s)); d.ellipse([x+2*s,y-113*s,x+48*s,y-67*s],fill='white')
def heart(d,x,y,s,c):
    d.polygon([(x+16*s*math.sin(a)**3,y-s*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))) for a in [i/60*2*math.pi for i in range(60)]],fill=c)
def sub(t):
    u=t-27.05/SPEED
    im,d=bg(t,'#3a0f3f','#561652')
    text(d,540,320,"OBUNA BO'LING",100,stroke=8); pill(d,540,500,'+  OBUNA',int(70*max(.1,pop(u))),'#2b7de0',w=640,h=150)
    text(d,540,760,'LAYK BOSING!',108,'#ffd23f',stroke=8)
    k=max(.1,pop(u-0.7))
    heart(d,540,1040,(15+1.2*math.sin(t*12))*k,'#ff3b5c'); thumb(d,540,1560,1.3*k)
    return im
def ad(t):
    u=t-28.98/SPEED
    im,d=bg(t,'#1c6fc4','#2a80d4')
    d.rounded_rectangle([420,330,660,500],20,fill='#140c33')
    d.polygon([(505,375),(505,455),(585,415)],fill='white')
    text(d,540,640,'BIZNESINGIZ UCHUN',80,stroke=8); text(d,540,770,'SHUNAQA VIDEO',92,'#ffd23f',stroke=8); text(d,540,900,'KERAKMI?',110,'#ffd23f',stroke=8)
    k=max(.1,pop(u))
    pill(d,540,1140,'TELEGRAMDA YOZING',int(62*k),'white','#1a6fc0',w=860,h=150,outline='#140c33')
    pill(d,540,1330,'Havola Instagram bioda',48,'#ffd23f','#140c33',w=740,h=110,outline='#140c33')
    return im

def frame(t):
    T=t*SPEED
    for end,fn in [(4.40,hook),(17.36,people),(22.60,city),(27.05,nextt),(28.98,sub),(99,ad)]:
        if T<end-0.03:
            im=fn(t); return im
if __name__=='__main__':
    if sys.argv[1]=='preview':
        ts=[0,3.3,4.6,5.9,8.0,11.6,15.2,20.0,24.8,27.2,28.4,31.5]
        sheet=Image.new('RGB',(2160,1920))
        for i,T in enumerate(ts): sheet.paste(frame(T/SPEED).resize((360,640)),((i%6)*360,(i//6)*640))
        sheet.crop((0,0,2160,1280)).save('preview.png')
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','voice.mp3',
          '-af',f'atempo={SPEED},loudnorm=I=-16:TP=-1.5,apad','-c:v','libx264','-pix_fmt','yuv420p','-crf','22','-c:a','aac','-ar','44100','-b:a','160k','-t',f'{DUR:.2f}','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
        for i in range(int(DUR*FPS)): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); sys.exit(p.wait())
