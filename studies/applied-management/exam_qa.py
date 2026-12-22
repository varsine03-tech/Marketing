# -*- coding: utf-8 -*-
# TikTok midterm: companion to the answer sheet — integration types + likely questions (simple English + Armenian)
import subprocess
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = "Sylfaen"; NAVY = RGBColor(0x1F, 0x2A, 0x44); GREY = RGBColor(0x44, 0x44, 0x44); GOLD = RGBColor(0xA0, 0x6A, 0x00)
OUT = "Varsine_Hovhannisyan_TikTok_Exam_QA.docx"
d = Document()
st = d.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(10)
rf = st.element.rPr.rFonts
for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), FONT)
st.paragraph_format.space_after = Pt(0); st.paragraph_format.line_spacing = 1.0
sec = d.sections[0]; sec.left_margin = sec.right_margin = Cm(1.6); sec.top_margin = sec.bottom_margin = Cm(1.3)

def par(text, size, bold=False, color=None, before=0, after=0, indent=0, keep=False):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(after)
    if indent: p.paragraph_format.left_indent = Cm(indent)
    p.paragraph_format.keep_with_next = keep
    parts = text if isinstance(text, list) else [(text, bold, color)]
    for t, b, c in parts:
        r = p.add_run(t); r.font.size = Pt(size); r.bold = b
        if c: r.font.color.rgb = c
    return p
def rule(p):
    pPr = p._p.get_or_add_pPr(); b = OxmlElement("w:pBdr"); e = OxmlElement("w:bottom")
    e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "8"); e.set(qn("w:space"), "1"); e.set(qn("w:color"), "1F2A44"); b.append(e); pPr.append(b)
def pair(label, en, hy, indent=0):
    par([(label, True, GOLD), (en, True, None)], 10, after=0, indent=indent, keep=True)
    par(hy, 9.5, color=GREY, after=3, indent=indent + 0.35)

par("TikTok — Integration Types and Exam Questions · Ինտեգրման տեսակներ և հարցեր", 14, True, NAVY, after=1)
rule(par("Companion to the Answer Sheet · Applied Management, 2nd Midterm · Varsine Hovhannisyan", 9.5, color=GREY, after=4))

par("Part A. What integration means in Applied Management · Ինչ է ինտեգրումը", 12, True, NAVY, before=2, after=2, keep=True)
pair("In one sentence: ", "Integration is a strategy where a company gets ownership or more control over its suppliers, its sellers or its competitors (David, 2011).",
     "Մեկ նախադասությամբ. ինտեգրումը ռազմավարություն է, երբ ընկերությունը դառնում է իր մատակարարների, վաճառողների կամ մրցակիցների սեփականատերը կամ ավելի շատ է վերահսկում նրանց (David, 2011)։")
pair("The chain: ", "Supplier → Company → Seller / Customer. Back = towards suppliers. Forward = towards customers. Horizontal = sideways, towards competitors.",
     "Շղթան. մատակարար → ընկերություն → վաճառող/հաճախորդ։ Հետադարձ՝ դեպի մատակարար, առաջընթաց՝ դեպի հաճախորդ, հորիզոնական՝ կողքով, դեպի մրցակից։")

