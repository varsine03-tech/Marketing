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


import re as _re
def nb(t):
    return _re.sub(r'(?<![Ա-Ֆա-ֆ])([Ա-Ֆ])[․.] ', lambda m: m.group(1) + '․\u00a0', t)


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
        r.text = nb(line)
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
        r.text = nb(line)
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
        "ԵՊՀ տնտեսագիտության և կառավարման ֆակուլտետ, Կառավարման և գործարարության ամբիոն · 2025/2026",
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



def bars(s, x, y, w, h, title, cats, prev, cur, label_size=11, legend=True):
    """Bar chart drawn with ordinary shapes: shows in every viewer (phone, PDF, Google Slides)."""
    txt(s, x, y, w, Inches(0.45), title, size=14, bold=True, align=PP_ALIGN.CENTER)
    # year legend on top, large and clear
    ly = y + Inches(0.45)
    items = ((PREV, OLDC), (CUR, NAVY))
    iw = min(w / 2, Inches(2.6))
    lx0 = x + (w - 2 * iw) / 2
    for k, (name, col) in enumerate(items if legend else ()):
        lx = int(lx0 + k * iw)
        sq = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, lx, ly + Inches(0.07), Inches(0.26), Inches(0.26))
        sq.fill.solid(); sq.fill.fore_color.rgb = col; sq.line.fill.background()
        txt(s, lx + Inches(0.3), ly, int(iw) - Inches(0.3), Inches(0.4), name, size=14, bold=True, color=NAVY)
    top = y + (Inches(1.35) if legend else Inches(0.9))
    base = y + h - Inches(0.6)
    area = base - top
    mx = max(list(prev) + list(cur)) or 1
    gw = w / len(cats)
    bw = min(Inches(0.55), gw * 0.32)
    for i, c in enumerate(cats):
        gx = x + gw * i + gw / 2
        for k, (v, col) in enumerate(((prev[i], OLDC), (cur[i], NAVY))):
            bx = gx - bw - Inches(0.03) if k == 0 else gx + Inches(0.03)
            bh = int(area * v / mx)
            if bh > 0:
                r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, int(bx), base - bh, int(bw), bh)
                r.fill.solid(); r.fill.fore_color.rgb = col; r.line.fill.background(); r.shadow.inherit = False
            txt(s, int(bx) - Inches(0.15), base - bh - Inches(0.36), int(bw) + Inches(0.3), Inches(0.32), str(v),
                size=13, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
        txt(s, int(gx - gw / 2), base + Inches(0.05), int(gw), Inches(0.55), c, size=label_size, color=GREY, align=PP_ALIGN.CENTER)
    ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, base, w, Emu(int(Pt(1))))
    ln.fill.solid(); ln.fill.fore_color.rgb = RGBColor(0xBF, 0xBF, 0xBF); ln.line.fill.background()


def legend_row(s, y):
    iw = Inches(3.2); lx0 = (W - 2 * iw) / 2
    for k, (name, col) in enumerate(((PREV, OLDC), (CUR, NAVY))):
        lx = int(lx0 + k * iw)
        sq = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, lx, y + Inches(0.06), Inches(0.3), Inches(0.3))
        sq.fill.solid(); sq.fill.fore_color.rgb = col; sq.line.fill.background()
        txt(s, lx + Inches(0.38), y, iw - Inches(0.4), Inches(0.45), name, size=16, bold=True, color=NAVY)


