import sys,numpy as np,wave,subprocess
S,END=sys.argv[1],31.6; SR=48000; N=int(END*SR); B=60/76; VT=17.9
rng=np.random.default_rng(2); dry=np.zeros((2,N)); wet=np.zeros((2,N)); hz=lambda m:440*2**((m-69)/12)
T=lambda d:np.arange(int(d*SR))/SR
def put(A,t,x,g,p=0):
    i=int(round(t*SR)); L=min(len(x),N-i)
    if L>0: A[0,i:i+L]+=x[:L]*g*np.sqrt((1-p)/2)*1.41; A[1,i:i+L]+=x[:L]*g*np.sqrt((1+p)/2)*1.41
def band(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(lo/np.maximum(f,1))**6)/(1+(f/hi)**6),len(x))
def pluck(m,d=1.8):   # soft felt-piano like tone
    t=T(d); f=hz(m); x=sum(a*np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*t)*np.exp(-(1.6+1.1*h)*t) for h,a in((1,1),(2,.45),(3,.22),(4,.12),(5,.06)))
    return x*np.minimum(t*220,1)*np.minimum((d-t)*20,1)
def pad(ch,d):
    t=T(d); x=sum(np.sin(2*np.pi*hz(m)*q*t+k)*(.6 if m>60 else 1) for k,m in enumerate(ch) for q in(.998,1.002)); return x/len(ch)*np.minimum(t/.5,1)*np.minimum((d-t)/.6,1)
t=T(.5); kick=np.sin(2*np.pi*(46*t+70/28*(1-np.exp(-28*t))))*np.exp(-7*t)
t=T(.09); tick=band(rng.standard_normal(len(t)),5000,11000)*np.exp(-60*t)
t=T(.16); rim=band(rng.standard_normal(len(t)),700,2600)*np.exp(-45*t)

def bell(m,d=2.6):
    t=T(d); f=hz(m); return sum(a*np.sin(2*np.pi*f*h*t)*np.exp(-k*t) for h,a,k in((1,1,2.2),(2.01,.35,3.2),(2.76,.3,4.5),(5.4,.12,8)))*np.minimum(t*400,1)*np.minimum((d-t)*20,1)
CH=[[48,55,60,64,67],[45,57,60,64,69],[41,53,60,65,69],[43,55,59,62,67]]; PA=[1,3,4,2,3,4,3,2]
bar=4*B
for b in range(int(END/bar)+1):
    t0=b*bar; c=CH[b%4]; q=1 if VT-.6<t0+bar and t0<VT+3.4 else 0
    put(wet,t0,pad(c[1:],bar+.6),.15)
    if b>=1: tb=T(bar*.95); put(dry,t0,np.sin(2*np.pi*hz(c[0]-12)*2*tb)*np.exp(-.8*tb)*np.minimum(tb*50,1)*np.minimum((bar*.95-tb)*20,1),.18)
    for e in range(8):
        tt=t0+e*B/2
        if tt>END-3: break
        put(wet,tt,pluck(c[PA[e]]+(12 if b>=6 and e%2 else 0)),.19 if e%2==0 else .12,(-.4,.4)[e%2])
        if b>=2 and e%2 and not q: put(dry,tt,tick,.03,.3)
    if b>=2 and not q: put(dry,t0,kick,.28); put(dry,t0+2*B,kick,.22)
for k,(x,m) in enumerate(((3.45,72),(3.7,76),(4.0,79),(4.25,84),(4.5,88),(4.8,91),(22.75,84),(24.85,88),(28.5,91))): put(wet,x,bell(m),.13,(-.4,.4)[k%2])
for m in(48,60,64,67,72,76): put(wet,28.5,pluck(m,2.9),.14)
t=T(1.6); ir=rng.standard_normal((2,len(t)))*np.exp(-3.4*t); n=N+len(t); w=np.stack([np.fft.irfft(np.fft.rfft(wet[c],n)*np.fft.rfft(ir[c],n),n)[:N] for c in(0,1)]); w*=.34*np.sqrt((wet**2).mean())/np.sqrt((w**2).mean())

y=np.tanh((dry+wet+w)*1.1); y*=.5/np.abs(y).max(); fd=np.ones(N); fd[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR)); y*=fd
r=subprocess.run(["ffmpeg","-v","error","-ss","324.33","-t","3.68","-i",S+"/src/armine.wav","-af","highpass=f=90,afade=t=in:d=0.08,afade=t=out:st=3.5:d=0.18,loudnorm=I=-15:TP=-2","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
v=np.frombuffer(r,np.float32); i=int((VT-.05)*SR); g=np.ones(N); t=np.arange(N)/SR; g-=.72*np.clip(np.minimum((t-VT+.5)/.45,(VT+4.1-t)/.6),0,1)
for nm,vo in(("mix",1),("voiceover_bed",1)):
    o_=y*(g if nm=="mix" else g*.45); o_=o_.copy(); o_[:,i:i+len(v)]+=v[:N-i]*.95; o_=np.clip(o_,-.97,.97)
    o=wave.open(f"{S}/hm/{nm}.wav","w"); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((o_.T*32767).astype(np.int16).tobytes()); o.close()
