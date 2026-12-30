# Edgar's works: mirrored split screen. usage: works.py ROOT clips|part i n|stills out t...
import sys,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1]; W,H,FPS=1080,1920,30; BLUE=(18,10,143); SL=.6
BT=60/90; OP=4*BT; D=4*BT; X=.55            # opening, one work, push length
CW,CH=1280,720
# name:(start,source seconds)
C=dict(talk1=(552.0,2.1),talk2=(702.0,2.1),talk3=(2060.2,2.1),talk4=(908.0,2.1),talk5=(258.0,2.1),talk6=(2095.0,2.1),
 gold=(428.52,1.9),bronze=(430.56,1.95),heads=(946.2,2.1),mosaic=(942.0,2.1),bust=(872.8,2.1),bug=(1513.6,2.1),
 knot=(34.62,2.05),figure=(1993.8,2.1),fish=(345.0,2.1),shelf=(230.2,2.1),tire=(2121.6,1.9),man=(2119.42,2.05))
NF=int((D+X)*FPS)+4
# companion, work, focus of the work in the tall half (cx,cy), focus of the companion, square window of the work (cx, width as part of 720)
P=[("talk3","man",(.52,.45),(.36,.42),.5),      # opening
 ("bronze","gold",(.50,.5),(.27,.45),.49),
 ("talk1","heads",(.42,.5),(.42,.42),.52),
 ("mosaic","bust",(.52,.5),(.45,.5),.55),
 ("talk6","figure",(.52,.5),(.38,.42),.5),
 ("talk4","bug",(.52,.5),(.32,.42),.50),
 ("shelf","knot",(.60,.5),(.55,.5),.58),
 ("talk2","fish",(.50,.5),(.42,.42),.52)]
END_T=OP+7*D; END=END_T+3.2
def clip(k):
    p=f"{S}/ew/{k}.raw"
    return np.memmap(p,np.uint8,"r").reshape(-1,CH,CW,3)
def mk(k):
    a,d=C[k]
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(d),"-i",f"{S}/src/edgar.mp4","-an","-vf",
     f"hqdn3d=2:2:4:4,setpts=PTS/{SL},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1,scale={CW}:{CH}:flags=lanczos,unsharp=5:5:0.8:3:3:0,tpad=stop_mode=clone:stop_duration=2","-frames:v",str(NF),"-f","rawvideo","-pix_fmt","rgb24",f"{S}/ew/{k}.raw"],check=True)
F=lambda n,s,w:(lambda f:(f.set_variation_by_axes([w] if len(f.get_variation_axes())==1 else [w,100] if f.get_variation_axes()[0]["name"] in(b"Weight","Weight") else [100,w]),f)[1])(ImageFont.truetype(f"{S}/fonts/{n}.ttf",s))
ease=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(min(max(x,0),1))
out=lambda x:1-(1-min(max(x,0),1))**4
yy=np.linspace(0,1,H)[:,None,None]
SH=1-.62*np.clip((.30-yy)/.16,0,1)**1-.55*np.clip((yy-.52)/.12,0,1)
def crop(im,cx,cy,w,h,z):   # fill w x h around focus, z>=1 zoom
    a=w/h; ch=CH/z; cw=ch*a
    if cw>CW: cw=CW/z; ch=cw/a
    x=min(max(cx*CW-cw/2,0),CW-cw); y=min(max(cy*CH-ch/2,0),CH-ch)
    return np.asarray(im.resize((w,h),Image.BICUBIC,box=(x,y,x+cw,y+ch))).astype(np.float32)
def tone(a,blue):
    if blue:
        l=(a@np.array([.3,.59,.11],np.float32))[...,None]/255; return np.clip(l**1.15,0,1)*np.array([118,120,255],np.float32)*.80+np.array(BLUE,np.float32)*.45
    return np.clip((a-128)*1.06+126,0,255)
