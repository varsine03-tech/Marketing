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
PALE = RGBColor(0xFF, 0xFF, 0xFF)
BG = RGBColor(0xF2, 0xF3, 0xF5)
GREY = RGBColor(0x59, 0x59, 0x59)
OLDC = RGBColor(0xA9, 0xC1, 0xE0)
FONT = "Sylfaen"
LG = "lg/"
YSU = LG + "ysu_logo_final.png"
FAC = LG + "faculty_logo_clean.png"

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
    s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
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
    dl.font.size = Pt(14); dl.font.bold = True; dl.font.name = FONT; dl.show_value = True
    dl.position = XL_LABEL_POSITION.OUTSIDE_END
    for i, s in enumerate(plot.series):
        s.format.fill.solid(); s.format.fill.fore_color.rgb = colors[i % len(colors)]
        sdl = s.data_labels
        sdl.show_value = True; sdl.position = XL_LABEL_POSITION.OUTSIDE_END
        sdl.font.size = Pt(14); sdl.font.bold = True; sdl.font.name = FONT
        sdl.font.color.rgb = NAVY
    return ch


Y0 = Inches(1.6)
CW = W - Inches(0.7)
X0 = Inches(0.35)
PREV, CUR = "2024-2025 ուստարի", "2025-2026 ուստարի"


def label_rows(s, items, top, row_h, gap, label_w=Inches(4.3), size=14):
    for i, (h, b) in enumerate(items):
        y = top + i * (row_h + gap)
        box_text(box(s, X0, y, label_w, row_h, fill=BLUE), [h], size=size)
        if b:
            txt(s, X0 + label_w + Inches(0.2), y, CW - label_w - Inches(0.2), row_h, b, size=13, color=GREY, anchor=MSO_ANCHOR.MIDDLE)


# 1. Title (original wording, year updated)
s = prs.slides.add_slide(BLANK)
s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
s.shapes.add_picture(YSU, Inches(0.6), Inches(0.5), height=Inches(1.6))
s.shapes.add_picture(FAC, W - Inches(2.2), Inches(0.5), height=Inches(1.6))
txt(s, Inches(2.4), Inches(0.75), W - Inches(4.8), Inches(1.2), "ԵՊՀ Տնտեսագիտության և կառավարման ֆակուլտետ",
    size=24, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2.4), Inches(2.45), W - Inches(4.8), Emu(int(Pt(2.25))))
ln.fill.solid(); ln.fill.fore_color.rgb = BLUE; ln.line.fill.background()
txt(s, Inches(1), Inches(2.8), W - Inches(2), Inches(3.8),
    ["Հաշվետվություն", "2025/2026 ուստարվա", "«Կառավարման և գործարարության»", "ամբիոնի վարիչի"],
    size=36, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# 2. Orientation — the original three items + details from the report
s = frame("Դիմորդների մասնագիտական կողմնորոշում", 2)
txt(s, X0, Y0, CW, Inches(0.5), "Աշխատանքներն իրականացվել են 3 ուղղությամբ", size=18, color=GREY, align=PP_ALIGN.CENTER)
cards = [
    ("1", "Դիմորդների այցելություններ ԵՊՀ տնտեսագիտության և կառավարման ֆակուլտետ",
     ["Հանդիպումներին մասնակցել են ամբիոնի վարիչ Ա․ Հակոբջանյանը, գրասենյակի ղեկավար–դեկանի տեղակալ Վ․ Ալեքսանյանը, ԿԾ ղեկավար Ն․ Խաչատրյանը և ասիստենտ Ա․ Մկրտչյանը"]),
    ("2", "Պրոֆեսորադասախոսական անձնակազմի այցելություններ դպրոցներ",
     ["Երևանի թիվ 2 ավագ դպրոց", "«Կառավարում» ԿԾ ղեկավար, դոցենտ Ն․ Խաչատրյան"]),
    ("3", "«ԵՊՀ Տնտեսագիտական դպրոց» ծրագիր",
     ["Դոցենտներ՝ Ն․ Խաչատրյան, Հ․ Երիցյան, Կ․ Ասրյան", "Ասիստենտներ՝ Ա․ Մկրտչյան, Հ․ Այվազյան, Ն․ Սահակյան", "Ասպիրանտներ՝ Ս․ Սարգսյան, Ա․ Գևորգյան, Գ․ Մինասյան", "Մագիստրանտ՝ Լ․ Խաչատրյան"]),
]
cw = (CW - Inches(0.6)) / 3
for i, (num, head, body) in enumerate(cards):
    x = X0 + i * (cw + Inches(0.3))
    box(s, x, Inches(2.3), cw, Inches(4.4), fill=PALE, line=LIGHT)
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.3), Inches(2.5), Inches(0.8), Inches(0.8))
    c.fill.solid(); c.fill.fore_color.rgb = BLUE; c.line.fill.background()
    box_text(c, [num], size=22, align=PP_ALIGN.CENTER)
    c.text_frame.margin_left = c.text_frame.margin_right = 0
    txt(s, x + Inches(0.3), Inches(3.45), cw - Inches(0.6), Inches(1.6), head, size=15, bold=True)
    by = Inches(4.4)
    txt(s, x + Inches(0.3), by, cw - Inches(0.6), Inches(6.65) - by, body, size=13, color=GREY)

