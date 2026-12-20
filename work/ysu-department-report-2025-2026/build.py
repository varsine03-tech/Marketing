from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION

NAVY = RGBColor(0x1F, 0x38, 0x64)
BLUE = RGBColor(0x4F, 0x81, 0xBD)
LIGHT = RGBColor(0xDC, 0xE6, 0xF2)
PALE = RGBColor(0xF3, 0xF6, 0xFB)
GREY = RGBColor(0x59, 0x59, 0x59)
OLDC = RGBColor(0xA9, 0xC1, 0xE0)
FONT = "Sylfaen"
LG = "lg/"
YSU = LG + "ysu_logo_final.png"
FAC = LG + "image2.jpeg"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
W, H = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]
TOTAL = 12


def txt(slide, x, y, w, h, text, size=16, bold=False, color=NAVY, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    lines = text if isinstance(text, list) else [text]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = line
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.name = FONT
        r.font.color.rgb = color
    return tb


def box(slide, x, y, w, h, fill=BLUE, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    s = slide.shapes.add_shape(shape, x, y, w, h)
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(1)
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.08
    s.shadow.inherit = False
    return s


def box_text(s, lines, size=15, color=RGBColor(255, 255, 255), bold_first=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE):
    tf = s.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.18)
    tf.margin_top = tf.margin_bottom = Inches(0.08)
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if i > 0:
            p.space_before = Pt(4)
        r = p.add_run()
        r.text = line
        r.font.size = Pt(size if not (bold_first and i == 0) else size + 1)
        r.font.bold = bold_first and i == 0
        r.font.name = FONT
        r.font.color.rgb = color


def frame(title, n):
    s = prs.slides.add_slide(BLANK)
    s.shapes.add_picture(YSU, Inches(0.35), Inches(0.25), height=Inches(0.95))
    s.shapes.add_picture(FAC, W - Inches(1.3), Inches(0.25), height=Inches(0.95))
    txt(s, Inches(1.5), Inches(0.3), W - Inches(3.0), Inches(0.9), title, size=28, bold=True,
        align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.35), Inches(1.32), W - Inches(0.7), Emu(int(Pt(2.25))))
    ln.fill.solid(); ln.fill.fore_color.rgb = BLUE; ln.line.fill.background()
    txt(s, Inches(0.35), H - Inches(0.45), Inches(9), Inches(0.3),
        "ԵՊՀ Տնտեսագիտության և կառավարման ֆակուլտետ · «Կառավարման և գործարարության» ամբիոն · 2025/2026",
        size=10, color=GREY)
    txt(s, W - Inches(1.2), H - Inches(0.45), Inches(0.85), Inches(0.3), f"{n}/{TOTAL}", size=10, color=GREY, align=PP_ALIGN.RIGHT)
    return s


def chart(slide, x, y, w, h, title, cats, series, colors=(OLDC, NAVY), legend=True):
    cd = CategoryChartData()
    cd.categories = cats
    for name, vals in series:
        cd.add_series(name, vals)
    gf = slide.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, x, y, w, h, cd)
    ch = gf.chart
    ch.has_title = True
    ch.chart_title.text_frame.text = title
    for p in ch.chart_title.text_frame.paragraphs:
        for r in p.runs:
            r.font.size = Pt(14); r.font.bold = True; r.font.name = FONT; r.font.color.rgb = NAVY
    ch.has_legend = legend and len(series) > 1
    if ch.has_legend:
        ch.legend.position = XL_LEGEND_POSITION.BOTTOM
        ch.legend.include_in_layout = False
        ch.legend.font.size = Pt(11); ch.legend.font.name = FONT
    ch.font.name = FONT
    ch.font.size = Pt(11)
    va = ch.value_axis
    va.visible = False
    va.has_major_gridlines = False
    ca = ch.category_axis
    ca.tick_labels.font.size = Pt(11)
    ca.tick_labels.font.name = FONT
    ca.format.line.color.rgb = RGBColor(0xBF, 0xBF, 0xBF)
    plot = ch.plots[0]
    plot.gap_width = 70
    plot.overlap = -10
    plot.has_data_labels = True
    dl = plot.data_labels
    dl.font.size = Pt(12); dl.font.bold = True; dl.font.name = FONT
    dl.position = XL_LABEL_POSITION.OUTSIDE_END
    for i, s in enumerate(plot.series):
        s.format.fill.solid(); s.format.fill.fore_color.rgb = colors[i % len(colors)]
    return ch


