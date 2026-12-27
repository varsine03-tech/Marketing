import sys,json,subprocess,numpy as np,wave
from numpy.fft import rfft,irfft
S=sys.argv[1]; J=json.loads(sys.argv[2]); SR=48000; N=int(J["end"]*SR); v=np.zeros(N)
for k,a,b,t in J["vo"]:
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a-.03),"-t",str(b-a+.06),"-i",f"{S}/src/{k}.mp4","-ac","1","-ar",str(SR),"-af","highpass=f=120","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(float)
    r=np.sqrt((x[:len(x)//960*960].reshape(-1,960)**2).mean(1)); x*=.11/np.sqrt((r[r>r.max()*.15]**2).mean())
    n=int(.06*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); i=int((t-.03)*SR); L=min(len(x),N-i); v[i:i+L]+=np.tanh(x[:L])
rng=np.random.default_rng(5); dr=np.zeros((2,N)); mu=np.zeros((2,N))
def put(B,t,x,g,pan=0):
    i=int(round(t*SR)); L=min(len(x),N-i)
    if L>0:
        B[0,i:i+L]+=x[:L]*g*(1-max(pan,0)); B[1,i:i+L]+=x[:L]*g*(1+min(pan,0))
tt=lambda d:np.arange(int(d*SR))/SR
def band(x,lo,hi):
    X=rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(lo/np.maximum(f,1))**6)/(1+(f/hi)**6); return irfft(X,len(x))
def saw(f,t,n=14): return sum(np.sin(2*np.pi*f*h*t)/h for h in range(1,n+1))
t=tt(.34); KICK=np.tanh(1.8*np.sin(2*np.pi*(50*t+130/32*(1-np.exp(-32*t))))*np.exp(-9*t))+band(rng.standard_normal(len(t)),1500,6000)*np.exp(-400*t)*.4
t=tt(.2); CLAP=band(rng.standard_normal(len(t)),900,5000)*(np.exp(-26*t)+.7*np.exp(-300*abs(t-.012))+.7*np.exp(-300*abs(t-.024)))
t=tt(.05); HAT=band(rng.standard_normal(len(t)),7000,15000)*np.exp(-80*t)
t=tt(.2); OH=band(rng.standard_normal(len(t)),6500,14000)*np.exp(-18*t)
def bass(f,d): t=tt(d); return np.tanh(2*(np.sin(2*np.pi*f*t)+.35*saw(f,t,5)))*np.exp(-4*t)*np.minimum(t*300,1)*np.minimum((d-t)*150,1)
def stab(ch,d=.26):
    t=tt(d); x=sum(saw(f*q,t,10) for f in ch for q in(.997,1.004)); return band(x*np.exp(-13*t)*np.minimum(t*400,1),180,2600)/len(ch)
hz=lambda m:440*2**((m-69)/12)
CH=[[57,60,64,67],[53,57,60,64],[60,64,67,71],[55,59,62,65]]; RT=[33,29,36,31]
E=J["end"]; LE=J["LE"]; beats=int(E/.5)
for b in range(beats+1):
    t=b*.5; bar=b//4; c=bar%4; full=1.5<=t<LE
    if t<LE: put(dr,t,KICK,.62)
    if full:
        if b%2==1: put(dr,t,CLAP,.34)
        put(dr,t+.25,OH,.17,.2)
        for q in(0,.125,.25,.375): put(dr,t+q,HAT,.10 if q in(.125,.375) else .06,-.3)
        for q,o in ([(0.25,0),(.375,12)] if b%2==0 else [(0,0),(.25,7),(.375,0)]): put(mu,t+q,bass(hz(RT[c]+o),.13 if q else .2),.30)
    if t<LE and b%4 in(0,1,3):
        q={0:0,1:.25,3:.125}[b%4]; put(mu,t+q,stab([hz(m) for m in CH[c]]),.42,.15 if b%2 else -.15); put(mu,t+q+.375,stab([hz(m) for m in CH[c]]),.12,-.5 if b%2 else .5)
# rise into the first artist, final hit on the logo
t=tt(.5); n=band(rng.standard_normal(len(t)),2500,12000)*(t/.5)**3; put(dr,1.0,n,.3)
lh=LE+.4; put(dr,lh,KICK,.8); t=tt(1.6); put(mu,lh,sum(np.sin(2*np.pi*hz(m)*t)+.4*np.sin(4*np.pi*hz(m)*t) for m in[45,57,60,64,71])*np.exp(-2.4*t)/5,.5)
g=np.ones(N)
for b in range(int(LE*2)):
    i=int(b*.5*SR); L=min(int(.22*SR),N-i); g[i:i+L]=np.minimum(g[i:i+L],.35+.65*np.linspace(0,1,L)**.7)
m=np.tanh((dr+mu*g)*1.0); m[:,-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))
rms=lambda x:np.sqrt((x**2).mean()); m*=.13/rms(m[:,int(2*SR):int(LE*SR)])
def save(n,y):
    y=y/max(1,np.abs(y).max()/.92); w=wave.open(f"{S}/out/{n}.wav","w"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y.T*32767).astype(np.int16).tobytes()); w.close()
save("mixA",m+v*.22)   # voice about 13 dB under its own old level, ~14 dB under the music
save("mixB",np.stack([v,v])*.22)
