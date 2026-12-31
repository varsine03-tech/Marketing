# "A home for Armenian art": a tuff-stone house whose windows are real footage. usage: home.py ROOT clips|stills out t..|part i n
import sys,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=sys.argv[1]; W,H,FPS=1080,1920,30; END=31.6
WINE=(58,17,24); TUFF=np.array([211,152,124]); CREAM=(250,238,224); GLOW=(255,206,140)
WW,WH=600,900; PX,PY=800,1150
X0,X1,Y0,Y1=-1400,1400,-1560,2960      # facade bounds in world units
# window id:(col,row, source, start, focus x, focus y, height fraction)
C=dict(hands=("maggie",71.6,.50,.5,1.0,2.2),sculpt=("armine",142.75,.52,.5,1.0,2.75),v1=("armine",323.78,.55,.5,1.0,2.86),v2=("armine",326.66,.62,.5,1.0,1.6),sketch=("maggie",70.6,.42,.5,1.0,9),gold=("edgar",428.52,.5,.5,1.0,1.9),
 rubina=("rubina",99.6,.48,.40,.80,6),sona=("sona",107.0,.40,.5,.96,6),gor=("gor",1399.5,.40,.5,.96,6),rec=("maggie",221.5,.52,.5,.92,6),t1=("plat",13.4,.28,.5,.80,3.0),t2=("plat",16.68,.33,.5,.86,1.4),t5=("plat",25.1,.485,.5,.86,3.5),hold=("plat",1.2,1,.48,.86,2.7),shake=("plat",21.25,1,.52,.84,1.55),role=("oct",6.95,0,0,0,1.95),feed=("oct",11.27,0,0,0,.2))
SZ=dict(edgar=(640,360),gor=(1280,720),sona=(1280,720),armine=(1920,1080),maggie=(1920,1080),rubina=(1920,1080),plat=(1920,1080),oct=(1080,1920))
def mk(k):
    key,a,cx,cy,hf,d=C[k]; sw,sh=SZ[key]
    if key=="oct":
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(d),"-i",f"{S}/src/oct.mp4","-an","-vf",f"fps={FPS},crop=812:1664:137:163,scale=460:940:flags=lanczos","-f","rawvideo","-pix_fmt","rgb24",f"{S}/hm/c/{k}.raw"],check=True); return
    ch=sh*hf; cw=ch*2/3; x=min(max(cx*sw-cw/2,0),sw-cw); y=min(max(cy*sh-ch/2,0),sh*(.87 if key=="rubina" else .915 if key=="plat" else 1)-ch)
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(d),"-i",f"{S}/src/{key}.mp4","-an","-vf",f"fps={FPS},crop={int(cw)}:{int(ch)}:{int(x)}:{int(max(y,0))},scale=720:1080:flags=lanczos,eq=contrast=1.05:saturation=1.05:gamma=1.06"+(",gblur=sigma=2.6,unsharp=9:9:.7" if key=="plat" else ""),"-f","rawvideo","-pix_fmt","rgb24",f"{S}/hm/c/{k}.raw"],check=True)
_m={}
def clip(k,t):
    if k not in _m: _m[k]=np.memmap(f"{S}/hm/c/{k}.raw",np.uint8,"r").reshape((-1,940,460,3) if C[k][0]=="oct" else (-1,1080,720,3))
    a=_m[k]; n=len(a); i=int(max(t,0)*FPS)%(2*n-2); return Image.fromarray(a[i if i<n else 2*n-2-i])
ease=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(min(max(x,0),1))
out=lambda x:1-(1-min(max(x,0),1))**4
F_={}
def F(n,s,w=600):
    if (n,s,w) not in F_:
        f=ImageFont.truetype(f"{S}/fonts/{n}.ttf",s)
        if n!="ys":
            ax=[a["name"] for a in f.get_variation_axes()]; f.set_variation_by_axes([w] if len(ax)==1 else [w,100] if ax[0] in(b"Weight","Weight") else [100,w])
        F_[n,s,w]=f
    return F_[n,s,w]
def lg(w):
    g=Image.open(f"{S}/src/logo.png").convert("L"); a=np.array(g); ys,xs=np.where(a>120); g=g.crop((xs.min()-2,ys.min()-2,xs.max()+3,ys.max()+3))
    return g.resize((w,round(g.height*w/g.width)),Image.LANCZOS).point(lambda v:int(min(max((v-95)*4,0),255)))