Y0 = Inches(1.6)
CW = W - Inches(0.7)
X0 = Inches(0.35)
PREV, CUR = "2024-2025 ուստարի", "2025-2026 ուստարի"

# 1. Title
s = prs.slides.add_slide(BLANK)
s.shapes.add_picture(YSU, Inches(0.6), Inches(0.5), height=Inches(1.6))
s.shapes.add_picture(FAC, W - Inches(2.2), Inches(0.5), height=Inches(1.6))
txt(s, Inches(2.4), Inches(0.75), W - Inches(4.8), Inches(1.2), "ԵՊՀ Տնտեսագիտության և կառավարման ֆակուլտետ",
    size=24, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2.4), Inches(2.45), W - Inches(4.8), Emu(int(Pt(2.25))))
ln.fill.solid(); ln.fill.fore_color.rgb = BLUE; ln.line.fill.background()
txt(s, Inches(1), Inches(2.8), W - Inches(2), Inches(3.8),
    ["Հաշվետվություն", "2025/2026 ուստարվա", "«Կառավարման և գործարարության»", "ամբիոնի վարիչի"],
    size=36, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# 2. Orientation
s = frame("Դիմորդների մասնագիտական կողմնորոշում", 2)
txt(s, X0, Y0, CW, Inches(0.5), "Աշխատանքներն իրականացվել են 3 ուղղությամբ", size=18, color=GREY, align=PP_ALIGN.CENTER)
cards = [
    ("01", "Այցելություններ դպրոցներ", ["Երևանի թիվ 2 ավագ դպրոց", "«Կառավարում» ԿԾ ղեկավար, դոցենտ Ն․ Խաչատրյան"]),
    ("02", "Դպրոցականների այցեր ֆակուլտետ", ["Հանդիպումներին մասնակցել են ամբիոնի վարիչը, դեկանի տեղակալը, ԿԾ ղեկավարը և ասիստենտ Ա․ Մկրտչյանը"]),
    ("03", "«ԵՊՀ Տնտեսագիտական դպրոց» ծրագիր", ["Ակտիվ մասնակցություն՝", "3 դոցենտ · 3 ասիստենտ", "3 ասպիրանտ · 1 մագիստրանտ"]),
]
cw = (CW - Inches(0.6)) / 3
for i, (num, head, body) in enumerate(cards):
    x = X0 + i * (cw + Inches(0.3))
    b = box(s, x, Inches(2.4), cw, Inches(4.2), fill=PALE, line=LIGHT)
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.3), Inches(2.65), Inches(0.9), Inches(0.9))
    c.fill.solid(); c.fill.fore_color.rgb = BLUE; c.line.fill.background()
    box_text(c, [num.lstrip("0")], size=22, align=PP_ALIGN.CENTER)
    c.text_frame.margin_left = c.text_frame.margin_right = 0
    txt(s, x + Inches(0.3), Inches(3.7), cw - Inches(0.6), Inches(1.2), head, size=18, bold=True)
    txt(s, x + Inches(0.3), Inches(5.0), cw - Inches(0.6), Inches(1.5), body, size=15, color=GREY)

# 3. Programs
s = frame("Կրթական ծրագրեր", 3)
box_text(box(s, X0, Y0, Inches(3.0), Inches(0.55), fill=NAVY), ["Բակալավրիատ"], size=16, align=PP_ALIGN.CENTER)
box_text(box(s, X0, Y0 + Inches(0.65), Inches(3.0), Inches(0.75), fill=BLUE), ["«Կառավարում»"], size=15, align=PP_ALIGN.CENTER)
box_text(box(s, X0, Y0 + Inches(1.6), Inches(3.0), Inches(0.55), fill=NAVY), ["Մագիստրատուրա"], size=16, align=PP_ALIGN.CENTER)
for i, name in enumerate(["«Գործարար վարչարարություն (կառավարում)»", "«Շուկայագիտություն (մարքեթինգ)»", "«Կանաչ տնտեսություն և կառավարում»"]):
    box_text(box(s, X0, Y0 + Inches(2.25) + i * Inches(0.95), Inches(3.0), Inches(0.85), fill=BLUE), [name], size=14, align=PP_ALIGN.CENTER)
