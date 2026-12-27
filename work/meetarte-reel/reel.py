import sys,subprocess,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1]; MODE=sys.argv[2]
W,H,F=1080,1920,30; U,Rw=180,120
GREY=(218,218,218); BLK=(12,12,12); WH=(255,255,255)
hx=lambda s:tuple(int(s[i:i+2],16) for i in (1,3,5))
def font(n,s,w=900):
    f=ImageFont.truetype(f"{S}/fonts/{n}.ttf",s)
    f.set_variation_by_axes([w,100] if n=="arm" else [w]); return f
_fc={}
def fnt(n,s):
    if (n,s) not in _fc:_fc[(n,s)]=font(n,s,900 if n=="inter" else 800)
    return _fc[(n,s)]
SZ={"edgar":(640,360),"gor":(1280,720),"sona":(1280,720),"armine":(1920,1080),"maggie":(1920,1080),"rubina":(1920,1080)}
CL={}   # name->(key,src,dur,cx,cy,hf,w,h)
def clip(key,src,dur,cx,cy,hf,w,h):
    n=f"{key}_{src:.2f}_{dur:.2f}_{cx}_{cy}_{hf}_{w}x{h}"; CL[n]=(key,src,dur,cx,cy,hf,w,h); return n
def extract(n):
    p=f"{S}/clips/{n}.raw"
    if os.path.exists(p): return
    key,src,dur,cx,cy,hf,w,h=CL[n]; sw,sh=SZ[key]
    ch=sh*hf; cw=ch*w/h
    if cw>sw: cw=sw; ch=cw*h/w
    x=min(max(cx*sw-cw/2,0),sw-cw); y=min(max(cy*sh-ch/2,0),sh*(0.86 if key=="rubina" else 1)-ch); y=max(y,0)
    sharp="unsharp=5:5:0.7:3:3:0" if key in("edgar","gor","sona") else "null"
    subprocess.run(["ffmpeg","-v","error","-ss",f"{src:.3f}","-i",f"{S}/src/{key}.mp4","-t",f"{dur+.2:.3f}","-vf",f"fps={F},crop={int(cw)}:{int(ch)}:{int(x)}:{int(y)},scale={w}:{h}:flags=lanczos,{sharp},eq=contrast=1.06:saturation=1.08","-f","rawvideo","-pix_fmt","rgb24","-y",p+".t"],check=True); os.rename(p+".t",p)