# 2. Orientation
s = frame("Դիմորդների մասնագիտական կողմնորոշում", 2)
txt(s, X0, Y0, CW, Inches(0.5), "Աշխատանքներն իրականացվել են 3 ուղղությամբ", size=18, color=GREY, align=PP_ALIGN.CENTER)
cards = [
    ("1", "Դիմորդների այցելություններ ԵՊՀ տնտեսագիտության և կառավարման ֆակուլտետ",
     ["Ամբիոնի վարիչ Ա․ Հակոբջանյանը, գրասենյակի ղեկավար – դեկանի տեղակալ Վ․ Ալեքսանյանը, «Կառավարում» կրթական ծրագրի ղեկավար Ն․ Խաչատրյանը և ասիստենտ Ա․ Մկրտչյանը"]),
    ("2", "Պրոֆեսորադասախոսական անձնակազմի այցելություններ դպրոցներ",
     ["Երևանի թիվ 2 ավագ դպրոց", "«Կառավարում» կրթական ծրագրի ղեկավար, դոցենտ Ն․ Խաչատրյան"]),
    ("3", "«ԵՊՀ Տնտեսագիտական դպրոց» ծրագիր",
     ["Դոցենտներ՝ Ն․ Խաչատրյան, Հ․ Երիցյան, Կ․ Ասրյան", "Ասիստենտներ՝ Ա․ Մկրտչյան, Հ․ Այվազյան, Ն․ Սահակյան",
      "Ասպիրանտներ՝ Ս․ Սարգսյան, Ա․ Գևորգյան, Գ․ Մինասյան", "Մագիստրանտ՝ Լ․ Խաչատրյան"]),
]
cw = (CW - Inches(0.6)) / 3
for i, (num, head, body) in enumerate(cards):
    x = X0 + i * (cw + Inches(0.3))
    box(s, x, Inches(2.3), cw, Inches(4.4), fill=PALE, line=LIGHT)
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.3), Inches(2.5), Inches(0.8), Inches(0.8))
    c.fill.solid(); c.fill.fore_color.rgb = BLUE; c.line.fill.background()
    box_text(c, [num], size=22, align=PP_ALIGN.CENTER)
    c.text_frame.margin_left = c.text_frame.margin_right = 0
    txt(s, x + Inches(0.25), Inches(3.4), cw - Inches(0.5), Inches(1.75), head, size=16, bold=True)
    txt(s, x + Inches(0.25), Inches(5.2), cw - Inches(0.5), Inches(1.45), body, size=11, color=GREY)

# 3. Programs — bachelor and master clearly separated
s = frame("Կրթական ծրագրեր", 3)
box_text(box(s, X0, Y0, CW, Inches(0.7), fill=PALE, line=LIGHT),
         ["Միջազգային հավատարմագրում. «Կառավարում», «Գործարար վարչարարություն (կառավարում)» և «Շուկայագիտություն (մարքեթինգ)» ծրագրերը միջազգային հավատարմագրման փուլում են"],
         size=14, color=NAVY, align=PP_ALIGN.CENTER)
LW = Inches(3.0); PW = Inches(3.9); NX = X0 + LW + Inches(0.2) + PW + Inches(0.2); NW = CW - (LW + PW + Inches(0.4))
yb = Y0 + Inches(0.95)
box_text(box(s, X0, yb, LW, Inches(0.8), fill=NAVY), ["Բակալավրիատ"], size=17, align=PP_ALIGN.CENTER)
box_text(box(s, X0 + LW + Inches(0.2), yb, PW, Inches(0.8), fill=BLUE), ["«Կառավարում»"], size=15, align=PP_ALIGN.CENTER)
sep = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, X0, yb + Inches(1.0), CW, Emu(int(Pt(1.5))))
sep.fill.solid(); sep.fill.fore_color.rgb = LIGHT; sep.line.fill.background()
ym = yb + Inches(1.2)
mast = [
    ("«Գործարար վարչարարություն (կառավարում)»", "Դասընթացների փոփոխություն. «Բանակցությունների վարում» → «Գործարար հաղորդակցություն», «Կազմակերպությունների գործունեության կոնտրոլինգ» → «Կազմակերպության արդյունավետության կառավարում»"),
    ("«Շուկայագիտություն (մարքեթինգ)»", "Ծրագրի լրացուցիչ ֆինանսավորման հայտը հաստատվել է"),
    ("«Կանաչ տնտեսություն և կառավարում»", "2026-2027 ուստարում հայտարարվել է ընդունելություն"),
]
rh = Inches(0.9); rg = Inches(0.12)
mb = box(s, X0, ym, LW, rh * 3 + rg * 2, fill=NAVY)
box_text(mb, ["Մագիստրատուրա"], size=17, align=PP_ALIGN.CENTER)
for i, (p, n) in enumerate(mast):
    y = ym + i * (rh + rg)
    box_text(box(s, X0 + LW + Inches(0.2), y, PW, rh, fill=BLUE), [p], size=14, align=PP_ALIGN.CENTER)
    txt(s, NX, y, NW, rh, n, size=13, color=GREY, anchor=MSO_ANCHOR.MIDDLE)