pts = [
    ("Միջազգային հավատարմագրում", "«Կառավարում», «Գործարար վարչարարություն (կառավարում)» և «Շուկայագիտություն (մարքեթինգ)» ծրագրերը միջազգային հավատարմագրման փուլում են. վերանայվել են նկարագրիչները, դասընթացների բովանդակությունը և վերջնարդյունքները"),
    ("Նոր դասընթացներ", "«Բանակցությունների վարում» → «Գործարար հաղորդակցություն», «Կազմակերպությունների գործունեության կոնտրոլինգ» → «Կազմակերպության արդյունավետության կառավարում»"),
    ("Լրացուցիչ ֆինանսավորում", "«Շուկայագիտություն (մարքեթինգ)» ծրագրի լրացուցիչ ֆինանսավորման հայտը հաստատվել է, իրականացվել են ծրագրի բարելավման միջոցառումներ"),
    ("«Կանաչ տնտեսություն և կառավարում»", "Էրազմուս+ T-Green նախագծի շրջանակում մշակված ծրագրի համար 2026-2027 ուստարում հայտարարվել է ընդունելություն"),
]
px = X0 + Inches(3.4); pw = CW - Inches(3.4)
for i, (h, b) in enumerate(pts):
    y = Y0 + i * Inches(1.32)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, px, y + Inches(0.05), Inches(0.08), Inches(1.1))
    bar.fill.solid(); bar.fill.fore_color.rgb = BLUE; bar.line.fill.background()
    txt(s, px + Inches(0.2), y, pw - Inches(0.2), Inches(0.4), h, size=16, bold=True)
    txt(s, px + Inches(0.2), y + Inches(0.38), pw - Inches(0.2), Inches(0.9), b, size=13, color=GREY)

# 4. Student achievements
s = frame("Ուսանողների հաջողություններ", 4)
items = [
    ("CaseKey բիզնես խնդիրների լուծման միջազգային մրցույթ", "3-րդ մասնակցություն, 2 թիմ, որից մեկը՝ եզրափակչում։ CaseKey Academy՝ 16 ուսանող։ Ասիստենտ Ա․ Մկրտչյանը ճանաչվել է ամենանվիրված քոուչ"),
    ("Միջազգային շարժունություն", "Erasmus+. 3 ուսանողուհի մեկ կիսամյակ սովորել են Ludwigshafen University of Business and Society համալսարանում (Գերմանիա)"),
    ("ԵՊՀ անվանական կրթաթոշակ", "«Կառավարում» ԿԾ 3-րդ կուրսի 2 ուսանող՝ բարձր առաջադիմության և ակտիվության համար"),
    ("Միջազգային գիտաժողովի մասնակցություն", "Զ․ Ղազարյան՝ զեկույց ՌՀՀ XXII միջազգային ուսանողական գիտաժողովում, պատվոգիր"),
    ("Գիտական հոդվածների հրատարակում", "«Գործարար վարչարարություն (կառավարում)» ԿԾ 3 մագիստրանտի համահեղինակությամբ տպագրվել է գիտական հոդված"),
]
for i, (h, b) in enumerate(items):
    y = Y0 + Inches(0.05) + i * Inches(1.03)
    box_text(box(s, X0, y, Inches(4.3), Inches(0.9), fill=BLUE), [h], size=15)
    txt(s, X0 + Inches(4.5), y, CW - Inches(4.5), Inches(0.9), b, size=14, color=GREY, anchor=MSO_ANCHOR.MIDDLE)

# 5. Third level
s = frame("Կրթության երրորդ աստիճան", 5)
txt(s, X0, Y0, CW, Inches(0.5), "Ը.00.02 «Տնտեսության, նրա ոլորտների տնտեսագիտություն և կառավարում» մասնագիտություն",
    size=16, color=GREY, align=PP_ALIGN.CENTER)