types = [
 ("1. Backward integration · Հետադարձ ինտեգրում",
  ("The company gets control over its suppliers, so it has the inputs it needs, pays less and does not depend on strong suppliers.",
   "Ընկերությունը վերահսկում է իր մատակարարներին, որ ունենա իրեն պետք եղածը, քիչ վճարի և կախված չլինի ուժեղ մատակարարներից։"),
  ("A bakery buys a farm to grow its own wheat.", "Փուռը գնում է ֆերմա, որ ինքը աճեցնի ցորենը։"),
  ("Apple makes its own chips instead of buying them from Intel.", "Apple-ը ինքն է պատրաստում չիպերը՝ Intel-ից գնելու փոխարեն։"),
  ("TikTok makes its own algorithm and cloud, the editing app CapCut and the music service SoundOn.", "TikTok-ը ինքն է ստեղծում ալգորիթմը, ամպը, CapCut խմբագրիչը և SoundOn երաժշտական ծառայությունը։")),
 ("2. Forward integration · Առաջընթաց ինտեգրում",
  ("The company gets control over selling and delivery, so it is closer to customers and keeps more of the final price.",
   "Ընկերությունը վերահսկում է վաճառքը և առաքումը, որ մոտ լինի հաճախորդին և իրեն մնա վերջնական գնի ավելի մեծ մասը։"),
  ("A bakery opens its own shops instead of selling bread to supermarkets.", "Փուռը բացում է սեփական խանութներ՝ սուպերմարկետներին տալու փոխարեն։"),
  ("Apple opened Apple Stores. Netflix makes films and shows them on its own platform.", "Apple-ը բացեց Apple Store-երը։ Netflix-ը նկարում է ֆիլմեր և ցույց տալիս իր հարթակում։"),
  ("With TikTok Shop people buy inside the app. With Fulfilled by TikTok, TikTok stores and delivers products.", "TikTok Shop-ում մարդիկ գնում են հավելվածում, իսկ Fulfilled by TikTok-ով TikTok-ը պահում և առաքում է ապրանքները։")),
 ("3. Horizontal integration · Հորիզոնական ինտեգրում",
  ("The company buys or joins a competitor, so it grows faster, gets more customers and works at a bigger scale.",
   "Ընկերությունը գնում կամ միավորվում է մրցակցի հետ, որ արագ աճի, ստանա ավելի շատ հաճախորդ և աշխատի ավելի մեծ ծավալով։"),
  ("One bakery buys another bakery in the same city.", "Մի փուռը գնում է նույն քաղաքի մեկ այլ փուռ։"),
  ("Facebook (Meta) bought Instagram (2012) and WhatsApp (2014).", "Facebook-ը (Meta) գնեց Instagram-ը (2012) և WhatsApp-ը (2014)։"),
  ("In 2017 ByteDance bought Musical.ly, a competitor, and got many users in the US and Europe.", "2017-ին ByteDance-ը գնեց մրցակից Musical.ly-ը և ստացավ ԱՄՆ-ի ու Եվրոպայի օգտատերերին։")),
]
for head, meaning, simple, famous, tiktok in types:
    par(head, 11, True, NAVY, before=4, after=1, keep=True)
    pair("Meaning: ", *meaning, indent=0.2)
    pair("Simple example: ", *simple, indent=0.2)
    pair("Famous example: ", *famous, indent=0.2)
    pair("TikTok: ", *tiktok, indent=0.2)
pair("Easy to remember: ", "Back = to suppliers. Forward = to customers. Horizontal = to competitors.",
     "Հեշտ հիշելու համար. Back՝ դեպի մատակարար, Forward՝ դեպի հաճախորդ, Horizontal՝ դեպի մրցակից։")

