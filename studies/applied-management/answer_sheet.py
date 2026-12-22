# -*- coding: utf-8 -*-
# TikTok midterm: 2-page answer sheet (simple English A2 + Armenian explanation)
import subprocess
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = "Sylfaen"; NAVY = RGBColor(0x1F, 0x2A, 0x44); GREY = RGBColor(0x44, 0x44, 0x44); RED = RGBColor(0xC0, 0x1E, 0x2E)
OUT = "Varsine_Hovhannisyan_TikTok_Answer_Sheet.docx"

S = [
("1. Topic · Թեման", [
 ("My report is about TikTok. TikTok uses integration to grow and to control its business.",
  "Աշխատանքս TikTok-ի մասին է. TikTok-ը ինտեգրումն օգտագործում է աճելու և իր բիզնեսը վերահսկելու համար։"),
 ("I use these models: David (integration), Porter (value chain, Five Forces), VRIO, Lewin and Kotter (change), KRI (risk).",
  "Մոդելներ. David՝ ինտեգրում, Porter՝ արժեքի շղթա և 5 ուժեր, VRIO, Lewin և Kotter՝ փոփոխություն, KRI՝ ռիսկ։"),
]),
("2. The company · Ընկերությունը", [
 ("ByteDance started in 2012. TikTok started in 2017. In 2021 TikTok had 1 billion users every month. In 2024 ByteDance earned about 155 billion dollars.",
  "ByteDance-ը հիմնվել է 2012-ին, TikTok-ը՝ 2017-ին։ 2021-ին ամսական 1 մլրդ օգտատեր, 2024-ին ByteDance-ի եկամուտը մոտ 155 մլրդ դոլար։"),
 ("TikTok is different: the “For You” page shows videos from anyone, not only from friends. Instagram and YouTube later copied this idea.",
  "TikTok-ի տարբերությունը. «For You» էջը ցույց է տալիս բոլորի տեսանյութերը, ոչ միայն ընկերներինը։ Instagram-ը և YouTube-ը հետո պատճենեցին։"),
]),
("3. Why integration? (Porter’s Five Forces) · Ինչու ինտեգրում", [
 ("Music companies are strong suppliers. In 2024 Universal Music took its songs off TikTok.",
  "Երաժշտական ընկերությունները ուժեղ մատակարարներ են. 2024-ին Universal Music-ը հանեց իր երգերը TikTok-ից։"),
 ("Competition is very strong: Meta and Google copied short videos. Governments are also a big risk.",
  "Մրցակցությունը շատ ուժեղ է (Meta, Google), իսկ պետությունները նույնպես մեծ ռիսկ են։"),
]),
("4. Three types of integration · Ինտեգրման 3 տեսակ", [
 ("Horizontal: in 2017 TikTok bought Musical.ly, a competitor. It got many users in the US and Europe very fast.",
  "Հորիզոնական. 2017-ին գնեց մրցակից Musical.ly-ը և արագ ստացավ ԱՄՆ-ի և Եվրոպայի օգտատերերին։"),
 ("Backward (the most important): TikTok makes its own algorithm, cloud, editing app CapCut and music service SoundOn.",
  "Հետադարձ (ամենակարևորը). սեփական ալգորիթմ, ամպ, CapCut խմբագրիչ և SoundOn երաժշտական ծառայություն։ Մատակարարներից քիչ է կախված։"),
 ("Forward (new growth): with TikTok Shop people buy products in the app. TikTok also stores and delivers the products.",
  "Առաջընթաց (նոր աճ). TikTok Shop-ում մարդիկ գնում են հենց հավելվածում, իսկ TikTok-ը պահում և առաքում է ապրանքները։"),
]),
("5. Value chain and VRIO · Արժեքի շղթա", [
 ("Integration made four activities stronger: getting content, the algorithm, sales and delivery.",
  "Ինտեգրումը ուժեղացրեց 4 գործառույթ. բովանդակության ստացում, ալգորիթմ, վաճառք, առաքում։"),
 ("The algorithm is TikTok’s special strength. It is valuable, rare and hard to copy (VRIO).",
  "Ալգորիթմը TikTok-ի տարբերակիչ ուժն է. արժեքավոր է, հազվադեպ և դժվար պատճենվող։"),
]),
("6. Benefits · Առավելություններ", [
 ("Fast growth, control of technology, enough content, new money from shopping and better data for advertisers.",
  "Արագ աճ, տեխնոլոգիայի վերահսկում, բավարար բովանդակություն, նոր եկամուտ առևտրից, ավելի լավ տվյալներ գովազդատուների համար։"),
]),
("7. Problems and solutions · Ռիսկեր և լուծումներ", [
 ("Money: TikTok Shop needs a lot of money and lost money at first.",
  "Կապիտալ. TikTok Shop-ը շատ գումար է պահանջում, սկզբում վնասով էր։"),
 ("Operations: fake products and late deliveries. TikTok made new rules and product checks.",
  "Գործառնական խնդիրներ. կեղծ ապրանքներ, ուշ առաքում։ Լուծումը՝ նոր կանոններ և ստուգումներ։"),
 ("Too much growth: in 2023 Indonesia stopped shopping in social apps. TikTok bought part of Tokopedia.",
  "Գերընդարձակում. Ինդոնեզիան 2023-ին արգելեց առևտուրը սոցցանցերում, TikTok-ը գնեց Tokopedia-ի մի մասը։"),
 ("Politics: India banned TikTok (2020), the US made a law (2024), the EU fined €530 million for data (2025). TikTok moved data to the US and Europe (Project Texas, Project Clover).",
  "Քաղաքական ռիսկ. Հնդկաստանի արգելք, ԱՄՆ-ի օրենք, ԵՄ-ի տուգանք տվյալների համար։ TikTok-ը տվյալները տեղափոխեց ԱՄՆ և Եվրոպա։"),
]),
("8. NEW: the EU fine in December 2026 · Նոր տուգանք", [
 ("In December 2026 the EU fined TikTok €1.91 billion. It is a record fine.",
  "2026-ի դեկտեմբերին ԵՄ-ն TikTok-ին տուգանեց 1.91 մլրդ եվրո. սա ռեկորդային տուգանք է։"),
 ("The reason: endless scrolling and autoplay keep people in the app too long. TikTok did not check the risk for users’ health.",
  "Պատճառը. անվերջ թերթելը և ինքնաշխատ միացող տեսանյութերը մարդուն երկար պահում են հավելվածում, իսկ TikTok-ը չի գնահատել վտանգը օգտատերերի առողջության համար։"),
 ("TikTok must send a plan to the EU by May. TikTok says it will go to court.",
  "TikTok-ը մինչև մայիս պետք է ներկայացնի պլան։ TikTok-ը կբողոքարկի դատարանում։"),
 ("Key idea: TikTok’s biggest strength, the algorithm, is also its biggest risk.",
  "Գլխավոր միտքը. TikTok-ի ամենամեծ ուժը՝ ալգորիթմը, միաժամանակ նրա ամենամեծ ռիսկն է։"),
 ("The fine is only about 1% of yearly revenue. The bigger danger: if TikTok changes its design, people spend less time, and ads and shopping bring less money.",
  "Տուգանքը տարեկան եկամտի մոտ 1%-ն է։ Ավելի մեծ վտանգը. եթե դիզայնը փոխվի, մարդիկ քիչ ժամանակ կանցկացնեն, և գովազդից ու առևտրից եկամուտը կնվազի։"),
 ("This is why I suggest a KRI: fines as a share of revenue.",
  "Դրա համար եմ առաջարկում KRI՝ «տուգանքներ / եկամուտ»։"),
]),
("9. Change and control · Փոփոխություն և վերահսկում", [
 ("Lewin: unfreeze, change, refreeze. Kotter: first create urgency. The risk of a ban created urgency for TikTok.",
  "Lewin՝ ապասառեցում, փոփոխություն, նոր սառեցում։ Kotter՝ նախ հրատապություն։ Արգելքի վտանգը ստեղծեց հրատապություն։"),
 ("KPIs: users, time in the app, ad revenue, TikTok Shop sales. KRIs: countries with bans, fines, music licences, product returns.",
  "KPI. օգտատերեր, ժամանակ հավելվածում, գովազդի եկամուտ, վաճառք։ KRI. արգելքներ, տուգանքներ, լիցենզիաներ, վերադարձներ։"),
]),
("10. Conclusion · Եզրակացություն", [
 ("TikTok uses all three types. Backward integration creates the advantage, horizontal brought the users, forward turns attention into money.",
  "TikTok-ը կիրառում է 3 տեսակն էլ. հետադարձը ստեղծում է առավելությունը, հորիզոնականը բերեց օգտատերերին, առաջընթացը ուշադրությունը դարձնում է եկամուտ։"),
 ("My advice: protect the algorithm, grow shopping step by step, watch legal risks with KRIs, work with music companies.",
  "Առաջարկներ. պաշտպանել ալգորիթմը, առևտուրը զարգացնել քայլ առ քայլ, իրավական ռիսկերին հետևել KRI-ով, համագործակցել լեյբլների հետ։"),
]),
]

