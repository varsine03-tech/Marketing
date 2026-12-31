import sys
S=sys.argv[1]; a_=sys.argv; sys.argv=["x",S,"n"]
exec(open(S+'/code/home.py').read().split('if __name__')[0])
Lf=lambda n:F("ys",n)
P_W,P_H=2160,2700; Z=.62
hero=clip("sculpt",1.4).crop((40,300,560,1080))
W9={(-1,0):pic("sketch",2),(0,0):hero,(1,0):clip("gold",0),(-1,1):clip("hold",1),(0,1):clip("shake",.8),(1,1):pic("role",1.5)}
im=wall().copy().convert("RGB")
for (c,r),p in W9.items():
    x,y=c*PX-X0-WW//2,r*PY-Y0-WH//2; m=Image.new("L",(WW,WH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,WW-1,WH+500),WW//2,fill=255)
    im.paste(p.resize((WW,WH),Image.LANCZOS),(x,y),m)
# facade: logo plus two floors
top=0; bot=1*PY-Y0+WH//2+58; f=im.crop((0,top,X1-X0,bot)); k=1560/f.height; f=f.resize((round(f.width*k),1560),Image.LANCZOS)
yy=np.linspace(0,1,P_H)[:,None]; sky=np.repeat(((1-yy)*np.array([[38,44,84]])+yy*np.array([[214,140,130]]))[:,None],P_W,1).astype(np.uint8); o=Image.fromarray(sky)
s=Image.new("L",(P_W,P_H),0); d=ImageDraw.Draw(s); g=np.random.default_rng(3)
for _ in range(170):
    x,y,r=g.uniform(0,P_W),g.uniform(0,P_H),g.uniform(2,7); d.ellipse((x-r,y-r,x+r,y+r),fill=int(110+r*18))
o.paste(f,((P_W-f.width)//2,P_H-1560-60)); d=ImageDraw.Draw(o); d.rectangle((0,P_H-60,P_W,P_H),fill=(246,240,240))
m=s.copy(); ImageDraw.Draw(m).rectangle((0,120,P_W,1060),fill=0); o.paste((255,255,255),(0,0),m)
C_=P_W//2
for y,t in((340,"Armenian art needs a home."),(495,"We are building it.")): d.text((C_,y),t,font=Lf(130),fill=CREAM,anchor="ms")
d.text((C_,650),"Help us film the next artist and improve the MeetArte app.",font=F("inter",62,600),fill=CREAM,anchor="ms")
f_=F("inter",60,750); t="rearmenia.com/en/fundraisers/meetarte"; w=d.textlength(t,font=f_)+140; d.rounded_rectangle((C_-w/2,760,C_+w/2,910),75,fill=CREAM); d.text((C_,836),t,font=f_,fill=WINE,anchor="mm")
o.save(S+"/out/MeetArte_poster_LinkedIn.png"); o.resize((864,1080),Image.LANCZOS).save("po.jpg",quality=90)