QA = [
 ("Which type of integration does TikTok use most?", "Ինտեգրման ո՞ր տեսակն է TikTok-ը ամենաշատը օգտագործում։",
  "All three, but backward is the most important: the algorithm, cloud, CapCut and SoundOn are the base. Forward (TikTok Shop) is the new growth.",
  "Երեքն էլ, բայց ամենակարևորը հետադարձն է. ալգորիթմը, ամպը, CapCut-ը և SoundOn-ը հիմքն են։ Առաջընթացը (TikTok Shop) նոր աճն է։"),
 ("Why was buying Musical.ly horizontal integration?", "Ինչու՞ է Musical.ly-ի գնումը հորիզոնական ինտեգրում։",
  "Musical.ly was a competitor in the same market. TikTok bought it and got its users in the US and Europe.",
  "Musical.ly-ը նույն շուկայի մրցակից էր. TikTok-ը գնեց այն և ստացավ նրա օգտատերերին ԱՄՆ-ում և Եվրոպայում։"),
 ("Why did TikTok choose backward integration?", "Ինչու՞ ընտրեց TikTok-ը հետադարձ ինտեգրումը։",
  "Suppliers are strong. Music companies control popular songs; in 2024 Universal Music took its songs off TikTok. SoundOn and CapCut reduce this dependence.",
  "Մատակարարները ուժեղ են. երաժշտական ընկերությունները վերահսկում են երգերը, 2024-ին Universal Music-ը հանեց իր երգերը։ SoundOn-ը և CapCut-ը նվազեցնում են կախվածությունը։"),
 ("What is forward integration in TikTok’s case?", "Ի՞նչ է առաջընթաց ինտեգրումը TikTok-ի դեպքում։",
  "TikTok Shop: people watch a video and buy in the same app. TikTok also stores and delivers products.",
  "TikTok Shop-ը. մարդը դիտում է տեսանյութը և գնում նույն հավելվածում։ TikTok-ը նաև պահում և առաքում է ապրանքները։"),
 ("Which value chain activities became stronger?", "Արժեքի շղթայի ո՞ր գործառույթներն ուժեղացան։",
  "Four: getting content, the algorithm (operations and technology), sales and delivery.",
  "Չորսը. բովանդակության ստացում, ալգորիթմ, վաճառք, առաքում։"),
 ("What is TikTok’s core competence? Explain with VRIO.", "Ո՞րն է TikTok-ի հիմնական կարողությունը. բացատրիր VRIO-ով։",
  "The algorithm. Valuable (people stay longer), Rare (only TikTok has this data), hard to Imitate (rivals copied the format, not the algorithm), Organized (ByteDance uses it in many apps).",
  "Ալգորիթմը. արժեքավոր է, հազվադեպ է, դժվար է պատճենել (պատճենեցին ձևաչափը, ոչ ալգորիթմը), և ByteDance-ը կազմակերպված է այն օգտագործելու։"),
 ("What are the main benefits of integration?", "Որո՞նք են ինտեգրման հիմնական առավելությունները։",
  "Fast growth, control of technology, enough content, new money from shopping and better data for advertisers.",
  "Արագ աճ, տեխնոլոգիայի վերահսկում, բավարար բովանդակություն, նոր եկամուտ առևտրից, ավելի լավ տվյալներ գովազդատուների համար։"),
 ("What problems did integration create?", "Ի՞նչ խնդիրներ ստեղծեց ինտեգրումը։",
  "Big costs (TikTok Shop lost money at first), operational problems (fake products, late delivery) and too much growth (Indonesia ban, weak Pico VR).",
  "Մեծ ծախսեր (TikTok Shop-ը սկզբում վնասով էր), գործառնական խնդիրներ (կեղծ ապրանքներ, ուշ առաքում), գերընդարձակում (Ինդոնեզիայի արգելք, Pico VR)։"),
 ("What is TikTok’s biggest risk?", "Ո՞րն է TikTok-ի ամենամեծ ռիսկը։",
  "Political and legal risk: India ban (2020), US sale law (2024), EU fines of €530 million (2025) and €1.91 billion (December 2026).",
  "Քաղաքական և իրավական ռիսկը. Հնդկաստանի արգելք, ԱՄՆ-ի օրենք, ԵՄ-ի տուգանքներ՝ 530 մլն և 1.91 մլրդ եվրո։"),
 ("Why did the EU fine TikTok in December 2026, and what does it mean?", "Ինչու՞ տուգանեց ԵՄ-ն TikTok-ին 2026-ի դեկտեմբերին, և ի՞նչ է դա նշանակում։",
  "For addictive design: endless scrolling and autoplay. It means TikTok’s biggest strength, the algorithm, is also its biggest risk. The fine is about 1% of revenue, but a design change can reduce time in the app and income.",
  "Կախվածություն առաջացնող դիզայնի համար։ Նշանակում է, որ TikTok-ի ամենամեծ ուժը՝ ալգորիթմը, նաև ամենամեծ ռիսկն է։ Տուգանքը եկամտի մոտ 1%-ն է, բայց դիզայնի փոփոխությունը կարող է նվազեցնել եկամուտը։"),
 ("How did TikTok manage the political risk? Use a change model.", "Ինչպե՞ս կառավարեց TikTok-ը քաղաքական ռիսկը. օգտագործիր փոփոխության մոդել։",
  "Lewin: unfreeze (the risk of a ban created urgency, Kotter’s first step), change (data moved to the US and Europe: Project Texas, Project Clover), refreeze (new regional companies, the US joint venture).",
  "Lewin. ապասառեցում (արգելքի վտանգը ստեղծեց հրատապություն), փոփոխություն (տվյալները տեղափոխվեցին ԱՄՆ և Եվրոպա), նոր սառեցում (նոր կառույցներ, ԱՄՆ-ի համատեղ ձեռնարկություն)։"),
 ("What is the difference between a KPI and a KRI?", "Ի՞նչ տարբերություն կա KPI-ի և KRI-ի միջև։",
  "A KPI shows results (users, time in app, ad revenue, Shop sales). A KRI is an early warning of risk, like a “check engine” light (countries with bans, fines/revenue, music licences, returns).",
  "KPI-ն ցույց է տալիս արդյունքը, իսկ KRI-ն ռիսկի վաղ ազդանշան է, ինչպես «check engine» լույսը (արգելքներ, տուգանքներ/եկամուտ, լիցենզիաներ, վերադարձներ)։"),
 ("Was integration a good strategy? What do you recommend?", "Ինտեգրումը լա՞վ ռազմավարություն էր. ի՞նչ ես առաջարկում։",
  "Yes. TikTok is strong in a fast-growing market (Quadrant I, Grand Strategy Matrix). Protect the algorithm, grow shopping step by step, watch legal risks with KRIs, work with music companies.",
  "Այո. TikTok-ը ուժեղ է արագ աճող շուկայում (I քառորդ)։ Պաշտպանել ալգորիթմը, առևտուրը զարգացնել քայլ առ քայլ, ռիսկերին հետևել KRI-ով, համագործակցել լեյբլների հետ։"),
 ("Was Musical.ly the old name of TikTok?", "Musical.ly-ը TikTok-ի նախկին անո՞ւնն էր։",
  "No. Musical.ly was a separate competitor, made in 2014 by another company. ByteDance made its own TikTok in 2017, bought Musical.ly in 2017 and joined it with TikTok in 2018. Its users moved to TikTok, so many people think it was the old TikTok.",
  "Ոչ։ Musical.ly-ը առանձին մրցակից էր, ստեղծվել էր 2014-ին այլ ընկերության կողմից։ ByteDance-ը 2017-ին թողարկեց իր TikTok-ը, նույն տարում գնեց Musical.ly-ը և 2018-ին միացրեց TikTok-ին։ Օգտատերերը տեղափոխվեցին TikTok, դրա համար շատերը կարծում են, թե դա նախկին TikTok-ն էր։"),
]
p = par("Part B. Possible questions and answers · Հնարավոր հարցեր և պատասխաններ", 12, True, NAVY, before=6, after=2, keep=True)
for i, (q, qh, a, ah) in enumerate(QA, 1):
    par(f"{i}. {q}", 10.5, True, NAVY, before=3, keep=True)
    par(qh, 9.5, True, GREY, after=1, keep=True)
    pair("A: ", a, "Պ. " + ah, indent=0.2)
pair("If you are lost: ", "Backward integration is TikTok’s advantage, forward integration is its growth, and politics is its biggest risk.",
     "Եթե շփոթվես. հետադարձ ինտեգրումը TikTok-ի առավելությունն է, առաջընթացը՝ աճը, իսկ քաղաքականությունը՝ ամենամեծ ռիսկը։")
d.save(OUT)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", OUT], capture_output=True)
print(subprocess.run(["pdfinfo", OUT.replace(".docx", ".pdf")], capture_output=True, text=True).stdout.split("Pages:")[1].split()[0], "pages")
