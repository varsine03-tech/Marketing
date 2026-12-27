import sys,json,subprocess,numpy as np,wave
S=sys.argv[1]; J=json.loads(sys.argv[2]); SR=48000; N=int(J["end"]*SR); v=np.zeros(N); duck=np.zeros(N)
for k,a,b,t in J["vo"]:
    d=b-a+.06
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a-.03),"-t",str(d),"-i",f"{S}/src/{k}.mp4","-ac","1","-ar",str(SR),"-af","highpass=f=80","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(float)
    f=np.abs(x).reshape(-1)[:len(x)//960*960].reshape(-1,960); r=np.sqrt((f**2).mean(1)); act=r[r>r.max()*.15]; x*= .11/np.sqrt((act**2).mean())
    n=int(.03*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n)
    x=np.tanh(x*1.4)/1.4; i=int((t-.03)*SR); L=min(len(x),N-i); v[i:i+L]+=x[:L]; duck[i:i+L]=1
rng=np.random.default_rng(3); bed=np.zeros(N)
def put(t,x,g):
    i=int(round(t*SR)); L=min(len(x),N-i)
    if L>0: bed[i:i+L]+=x[:L]*g
tt=lambda d:np.arange(int(d*SR))/SR
def kick(): t=tt(.28); return np.sin(2*np.pi*(48*t+ (95/28)*(1-np.exp(-28*t))))*np.exp(-13*t)
def tick(): t=tt(.05); n=rng.standard_normal(len(t)); return np.diff(n,prepend=0)*np.exp(-95*t)*.5
def wood(f): t=tt(.16); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t))*np.exp(-32*t)
def bass(f): t=tt(.42); return np.tanh(1.6*np.sin(2*np.pi*f*t))*np.exp(-5*t)*np.minimum(t*200,1)
t=0;b=0; notes=[55,55,65.4,49]; mel=[440,0,523.3,659.3,0,523.3,392,0]
while t<J["end"]-.6:
    put(t,kick(),.5 if b%2==0 else .0)
    if b%2==1: put(t,wood(880),.16)
    put(t+.25,tick(),.16); put(t+.125,tick(),.05)
    if b%2==0: put(t,bass(notes[(b//4)%4]),.22)
    for h in(0,.25):
        m=mel[(2*b+(h>0))%8]
        if m: put(t+h,wood(m),.10)
    t+=.5;b+=1
put(J["end"]-2.0,wood(440),.2)
k=int(.12*SR); e=np.convolve(duck,np.ones(k)/k,"same"); g=1-.62*e
fo=int(.5*SR); g[-fo:]*=np.linspace(1,0,fo)
y=v+bed*g*.55; y/=max(1,np.abs(y).max()/.89)
w=wave.open(f"{S}/out/mix.wav","w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype(np.int16).tobytes()); w.close()
