import numpy as np, json, subprocess, wave
C=json.load(open('cues.json')); sr=48000; N=int(C['end']*sr); s=C['s']
rng=np.random.default_rng(1); mus=np.zeros(N); fx=np.zeros(N)
def add(buf,t,x):
    i=int(t*sr); n=min(len(x),N-i)
    if n>0: buf[i:i+n]+=x[:n]
def tt(d): return np.arange(int(d*sr))/sr
def note(f,d,a=.02,dec=3): t=tt(d); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.minimum(1,t/a)*np.exp(-dec*t/d)
# pad + pulse; minor while tense, major after the mirror breaks
beat=60/96; t=0; k=0
while t<C['end']:
    happy = t>=s[11]
    chords=[[220,261.6,329.6],[174.6,220,261.6],[146.8,174.6,220],[164.8,207.7,246.9]] if not happy or t>=s[14] else [[261.6,329.6,392],[196,246.9,293.7],[220,261.6,329.6],[174.6,220,261.6]]
    ch=chords[(k//4)%4]
    if k%4==0:
        for f in ch: add(mus,t,note(f,beat*4.2,.5,1.2)*.12)
    add(mus,t,note(ch[0]/2,beat*.9,.005,4)*.35)
    for j in range(2): add(mus,t+j*beat/2,note(ch[(k*2+j)%3]*2,beat/2,.004,5)*.09)
    t+=beat; k+=1
def boom(d=.9): t=tt(d); return np.sin(2*np.pi*(90*t-30*t*t))*np.exp(-5*t)+rng.standard_normal(len(t))*np.exp(-25*t)*.3
def whoosh(d=.45):
    t=tt(d); n=np.convolve(rng.standard_normal(len(t)),np.ones(30)/30,'same'); return n*np.sin(np.pi*t/d)**2*2
def glass():
    t=tt(1.3); x=rng.standard_normal(len(t)); x=np.diff(x,prepend=0)*np.exp(-7*t)*.5
    for f in rng.uniform(2000,7000,14): x+=np.sin(2*np.pi*f*t)*np.exp(-rng.uniform(5,14)*t)*.08
    return x
for i in range(1,16):
    if i not in (7,8): add(fx,s[i]-.2,whoosh()*.16)
add(fx,0,boom(1.4)*.55); add(fx,s[3],boom()*.6)
for h in C['hits']: add(fx,h,boom(.6)*.6); add(fx,h,glass()[:int(.3*sr)]*.3)
add(fx,s[8],glass()*.75); add(fx,s[8],boom()*.5)
add(fx,s[12]+3.0,boom(1.2)*.45)
for j,f in enumerate([523,659,784,1047]): add(fx,s[13]+j*.09,note(f,.5)*.2)
add(fx,s[14]+1.0,boom(1.6)*.5)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice.mp3','-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768
voice=np.zeros(N); add(voice,0,v)
env=np.convolve(np.abs(voice),np.ones(sr//5)/(sr//5),'same'); duck=1-.55*np.clip(env/.05,0,1)
mix=voice*1.1+mus*duck*.4+fx*(.55+.45*duck)*.75
mix*=np.minimum(1,(C['end']-np.arange(N)/sr)/.6).clip(0,1)
mix=np.clip(mix/np.abs(mix).max()*.95,-1,1)
w=wave.open('mix.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes())