d = Document()
st = d.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(10.5)
rf = st.element.rPr.rFonts
for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), FONT)
st.paragraph_format.space_after = Pt(0); st.paragraph_format.line_spacing = 1.0
sec = d.sections[0]; sec.left_margin = sec.right_margin = Cm(1.6); sec.top_margin = sec.bottom_margin = Cm(1.3)

def par(text, size, bold=False, color=None, before=0, after=0, italic=False):
    p = d.add_paragraph(); r = p.add_run(text); r.font.size = Pt(size); r.bold = bold; r.italic = italic
    if color: r.font.color.rgb = color
    p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(after)
    return p
def rule(p):
    pPr = p._p.get_or_add_pPr(); b = OxmlElement("w:pBdr"); e = OxmlElement("w:bottom")
    e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "8"); e.set(qn("w:space"), "1"); e.set(qn("w:color"), "1F2A44"); b.append(e); pPr.append(b)

p = par("TikTok — Answer Sheet · Պատասխանների թերթիկ", 14, True, NAVY, after=1)
rule(par("Applied Management, 2nd Midterm · Vertical Integration as a Strategic Tool · Varsine Hovhannisyan", 9.5, False, GREY, after=3))
for head, pairs in S:
    new = head.startswith("8.")
    par(head, 11.5, True, RED if new else NAVY, before=4, after=1).paragraph_format.keep_with_next = True
    for en, hy in pairs:
        pe = par("• " + en, 10, True, after=0); pe.paragraph_format.keep_with_next = True
        ph = par(hy, 9.5, False, GREY, after=2); ph.paragraph_format.left_indent = Cm(0.35)
d.save(OUT)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", OUT], capture_output=True)
print(subprocess.run(["pdfinfo", OUT.replace(".docx", ".pdf")], capture_output=True, text=True).stdout.split("Pages:")[1].split()[0], "pages")
