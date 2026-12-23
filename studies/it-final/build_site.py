# -*- coding: utf-8 -*-
# Builds the AURA selling site for each student into site_<key>/index.html
import json, os, html
from brands import BRANDS, COMMON_FAQ

FORMS = json.load(open("forms.json")) if os.path.exists("forms.json") else {}

def page(b):
    c = b["colors"]; e = html.escape
    form = FORMS.get(b["key"], {"action": "", "fields": {}})
    plans_cards = "".join(f"""
      <article class="plan">
        <img src="assets/plan_{p[4]}.jpg" alt="{e(p[0])}" loading="lazy" onerror="this.style.display='none'">
        <h3>{e(p[0])}</h3><p class="muted">{e(p[1])}</p>
        <p class="kcal">{e(p[2])} / օր</p>
        <p class="price">{p[3]:,} դրամ <span>/ օր</span></p>
        <a class="btn" href="#order" data-plan="{e(p[0])}">Պատվիրել</a>
      </article>""" for p in b["plans"])
    compare = "".join(f"<tr><td>{e(p[0])}</td><td>{e(p[2])}</td><td>{p[3]:,} դր</td><td>{round(p[3]*5*0.95):,} դր</td><td>{round(p[3]*20*0.85):,} դր</td></tr>" for p in b["plans"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in COMMON_FAQ)
    plan_opts = "".join(f"<option>{e(p[0])}</option>" for p in b["plans"])
    plans_js = json.dumps([[p[0], p[3]] for p in b["plans"]], ensure_ascii=False)
    return f"""<!doctype html><html lang="hy"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AURA — առողջ սննդի առաքում Երևանում</title>
<meta name="description" content="{e(b['slogan'])}">
<link href="https://fonts.googleapis.com/css2?family={b['font_head'].replace(' ','+')}:wght@600;800&family=Noto+Sans+Armenian:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{{--main:{c['main']};--dark:{c['dark']};--acc:{c['accent']};--bg:{c['bg']};--card:{c['card']};--soft:{c['soft']}}}
*{{box-sizing:border-box}}body{{margin:0;font-family:'Noto Sans Armenian',sans-serif;background:var(--bg);color:#222;line-height:1.55}}
a{{color:inherit}}img{{max-width:100%;display:block}}
header{{position:sticky;top:0;z-index:20;background:var(--dark);color:#fff}}
.nav{{max-width:1150px;margin:auto;display:flex;align-items:center;justify-content:space-between;padding:12px 18px;gap:12px}}
.logo{{font-family:'{b['font_head']}',serif;font-weight:800;font-size:26px;letter-spacing:3px}}.logo span{{color:var(--acc)}}
.links{{display:flex;gap:16px;flex-wrap:wrap;font-size:14px}}.links a{{text-decoration:none;opacity:.9}}.links a:hover{{opacity:1;color:var(--acc)}}
.burger{{display:none;background:none;border:0;color:#fff;font-size:26px}}
section{{padding:70px 18px}}.wrap{{max-width:1150px;margin:auto}}
h1,h2{{font-family:'{b['font_head']}','Noto Sans Armenian',serif;color:var(--dark);line-height:1.2}}h2{{font-size:34px;margin:0 0 10px}}
.muted{{color:#666}}.btn{{display:inline-block;background:var(--main);color:#fff;padding:12px 22px;border-radius:30px;text-decoration:none;font-weight:700;border:0;cursor:pointer;font-size:15px}}
.btn.alt{{background:var(--acc);color:var(--dark)}}
.hero{{background:linear-gradient(135deg,var(--soft),var(--bg));}}.hero .wrap{{display:grid;grid-template-columns:1.2fr .8fr;gap:30px;align-items:center}}
.hero h1{{font-size:46px;margin:0 0 14px}}.hero img{{border-radius:24px}}
.badges{{display:flex;gap:12px;flex-wrap:wrap;margin:22px 0}}.badges div{{background:#fff;border-radius:14px;padding:10px 14px;font-size:14px;box-shadow:0 2px 8px #0001}}
.proof{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:30px}}.proof div{{background:#fff;padding:16px;border-radius:16px;font-size:14px}}.proof b{{display:block;font-size:26px;color:var(--main)}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:34px;align-items:center}}.two img{{border-radius:24px}}
.plans{{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:24px}}
.plan{{background:var(--card);border-radius:20px;padding:16px;box-shadow:0 4px 16px #0001;display:flex;flex-direction:column}}
.plan img{{border-radius:14px;aspect-ratio:4/3;object-fit:cover;margin-bottom:10px}}.plan h3{{margin:4px 0}}.plan .kcal{{font-weight:600;color:var(--main)}}
.plan .price{{font-size:22px;font-weight:700;margin:6px 0 14px}}.plan .price span{{font-size:13px;color:#777}}.plan .btn{{margin-top:auto;text-align:center}}
table{{width:100%;border-collapse:collapse;margin-top:26px;background:#fff;border-radius:14px;overflow:hidden;font-size:14px}}th,td{{padding:10px;border-bottom:1px solid #eee;text-align:left}}th{{background:var(--dark);color:#fff}}
.video{{display:grid;grid-template-columns:1.2fr .8fr;gap:26px}}video{{width:100%;border-radius:20px;background:#000}}
.quiz{{background:#fff;border-radius:20px;padding:20px}}.quiz label{{display:block;margin:10px 0 4px;font-weight:600;font-size:14px}}
.quiz select,.quiz input{{width:100%;padding:9px;border-radius:10px;border:1px solid #ccc;font:inherit}}
.result{{margin-top:14px;background:var(--soft);padding:12px;border-radius:12px;display:none}}
.faq{{display:grid;grid-template-columns:.7fr 1.3fr;gap:30px}}details{{background:#fff;border-radius:14px;padding:14px 18px;margin-bottom:10px}}summary{{font-weight:700;cursor:pointer}}
.order{{background:var(--dark);color:#fff}}.order h2{{color:#fff}}.order .two{{align-items:start}}
form{{background:#fff;color:#222;border-radius:20px;padding:22px;display:grid;gap:12px}}form label{{font-weight:600;font-size:14px}}
form input,form select,form textarea{{width:100%;padding:10px;border-radius:10px;border:1px solid #ccc;font:inherit}}
.modal{{position:fixed;inset:0;background:#0008;display:none;align-items:center;justify-content:center;z-index:50;padding:18px}}.modal.on{{display:flex}}
.modal div{{background:#fff;border-radius:22px;padding:26px;max-width:420px;text-align:center}}.modal img{{width:140px;margin:0 auto 10px;border-radius:50%}}
footer{{background:#111;color:#bbb;text-align:center;padding:24px;font-size:13px}}
@media(max-width:860px){{.hero .wrap,.two,.video,.faq{{grid-template-columns:1fr}}.plans{{grid-template-columns:1fr 1fr}}.proof{{grid-template-columns:1fr}}.hero h1{{font-size:34px}}
.links{{display:none;position:absolute;top:56px;left:0;right:0;background:var(--dark);flex-direction:column;padding:14px 18px}}.links.on{{display:flex}}.burger{{display:block}}}}
@media(max-width:520px){{.plans{{grid-template-columns:1fr}}table{{font-size:12px}}}}
</style></head><body>
<header><div class="nav"><div class="logo">AU<span>R</span>A</div><button class="burger" onclick="document.querySelector('.links').classList.toggle('on')">☰</button>
<nav class="links"><a href="#home">Գլխավոր</a><a href="#about">Մեր մասին</a><a href="#plans">Փաթեթներ</a><a href="#video">Վիդեո և ընտրիչ</a><a href="#faq">Հարցեր</a><a href="#order">Պատվեր</a></nav></div></header>

<section class="hero" id="home"><div class="wrap"><div>
<p class="muted">Առողջ սննդի առաքում Երևանում</p><h1>{e(b['slogan'])}</h1>
<p>{e(b['usp'])}</p>
<div class="badges"><div>🥗 Թարմ ամեն առավոտ</div><div>🤖 ԱԲ սննդային խորհրդատվություն</div><div>🚚 Անվճար առաքում</div></div>
<a class="btn" href="#order">Պատվիրել հիմա</a> <a class="btn alt" href="#video">Ընտրել փաթեթ 1 րոպեում</a>
<div class="proof"><div><b>4.9★</b>փորձնական հաճախորդների գնահատական</div><div><b>500+</b>առաջին ամսվա պատվերների նպատակ</div><div><b>48 ժամ</b>թարմության երաշխիք</div></div>
</div><img src="assets/mascot_1.png" alt="{e(b['mascot'])}՝ ողջունում է"></div></section>

<section id="about"><div class="wrap two"><img src="assets/mascot_2.png" alt="{e(b['mascot'])}՝ խորհուրդ է տալիս">
<div><h2>Մեր մասին</h2>
<p><b>AURA</b>-ն Երևանի նոր սերնդի առողջ սննդի ծառայությունն է։ Մենք հավատում ենք, որ առողջ սնվելը չպետք է լինի դժվար, ձանձրալի կամ ժամանակ խլող։</p>
<p><b>Առաքելություն.</b> ամեն օր տալ համով, հաշվարկված և թարմ սնունդ, որ մարդիկ ավելի շատ ժամանակ ունենան իրենց և իրենց սիրելիների համար։</p>
<p><b>Որակի չափանիշներ.</b> տեղական թարմ մթերք, պատրաստում առաքման գիշերը, առանց սառեցման և կոնսերվանտների, ամեն ուտեստի կալորիականությունը նշված։</p>
<p><b>{e(b['mascot'])}</b>՝ {e(b['mascot_role'])}, հարցնում է քո նպատակը, ակտիվությունը և ճաշակը, և առաջարկում փաթեթ։ Նա օգնում է ընտրել, իսկ վերջնական որոշումը քոնն է։</p></div></div></section>

<section id="plans" style="background:var(--soft)"><div class="wrap"><h2>Սննդակարգերի փաթեթներ</h2><p class="muted">Գինը մեկ օրվա համար է՝ 5 ուտեստ. նախաճաշ, ճաշ, ընթրիք և 2 թեթև խորտիկ։</p>
<div class="plans">{plans_cards}</div>
<table><tr><th>Փաթեթ</th><th>Կալորիա/օր</th><th>1 օր</th><th>5 օր (−5%)</th><th>20 օր (−15%)</th></tr>{compare}</table></div></section>

<section id="video"><div class="wrap"><h2>Ծանոթացիր {e(b.get('mascot_gen', b['mascot']+'-ի'))} հետ</h2><p class="muted">Դիտիր տեսանյութը և անցիր կարճ ընտրիչը. {e(b.get('mascot_def', b['mascot']+'-ն'))} կառաջարկի քո փաթեթը։</p>
<div class="video"><video src="assets/aura.mp4" controls playsinline poster="assets/mascot_3.png"></video>
<div class="quiz"><img src="assets/mascot_3.png" alt="" style="width:90px;border-radius:50%;float:right">
<b>Անհատական ընտրիչ</b>
<label>Քո նպատակը</label><select id="goal"><option value="lose">Նիհարել</option><option value="keep">Պահել քաշը</option><option value="gain">Մկանային զանգված</option><option value="detox">Թեթևություն, դետոքս</option></select>
<label>Քաշը (կգ)</label><input id="kg" type="number" value="65" min="35" max="200">
<label>Ակտիվությունը</label><select id="act"><option value="1.3">Քիչ (նստակյաց աշխատանք)</option><option value="1.5" selected>Միջին (2–3 մարզում/շաբաթ)</option><option value="1.7">Բարձր (4+ մարզում/շաբաթ)</option></select>
<label>Քանի՞ օր</label><select id="days"><option value="1">1 օր (փորձնական)</option><option value="5" selected>5 օր</option><option value="20">20 օր</option></select>
<p><button class="btn" type="button" onclick="pick()">Առաջարկել փաթեթ</button></p><div class="result" id="res"></div></div></div></div></section>

<section id="faq"><div class="wrap faq"><div><h2>Հաճախ տրվող հարցեր</h2><p class="muted">Չգտա՞ր պատասխանը. գրիր պատվերի ձևում, մենք կզանգենք։</p><img src="assets/mascot_4.png" alt="{e(b['mascot'])}՝ պատասխանում է հարցերին" style="border-radius:24px;margin-top:16px"></div>
<div>{faq}</div></div></section>

<section class="order" id="order"><div class="wrap two"><div><h2>Պատվերի գրանցում</h2>
<p>Ընտրիր փաթեթը, լրացրու տվյալները, և մենք կզանգենք հաստատելու համար։ Առաջին առաքումը՝ վաղը առավոտյան։</p>
<p>🚚 Առաքում՝ 07:00–10:00<br>💳 Վճարում՝ կանխիկ, քարտով, Idram/Telcell<br>🔄 Փաթեթը կարելի է փոխել ցանկացած պահի</p></div>
<form id="f" onsubmit="return send(event)">
<label>Փաթեթ</label><select name="plan" id="plan">{plan_opts}</select>
<label>Տևողություն</label><select name="days" id="odays"><option>1 օր (փորձնական)</option><option selected>5 օր</option><option>20 օր</option></select>
<label>Անուն, ազգանուն</label><input name="name" required>
<label>Հեռախոս</label><input name="phone" type="tel" required placeholder="+374 __ ______">
<label>Առաքման հասցե</label><input name="address" required>
<label>Նշումներ (ալերգիա, մուտք, հարկ)</label><textarea name="notes" rows="2"></textarea>
<button class="btn" type="submit">Հաստատել պատվերը</button></form></div></section>

<div class="modal" id="ok"><div><img src="assets/mascot_1.png" alt=""><h3>Շնորհակալություն, պատվերն ընդունված է 🎉</h3><p id="okt">Մենք կզանգենք 30 րոպեի ընթացքում՝ հաստատելու համար։</p><button class="btn" onclick="document.getElementById('ok').classList.remove('on')">Լավ</button></div></div>
<footer>© 2027 AURA · Առողջ սննդի առաքում Երևանում · Ուսումնական նախագիծ՝ {e(b['student'])}, ԵՊՀ</footer>
<iframe name="gf" style="display:none"></iframe>
<script>
const PLANS={plans_js};const FORM={json.dumps(form, ensure_ascii=False)};
document.querySelectorAll('[data-plan]').forEach(a=>a.addEventListener('click',()=>{{document.getElementById('plan').value=a.dataset.plan}}));
function pick(){{const g=goal.value,kg=+document.getElementById('kg').value||65,act=+document.getElementById('act').value,d=document.getElementById('days').value;
let kcal=Math.round(kg*22*act/50)*50;if(g=='lose')kcal-=400;if(g=='gain')kcal+=300;if(g=='detox')kcal=Math.min(kcal-500,1400);
let p=g=='detox'?'Detox':g=='gain'||act>=1.7?'Fit & Active':kcal>=1900?'Executive':'Balance';
const price=PLANS.find(x=>x[0]==p)[1];const disc=d==5?0.95:d==20?0.85:1;const total=Math.round(price*d*disc);
res.style.display='block';res.innerHTML='<b>'+p+'</b> · մոտ '+kcal+' կկալ/օր<br>'+d+' օրը՝ '+total.toLocaleString('en')+' դրամ<br><a class="btn" href="#order" onclick="plan.value=\\''+p+'\\';odays.selectedIndex='+(d==1?0:d==5?1:2)+'">Պատվիրել այս փաթեթը</a>';}}
function send(ev){{ev.preventDefault();const f=new FormData(document.getElementById('f'));
if(FORM.action){{const q=new URLSearchParams();for(const[k,v]of f.entries()){{if(FORM.fields[k])q.append(FORM.fields[k],v)}}
fetch(FORM.action,{{method:'POST',mode:'no-cors',headers:{{'Content-Type':'application/x-www-form-urlencoded'}},body:q.toString()}}).catch(()=>{{}});}}
okt.textContent=f.get('name')+', Ձեր '+f.get('plan')+' ('+f.get('days')+') պատվերն ընդունված է։ Կզանգենք 30 րոպեի ընթացքում։';
document.getElementById('ok').classList.add('on');document.getElementById('f').reset();return false;}}
</script></body></html>"""

for b in BRANDS:
    d = f"site_{b['key']}"; os.makedirs(f"{d}/assets", exist_ok=True)
    open(f"{d}/index.html", "w", encoding="utf-8").write(page(b))
    print("built", d)