# 4. Student achievements
s = frame("Ուսանողների հաջողություններ", 4)
items = [
    ("Միջազգային շարժունության ծրագրեր", "Միջազգային շարժունության ծրագրի շրջանակում 3 ուսանող մեկ կիսամյակ սովորել են Ludwigshafen University of Business and Society համալսարանում (Գերմանիա)"),
    ("CaseKey բիզնես ակադեմիա և բիզնես խնդիրների լուծման մրցույթ", "Մասնակցել են 2 թիմ, որոնցից մեկի քոուչը եղել է Կառավարման և գործարարության ամբիոնի ասիստենտ Ա․ Մկրտչյանը, թիմը հաղթող է ճանաչվել և անցել եզրափակիչ։ Թիմերի 16 մասնակիցներից 8-ը «Կառավարում» կրթական ծրագրի ուսանողներ են"),
    ("Գիտական հոդվածների հրատարակում", "«Գործարար վարչարարություն (կառավարում)» կրթական ծրագրի 2 մագիստրանտի և կրթական ծրագրի ղեկավարի համահեղինակությամբ տպագրվել է գիտական հոդված"),
    ("Միջազգային գիտաժողովների մասնակցություն", "Զ․ Ղազարյան՝ զեկույց ՌՀՀ XXII միջազգային ուսանողական գիտաժողովում, պատվոգիր"),
    ("ԵՊՀ անվանական կրթաթոշակ", "«Կառավարում» կրթական ծրագրի 3-րդ կուրսի 2 ուսանող՝ Բենիկ Բալայանը և Անի Հովհաննիսյանը, ստացել են անվանական կրթաթոշակ բարձր առաջադիմության և ակտիվության համար"),
]
label_rows(s, items, Y0 + Inches(0.1), Inches(0.9), Inches(0.15))

# 5. Third level of education (without the defences box)
s = frame("Կրթության երրորդ աստիճան", 5)
txt(s, X0, Y0, CW, Inches(0.5), "Ը.00.02 «Տնտեսության, նրա ոլորտների տնտեսագիտություն և կառավարում» մասնագիտություն",
    size=16, color=GREY, align=PP_ALIGN.CENTER)
txt(s, X0, Inches(2.5), CW, Inches(0.4), "2025-2026 ուստարում ընդունվել են", size=18, bold=True, align=PP_ALIGN.CENTER)
sw = Inches(3.3)
sx0 = (W - 3 * sw - Inches(0.6)) / 2
for i, (n, l1, l2) in enumerate([("4", "առկա ուսուցման ասպիրանտ", "(որից 2-ը՝ օտարերկրյա)"), ("3", "հեռակա ուսուցման ասպիրանտ", ""), ("3", "հայցորդ", "")]):
    x = sx0 + i * (sw + Inches(0.3))
    box(s, x, Inches(3.05), sw, Inches(1.8), fill=PALE, line=LIGHT)
    txt(s, x, Inches(3.1), sw, Inches(0.9), n, size=44, bold=True, color=BLUE, align=PP_ALIGN.CENTER)
    txt(s, x, Inches(3.95), sw, Inches(0.8), [l1] + ([l2] if l2 else []), size=14, color=GREY, align=PP_ALIGN.CENTER)
txt(s, X0, Inches(5.3), CW, Inches(0.5),
    "Հաշվետու ժամանակահատվածում՝ 7 առկա և 3 հեռակա ուսուցման ասպիրանտ, 6 հայցորդ", size=17, align=PP_ALIGN.CENTER)

# 6. Academic staff — comparison charts (shapes)
s = frame("Կառավարման և գործարարության ամբիոնի ակադեմիական համակազմի նկարագիր", 6)
txt(s, X0, Y0, CW, Inches(0.5),
    "2025-2026 ուստարում՝ 14 հիմնական, 8 համատեղությամբ և 26 ժամավճարային հիմունքներով դասախոս",
    size=16, color=GREY, align=PP_ALIGN.CENTER)
