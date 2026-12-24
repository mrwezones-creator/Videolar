import numpy as np,subprocess,wave
sr=48000;END=33.5;N=int(END*sr);rng=np.random.default_rng(3);mus=np.zeros(N);fx=np.zeros(N)
def add(b,t,x):
    i=int(t*sr);n=min(len(x),N-i)
    if n>0:b[i:i+n]+=x[:n]
def tt(d):return np.arange(int(d*sr))/sr
def note(f,d,dec=5):t=tt(d);return (np.sin(2*np.pi*f*t)+.25*np.sin(6*np.pi*f*t))*np.minimum(1,t/.005)*np.exp(-dec*t/d)
beat=60/112;k=0;t=0
ch=[[261.6,329.6,392],[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7]]
while t<END:
    c=ch[(k//4)%4]
    add(mus,t,note(c[0]/2,beat*.8)*.4)
    add(mus,t+beat/2,sum(note(f,beat*.4)for f in c)*.07)
    add(mus,t,note(c[[0,1,2,1][k%4]]*2,beat*.5)*.1)
    x=rng.standard_normal(int(.04*sr));add(mus,t+beat/2,np.diff(x,prepend=0)*np.exp(-tt(.04)*120)*.08)
    t+=beat;k+=1
def whoosh():
    d=.35;t=tt(d);return np.convolve(rng.standard_normal(len(t)),np.ones(25)/25,'same')*np.sin(np.pi*t/d)**2*2
def pop():t=tt(.12);return np.sin(2*np.pi*(400*t+2500*t*t))*np.exp(-30*t)
def thud():t=tt(.4);return np.sin(2*np.pi*(120*t-100*t*t))*np.exp(-9*t)
def ding(f=1046):return note(f,.7,6)+note(f*1.5,.7,6)*.5
for s in [1.9,5.6,11.35,14.05,15.9,18.7,22.2,25.2,27.75]:add(fx,s-.15,whoosh()*.2)
for i,s in enumerate([5.87,6.76,7.84]):add(fx,s,pop()*.4)
add(fx,8.75,thud()*.8)
for s in [12,13.07,14.5]:add(fx,s,ding(880)*.2)
for i,s in enumerate([22.29,22.96,23.76,24.4]):add(fx,s,note(523*2**(i*3/12),.4)*.3)
for i,f in enumerate([523,659,784,1047]):add(fx,26.3+i*.1,ding(f)*.22)
for s in [27.8,28.0,31.6]:add(fx,s,pop()*.35)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice.mp3','-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True).stdout,np.int16)/32768
voice=np.zeros(N);add(voice,0,v)
env=np.convolve(np.abs(voice),np.ones(sr//5)/(sr//5),'same');duck=1-.55*np.clip(env/.05,0,1)
m=voice*1.1+mus*duck*.35+fx*(.5+.5*duck)*.7
m*=np.clip((END-np.arange(N)/sr)/.5,0,1);m=m/np.abs(m).max()*.95
w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m*32767).astype(np.int16).tobytes())
