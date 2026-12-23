"""Moodle submission file (DOCX + PDF) with all project links, one per student."""
import json, subprocess
from docx import Document
from docx.shared import Pt, RGBColor
from brands import V, M

FORMS = json.load(open("forms.json"))
BASE = "https://varsine03-tech.github.io/Marketing/"
CLICKUP = {"varsine": "https://app.clickup.com/1100310000046562/v/f/1100310000279494",
           "milena": "https://app.clickup.com/1100350000039645/v/f/1100350000270613"}
AGENT = "AURA Go-To-Market Ռազմավարական և Մարքեթինգային Ասիստենտ"


def build(b):
    k = b["key"]
    d = Document()
    st = d.styles["Normal"]; st.font.name = "Noto Sans Armenian"; st.font.size = Pt(11)
    st.element.rPr.rFonts.set("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia", "Noto Sans Armenian")
    def h(t, size=14):
        r = d.add_paragraph().add_run(t); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = RGBColor.from_string(b["colors"]["dark"][1:])
    def p(label, text=""):
        para = d.add_paragraph()
        if label: para.add_run(label + " ").bold = True
        para.add_run(text)
    h("«AURA» Go-To-Market. Ավարտական աշխատանք", 18)
    p("Դասընթաց.", "Տեղեկատվական տեխնոլոգիաները մասնագիտական ոլորտում")
    p("Ուսանող.", b["student"])
    p("Բրենդային կերպար.", f"{b['mascot']}՝ {b['mascot_role']}")
    p("Կարգախոս.", f"«{b['slogan']}»")

    h("1. ClickUp նախագծային միջավայր և Docs")
    p("Նախագծի հղում.", CLICKUP[k])
    p("", "Space «AURA — Go-To-Market Launch», Folder «AURA Թվային Գործարկում (Q1 Launch)»։ "
          "4 List, 16 Task, 8 Subtask, 2 Milestone, կարգավիճակներ To Do / In Progress / Review / Complete, "
          "Start/Due Date, Percent Completed, Priority, Dependencies (Waiting on), մեկնաբանություններ։ "
          "Տեսքեր՝ List, Board (Kanban), Table, Gantt։ Docs՝ Project Charter, Meeting Minutes #1 և #2։")

    h("2. Վաճառող վեբ-կայք և Google Forms")
    p("Կայքը (GitHub Pages).", BASE + k + "/")
    p("Պատվերի ձևը (Google Form).", FORMS[k]["view"])
    p("", "Կայքում 6 բաժին՝ Home, About, Plans (4 փաթեթ և համեմատական աղյուսակ), Video Hub (տեսանյութ և "
          "փաթեթ ընտրելու հաշվիչ), FAQ, Order։ Պատվերի ձևը տվյալները ուղարկում է Google Form-ին (formResponse, entry ID-ներ), "
          "հետո ցույց է տալիս հաստատման պատուհան։ Կատարված են 3 փորձնական պատվեր, որոնք երևում են Google Form-ի Responses-ում։ Կայքը հարմարեցված է հեռախոսի և համակարգչի համար։")

    h("3. Վիրտուալ դեսպան և հայերեն տեսանյութ")
    p("", f"{b['mascot']}ն նույն տեսքով կա կայքի 4 բաժնում՝ Home, About, Video Hub, FAQ։ "
          f"Video Hub-ում {b['mascot']}ն հայերեն խոսում է ըստ AIDA մոդելի (ուշադրություն, հետաքրքրություն, ցանկություն, գործողություն)։")
    p("Տեսանյութը.", BASE + k + "/assets/aura.mp4")

    h("4. ClickUp ԱԲ ագենտ")
    p("Ագենտի անունը.", AGENT)
    p("", "Instructions. վերլուծում է առաջադրանքները և կազմում Executive Status Report, գտնում է ժամկետային ռիսկերը, "
          "գրում է մարքեթինգային տեքստեր AURA-ի տոնայնությամբ, պատասխանում է հայերեն և չի հորինում թվեր։ "
          "Knowledge Sources. Project Charter, Meeting Minutes և նախագծի Folder-ը։ Աշխատանքը կցուցադրվի պաշտպանության ժամանակ։")

    out = f"AURA_{k}_hanznum"
    d.save(out + ".docx")
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", out + ".docx"], check=True, capture_output=True)
    print("built", out)


for b in (V, M):
    build(b)
