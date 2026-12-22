# -*- coding: utf-8 -*-
# TikTok midterm: 1-page speech (simple English top half, Armenian bottom half)
import subprocess
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = "Sylfaen"; NAVY = RGBColor(0x1F, 0x2A, 0x44); GREY = RGBColor(0x33, 0x33, 0x33)
OUT = "Varsine_Hovhannisyan_TikTok_Speech.docx"
EN = [
 [("Good morning. My name is Varsine Hovhannisyan. My topic is ", False), ("“Vertical Integration as a Strategic Tool: The Case of TikTok.”", True)],
 [("Integration", True), (" means that a company takes control of its suppliers, its sellers or its competitors. There are three types: ", False), ("backward, forward and horizontal.", True), (" Vertical integration has two directions: backward and forward. Horizontal integration is a separate type, but David puts all three in the same group, so I talk about all three.", False)],
 [("TikTok belongs to the Chinese company ", False), ("ByteDance", True), (". TikTok started in 2017. Today it has more than ", False), ("one billion users.", True)],
 [("First, horizontal integration.", True), (" In 2017 ByteDance bought ", False), ("Musical.ly", True), (", a competitor. In 2018 it joined Musical.ly with TikTok. So TikTok got many users in the US and Europe very fast.", False)],
 [("Second, backward integration.", True), (" This is the most important type for TikTok. TikTok makes its own ", False), ("algorithm", True), (", its own editing app ", False), ("CapCut", True), (" and its own music service ", False), ("SoundOn", True), (". So it depends less on music companies. The algorithm is TikTok’s special strength: it is valuable, rare and hard to copy.", False)],
 [("Third, forward integration.", True), (" With ", False), ("TikTok Shop", True), (" people watch a video and buy the product in the same app. TikTok also stores and delivers products.", False)],
 [("Integration also brought ", False), ("problems", True), (": high costs, fake products and political risks. In ", False), ("December 2026", True), (" the EU fined TikTok ", False), ("€1.91 billion", True), (" for addictive design. This shows that TikTok’s biggest strength, the algorithm, is also its biggest risk.", False)],
 [("To conclude:", True), (" backward integration is TikTok’s advantage, forward integration is its growth, and politics is its biggest risk. Thank you.", False)],
]
HY = [
 [("Բարի առավոտ։ Ես Վարսինե Հովհաննիսյանն եմ։ Իմ թեման է ", False), ("«Ուղղահայաց ինտեգրումը որպես ռազմավարական գործիք. TikTok-ի օրինակը»։", True)],
 [("Ինտեգրումը", True), (" նշանակում է, որ ընկերությունը վերահսկողության տակ է վերցնում իր մատակարարներին, վաճառողներին կամ մրցակիցներին։ Կա երեք տեսակ՝ ", False), ("հետադարձ, առաջընթաց և հորիզոնական։", True), (" Ուղղահայաց ինտեգրումն ունի երկու ուղղություն՝ հետադարձ և առաջընթաց։ Հորիզոնականը առանձին տեսակ է, բայց David-ը երեքը դնում է նույն խմբում, դրա համար խոսում եմ երեքի մասին էլ։", False)],
 [("TikTok-ը պատկանում է չինական ", False), ("ByteDance", True), (" ընկերությանը։ TikTok-ը ստեղծվել է 2017-ին, և այսօր այն ունի ավելի քան ", False), ("մեկ միլիարդ օգտատեր։", True)],
 [("Առաջինը՝ հորիզոնական ինտեգրում։", True), (" 2017-ին ByteDance-ը գնեց մրցակից ", False), ("Musical.ly", True), ("-ը, իսկ 2018-ին այն միացրեց TikTok-ին։ Այդպես TikTok-ը շատ արագ ստացավ ԱՄՆ-ի և Եվրոպայի օգտատերերին։", False)],
 [("Երկրորդը՝ հետադարձ ինտեգրում։", True), (" TikTok-ի համար սա ամենակարևոր տեսակն է։ TikTok-ը ունի իր սեփական ", False), ("ալգորիթմը", True), (", ", False), ("CapCut", True), (" խմբագրիչը և ", False), ("SoundOn", True), (" երաժշտական ծառայությունը, ուստի քիչ է կախված երաժշտական ընկերություններից։ Ալգորիթմը TikTok-ի հատուկ ուժն է. այն արժեքավոր է, հազվադեպ և դժվար պատճենվող։", False)],
 [("Երրորդը՝ առաջընթաց ինտեգրում։", True), (" ", False), ("TikTok Shop", True), ("-ում մարդը դիտում է տեսանյութը և գնում ապրանքը նույն հավելվածում։ TikTok-ը նաև պահում և առաքում է ապրանքները։", False)],
 [("Ինտեգրումը բերեց նաև ", False), ("խնդիրներ", True), ("՝ մեծ ծախսեր, կեղծ ապրանքներ և քաղաքական ռիսկեր։ ", False), ("2026-ի դեկտեմբերին", True), (" ԵՄ-ն TikTok-ին տուգանեց ", False), ("1.91 մլրդ եվրո", True), (" կախվածություն առաջացնող դիզայնի համար։ Սա ցույց է տալիս, որ TikTok-ի ամենամեծ ուժը՝ ալգորիթմը, միաժամանակ նրա ամենամեծ ռիսկն է։", False)],
 [("Եզրակացություն.", True), (" հետադարձ ինտեգրումը TikTok-ի առավելությունն է, առաջընթացը՝ նրա աճը, իսկ քաղաքականությունը՝ ամենամեծ ռիսկը։ Շնորհակալություն։", False)],
]
d = Document()
st = d.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(10.5)
rf = st.element.rPr.rFonts
for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), FONT)
st.paragraph_format.space_after = Pt(3); st.paragraph_format.line_spacing = 1.05
sec = d.sections[0]; sec.left_margin = sec.right_margin = Cm(1.8); sec.top_margin = sec.bottom_margin = Cm(1.2)
def head(t):
    p = d.add_paragraph(); r = p.add_run(t); r.bold = True; r.font.size = Pt(12.5); r.font.color.rgb = NAVY
    p.paragraph_format.space_after = Pt(4)
    pPr = p._p.get_or_add_pPr(); b = OxmlElement("w:pBdr"); e = OxmlElement("w:bottom")
    e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "8"); e.set(qn("w:space"), "1"); e.set(qn("w:color"), "1F2A44"); b.append(e); pPr.append(b)
def block(paras, size):
    for parts in paras:
        p = d.add_paragraph()
        for t, b in parts:
            r = p.add_run(t); r.bold = b; r.font.size = Pt(size); r.font.color.rgb = GREY
head("Speech · TikTok (≈2 minutes)")
block(EN, 10.5)
p = d.add_paragraph(); p.paragraph_format.space_after = Pt(2)
head("Խոսք · հայերեն թարգմանություն")
block(HY, 9.5)
d.save(OUT)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", OUT], capture_output=True)
print(subprocess.run(["pdfinfo", OUT.replace(".docx", ".pdf")], capture_output=True, text=True).stdout.split("Pages:")[1].split()[0], "pages")