stats = [("4", "առկա ուսուցման ասպիրանտ", "(որից 2-ը՝ օտարերկրյա)"), ("3", "հեռակա ուսուցման ասպիրանտ", ""), ("3", "հայցորդ", "")]
txt(s, X0, Inches(2.2), CW, Inches(0.4), "2025-2026 ուստարում ընդունվել են", size=17, bold=True, align=PP_ALIGN.CENTER)
sw = Inches(3.3)
sx0 = (W - 3 * sw - Inches(0.6)) / 2
for i, (n, l1, l2) in enumerate(stats):
    x = sx0 + i * (sw + Inches(0.3))
    b = box(s, x, Inches(2.7), sw, Inches(1.6), fill=PALE, line=LIGHT)
    txt(s, x, Inches(2.75), sw, Inches(0.8), n, size=40, bold=True, color=BLUE, align=PP_ALIGN.CENTER)
    txt(s, x, Inches(3.5), sw, Inches(0.8), [l1] + ([l2] if l2 else []), size=13, color=GREY, align=PP_ALIGN.CENTER)
txt(s, X0, Inches(4.55), CW, Inches(0.5),
    "Հաշվետու ժամանակահատվածում՝ 7 առկա և 3 հեռակա ուսուցման ասպիրանտ, 6 հայցորդ", size=16, align=PP_ALIGN.CENTER)
b = box(s, X0 + Inches(0.6), Inches(5.15), CW - Inches(1.2), Inches(1.6), fill=NAVY)
box_text(b, ["Պաշտպանվել է 4 թեկնածուական ատենախոսություն",
             "Տ․ Գաբրիելյան, Ք․ Նիկողոսյան, Ա․ Մարտիրոսյան (գիտ․ ղեկ․՝ պրոֆ․ Հ․ Սարգսյան), Ս․ Թևոսյան (գիտ․ ղեկ․՝ պրոֆ․ Ա․ Մարկոսյան)"],
         size=15, bold_first=True, align=PP_ALIGN.CENTER)

# 6. Academic staff
s = frame("Ակադեմիական համակազմի նկարագիր", 6)
txt(s, X0, Y0, CW, Inches(0.5),
    "2025-2026 ուստարում՝ 48 դասախոս. 14 հիմնական, 8 համատեղությամբ և 26 ժամավճարային հիմունքներով",
    size=16, color=GREY, align=PP_ALIGN.CENTER)
cw3 = (CW - Inches(0.4)) / 3
chart(s, X0, Inches(2.2), cw3, Inches(4.7), "Ըստ պաշտոնի",
      ["դասախոս", "ասիստենտ", "դոցենտ", "պրոֆեսոր"], [(PREV, (4, 12, 19, 7)), (CUR, (16, 12, 15, 5))])
chart(s, X0 + cw3 + Inches(0.2), Inches(2.2), cw3, Inches(4.7), "Ըստ աշխատանքային պայմանագրի",
      ["հիմնական", "ժամավճարով", "համատեղությամբ"], [(PREV, (16, 17, 9)), (CUR, (14, 26, 8))])
chart(s, X0 + 2 * (cw3 + Inches(0.2)), Inches(2.2), cw3, Inches(4.7), "Ըստ գիտական աստիճանի",
      ["թեկնածու", "դոկտոր"], [(PREV, (32, 5)), (CUR, (27, 4))])

# 7. Gender and age
s = frame("Պրոֆեսորադասախոսական կազմն ըստ սեռատարիքային խմբերի", 7)
cw2 = (CW - Inches(0.3)) / 2
chart(s, X0, Inches(1.7), cw2, Inches(4.6), "Ըստ տարիքային խմբի",
      ["մինչև 35", "36-63", "64 և ավելի"], [(PREV, (3, 29, 10)), (CUR, (12, 27, 9))])
chart(s, X0 + cw2 + Inches(0.3), Inches(1.7), cw2, Inches(4.6), "Ըստ սեռի",
      ["կին", "տղամարդ"], [(PREV, (21, 21)), (CUR, (27, 21))])
txt(s, X0, Inches(6.4), CW, Inches(0.5), "Մինչև 35 տարեկան դասախոսների թիվն աճել է 3-ից 12-ի",
    size=16, bold=True, color=BLUE, align=PP_ALIGN.CENTER)

