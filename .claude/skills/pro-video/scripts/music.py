import numpy as np,wave
sr=44100;D=28.6;n=int(sr*D);x=np.zeros(n);rng=np.random.default_rng(3)
def add(t,s):
    i=int(t*sr);s=s[:n-i];x[i:i+len(s)]+=s
T=lambda d:np.arange(int(sr*d))/sr
beat=60/112
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
hz=lambda m:440*2**((m-69)/12)
for b in range(int(D/beat)):
    t=b*beat;c=chords[(b//4)%4];k=T(.22)
    add(t,.8*np.sin(2*np.pi*(45*k+90*(1-np.exp(-k*30))/30))*np.exp(-k*16))
    h=T(.05);add(t+beat/2,.12*np.diff(rng.standard_normal(len(h)+1))*np.exp(-h*90))
    p=T(beat);add(t,.22*np.sin(2*np.pi*hz(c[0]-12)*p)*np.exp(-p*4))
    for j in range(2):
        q=T(.3);add(t+j*beat/2,.13*np.sin(2*np.pi*hz(c[(b*2+j)%3]+12)*q)*np.exp(-q*11))
for t in [2.76,7.6,10.8,13.08,15.56,17.46,19.78,24.78]:
    w=T(.45);s=np.convolve(rng.standard_normal(len(w)),np.ones(8)/8,'same');add(t-.25,.6*s*np.sin(np.pi*w/.45)**3)
x*=np.minimum(1,(D-T(D)[:n])/1.2)
x/=np.abs(x).max()
w=wave.open('music.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32000).astype(np.int16).tobytes())