# 3. Programs — same tree + the report's facts
s = frame("Կրթական ծրագրեր", 3)
box_text(box(s, X0, Y0, Inches(3.0), Inches(0.55), fill=NAVY), ["Բակալավրիատ"], size=16, align=PP_ALIGN.CENTER)
box_text(box(s, X0, Y0 + Inches(0.65), Inches(3.0), Inches(0.75), fill=BLUE), ["«Կառավարում»"], size=15, align=PP_ALIGN.CENTER)
box_text(box(s, X0, Y0 + Inches(1.6), Inches(3.0), Inches(0.55), fill=NAVY), ["Մագիստրատուրա"], size=16, align=PP_ALIGN.CENTER)
for i, name in enumerate(["«Գործարար վարչարարություն (կառավարում)»", "«Շուկայագիտություն (մարքեթինգ)»", "«Կանաչ տնտեսություն և կառավարում»"]):
    box_text(box(s, X0, Y0 + Inches(2.25) + i * Inches(0.95), Inches(3.0), Inches(0.85), fill=BLUE), [name], size=14, align=PP_ALIGN.CENTER)
pts = [
    ("Միջազգային հավատարմագրում", "«Կառավարում», «Գործարար վարչարարություն (կառավարում)» և «Շուկայագիտություն (մարքեթինգ)» ծրագրերը միջազգային հավատարմագրման փուլում են. վերանայվել են նկարագրիչները, դասընթացների բովանդակությունը և վերջնարդյունքները"),
    ("Դասընթացների փոփոխություն", "«Բանակցությունների վարում» → «Գործարար հաղորդակցություն», «Կազմակերպությունների գործունեության կոնտրոլինգ» → «Կազմակերպության արդյունավետության կառավարում»"),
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

# 4. Student achievements — original lines without the first one + report facts
s = frame("Ուսանողների հաջողություններ", 4)
items = [
    ("Միջազգային շարժունության ծրագրեր", "Erasmus+. 3 ուսանողուհի մեկ կիսամյակ սովորել են Ludwigshafen University of Business and Society համալսարանում (Գերմանիա)"),
    ("CaseKey բիզնես ակադեմիա և բիզնես խնդիրների լուծման մրցույթ", "6 ամիս ուսուցում ակադեմիայում, 3-րդ մասնակցություն մրցույթին, 2 թիմ, 16 ուսանող, թիմերից մեկը՝ եզրափակչում։ Ա․ Մկրտչյան՝ ամենանվիրված քոուչ"),
    ("Գիտական հոդվածների հրատարակում", "«Գործարար վարչարարություն (կառավարում)» ԿԾ 3 մագիստրանտի համահեղինակությամբ տպագրվել է գիտական հոդված"),
    ("Միջազգային գիտաժողովների մասնակցություն", "Զ․ Ղազարյան՝ զեկույց ՌՀՀ XXII միջազգային ուսանողական գիտաժողովում, պատվոգիր"),
    ("Սերտիֆիկացված դասընթացների մասնակցություն", ""),
    ("ԵՊՀ անվանական կրթաթոշակ", "«Կառավարում» ԿԾ 3-րդ կուրսի 2 ուսանող՝ բարձր առաջադիմության և ակտիվության համար"),
]
label_rows(s, items, Y0 - Inches(0.05), Inches(0.8), Inches(0.12))

# 5. Third level of education (report section 4)
s = frame("Կրթության երրորդ աստիճան", 5)
txt(s, X0, Y0, CW, Inches(0.5), "Ը.00.02 «Տնտեսության, նրա ոլորտների տնտեսագիտություն և կառավարում» մասնագիտություն",
    size=16, color=GREY, align=PP_ALIGN.CENTER)
txt(s, X0, Inches(2.2), CW, Inches(0.4), "2025-2026 ուստարում ընդունվել են", size=17, bold=True, align=PP_ALIGN.CENTER)
sw = Inches(3.3)
sx0 = (W - 3 * sw - Inches(0.6)) / 2
for i, (n, l1, l2) in enumerate([("4", "առկա ուսուցման ասպիրանտ", "(որից 2-ը՝ օտարերկրյա)"), ("3", "հեռակա ուսուցման ասպիրանտ", ""), ("3", "հայցորդ", "")]):
    x = sx0 + i * (sw + Inches(0.3))
    box(s, x, Inches(2.7), sw, Inches(1.6), fill=PALE, line=LIGHT)
    txt(s, x, Inches(2.75), sw, Inches(0.8), n, size=40, bold=True, color=BLUE, align=PP_ALIGN.CENTER)
    txt(s, x, Inches(3.5), sw, Inches(0.8), [l1] + ([l2] if l2 else []), size=13, color=GREY, align=PP_ALIGN.CENTER)
txt(s, X0, Inches(4.55), CW, Inches(0.5),
    "Հաշվետու ժամանակահատվածում՝ 7 առկա և 3 հեռակա ուսուցման ասպիրանտ, 6 հայցորդ", size=16, align=PP_ALIGN.CENTER)
b = box(s, X0 + Inches(0.6), Inches(5.15), CW - Inches(1.2), Inches(1.6), fill=NAVY)
box_text(b, ["Պաշտպանվել է 4 թեկնածուական ատենախոսություն",
             "Տ․ Գաբրիելյան, Ք․ Նիկողոսյան, Ա․ Մարտիրոսյան (գիտ․ ղեկ․՝ պրոֆ․ Հ․ Սարգսյան), Ս․ Թևոսյան (գիտ․ ղեկ․՝ պրոֆ․ Ա․ Մարկոսյան)"],
         size=15, bold_first=True, align=PP_ALIGN.CENTER)

# 5. Academic staff — renewed charts
s = frame("Կառավարման և գործարարության ամբիոնի ակադեմիական համակազմի նկարագիր", 6)
txt(s, X0, Y0, CW, Inches(0.5),
    "2025-2026 ուստարում՝ 14 հիմնական, 8 համատեղությամբ և 26 ժամավճարային հիմունքներով դասախոս",
    size=16, color=GREY, align=PP_ALIGN.CENTER)
cw3 = (CW - Inches(0.4)) / 3
chart(s, X0, Inches(2.2), cw3, Inches(4.7), "Ըստ պաշտոնի",
      ["դասախոս", "ասիստենտ", "դոցենտ", "պրոֆեսոր"], [(PREV, (4, 12, 19, 7)), (CUR, (16, 12, 15, 5))])
chart(s, X0 + cw3 + Inches(0.2), Inches(2.2), cw3, Inches(4.7), "Ըստ աշխատանքային պայմանագրի տեսակի",
      ["հիմնական", "ժամավճարով", "համատեղությամբ"], [(PREV, (16, 17, 9)), (CUR, (14, 26, 8))])
chart(s, X0 + 2 * (cw3 + Inches(0.2)), Inches(2.2), cw3, Inches(4.7), "Ըստ գիտական աստիճանի",
      ["թեկնածու", "դոկտոր"], [(PREV, (32, 5)), (CUR, (27, 4))])

# 6. Gender and age
s = frame("Պրոֆեսորադասախոսական կազմն ըստ սեռատարիքային խմբերի", 7)
cw2 = (CW - Inches(0.3)) / 2
chart(s, X0, Inches(1.7), cw2, Inches(4.6), "Ըստ տարիքային խմբի",
      ["մինչև 35 տարեկան", "36-63 տարեկան", "64 և ավել տարեկան"], [(PREV, (3, 29, 10)), (CUR, (12, 27, 9))])
chart(s, X0 + cw2 + Inches(0.3), Inches(1.7), cw2, Inches(4.6), "Ըստ սեռի",
      ["իգական", "արական"], [(PREV, (21, 21)), (CUR, (27, 21))])
txt(s, X0, Inches(6.4), CW, Inches(0.5), "Տղամարդ՝ 21, կին՝ 27 · մինչև 35 տարեկան՝ 12, 36-63 տարեկան՝ 27, 64-ից բարձր՝ 9",
    size=15, bold=True, color=BLUE, align=PP_ALIGN.CENTER)

# 7. Scientific activity
s = frame("Կառավարման և գործարարության ամբիոնի գիտական գործունեություն", 8)
chart(s, X0, Inches(1.7), Inches(7.6), Inches(5.1), "Պրոֆեսորադասախոսական կազմի հրատարակությունների քանակ",
      ["հոդվածներ", "ազդեցության գործակցով", "մենագրություն", "դասագիրք", "ձեռնարկ", "դրամ․ հայտեր", "ստացված դրամ․"],
      [(PREV, (30, 4, 0, 1, 1, 6, 5)), (CUR, (47, 26, 1, 1, 1, 5, 1))])
kx = X0 + Inches(7.9); kw = CW - Inches(7.9)
kpis = [("47", "հոդված, որից 26-ը՝ ազդեցության գործակցով ամսագրերում (Scopus)"),
        ("1 + 1 + 1", "մենագրություն, դասագիրք, ուսումնական ձեռնարկ"),
        ("5 → 1", "ներկայացված դրամաշնորհային հայտ → հաղթող"),
        ("8%", "ՊԴԿ ներգրավվածություն գիտահետազոտական աշխատանքներում, 3 երիտասարդ գիտաշխատող, 2 ուսանող")]
for i, (n, l) in enumerate(kpis):
    y = Inches(1.75) + i * Inches(1.27)
    box(s, kx, y, kw, Inches(1.12), fill=PALE, line=LIGHT)
    txt(s, kx + Inches(0.15), y, Inches(1.7), Inches(1.12), n, size=24, bold=True, color=BLUE, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, kx + Inches(1.85), y, kw - Inches(1.95), Inches(1.12), l, size=12, color=GREY, anchor=MSO_ANCHOR.MIDDLE)

# 8. Research — the original two directions, filled from the report
s = frame("Գիտահետազոտական գործունեություն և մասնակցություն ֆինանսավորվող նախագծերին", 9)
colw = (CW - Inches(0.4)) / 2
box_text(box(s, X0, Y0, colw, Inches(0.6), fill=NAVY), ["Միջազգային գիտաժողովներ"], size=17, align=PP_ALIGN.CENTER)
box_text(box(s, X0 + colw + Inches(0.4), Y0, colw, Inches(0.6), fill=NAVY),
         ["Պրոֆեսորադասախոսական կազմի փորձի փոխանակում և վերապատրաստումներ"], size=15, align=PP_ALIGN.CENTER)
confs = [
    ("2025 հոկտ․", "Ս․ Պետերբուրգի Պոլիտեխնիկական համալսարան, 7-րդ գիտաժողով"),
    ("2025 հոկտ․", "ՀՊՏՀ միջազգային գիտաժողով"),
    ("2025 հոկտ․", "ՄՊՀ, «Գրությունը և ինքնությունը Կովկասում»"),
    ("2025 դեկտ․", "ՌՀՀ XIX միջազգային գիտաժողով"),
    ("2026 մարտ", "ՌԴ, 6-րդ միջազգային գիտաժողով · Հռոմ, Consumer Rights"),
    ("2026 ապր․–մայ․", "ՄՊՀ «Լոմոնոսովյան ընթերցումներ» · ԵՊՀ ամենամյա գիտաժողով"),
    ("2026 հուն․–օգ․", "Ֆլորենցիա, AISRe-ի 47-րդ · Սոֆիա, ERSA-ի 65-րդ գիտաժողով"),
]
for i, (d, t) in enumerate(confs):
    y = Y0 + Inches(0.75) + i * Inches(0.66)
    box_text(box(s, X0, y, Inches(1.9), Inches(0.56), fill=BLUE), [d], size=12, align=PP_ALIGN.CENTER)
    txt(s, X0 + Inches(2.0), y, colw - Inches(2.0), Inches(0.56), t, size=12, color=GREY, anchor=MSO_ANCHOR.MIDDLE)
ex = [
    ("Էրազմուս+ «Միջազգային ակադեմիական շաբաթ»", "Լատվիա, 2026 թ․ ապրիլ"),
    ("Բրատիսլավայի տնտեսագիտության և գործարարության համալսարան", "Սլովակիա, 2026 թ․ մայիս՝ «Շուկայագիտություն (մարքեթինգ)» ծրագրի լավարկման նպատակով"),
]
xr = X0 + colw + Inches(0.4)
for i, (h, b) in enumerate(ex):
    y = Y0 + Inches(0.75) + i * Inches(1.55)
    bb = box(s, xr, y, colw, Inches(1.4), fill=PALE, line=LIGHT)
    box_text(bb, [h, b], size=13, color=NAVY, bold_first=True)
box_text(box(s, xr, Y0 + Inches(0.75) + 2 * Inches(1.55), colw, Inches(1.35), fill=BLUE),
         ["11 մասնակցություն միջազգային գիտաժողովներին և ակադեմիական միջոցառումներին"], size=16, align=PP_ALIGN.CENTER)

# 9. Partners — the original four lines + new partners from the report
s = frame("Գործընկերների հետ համագործակցություն", 10)
items = [
    ("Վարպետության դասերի կազմակերպում", "Պետական և մասնավոր հատվածի ղեկավարների, ստորաբաժանումների ղեկավարների և բիզնեսի հիմնադիրների մասնակցությամբ՝ ավարտական կուրսի և մագիստրատուրայի ուսանողների համար"),
    ("Արտալսարանային դասերի կազմակերպում", "Այցեր կազմակերպություններ, ծանոթություն գործունեությանը և հանդիպում-քննարկումներ ոլորտային մասնագետների հետ"),
    ("Առցանց դասախոսությունների կազմակերպում", ""),
    ("«Kotler Impact»-ի ներկայացուցիչ AWE Consulting ընկերության հետ համագործակցություն", ""),
    ("Նոր գործընկերներ", "Պայմանագրեր կնքելու համաձայնություններ՝ «Big Projects», «Braind», «Anna Salome», «ՄեդիաՍթրիմ» ընկերությունների հետ"),
]
label_rows(s, items, Y0 + Inches(0.1), Inches(0.85), Inches(0.15), size=14)

# 11. Infrastructure (report section 8)
s = frame("Ենթակառուցվածքներ և պայմաններ", 11)
b = box(s, Inches(1.5), Inches(2.6), W - Inches(3), Inches(2.4), fill=PALE, line=LIGHT)
box_text(b, ["Ամբիոնում առկա են տեխնիկական և գույքային պայմանների բարելավման որոշակի խնդիրներ, որոնց առկայությունն առավել նպաստավոր պայմաններ կստեղծի պրոֆեսորադասախոսական կազմի աշխատանքի համար"],
         size=20, color=NAVY, align=PP_ALIGN.CENTER)

# 10. Next steps — from the report
s = frame("Հետագա անելիքներ", 12)
steps = [
    "«Կառավարում» բակալավրի, «Գործարար վարչարարություն (կառավարում)» և «Շուկայագիտություն (մարքեթինգ)» մագիստրոսի կրթական ծրագրերի միջազգային հավատարմագրման գործընթացի բարեհաջող ավարտ",
    "2027/2028 ուսումնական տարում «Կանաչ տնտեսություն և կառավարում» մագիստրոսի կրթական ծրագրի ընդունելության կազմակերպում և համալրում",
    "«Մենեջմենթ», «Կանաչ տնտեսության կառավարման հիմնախնդիրները» ուսումնամեթոդական/ուսումնական ձեռնարկների տպագրություն",
    "Միջազգային ինդեքսավորում ունեցող գիտատեղեկատվական շտեմարաններում գիտական հոդվածների տպագրության, միջազգային գիտաժողովներին մասնակցության խրախուսում",
    "«Շուկայագիտություն (մարքեթինգ)» մագիստրոսի կրկնակի դիպլոմով կրթական ծրագրում ուսանողների ներգրավվածության ապահովում",
]
for i, t in enumerate(steps):
    y = Y0 + Inches(0.05) + i * Inches(1.03)
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, X0 + Inches(0.3), y + Inches(0.1), Inches(0.7), Inches(0.7))
    c.fill.solid(); c.fill.fore_color.rgb = NAVY; c.line.fill.background()
    box_text(c, [str(i + 1)], size=18, align=PP_ALIGN.CENTER)
    c.text_frame.margin_left = c.text_frame.margin_right = 0
    box_text(box(s, X0 + Inches(1.2), y, CW - Inches(1.2), Inches(0.9), fill=PALE, line=LIGHT), [t], size=14, color=NAVY)

prs.core_properties.title = "Կառավարման և գործարարության ամբիոնի հաշվետվություն 2025/2026"
prs.core_properties.author = "Կառավարման և գործարարության ամբիոն"
OUT = "Hashvetvutyun_Karavarman_ev_gortsararutyan_ambion_2025-2026.pptx"
prs.save(OUT)
print("saved", len(prs.slides._sldIdLst))