cw3 = (CW - Inches(0.4)) / 3
legend_row(s, Inches(2.1))
bars(s, X0, Inches(2.65), cw3, Inches(4.25), "Ըստ պաշտոնի", ["դասախոս", "ասիստենտ", "դոցենտ", "պրոֆեսոր"], (4, 12, 19, 7), (16, 12, 15, 5), legend=False)
bars(s, X0 + cw3 + Inches(0.2), Inches(2.65), cw3, Inches(4.25), "Ըստ աշխատանքային պայմանագրի", ["հիմնական", "ժամավճարով", "համատեղու­թյամբ"], (16, 17, 9), (14, 26, 8), legend=False)
bars(s, X0 + 2 * (cw3 + Inches(0.2)), Inches(2.65), cw3, Inches(4.25), "Ըստ գիտական աստիճանի", ["թեկնածու", "դոկտոր"], (32, 5), (27, 4), legend=False)

# 7. Gender and age
s = frame("Պրոֆեսորադասախոսական կազմն ըստ սեռատարիքային խմբերի", 7)
txt(s, X0, Y0, CW, Inches(0.5), "Տղամարդ՝ 21, կին՝ 27 · մինչև 35 տարեկան՝ 12, 36-63 տարեկան՝ 27, 64-ից բարձր՝ 9",
    size=16, bold=True, color=BLUE, align=PP_ALIGN.CENTER)
cw2 = (CW - Inches(0.3)) / 2
bars(s, X0, Inches(2.2), cw2, Inches(4.7), "Ըստ տարիքային խմբերի", ["մինչև 35 տարեկան", "36-63 տարեկան", "64 և ավել"], (3, 29, 10), (12, 27, 9), 12)
bars(s, X0 + cw2 + Inches(0.3), Inches(2.2), cw2, Inches(4.7), "Ըստ սեռի", ["իգական", "արական"], (21, 21), (27, 21), 12)

# 8. Scientific activity (without the 8% card)
s = frame("Կառավարման և գործարարության ամբիոնի գիտական գործունեություն", 8)
bars(s, X0, Inches(1.6), Inches(8.0), Inches(5.3), "Պրոֆեսորադասախոսական կազմի հրատարակություններ և դրամաշնորհներ",
     ["հոդվածներ", "ազդ. գործակցով", "մենագրու­թյուն", "դասագիրք", "ձեռնարկ", "դրամ. հայտեր", "ստացված դրամ."],
     (30, 4, 0, 1, 1, 6, 5), (47, 26, 1, 1, 1, 5, 1), 10)
kx = X0 + Inches(8.3); kw = CW - Inches(8.3)
kpis = [("47", "գիտական հոդված, որից 26-ը՝ ազդեցության գործակցով ամսագրերում (Scopus)"),
        ("1 + 1 + 1", "մենագրություն, դասագիրք, ուսումնական ձեռնարկ"),
        ("5 → 1", "ներկայացված դրամաշնորհային հայտ → հաղթող")]
for i, (n, l) in enumerate(kpis):
    y = Inches(1.9) + i * Inches(1.6)
    box(s, kx, y, kw, Inches(1.4), fill=PALE, line=LIGHT)
    txt(s, kx + Inches(0.15), y, Inches(1.6), Inches(1.4), n, size=24, bold=True, color=BLUE, anchor=MSO_ANCHOR.MIDDLE)
    txt(s, kx + Inches(1.75), y, kw - Inches(1.85), Inches(1.4), l, size=13, color=GREY, anchor=MSO_ANCHOR.MIDDLE)