# 8. Scientific output
s = frame("Ամբիոնի գիտական գործունեություն", 8)
chart(s, X0, Inches(1.7), Inches(7.6), Inches(5.1), "Հրատարակություններ և դրամաշնորհներ",
      ["հոդվածներ", "Scopus", "մենագրություն", "դասագիրք", "ձեռնարկ", "դրամ․ հայտ", "ստացված դրամ․"],
      [(PREV, (30, 4, 0, 1, 1, 6, 5)), (CUR, (47, 26, 1, 1, 1, 5, 1))])
kx = X0 + Inches(7.9); kw = CW - Inches(7.9)
kpis = [("47", "հոդված (30-ից)"), ("26", "Scopus ամսագրերում (4-ից)"), ("8%", "ՊԴԿ ներգրավվածություն գիտահետազոտական աշխատանքներում"),
        ("3 + 2", "երիտասարդ գիտաշխատող և ուսանող՝ գիտական աշխատանքներում")]
for i, (n, l) in enumerate(kpis):
    y = Inches(1.75) + i * Inches(1.27)
    b = box(s, kx, y, kw, Inches(1.12), fill=PALE, line=LIGHT)
    txt(s, kx + Inches(0.15), y, Inches(1.5), Inches(1.12), n, size=28, bold=True, color=BLUE, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, kx + Inches(1.65), y, kw - Inches(1.75), Inches(1.12), l, size=13, color=GREY, anchor=MSO_ANCHOR.MIDDLE)

# 9. Research & conferences
s = frame("Գիտահետազոտական գործունեություն և միջազգային գիտաժողովներ", 9)
txt(s, X0, Y0, CW, Inches(0.45), "11 մասնակցություն միջազգային գիտաժողովներին և ակադեմիական միջոցառումներին",
    size=16, color=GREY, align=PP_ALIGN.CENTER)
left = [
    ("2025 հոկտ․", "Ս․ Պետերբուրգի Պոլիտեխնիկական համալսարան, 7-րդ գիտաժողով"),
    ("2025 հոկտ․", "ՀՊՏՀ միջազգային գիտաժողով (Armenia–Georgia Spatial Analysis)"),
    ("2025 հոկտ․", "ՄՊՀ, «Գրությունը և ինքնությունը Կովկասում»"),
    ("2025 դեկտ․", "ՌՀՀ XIX միջազգային գիտաժողով (Digitalization and Economic Growth)"),
    ("2026 մարտ", "ՌԴ, 6-րդ միջազգային գիտաժողով մենեջմենթի տեխնոլոգիաների մասին"),
    ("2026 մարտ", "Հռոմ, Consumer Rights in the Age of the Circular Economy"),
]
right = [
    ("2026 ապրիլ", "ՄՊՀ, «Լոմոնոսովյան ընթերցումներ»"),
    ("2026 մայիս", "ԵՊՀ ամենամյա միջազգային գիտաժողով"),
    ("2026 հունիս", "Ֆլորենցիա, AISRe-ի 47-րդ միջազգային գիտաժողով"),
    ("2026 օգոստ․", "Սոֆիա, ERSA-ի 65-րդ միջազգային գիտաժողով"),
]
colw = (CW - Inches(0.4)) / 2
for col, lst in ((0, left), (1, right)):
    for i, (d, t) in enumerate(lst):
        x = X0 + col * (colw + Inches(0.4)); y = Inches(2.15) + i * Inches(0.74)
        box_text(box(s, x, y, Inches(1.7), Inches(0.6), fill=BLUE), [d], size=13, align=PP_ALIGN.CENTER)
        txt(s, x + Inches(1.85), y, colw - Inches(1.85), Inches(0.6), t, size=13, color=GREY, anchor=MSO_ANCHOR.MIDDLE)
xb = X0 + colw + Inches(0.4); yb = Inches(2.15) + 4 * Inches(0.74) + Inches(0.1)
b = box(s, xb, yb, colw, Inches(1.45), fill=NAVY)
box_text(b, ["Փորձի փոխանակում",
             "Էրազմուս+ «Միջազգային ակադեմիական շաբաթ» (Լատվիա) · Բրատիսլավայի տնտեսագիտության և գործարարության համալսարան (Սլովակիա)՝ «Շուկայագիտություն (մարքեթինգ)» ծրագրի լավարկման նպատակով"],
         size=13, bold_first=True)

