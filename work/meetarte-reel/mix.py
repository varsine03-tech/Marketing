import sys,json,subprocess,numpy as np,wave
S=sys.argv[1]; J=json.loads(sys.argv[2]); SR=48000; N=int(J["end"]*SR)
def load(f,a=0,d=None,ch=2,hp=20):
    c=["ffmpeg","-v","error","-ss",str(max(a,0))]+(["-t",str(d)] if d else[])+["-i",f,"-ac",str(ch),"-ar",str(SR),"-af",f"highpass=f={hp}","-f","f32le","-"]
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).astype(float).reshape(-1,ch).T
M=load(S+"/dl2/m.mp4"); B=np.zeros((2,N)); v=np.zeros(N)
def seg(a,b,fi=.003,fo=.05):
    x=M[:,int(a*SR):int(b*SR)].copy(); n=int(fi*SR); k=int(fo*SR); x[:,:n]*=np.linspace(0,1,n); x[:,-k:]*=np.linspace(1,0,k)**1.5; return x
def put(t,x,g=1):
    i=int(t*SR); L=min(x.shape[1],N-i)
    if L>0: B[:,i:i+L]+=x[:,:L]*g
def onset(t0):   # exact start of a hit near t0
    y=np.abs(np.diff(M.mean(0)[int((t0-.05)*SR):int((t0+.05)*SR)])); e=np.convolve(y,np.ones(48)/48,"same"); return t0-.05+int(np.argmax(np.diff(e,prepend=e[0])))/SR
h=[onset(q) for q in(5.29,5.69,6.13,6.65,7.26)]; print("onsets",np.round(h,3))
ends=h[1:]+[min(7.9,M.shape[1]/SR)]
rng=np.random.default_rng(1); T=np.arange(int(1.7*SR))/SR; ir=rng.standard_normal((2,len(T)))*np.exp(-2.6*T); 
def tail(x):
    n=x.shape[1]+len(T); w=np.stack([np.fft.irfft(np.fft.rfft(x[c],n)*np.fft.rfft(ir[c],n),n) for c in(0,1)]); w*=np.sqrt((x**2).mean())*.6/np.sqrt((w[:,:SR]**2).mean()); w[:,:x.shape[1]]+=x; return w
long=[tail(seg(a,b-.012,fo=.12)) for a,b in zip(h,ends)]
put(0,seg(0,h[0]-.9,fo=.02)[:, :int(4.385*SR)])
cuts=[4.4]+[x for x in J["hits"] if x>4.41]+[J["t"]+.08+i*.05*1.6 for i in range(6)]+[J["t"]+1.5,J["LE"]+.05,J["LE"]+.42]
cuts=sorted(cuts)
for i,c in enumerate(cuts):
    nx=cuts[i+1] if i+1<len(cuts) else J["end"]; d=nx-c; x=long[(i*2)%5].copy(); L=min(x.shape[1],int((d+.02)*SR)); x=x[:,:L]; k=min(int(.02*SR),L); 
    if nx<J["end"]: x[:,-k:]*=np.linspace(1,0,k)
    put(c-.004,x,1 if d>.2 else .8)
for k,a,b,t in J["vo"]:
    x=load(f"{S}/src/{k}.mp4",a-.03,b-a+.06,1,120)[0]; r=np.sqrt((x[:len(x)//960*960].reshape(-1,960)**2).mean(1)); x*=.11/np.sqrt((r[r>r.max()*.15]**2).mean())
    n=int(.06*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); i=int((t-.03)*SR); L=min(len(x),N-i); v[i:i+L]+=np.tanh(x[:L])
B*=.15/np.sqrt((B[:,:int(4*SR)]**2).mean()); B[:,-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))
def save(n,y):
    y=np.tanh(y*1.1)/1.1; y=y/max(1,np.abs(y).max()/.92); w=wave.open(f"{S}/out/{n}.wav","w"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y.T*32767).astype(np.int16).tobytes()); w.close()
save("mix3",B+v*.2); print("cuts",len(cuts),"end",J["end"])