# 9. Research
s = frame("Գիտահետազոտական գործունեություն և մասնակցություն ֆինանսավորվող նախագծերին", 9)
colw = (CW - Inches(0.4)) / 2
box_text(box(s, X0, Y0, colw, Inches(0.6), fill=NAVY), ["Միջազգային գիտաժողովներ"], size=17, align=PP_ALIGN.CENTER)
b = box(s, X0, Y0 + Inches(0.8), colw, Inches(4.3), fill=PALE, line=LIGHT)
txt(s, X0, Y0 + Inches(1.5), colw, Inches(1.5), "16", size=96, bold=True, color=BLUE, align=PP_ALIGN.CENTER)
txt(s, X0 + Inches(0.4), Y0 + Inches(3.3), colw - Inches(0.8), Inches(1.2), "մասնակցություն միջազգային գիտաժողովներին",
    size=22, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
xr = X0 + colw + Inches(0.4)
box_text(box(s, xr, Y0, colw, Inches(0.6), fill=NAVY),
         ["Պրոֆեսորադասախոսական կազմի փորձի փոխանակում"], size=17, align=PP_ALIGN.CENTER)
ex = ["Էրազմուս+ «Միջազգային ակադեմիական շաբաթ»",
      "«Շուկայագիտություն (մարքեթինգ)» ծրագրի դրամաշնորհի շրջանակում գործուղում Բրատիսլավայի տնտեսագիտության և գործարարության համալսարան (Սլովակիա)",
      "Դասախոսների փոխանակման ծրագիր"]
for i, h in enumerate(ex):
    y = Y0 + Inches(0.8) + i * Inches(1.48)
    box_text(box(s, xr, y, colw, Inches(1.3), fill=BLUE), [h], size=16, align=PP_ALIGN.CENTER)

# 10. Partners — three blue boxes, partner names below
s = frame("Գործընկերների հետ համագործակցություն", 10)
pk = ["Վարպետության դասերի կազմակերպում", "Արտալսարանային դասերի կազմակերպում", "Պայմանագրեր կնքելու համաձայնությունների ձեռքբերում"]
for i, h in enumerate(pk):
    y = Y0 + Inches(0.2) + i * Inches(1.15)
    box_text(box(s, X0 + Inches(1.0), y, CW - Inches(2.0), Inches(0.95), fill=BLUE), [h], size=20, align=PP_ALIGN.CENTER)
names = ["Big Projects", "Braind", "Anna Salome", "ՄեդիաՍթրիմ"]
nw = (CW - Inches(2.0) - Inches(0.6)) / 4
for i, nme in enumerate(names):
    x = X0 + Inches(1.0) + i * (nw + Inches(0.2))
    box_text(box(s, x, Inches(5.4), nw, Inches(0.8), fill=PALE, line=LIGHT), [f"«{nme}»"], size=16, color=NAVY, align=PP_ALIGN.CENTER)

# 11. Next steps
s = frame("Հետագա անելիքներ", 11)
steps = [
    "«Կառավարում» բակալավրի, «Գործարար վարչարարություն (կառավարում)» և «Շուկայագիտություն (մարքեթինգ)» մագիստրոսի կրթական ծրագրերի միջազգային հավատարմագրման գործընթացի բարեհաջող ավարտ",
    "2027/2028 ուսումնական տարում «Կանաչ տնտեսություն և կառավարում» մագիստրոսի կրթական ծրագրի ընդունելության կազմակերպում և համալրում",
    "«Մենեջմենթ», «Կանաչ տնտեսության կառավարման հիմնախնդիրները» ուսումնական/ուսումնամեթոդական ձեռնարկների պատրաստում և տպագրություն",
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

# 12. Thank you
s = prs.slides.add_slide(BLANK)
s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
s.shapes.add_picture(YSU, Inches(0.6), Inches(0.5), height=Inches(1.6))
s.shapes.add_picture(FAC, W - Inches(2.2), Inches(0.5), height=Inches(1.6))
txt(s, Inches(1), Inches(2.6), W - Inches(2), Inches(1.5), "Շնորհակալություն", size=54, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
ln = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.5), Inches(4.25), W - Inches(9.0), Emu(int(Pt(2.25))))
ln.fill.solid(); ln.fill.fore_color.rgb = BLUE; ln.line.fill.background()
txt(s, Inches(1), Inches(6.2), W - Inches(2), Inches(0.5), "Կառավարման և գործարարության ամբիոն · 2025/2026",
    size=13, color=GREY, align=PP_ALIGN.CENTER)

prs.core_properties.title = "Կառավարման և գործարարության ամբիոնի հաշվետվություն 2025/2026"
prs.core_properties.author = "Կառավարման և գործարարության ամբիոն"
OUT = "Hashvetvutyun_Karavarman_ev_gortsararutyan_ambion_2025-2026.pptx"
prs.save(OUT)
print("saved", len(prs.slides._sldIdLst))
