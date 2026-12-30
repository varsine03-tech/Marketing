import sys,numpy as np,wave
S,END=sys.argv[1],float(sys.argv[2]); SR=48000; N=int(END*SR); B=60/90; OP=4*B; D=4*B; ET=OP+7*D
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
def whoosh(d=.55): t=T(d); return band(rng.standard_normal(len(t)),500,4500)*np.sin(np.pi*t/d)**2.5
CH=[[45,57,60,64,71],[41,53,60,64,69],[48,55,60,64,67],[43,55,59,62,69]]
AR=[2,3,4,3,2,4,3,1]
for b in range(8):
    t0=b*D; c=CH[b%4]; put(wet,t0,pad(c[1:],D+.5),.16)
    tb=T(D*.95); put(dry,t0,np.sin(2*np.pi*hz(c[0]-12 if c[0]>45 else c[0])*tb)*np.exp(-.7*tb)*np.minimum(tb*60,1)*np.minimum((D*.95-tb)*20,1),.26)
    for e in range(8):
        m=c[AR[e]]+(12 if b>=4 and e%2 else 0); put(wet,t0+e*B/2,pluck(m),.20 if e%2==0 else .13,(-.45,.45)[e%2])
    for k in range(4):
        if b>=1: put(dry,t0+k*B+B/2,tick,.05,.3)
        if b>=1 and k%2==0: put(dry,t0+k*B,kick,.42)
        if b>=2 and k%2==1: put(dry,t0+k*B,rim,.10,-.1)
    if b: put(wet,t0-.02,whoosh(),.07,(-.3,.3)[b%2])        # the push
    put(wet,t0+1.9*B,pluck(c[4]+12,1.4),.12,.2)               # the work closes
put(dry,ET+.55,kick,.6)
for m in(45,57,60,64,71): put(wet,ET+.55,pluck(m,2.5),.24)
put(wet,ET,whoosh(.7),.09)
t=T(1.6); ir=rng.standard_normal((2,len(t)))*np.exp(-3.4*t); n=N+len(t); w=np.stack([np.fft.irfft(np.fft.rfft(wet[c],n)*np.fft.rfft(ir[c],n),n)[:N] for c in(0,1)]); w*=.34*np.sqrt((wet**2).mean())/np.sqrt((w**2).mean())
y=np.tanh((dry+wet+w)*1.1); y[:,-int(.5*SR):]*=np.linspace(1,0,int(.5*SR)); y*=.85/np.abs(y).max()
o=wave.open(S+"/ew/mix.wav","w"); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((y.T*32767).astype(np.int16).tobytes()); o.close()