# 10. Partners
s = frame("Գործընկերների հետ համագործակցություն", 10)
txt(s, X0, Y0, CW, Inches(0.5), "Բուհ-կազմակերպություն համագործակցության առանցքային ուղղություններ", size=17, color=GREY, align=PP_ALIGN.CENTER)
cards = [
    ("Վարպետության դասեր", "Պետական և մասնավոր հատվածի ղեկավարների, ստորաբաժանումների ղեկավարների և բիզնեսի հիմնադիրների մասնակցությամբ՝ ավարտական կուրսի և մագիստրատուրայի ուսանողների համար"),
    ("Արտալսարանային դասեր", "Այցեր կազմակերպություններ, ծանոթություն գործունեությանը և քննարկումներ ոլորտային մասնագետների հետ"),
    ("Նոր գործընկերներ", "Պայմանագրեր կնքելու համաձայնություններ՝ «Big Projects», «Braind», «Anna Salome», «ՄեդիաՍթրիմ» ընկերությունների հետ"),
]
for i, (h, b) in enumerate(cards):
    x = X0 + i * (cw + Inches(0.3))
    box_text(box(s, x, Inches(2.4), cw, Inches(0.9), fill=BLUE), [h], size=18, align=PP_ALIGN.CENTER)
    bb = box(s, x, Inches(3.4), cw, Inches(3.1), fill=PALE, line=LIGHT)
    box_text(bb, [b], size=15, color=GREY, anchor=MSO_ANCHOR.TOP)

# 11. Infrastructure
s = frame("Ենթակառուցվածքներ և պայմաններ", 11)
b = box(s, Inches(1.5), Inches(2.6), W - Inches(3), Inches(2.4), fill=PALE, line=LIGHT)
box_text(b, ["Ամբիոնում առկա են տեխնիկական և գույքային պայմանների բարելավման որոշակի խնդիրներ, որոնց լուծումն առավել նպաստավոր պայմաններ կստեղծի պրոֆեսորադասախոսական կազմի աշխատանքի համար"],
         size=20, color=NAVY, align=PP_ALIGN.CENTER)

# 12. Next steps
s = frame("Հետագա անելիքներ", 12)
steps = [
    "«Կառավարում», «Գործարար վարչարարություն (կառավարում)» և «Շուկայագիտություն (մարքեթինգ)» ծրագրերի միջազգային հավատարմագրման բարեհաջող ավարտ",
    "2027/2028 ուստարում «Կանաչ տնտեսություն և կառավարում» մագիստրոսական ծրագրի ընդունելության կազմակերպում և համալրում",
    "«Մենեջմենթ», «Կանաչ տնտեսության կառավարման հիմնախնդիրները» ուսումնական ձեռնարկների տպագրություն",
    "Միջազգային ինդեքսավորում ունեցող շտեմարաններում հոդվածների տպագրության և միջազգային գիտաժողովներին մասնակցության խրախուսում",
    "«Շուկայագիտություն (մարքեթինգ)» կրկնակի դիպլոմով ծրագրում ուսանողների ներգրավվածության ապահովում",
]
for i, t in enumerate(steps):
    y = Y0 + Inches(0.05) + i * Inches(1.03)
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, X0 + Inches(0.3), y + Inches(0.1), Inches(0.7), Inches(0.7))
    c.fill.solid(); c.fill.fore_color.rgb = NAVY; c.line.fill.background()
    box_text(c, [str(i + 1)], size=18, align=PP_ALIGN.CENTER)
    c.text_frame.margin_left = c.text_frame.margin_right = 0
    box_text(box(s, X0 + Inches(1.2), y, CW - Inches(1.2), Inches(0.9), fill=PALE, line=LIGHT), [t], size=15, color=NAVY)

prs.core_properties.title = "Կառավարման և գործարարության ամբիոնի հաշվետվություն 2025/2026"
prs.core_properties.author = "Կառավարման և գործարարության ամբիոն"
prs.save("Hashvetvutyun_Karavarman_ev_gortsararutyan_ambion_2025-2026.pptx")
print("saved", len(prs.slides._sldIdLst))