_mm={}
def frame(n,i):
    if n not in _mm:
        w,h=CL[n][6:]; a=np.memmap(f"{S}/clips/{n}.raw",np.uint8,"r"); _mm[n]=a[:len(a)//(w*h*3)*(w*h*3)].reshape(-1,h,w,3)
    a=_mm[n]; return a[min(max(i,0),len(a)-1)]
IT=[]
ease=lambda p:1-(1-min(max(p,0),1))**4
def grow(x,y,w,h,an,p):
    if an=="L":return x,y,round(w*p),h
    if an=="R":k=round(w*p);return x+w-k,y,k,h
    if an=="U":return x,y,w,round(h*p)
    if an=="D":k=round(h*p);return x,y+h-k,w,k
    return x,y,w,h
def R(t0,t1,x,y,w,h,c,an="L",d=.24):IT.append(("R",t0,t1,[int(v) for v in(x*U,y*Rw,w*U,h*Rw)],c,an,d))
def V(t0,t1,x,y,w,h,n,o,an="L",d=.24):IT.append(("V",t0,t1,[int(v) for v in(x*U,y*Rw,w*U,h*Rw)],n,an,d,o))
def T(t0,t1,x,y,s,size,c,fn="inter",an="up",d=.2,anchor="ls"):IT.append(("T",t0,t1,(x,y),s,an,d,size,c,fn,anchor))
def fit(s,wmax,fn="inter",cap=400):
    k=100; w=fnt(fn,k).getlength(s); return int(min(cap,wmax/w*k))
A=dict(
 rubina=dict(n=("Kafieva","Rubina"),c="#ed8207",ink=BLK),
 edgar=dict(n=("Edgar","Grigoryan"),c="#120A8F",ink=WH),
 sona=dict(n=("Sona","Parsamyan"),c="#A5490C",ink=WH),
 gor=dict(n=("Gor","Yengoyan"),c="#71DECE",ink=BLK),
 armine=dict(n=("Armine","Avetisyan"),c="#963417",ink=WH),
 maggie=dict(n=("Maggie","Araratyan"),c="#212b17",ink=WH))
ORD=["rubina","edgar","sona","gor","armine","maggie"]
VO=[] # (key,src0,src1,time)
def seg(T0,k,D,talk,phases,subs,br):
    """talk: list (t_from,src_at_t_from,t_to,cx,cy,hf)"""
    a=A[k]; C=hx(a["c"]); I=a["ink"]; E=T0+D+.26  # hold under next wipe
    G_=globals()["T"]
    def T(t0,*q,**k): G_(max(t0,T0+.17),*q,**k)
    def tv(t0,t1,x,y,w,h,an):
        for f,src,to,cx,cy,hf in talk:
            s,e=max(t0,f),min(t1,to)
            if e-s<.03: continue
            last=(to>=D); fy=FY[k]; clos=not(k=="sona" and src<109)
            if clos and not(k=="armine" and to<3):
                hf={"A":.72,"B":.74,"C":hf,"E":hf}[PH[0]]
                if k=="rubina": hf={"A":.6,"B":.62}.get(PH[0],.72)
                if k=="sona" and PH[0]=="C": hf=.66
                cy=fy+(.5-{"A":.29,"B":.27,"C":.27,"E":.5}[PH[0]])*hf
                cy=min(max(cy,hf/2),(.86 if k=="rubina" else 1)-hf/2)
            n=clip(k,src+(s-f),(e-s)+(.3 if last else 0),cx,cy,hf,int(w*U),int(h*Rw))
            V(T0+s,(E if e>=D else T0+e),x,y,w,h,n,T0+s,an if s==t0 else "0")
    def bv(t0,t1,x,y,w,h,b,an):
        key,src,cx,cy,hf=b; e=E if t1>=D else T0+t1
        V(T0+t0,e,x,y,w,h,clip(key,src,e-T0-t0,cx,cy,hf,int(w*U),int(h*Rw)),T0+t0,an)
    # colour field arrives as stepped rows
    for i in range(4): R(T0+i*.045,E,0,i*4,6,4,C,"L" if ORD.index(k)%2==0 else "R",.22)
    n1,n2=a["n"]; big=fit(n2,960,cap=300)
    sy=[]
    for pi,(ph,t0,t1,b) in enumerate(phases):
        e=E if t1>=D else T0+t1; s=T0+t0
        if pi: R(s,e,0,0,6,16,C,"0")
        an="L" if pi%2==0 else "R"; PH[0]=ph
        # safe zone for every letter and face: x 70..940, y 270..1250
        if ph=="A":
            T(s+.08,e,70,345,f"{n1} {n2}",fit(f"{n1} {n2}",870,cap=92),I)
            tv(t0,t1,0,5,5,8,an); R(s+.06,e,5,5,1,2.5,GREY,"U"); R(s+.12,e,5,7.5,1,2.5,BLK,"D")
            R(s+.1,e,0,9.4,3.6,1.1,C,"L"); T(s+.16,e,70,1226,a["c"].upper(),120,I); R(s+.1,e,0,14,3,2,GREY,"L"); sy.append((t0,t1,450,I))
        if ph in"BF":
            T(s+.1,e,70,408,n1,fit(n1,870,cap=190),I)
            if ph=="B": tv(t0,t1,0,5.25,6,10.75,an)
            else: bv(t0,t1,0,5.25,6,10.75,b,an)
            R(s+.08,e,4,4.5,2,.75,GREY,"R"); R(s+.12,e,5,5.25,1,1,C,"R"); R(s+.04,e,0,14,2,2,C,"L"); R(s+.1,e,2,15,1.5,1,GREY,"L"); sy.append((t0,t1,518,I))
        if ph=="C":
            T(s+.1,e,70,408,n2,fit(n2,870,cap=190),I)
            bv(t0,t1,0,5.25,6,2.5,b,"R"); tv(t0,t1,0,7.75,6,6,"L"); R(s+.1,e,0,7.75,1,1,C,"L"); R(s+.1,e,5,6.75,1,1,GREY,"R"); R(s+.1,e,3,14.5,3,1.5,GREY,"R"); sy.append((t0,t1,518,I))
        if ph=="E":
            tv(t0,t1,0,0,6,7.75,an); R(s+.05,e,0,7.25,3,.5,GREY,"L"); R(s+.08,e,5,0,1,1.5,C,"R")
            T(s+.1,e,70,1235,n2,fit(n2,870,cap=110),I)
            if not b: R(s+.1,e,2,13,4,3,GREY,"D"); R(s+.14,e,4,11.5,2,1.5,BLK,"R")
            if b: bv(t0,t1,2,11,4,5,b,"D"); R(s+.1,e,1,14,1,2,GREY,"D")
            sy.append((t0,t1,1015,I))
    # opening flash of the name, big, before the picture
    for s0,s1,lines in subs:
        for t0,t1,y,c in sy:
            p,q=max(s0,t0),min(s1,t1)
            if q-p<.08: continue
            e=E if q>=D else T0+q
            for j,l in enumerate(lines): T(T0+p,e,70,y+j*84,l,fit(l,870,"arm",80),c,"arm","up" if p==s0 else "0",.12)
G=.35
PH=["A"]
STARTS=[]
FY=dict(rubina=.31,edgar=.40,sona=.47,gor=.43,armine=.47,maggie=.27)
t=4.4
HITS=[]
def add(k,D,*x):
    global t; seg(t,k,D,*x); HITS.extend(round(t+q[1],3) for q in x[1]); STARTS.append((t,k)); t+=D
inf=99
VO+= [("rubina",213.54,216.74,t+G)]
add("rubina",4.0,[(0,213.54-G,inf,.40,.42,.80)],
 [("A",0,1.4,None),("B",1.4,2.6,None),("C",2.6,4.0,("rubina",99.6,.62,.36,.62))],
 [(.4,1.7,["Ես կուզենայի","երևի մի"]),(1.7,4.0,["200 տարի","ապրել"])],None)
VO+= [("edgar",174.07,178.72,t+G)]
add("edgar",5.5,[(0,174.07-G,inf,.37,.55,.86)],
 [("E",0,1.6,("edgar",2119.6,.55,.3,.6)),("C",1.6,3.4,("edgar",2125.6,.5,.33,.55)),("A",3.4,5.5,None)],
 [(.35,1.6,["Ես հիշում եմ,"]),(1.6,2.7,["որ իսկապես"]),(2.7,3.65,["սիրահարվեցի"]),(3.65,5.5,["քանդակագործությանը"])],None)
VO+= [("sona",31.46,32.66,t+G),("sona",33.04,35.44,t+G+1.2)]
add("sona",4.0,[(0,107.0,0.66,.40,.5,.86),(0.66,31.46+0.66-G,G+1.2,.375,.46,.74),(G+1.2,33.04,inf,.375,.46,.74)],
 [("E",0,1.55,None),("C",1.55,2.7,("sona",64.4,.745,.32,.22)),("E",2.7,4.0,("sona",967.5,.855,.18,.36))],
 [(.35,1.55,["Ես Սոնան եմ"]),(1.55,4.0,["Նկարում եմ"])],None)
VO+= [("gor",458.52,461.12,t+G)]
add("gor",3.5,[(0,458.52-G,inf,.43,.58,.84)],
 [("A",0,1.35,None),("C",1.35,2.4,("gor",397.4,.58,.45,.8)),("E",2.4,3.5,("gor",224.6,.55,.5,1.0))],
 [(.35,1.35,["Մանկության","տարիներին"]),(1.35,3.5,["ծառ էի սիրում","նկարել"])],None)
VO+= [("armine",324.38,327.92,t+G)]
_at=[(0,324.38-G,2.26,.55,.45,.9),(2.26,324.38+2.26-G,inf,.62,.5,.98)]
add("armine",4.0,_at,
 [("E",0,1.15,("armine",234.5,.62,.45,.9)),("F",1.15,2.28,("armine",234.9,.6,.5,1.0)),("E",2.28,4.0,("armine",142.6,.45,.5,1.0))],
 [(.35,1.15,["Այս բոլոր կանայք,"]),(1.15,2.28,["որ ես քանդակում եմ,"]),(2.28,4.0,["դրանք շատ","իմ մասին են"])],None)
VO+= [("maggie",66.76,69.72,t+G)]
add("maggie",3.5,[(0,66.76-G,inf,.57,.46,.86)],
 [("C",0,1.3,("maggie",140.4,.45,.5,.8)),("A",1.3,2.3,None),("F",2.3,3.5,("maggie",70.6,.5,.5,1.0))],
 [(.35,1.3,["Ես ինչ-որ չափով"]),(1.3,2.3,["հիշողություններ"]),(2.3,3.5,["եմ մեջը պահում"])],None)
# ---- six bands
fin=t; VO+= [("armine",397.5,399.5,t+.3)]
SIX=dict(rubina=(217.9,.40,.36,.42),edgar=(555,.42,.42,.5),sona=(1957.6,.37,.40,.42),gor=(1399.5,.40,.45,.45),armine=(397.2,.63,.42,.42),maggie=(180.4,.68,.36,.45))
h=16/6; LE=fin+2.6
R(fin,LE,0,0,6,4,hx(A["armine"]["c"]),"L"); R(fin+.05,LE,0,4,6,12,GREY,"R")
T(fin+.3,LE,70,345,"Ինչ ձեր մտքով",84,WH,"arm"); T(fin+.8,LE,70,440,"անցնում ա,",84,WH,"arm")
T(fin+1.5,LE,70+int(fnt("arm",84).getlength("անցնում ա, ")),440,"արեք",84,WH,"arm")
for i,k in enumerate(ORD):
    c,rw=i%2,i//2; C=hx(A[k]["c"]); s=fin+.08+i*.05; y=4+rw*2.15
    R(s,LE,c*3,y,3,2.15,C,"L" if c==0 else "R")
    src,cx,cy,hf=SIX[k]; dur=LE-s
    V(s+.06,LE,c*3,y,3,1.6,clip(k,src+i*.05+.08,dur,cx,cy,hf,540,192),s+.06,"R" if c==0 else "L")
    nm=" ".join(A[k]["n"]); T(s+.12,LE,70 if c==0 else 562,int(y*Rw)+242,nm,fit(nm,375,cap=44),A[k]["ink"])
    R(s+.1,LE,i,10.45+[0,1,.5,1.5,.25,1][i],1,5.6,C,"D")
# ---- bars
BAR=[(0,4.1,1.9),(2.1,4.1,1.6),(3.9,4.1,2.1),(.5,6.7,1.3),(2.0,6.7,1.8),(4.0,6.7,2.0)]
END=LE+2.4
def bars(t0,t1,seq):
    R(t0,t1,0,0,6,16,GREY,"0")
    IT.append(("BARS",t0,t1,None,seq,"0",0))

# spin: every hit of the sound brings a new picture, the mark stays still in the centre
ST=dict(
 rubina=[(29.8,.5,.36,.7),(99.6,.62,.36,.62),(84.2,.62,.45,.7),(122,.42,.4,.8),(51.5,.5,.42,.8)],
 edgar=[(2119.6,.55,.4,.7),(555,.42,.42,.8),(2060,.37,.45,.9),(2126,.5,.35,.6),(910,.4,.5,.8)],
 sona=[(107,.40,.5,.9),(64.4,.745,.32,.22),(1957.6,.37,.45,.8),(967.5,.855,.18,.36),(1183,.4,.5,.9)],
 gor=[(1399.5,.42,.5,.9),(397.4,.55,.5,.95),(224.6,.55,.5,1.0),(847,.4,.5,1.0),(709,.42,.5,.8)],
 armine=[(234.9,.62,.5,1.0),(142.6,.55,.55,.9),(326.6,.62,.5,1.0),(429,.42,.5,.9),(262.5,.5,.5,.9)],
 maggie=[(141,.5,.5,1.0),(180.4,.7,.42,.8),(191,.5,.5,.9),(72,.5,.5,1.0),(47,.62,.4,.7)])
def flip(s,e,k,j,mark=None):
    src,cx,cy,hf=ST[k][j%5]; C=hx(A[k]["c"]); v=(j*2+ORD.index(k))%4
    if mark is not None and s<2.1: v=3   # fast part: calm ground, only the picture changes
    R(s,e,0,0,6,16,C if v!=3 else GREY,"0")
    b=[(0,1.75,6,6.5),(1,2.25,5,6),(0,1.25,5,7),(.5,2.25,5,6)][v]
    V(s,e,*b,clip(k,src,.1,cx,cy,hf,int(b[2]*U),int(b[3]*Rw)),s,"0")
    if v==1: R(s,e,0,2.25,1,3,GREY,"0")
    if v==2: R(s,e,5,1.25,1,3,BLK,"0")
    if mark is not None: IT.append(("MARK",s,e,None,BLK if v==3 else A[k]["ink"],"0",0))
SPIN=[.0667,.2,.3333,.4667,.6,.7,.8,.9333,1.0667,1.1667,1.2333,1.3333,1.4333,1.5333,1.6333,1.7333,1.8333,1.9333,2.0333,2.1667,2.2667,2.3667,2.4667,2.5667,2.6667,2.7667,2.9,3.0333,3.2,3.3333,3.5333,3.7,3.9,4.1333,4.4]
bars(0,.07,"open")
for i,(a_,b_) in enumerate(zip(SPIN,SPIN[1:])): flip(a_,b_+(0 if i<len(SPIN)-2 else .3),ORD[i%6],i//6+i%6,i)
_n=len(IT); _head=None
IT[:]=sorted(IT,key=lambda i:0 if i[1]<4.39 else 1)
for T_,k in STARTS[1:]:
    q=[T_-.40,T_-.29,T_-.16,T_+.02]
    for j in range(3): flip(q[j],q[j+1],k,j+1); HITS.append(round(q[j],3))

bars(LE-.02,END,"close")
if MODE=="info": print(t,LE,END); sys.exit()
def rend_bars(d,im,t,seq,t0):
    for i,k in enumerate(ORD):
        x,y,w=BAR[i]; C=hx(A[k]["c"]); X,Y,WW,HH=x*U,y*Rw,w*U,2*Rw
        if seq=="open":
            # steps: hold cover, shuffle sideways on the beat, then rubina's bar opens the film
            sh=[0,.4,-.2,.3,-.3,-.05][i]*U
            off=sh*(ease((t-.25)/.2)-ease((t-.75)/.2)); X+=off
            hh=ease((t-.75-i*.02)/.24)-ease((t-1.2)/.2); Y-=hh*(60 if i<3 else -60)*1.0; HH+=hh*60
        else:
            q=t-t0; bx=(0,i*h*Rw,W,h*Rw); p=ease((q-.05-i*.03)/.42)
            tgt=(U*(.0)+i*U,14.6*Rw if 0 else 1330,U,H-1330)
            X,Y,WW,HH=[bx[j]+(tgt[j]-bx[j])*p for j in range(4)]
        d.rectangle([round(X),round(Y),round(X+WW)-1,round(Y+HH)-1],fill=C)
        if seq=="open":
            n=A[k]["n"][0] if k!="rubina" else "Rubina"
            d.text((round(X)+4+(70 if x==0 else 0),round(Y)-22 if i<3 else round(Y+HH)+22),n,font=fnt("inter",64),fill=BLK,anchor="ls" if i<3 else "lt")
    if seq=="close":
        q=t-t0
        p=ease((q-.4)/.3)
        if q>.4:
            L=LOGO; m=L.crop((0,0,L.width,int(L.height*p) or 1)); im.paste(BLK,( (W-L.width)//2,400),m)
        if q>.7: d.text((W//2,1160),"YouTube  @MeetArte",font=fnt("inter",62),fill=BLK,anchor="mm")
def loadlogo():
    p=f"{S}/src/logo.png"
    if not os.path.exists(p): subprocess.run(["ffmpeg","-v","error","-ss","26","-i",f"{S}/src/sona.mp4","-frames:v","1","-y",p])
    g=Image.open(p).convert("L"); a=np.array(g); ys,xs=np.where(a>120); g=g.crop((xs.min()-2,ys.min()-2,xs.max()+3,ys.max()+3))
    k=560/g.width; g=g.resize((560,round(g.height*k)),Image.LANCZOS)
    return g.point(lambda v:int(min(max((v-95)*4,0),255)))
def mark(L):
    a=np.array(L); rows=np.where(a.max(1)>60)[0]; gap=np.where(np.diff(rows)>4)[0]; m=L.crop((0,0,L.width,int(rows[gap[0]])+3 if len(gap) else L.height))
    m=m.crop(m.getbbox()); return m.resize((190,round(190*m.height/m.width)),Image.LANCZOS)
def draw(t):
    im=Image.new("RGB",(W,H),GREY); d=ImageDraw.Draw(im)
    for it in IT:
        k,t0,t1,box=it[:4]
        if not(t0-1e-6<=t<t1-1e-6): continue
        if k=="MARK":
            im.paste(it[4],((W-MK.width)//2,1125-MK.height//2),MK); continue
        if k=="BARS": rend_bars(d,im,t,it[4],t0); continue
        p=1 if it[5]=="0" else ease((t-t0+1/F)/it[6])
        if k in"RV":
            x,y,w,hh=grow(*box,it[5],p)
            if w<1 or hh<1: continue
            if k=="R": d.rectangle([x,y,x+w-1,y+hh-1],fill=it[4])
            else:
                fr=frame(it[4],round((t-it[7])*F)); a=fr[y-box[1]:y-box[1]+hh,x-box[0]:x-box[0]+w]
                im.paste(Image.fromarray(np.ascontiguousarray(a)),(x,y))
        else:
            _,_,_,(x,y),s,an,_,size,c,fn,anc=it
            f=fnt(fn,size); 
            if p>=.995 or an=="0": d.text((x,y),s,font=f,fill=c,anchor=anc)
            else:
                hh=int(size*1.35); m=Image.new("L",(W-x,hh),0); ImageDraw.Draw(m).text((0,size+int((1-p)*hh)),s,font=f,fill=255,anchor=anc); im.paste(c,(x,y-size),m)
    if SAFE:
        d=ImageDraw.Draw(im,"RGBA"); [d.rectangle(b,fill=(255,0,0,70)) for b in((0,0,W,269),(0,1250,W,H),(0,270,64,1249),(945,270,W,1249))]
    return im
SAFE="SAFE" in os.environ
if MODE=="extract":
    from concurrent.futures import ThreadPoolExecutor as P
    list(P(4).map(extract,CL)); print(len(CL),"clips",END)
elif MODE=="stills":
    LOGO=loadlogo(); MK=mark(LOGO); ts=[float(x) for x in sys.argv[4:]]
    ims=[draw(x).resize((270,480),Image.LANCZOS) for x in ts]; n=8; r=-(-len(ims)//n)
    sh=Image.new("RGB",(n*276,r*486),(255,0,255)); [sh.paste(m,((i%n)*276,(i//n)*486)) for i,m in enumerate(ims)]; sh.save(sys.argv[3],quality=88)
elif MODE=="part":
    LOGO=loadlogo(); MK=mark(LOGO); i,n=int(sys.argv[3]),int(sys.argv[4]); N=round(END*F); a,b=N*i//n,N*(i+1)//n
    p=subprocess.Popen(["ffmpeg","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(F),"-i","-","-c:v","libx264","-crf","16","-preset","veryfast","-threads","1","-pix_fmt","yuv420p","-y",f"{S}/out/p{i}.mp4"],stdin=subprocess.PIPE)
    for j in range(a,b): p.stdin.write(draw(j/F).tobytes())
    p.stdin.close(); p.wait()
elif MODE=="vo":
    import json; print(json.dumps(dict(vo=VO,end=END,t=t,LE=LE,hits=sorted(HITS))))