# stones, their shares, joint, trim, trim shade, trim shadow, ink
PAL=os.environ.get("PAL","pome")
ST,PR,JO,L,D,SD,INK={
 "tuff":([(222,142,112),(236,172,128),(205,118,104),(240,196,158),(190,112,118)],[.36,.24,.17,.15,.08],(170,104,88),(250,228,204),(168,82,78),(146,80,72),WINE),
 "pome":([(142,38,52),(156,48,56),(126,32,50),(172,66,62)],[.42,.28,.2,.1],(104,24,40),(244,196,140),(98,22,40),(88,18,34),CREAM),
 "blue":([(134,170,182),(150,184,190),(118,154,172),(176,200,196)],[.4,.28,.2,.12],(98,134,152),(250,232,208),(196,104,82),(84,116,134),WINE)}[PAL]
# ---- the wall
def arch(d,x,y,w,h,r,fill): d.rounded_rectangle((x,y,x+w,y+h),r,fill=fill,corners=(True,True,False,False))
def wall():
    p=f"{S}/hm/wall_{PAL}.png"
    if os.path.exists(p): return Image.open(p)
    w,h=X1-X0,Y1-Y0; g=np.random.default_rng(5); im=Image.new("RGB",(w,h)); d=ImageDraw.Draw(im); y=0; r=0
    while y<h:
        x=-int(g.integers(0,200)); hh=115
        while x<w:
            bw=int(g.integers(190,330)); c=np.array(ST[int(g.choice(len(ST),p=PR))],float)*(1+g.normal(0,.030))+np.array([g.normal(0,3),0,g.normal(0,3)]); c=tuple(int(v) for v in np.clip(c,0,255))
            d.rectangle((x,y,x+bw,y+hh),fill=c); d.line((x,y,x,y+hh),fill=JO,width=3); x+=bw
        d.line((0,y,w,y),fill=JO,width=3); y+=hh
    n=g.normal(0,1,(h//2,w//2)); n=np.asarray(Image.fromarray((n*30+128).clip(0,255).astype(np.uint8)).resize((w,h),Image.BICUBIC)).astype(np.float32)-128
    im=Image.fromarray((np.asarray(im)+n[...,None]*.16).clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    
    for yy in(PY,2*PY):                 # string course between floors
        y=yy-Y0-WH//2-165
        d.rectangle((0,y,w,y+26),fill=(178,66,68) if PAL=="pome" else L); d.rectangle((0,y+26,w,y+34),fill=SD)
    d.rectangle((0,0,w,70),fill=L); d.rectangle((0,70,w,84),fill=SD)
    for x in range(20,w,90): d.rectangle((x,84,x+44,118),fill=D)
    for c in(-1,0,1):
        for r in(0,1,2):
            x,y=c*PX-X0-WW//2,r*PY-Y0-WH//2
            arch(d,x-64,y-64,WW+128,WH+64,364,SD); arch(d,x-60,y-60,WW+120,WH+60,360,L); arch(d,x-26,y-26,WW+52,WH+26,326,D)
            for k in range(1,12):          # voussoirs
                a=np.pi*k/12; cx,cy=x+300,y+300; d.line((cx+np.cos(a)*326,cy-np.sin(a)*326,cx+np.cos(a)*360,cy-np.sin(a)*360),fill=JO,width=4)
            d.rectangle((x-90,y+WH,x+WW+90,y+WH+44),fill=L); d.rectangle((x-90,y+WH+44,x+WW+90,y+WH+54),fill=SD)
            pts=[(x-94,y+WH+4)]+[(x-94+i*(WW+188)/24,y+WH-14-12*np.sin(i*1.1)**2-(10 if 0<i<24 else 0)) for i in range(25)]+[(x+WW+94,y+WH+4)]; d.polygon(pts,fill=(250,246,244))
    pts=[(0,10)]+[(i*w/60,-0+6*np.sin(i)) for i in range(61)]+[(w,10)]
    m=lg(640); y=-1275-Y0; im.paste(L,((w-640)//2+4,y+5),m); im.paste(INK,((w-640)//2,y),m)
    im.save(p); return im
# ---- windows: (col,row):(clip, time it lights up)
# window -> lights up at, [(until, clip, clip time zero)]
WIN={(-1,0):(3.45,[(13,"t1",3.4),(99,"sketch",13)]),(0,0):(0,[(1.5,"hands",0),(17.3,"sculpt",1.5),(20.18,"v1",17.3),(21.85,"v2",20.18),(99,"sculpt",21.7)]),(1,0):(3.7,[(13,"gold",3.7),(99,"gold",13)]),
 (-1,1):(4.0,[(10,"t2",4.0),(15.8,"rubina",10.9),(99,"rubina",10)]),(0,1):(4.25,[(7.4,"t5",4.2),(99,"sona",7.4)]),(1,1):(4.5,[(10,"gor",4.5),(99,"gor",10)]),
 (-1,2):(22.75,[(99,"rec",22.7)]),(0,2):(4.8,[(9.95,"hold",7.6),(11.45,"role",9.95),(13.4,"shake",11.4),(99,"hold",13.4)]),(1,2):(24.85,[(99,"feed",24.9)])}
PM=Image.new("L",(920,1880),0); ImageDraw.Draw(PM).rounded_rectangle((2,2,917,1877),150,fill=255); PM=PM.resize((460,940),Image.LANCZOS)
def pic(k,u):
    c=clip(k,u)
    if C[k][0]!="oct": return c
    im=Image.new("RGB",(720,1080),(112,52,54)); im.paste(c,(130,118),PM); return im
def content(L,t):
    for i,(u,k,z) in enumerate(L):
        if t<u:
            c=pic(k,t-z)
            if i and t-L[i-1][0]<.2 and k[0]!="v": c=Image.blend(pic(L[i-1][1],t-L[i-1][2]),c,(t-L[i-1][0])/.2)
            return c
# ---- camera keys: t, world x, world y at the screen anchor, zoom, anchor y
K=[(0,0,0,2.24,960),(3.0,0,0,2.14,960),(5.2,0,480,.485,1060),(6.3,0,480,.47,1060),(7.3,0,-1000,1.02,800),(7.9,0,-1000,1.03,800),(9.0,0,2*PY,1.18,1090),(13.0,0,2*PY,1.24,1090),
 (14.0,-PX,PY,1.18,1090),(14.75,-PX+25,PY,1.19,1090),(15.4,0,PY,1.18,1090),(15.95,20,PY,1.19,1090),(16.6,PX,PY,1.18,1090),(17.05,PX,PY,1.18,1090),(17.95,0,0,1.18,1090),(21.45,0,0,1.24,1090),
 (22.6,-PX,2*PY,1.18,1090),(23.9,-PX+20,2*PY,1.2,1090),(24.8,PX-20,2*PY,1.18,1090),(26.0,PX,2*PY,1.2,1090),(27.9,0,700,.262,1290),(32,0,700,.27,1290)]
def cam(t):
    for a,b in zip(K,K[1:]):
        if t<=b[0]:
            p=(t-a[0])/(b[0]-a[0]); q=ease(p) if b[0]-a[0]<=2.4 and (abs(a[3]-b[3])>.1 or abs(a[1]-b[1])+abs(a[2]-b[2])>60) else p
            z=np.exp(np.log(a[3])*(1-q)+np.log(b[3])*q)
            # pan in step with the zoom so that the target never swings away
            r=(1/z-1/a[3])/(1/b[3]-1/a[3]) if abs(1/a[3]-1/b[3])>.25 else q
            return a[1]+(b[1]-a[1])*r,a[2]+(b[2]-a[2])*r,z,a[4]+(b[4]-a[4])*q
    return K[-1][1:]
yy=np.linspace(0,1,H)[:,None]; SKY=np.repeat(((1-yy)*np.array([[38,44,84]])+yy*np.array([[214,140,130]]))[:,None],W,1).clip(0,255).astype(np.uint8)
g=np.random.default_rng(9); FL=np.stack([g.uniform(0,W,110),g.uniform(0,H+80,110),g.uniform(.35,1,110),g.uniform(0,6.28,110)],1)
SH=np.clip((np.linspace(0,1,H)-.0)/.36,0,1)[:,None,None]
def draw(t,_w=[]):
    if not _w: _w.append(wall())
    x,y,z,ay=cam(t); im=Image.fromarray(SKY.copy()); sx=lambda u:(u-x)*z+W/2; sy=lambda v:(v-y)*z+ay
    # wall, clipped to screen
    a,b,c,e=max(0,sx(X0)),max(0,sy(Y0)),min(W,sx(X1)),min(H,sy(Y1)); ia,ib,ic,ie=map(int,map(round,(a,b,c,e)))
    if ic>ia and ie>ib:
        bx=((ia-W/2)/z+x-X0,(ib-ay)/z+y-Y0,(ic-W/2)/z+x-X0,(ie-ay)/z+y-Y0); bx=(max(bx[0],0),max(bx[1],0),min(bx[2],X1-X0),min(bx[3],Y1-Y0))
        im.paste(_w[0].resize((ic-ia,ie-ib),Image.BICUBIC,box=bx,reducing_gap=2),(ia,ib))
    d=ImageDraw.Draw(im); gy=sy(Y1)
    if gy<H: d.rectangle((0,gy,W,H),fill=(246,240,240)); d.rectangle((0,gy,W,gy+6),fill=(214,200,206))
    r_=ease((1.95-z)/.7)*WW/2          # square opening becomes an arch as we step back
    for (cx,cy),(on,k) in WIN.items():
        l,tp,w,h=sx(cx*PX-WW/2),sy(cy*PY-WH/2),WW*z,WH*z
        if l>W-2 or l+w<2 or tp>H-2 or tp+h<2: continue
        li,ti,wi,hi=round(l),round(tp),round(w),round(h); q=ease((t-on)/.55) if on else 1
        dk=Image.new("RGB",(wi,hi),(52,30,40)); e=ImageDraw.Draw(dk); lw=max(int(9*z),1)
        for u in(1/3,2/3): e.line((wi*u,0,wi*u,hi),fill=(84,54,60),width=lw)
        for u in(.34,.67): e.line((0,hi*u,wi,hi*u),fill=(84,54,60),width=lw)
        if q>0:
            o=max(0,li),max(0,ti),min(W,li+wi),min(H,ti+hi); s=720/wi
            c_=content(k,t).resize((o[2]-o[0],o[3]-o[1]),Image.BICUBIC,box=((o[0]-li)*s,(o[1]-ti)*1080/hi,min((o[2]-li)*s,720),min((o[3]-ti)*1080/hi,1080)),reducing_gap=2)
            if q<1: c_=Image.blend(Image.blend(dk.crop((o[0]-li,o[1]-ti,o[2]-li,o[3]-ti)),Image.new("RGB",c_.size,GLOW),min(q*1.6,.75)),c_,q)
            dk.paste(c_,(o[0]-li,o[1]-ti))
        m=Image.new("L",(wi*2,hi*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,wi*2-1,hi*2+800),max(int(r_*z*2),0),fill=255,corners=(True,True,False,False)); im.paste(dk,(li,ti),m.resize((wi,hi),Image.BILINEAR))
    # snow
    s=Image.new("L",(W//2,H//2),0); e=ImageDraw.Draw(s)
    for fx,fy,k,ph in FL:
        u=(fx+22*np.sin(t*.8+ph)*k-x*z*.12*k)%W/2; v=((fy+t*95*k-y*z*.12*k)%(H+80)-40)/2; r=2.6*k; e.ellipse((u-r,v-r,u+r,v+r),fill=int(210*k))
    im.paste((255,255,255),(0,0),s.resize((W,H),Image.BILINEAR)); text(im,t); return im
def line(im,t,t0,t1,x,y,s,f,fill,anc="m",bx=None):
    if not t0<=t<t1: return
    o=out((t-t0)/.5); q=1-ease((t-t1+.22)/.22); d=ImageDraw.Draw(im); b=d.textbbox((0,0),s,font=f,anchor="ls"); w,h=b[2]-b[0]+8,b[3]-b[1]+16
    l=Image.new("L",(w,h),0); ImageDraw.Draw(l).text((4-b[0],8-b[1]+h*(1-o)),s,font=f,fill=int(255*q),anchor="ls"); im.paste(Image.new("RGB",(w,h),fill),(int(x-(w/2 if anc=="m" else 0)),int(y+b[1]-8)),l)
def shade(im,k,top=True):
    a=np.asarray(im).astype(np.float32); g=(1-SH)*k; return Image.fromarray((a*(1-g)).clip(0,255).astype(np.uint8))
WHT=(255,255,255); B=505
def text(im,t):
    Lf=lambda s=78:F("ys",s); I=lambda s,w=650:F("inter",s,w)
    if t<4: im.paste(shade(im,.72*(1-ease((t-2.8)/.7))),(0,0))
    line(im,t,.1,3.0,B,366,"Let's start the",Lf(92),WHT); line(im,t,.5,3.0,B,470,"new year with art.",Lf(92),WHT); line(im,t,1.5,3.0,B,1210,"2027",Lf(250),WHT)
    if 3.5<t<6.7:             # plaque behind text on the wall
        plaque(im,t,3.55,6.12,300,545)
    line(im,t,3.7,6.35,B,398,"We are building a home",Lf(68),WINE); line(im,t,4.2,6.35,B,490,"for Armenian art.",Lf(68),WINE)
    line(im,t,7.1,8.1,W//2,1220,"It's called MeetArte.",Lf(76),INK)
    for a,b,s in((8.8,10.0,"Here, artists"),(9.9,11.4,"find work,"),(11.3,13.15,"and create")): line(im,t,a,b,B,360 if a!=9.9 else 410,s,Lf(84),INK)
    line(im,t,9.0,10.0,B,452,"meet art lovers,",Lf(84),INK); line(im,t,11.6,13.15,B,452,"together.",Lf(84),INK)
    pill(im,t,9.1,11.3,B,1218,"Almost 500 profiles")
    line(im,t,13.75,17.0,B,360,"We also film the people",Lf(63),INK); line(im,t,14.3,17.0,B,446,"who shape art in Armenia.",Lf(63),INK)
    for a,b,n in((13.9,14.95,"Rubina Kafieva"),(15.25,16.15,"Sona Parsamyan"),(16.45,17.15,"Gor Yengoyan")): pill(im,t,a,b,B,1218,n)
    line(im,t,17.85,21.5,B,344,"“All these women I sculpt",Lf(60),INK); line(im,t,20.0,21.5,B,416,"are very much about me.”",Lf(60),INK); pill(im,t,18.0,20.1,B,1218,"Armine Avetisyan")
    line(im,t,22.0,24.15,B,360,"Your gift helps us",Lf(80),INK); line(im,t,22.6,24.15,B,450,"film new episodes",Lf(80),INK)
    line(im,t,24.4,26.1,B,360,"and improve",Lf(80),INK); line(im,t,24.6,26.1,B,450,"the app.",Lf(80),INK)
    line(im,t,27.1,END+1,B,366,"Even a small gift",Lf(88),CREAM); line(im,t,27.35,END+1,B,468,"matters.",Lf(88),CREAM)
    if t>28.5:
        o=out((t-28.5)/.45); f=I(46,750); s="Donate on reArmenia"; d=ImageDraw.Draw(im); w=d.textlength(s,font=f)+100; h=104*o
        d.rounded_rectangle((B-w/2,574-h/2,B+w/2,574+h/2),h/2,fill=CREAM)
        if o>.75: d.text((B,574),s,font=f,fill=WINE,anchor="mm")
def plaque(im,t,a,b,y0,y1):
    k=ease((t-a)/.35)*(1-ease((t-b)/.3)); 
    if k<=0: return
    h=(y1-y0)*k; c=(y0+y1)/2; ImageDraw.Draw(im).rectangle((70,c-h/2,940,c+h/2),fill=(248,228,212))
def pill(im,t,a,b,x,y,s):
    if not a<=t<b: return
    k=out((t-a)/.35)*(1-ease((t-b+.2)/.2)); f=F("inter",40,700); d=ImageDraw.Draw(im); w=(d.textlength(s,font=f)+64); h=74*k
    if h<4: return
    d.rectangle((x-w/2,y-h/2,x+w/2,y+h/2),fill=WINE)
    if k>.8: d.text((x,y),s,font=f,fill=CREAM,anchor="mm")
if __name__=="__main__":
    m=sys.argv[2]
    if m=="clips":
        from concurrent.futures import ThreadPoolExecutor as P
        list(P(4).map(mk,C)); wall(); print({k:os.path.getsize(f"{S}/hm/c/{k}.raw")//(720*1080*3) for k in C})
    elif m=="stills":
        ts=list(map(float,sys.argv[4:])); n=8; o=Image.new("RGB",(n*272,-(-len(ts)//n)*484),(255,0,255))
        for j,t in enumerate(ts):
            i=draw(t)
            if os.environ.get("SAFE"): ImageDraw.Draw(i).rectangle((70,270,940,1250),outline=(255,0,0),width=4)
            o.paste(i.resize((270,480),Image.LANCZOS),(j%n*272,j//n*484))
        o.save(sys.argv[3],quality=90)
    else:
        i,n=int(sys.argv[3]),int(sys.argv[4]); T=int(END*FPS); a,b=T*i//n,T*(i+1)//n
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","16","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",f"{S}/hm/p{i}.mp4"],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(draw(f/FPS).tobytes())
        p.stdin.close(); assert p.wait()==0