Q=720; QX,QY=(W-Q)//2,400
def scene(i,lt):
    A,B,fb,fa,sq=P[i]; n=min(max(int(lt*FPS),0),NF-1); ia,ib=Image.fromarray(clip(A)[n]),Image.fromarray(clip(B)[n]); z=1.03+.035*lt
    side=i%2                                  # which half carries the work
    a=tone(crop(ia,*fa,W//2,H,z*1.0),1); b=tone(crop(ib,*fb,W//2,H,z*1.0),0)
    qa=tone(crop(ia,*fa,Q//2,Q,z),0); qb=tone(crop(ib,*fb,Q//2,Q,z),0); whole=tone(crop(ib,sq,.5,Q,Q,1.0+.02*lt),0)
    L,R=(a,b) if side==0 else (b,a); qL,qR=(qb,qa) if side==0 else (qa,qb)
    return L,R,np.concatenate([qL,qR],1),whole,side
def push(o,n,p,d):   # d=+1 new comes from below
    h=o.shape[0]; k=int(round(h*p))
    if k<=0: return o
    if k>=h: return n
    return np.concatenate([o[k:],n[:k]]) if d>0 else np.concatenate([n[h-k:],o[:h-k]])
def comp(i,lt,prev=None):
    L,R,q,w,side=scene(i,lt); p=ease(lt/X) if i else 1
    # the work closes over the whole square after two beats
    k=ease((lt-1.9*BT)/.6)
    if k>0:
        m=int(round(Q//2*k)); q=q.copy(); c=Q//2
        if side==0: q[:,:c]=q[:,:c]*(1-k)+w[:,:c]*k; q[:,c:c+m]=w[:,c:c+m]
        else: q[:,c:]=q[:,c:]*(1-k)+w[:,c:]*k; q[:,c-m:c]=w[:,c-m:c]
    if p<1:
        oL,oR,_,ow,_=scene(i-1,(OP if i==1 else D)+lt); d=1 if i%2 else -1
        L=push(oL,L,p,d); R=push(oR,R,p,-d); c=Q//2
        p2=ease((lt-.08)/X); q=np.concatenate([push(ow[:,:c],q[:,:c],p2,-d),push(ow[:,c:],q[:,c:],p2,d)],1)
    f=np.concatenate([L,R],1)*SH
    if i==0:
        o=out(lt/.6); h=int(Q*o)//2*2; y=QY+(Q-h)//2
        if h: f[y:y+h,QX:QX+Q]=q[(Q-h)//2:(Q-h)//2+h]
    else: f[QY:QY+Q,QX:QX+Q]=q
    return f
fn=F("inter",66,800); fs=F("inter",32,600); fa=F("arm",36,650)
def text(im,t):
    d=ImageDraw.Draw(im)
    def line(x,y,s,f,t0,anchor,t1=99,fill=(255,255,255)):
        if t<t0 or t>t1: return
        o=out((t-t0)/.45); b=d.textbbox((0,0),s,font=f,anchor="ls"); h=b[3]-b[1]+14; w=b[2]-b[0]+8
        l=Image.new("L",(w,h),0); ImageDraw.Draw(l).text((4-b[0],7-b[1]+h*(1-o)),s,font=f,fill=255,anchor="ls")
        x0=x-{"l":0,"c":w//2,"r":w}[anchor]; im.paste(Image.new("RGB",(w,h),fill),(int(x0),int(y)),l)
    line(W//2-14,290,"Edgar",fn,.25,"r"); line(W//2+14,290,"Grigoryan",fn,.37,"l")
    line(W//2,1160,"Սիրահարվեցի քանդակագործությանը",fa,.7,"c",OP+.1)
    line(W//2-24,1168,"#120A8F",fs,OP+.35,"r"); line(W//2+24,1168,"YouTube @MeetArte",fs,OP+.45,"l")
def logo():
    g=Image.open(f"{S}/src/logo.png").convert("L"); a=np.array(g); ys,xs=np.where(a>120); g=g.crop((xs.min()-2,ys.min()-2,xs.max()+3,ys.max()+3))
    g=g.resize((460,round(g.height*460/g.width)),Image.LANCZOS); return g.point(lambda v:int(min(max((v-95)*4,0),255)))
LG=logo()
RN=np.random.default_rng(3).normal(0,3.2,(H+64,W+64,1)).astype(np.float32)
def draw(t):
    n=int(round(t*FPS))
    if t<OP: f=comp(0,t); im=None
    else:
        i=min(1+int((t-OP)/D+1e-6),7); f=comp(i,t-OP-(i-1)*D)
    gx,gy=(n*37)%64,(n*53)%64; f=f+RN[gy:gy+H,gx:gx+W]
    im=Image.fromarray(np.clip(f,0,255).astype(np.uint8)); text(im,t)
    if t>=END_T:   # two blue halves close from opposite sides, then the logo
        p=ease((t-END_T)/.6); k=int(H*p); B=Image.new("RGB",(W//2,k),BLUE) if k else None
        if B: im.paste(B,(0,H-k)); im.paste(B,(W//2,0))
        if t>END_T+.55:
            o=out((t-END_T-.55)/.6); h=int(LG.height*o); im.paste(Image.new("RGB",(LG.width,max(h,1)),(255,255,255)),((W-LG.width)//2,760-LG.height//2+(LG.height-h)//2),LG.crop((0,(LG.height-h)//2,LG.width,(LG.height-h)//2+max(h,1))))
            d2=t-END_T-1.0
            def l(x,y,s,f,o,fill=(255,255,255)):
                if o>0: ImageDraw.Draw(im).text((x,y),s,font=f,anchor="mm",fill=tuple(int(BLUE[c]+(fill[c]-BLUE[c])*out(o/.4)) for c in range(3)))
            l(W//2,1060,"Edgar Grigoryan",F("inter",46,700),d2); l(W//2,1125,"YouTube @MeetArte",fs,d2-.15)
    return im
m=sys.argv[2]
if m=="clips":
    from concurrent.futures import ThreadPoolExecutor
    list(ThreadPoolExecutor(4).map(mk,C)); print({k:len(clip(k)) for k in C},"end",END)
elif m=="stills":
    ts=list(map(float,sys.argv[4:])); c=8; o=Image.new("RGB",(c*272,(len(ts)+c-1)//c*484),(255,0,255))
    for j,t in enumerate(ts):
        im=draw(t)
        if os.environ.get("SAFE"):
            r=Image.new("RGB",im.size,(255,0,0)); k=Image.new("L",im.size,90); ImageDraw.Draw(k).rectangle((70,270,940,1250),fill=0); im.paste(r,(0,0),k)
        o.paste(im.resize((270,480)),(j%c*272,j//c*484))
    o.save(sys.argv[3])
elif m=="part":
    i,n=int(sys.argv[3]),int(sys.argv[4]); T=int(round(END*FPS)); a,b=T*i//n,T*(i+1)//n
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","14","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"{S}/ew/p{i}.mp4"],stdin=subprocess.PIPE)
    for f in range(a,b): p.stdin.write(draw(f/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0
