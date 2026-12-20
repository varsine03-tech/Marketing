# -*- coding: utf-8 -*-
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
import content as C

NAVY = RGBColor(0x14, 0x1F, 0x3F); GOLD = RGBColor(0xE8, 0xA3, 0x17); GREY = RGBColor(0x59, 0x59, 0x59)
BG = RGBColor(0xF4, 0xF5, 0xF7); WHITE = RGBColor(0xFF, 0xFF, 0xFF); LIGHT = RGBColor(0xDC, 0xE3, 0xF0)
FONT = "Sylfaen"
p = Presentation(); p.slide_width = Inches(13.333); p.slide_height = Inches(7.5)
BL = p.slide_layouts[6]
TOTAL = 13
n = [0]

def bg(s, col=BG):
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, p.slide_width, p.slide_height)
    r.fill.solid(); r.fill.fore_color.rgb = col; r.line.fill.background(); return r

def txt(s, x, y, w, h, text, size=16, bold=False, col=NAVY, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame; tf.word_wrap = True
    tf.vertical_anchor = anchor
    for k, line in enumerate(text.split("\n")):
        para = tf.paragraphs[0] if k == 0 else tf.add_paragraph(); para.alignment = align
        r = para.add_run(); r.text = line; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = col; r.font.name = FONT
        para.space_after = Pt(4)
    return tb

def box(s, x, y, w, h, col=WHITE, line=None):
    r = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    r.adjustments[0] = 0.08; r.fill.solid(); r.fill.fore_color.rgb = col
    if line: r.line.color.rgb = line; r.line.width = Pt(1)
    else: r.line.fill.background()
    r.shadow.inherit = False; return r

def frame(title, kicker=None):
    n[0] += 1
    s = p.slides.add_slide(BL); bg(s)
    s.shapes.add_picture("vahan_logo.png", Inches(12.35), Inches(0.3), height=Inches(0.62))
    txt(s, 0.6, 0.35, 11.4, 0.8, title, 28, True)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.12), Inches(0.9), Inches(0.06))
    bar.fill.solid(); bar.fill.fore_color.rgb = GOLD; bar.line.fill.background()
    txt(s, 0.6, 7.0, 9, 0.3, "Vahan · Ռազմավարական մարքեթինգ · ԵՊՀ, 2026", 10, col=GREY)
    txt(s, 12.0, 7.0, 0.8, 0.3, f"{n[0]}/{TOTAL}", 10, col=GREY, align=PP_ALIGN.RIGHT)
    return s

def card(s, x, y, w, h, head, body, hs=18, bs=13, num=None, ns=30):
    box(s, x, y, w, h)
    if num:
        txt(s, x + 0.25, y + 0.15, w - 0.5, 0.7, num, ns, True, GOLD)
        txt(s, x + 0.25, y + 0.85, w - 0.5, 0.6, head, hs, True)
        txt(s, x + 0.25, y + 1.4, w - 0.5, h - 1.5, body, bs, col=GREY)
    else:
        txt(s, x + 0.25, y + 0.2, w - 0.5, 0.6, head, hs, True)
        txt(s, x + 0.25, y + 1.0, w - 0.5, h - 1.1, body, bs, col=GREY)

def table(s, x, y, w, rows, widths, size=12, rh=0.42):
    t = s.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(rh * len(rows))).table
    for i, wi in enumerate(widths): t.columns[i].width = Inches(wi)
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            cell = t.cell(r, c); cell.text = ""; para = cell.text_frame.paragraphs[0]
            run = para.add_run(); run.text = str(v); run.font.size = Pt(size); run.font.name = FONT
            run.font.bold = (r == 0); run.font.color.rgb = WHITE if r == 0 else NAVY
            cell.fill.solid(); cell.fill.fore_color.rgb = NAVY if r == 0 else (WHITE if r % 2 else BG)
            cell.margin_left = cell.margin_right = Inches(0.08)
    return t

# 1 title
n[0] += 1
s = p.slides.add_slide(BL); bg(s, NAVY)
s.shapes.add_picture("vahan_logo.png", Inches(0.9), Inches(1.6), height=Inches(3.2))
txt(s, 4.4, 1.6, 8.3, 1.2, "Ձայնը նրանն է։\nԲայց դա նա՞ է։", 40, True, WHITE)
txt(s, 4.4, 3.4, 8.3, 1.2, "Vahan-ի մարքեթինգային պլանը. ընտանիքը AI կեղծ ձայներից և կեղծ «բանկի» զանգերից պաշտպանող ծառայություն", 18, False, LIGHT)
txt(s, 4.4, 5.3, 8.3, 0.9, "Վարսինե Հովհաննիսյան · «Մարքեթինգ», մագիստրատուրա\nՌազմավարական մարքեթինգ · ԵՊՀ, 2026", 14, False, GOLD)

# 2 problem
s = frame("Խնդիրը. խաբեբան հիմա խոսում է զավակի ձայնով")
for i, (num, head, body) in enumerate([
    ("408", "խարդախության դեպք", "բանկային համակարգում միայն 2025թ. 1-ին եռամսյակում\n(ԿԲ նախագահ, ARKA)"),
    ("1.07 մլրդ դր", "59 քաղաքացուց", "կեղծ WhatsApp և Viber հաշիվներով, 2025–2026թթ.\n(ՀՀ դատախազություն)"),
    ("+25%", "կիբեռգողություններ", "2024թ. աճը՝ ըստ Գլխավոր դատախազի տարեկան զեկույցի\n(JAM News)"),
]):
    card(s, 0.6 + i * 4.1, 1.6, 3.8, 3.0, head, body, num=num)
box(s, 0.6, 4.9, 12.0, 1.6, NAVY)
txt(s, 0.9, 5.05, 11.4, 1.3, "IDBank-ը զգուշացնում է. խարդախները AI-ով կրկնօրինակում են հարազատների ձայնն ու դեմքը։ ԿԲ-ն և դատախազությունը պահանջում են ուժեղացնել պաշտպանությունը։ Բայց զանգի պահին ընտանիքը մնում է մենակ։", 17, False, WHITE, anchor=MSO_ANCHOR.MIDDLE)

# 3 market
s = frame("Շուկան")
for i, (num, head, body) in enumerate([
    ("3.08 մլն", "բնակչություն", "Վիճակագրական կոմիտե, 2025"),
    ("~446 հազ.", "65+ տարեկան", "բնակչության ~14.4%, ՄԱԿ/ՀԲ"),
    ("80%", "ինտերնետ", "2.37 մլն օգտատեր, DataReportal"),
    ("2.4 մլն", "Facebook օգտատեր", "~10%-ը՝ 55–64, NapoleonCat"),
]):
    card(s, 0.6 + i * 3.05, 1.55, 2.85, 2.3, head, body, hs=15, bs=12, num=num, ns=24)
table(s, 0.6, 4.2, 12.1, [
    ["Մակարդակ", "Ինչ է", "Չափ"],
    ["TAM", "55+ ծնող ունեցող ընտանիքներ Հայաստանում", "~460 հազ."],
    ["SAM", "ծնողը սմարթֆոնով, զավակը վճարում է առցանց (ենթադրություն՝ 40%)", "~185 հազ."],
    ["SOM", "մեր նպատակը 1-ին և 2-րդ տարում", "1,000 → 4,000 ընտանիք"],
], [2.0, 7.4, 2.7], 14, 0.5)
txt(s, 0.6, 6.35, 12, 0.4, "Գումարած սփյուռքը՝ մոտ 6 մլն հայ Հայաստանից դուրս (Migration Policy Institute)", 12, col=GREY)

# 4 product
s = frame("Լուծումը. «Կանգ առ և ստուգիր այլ ուղիով»")
items = [("Գաղտնի հարց", "Պատասխանը գիտի միայն իսկական հարազատը"),
         ("«Ստուգիր սա»", "Կասկածելի հղում, համար կամ սքրին. պատասխան՝ ինչ անել"),
         ("Զանգ զավակին", "Մեկ կոճակ և ահազանգ. «Ինձ կասկածելի զանգ է եկել»"),
         ("Բանկի զանգի կոդ", "Կոդ չկա՝ զանգը բանկից չէ"),
         ("Ընտանիքի հաստատում", "Մեծ փոխանցում՝ զավակի համաձայնությամբ"),
         ("Շաբաթական դաս", "1 րոպե՝ նոր սխեմայի մասին")]
for i, (h, b) in enumerate(items):
    card(s, 0.6 + (i % 3) * 4.1, 1.55 + (i // 3) * 2.3, 3.8, 2.05, h, b, 18, 14)
txt(s, 0.6, 6.25, 12, 0.6, "Vahan-ը չի լսում և չի ձայնագրում զանգերը, չի կարդում նամակագրությունը, չի պահում բանկային գաղտնաբառեր։", 14, True, NAVY)

# 5 competition / SWOT
s = frame("Ինչո՞վ են մարդիկ պաշտպանվում այսօր")
table(s, 0.6, 1.5, 12.1, [
    ["Այսօր", "Ինչն է պակասում", "Vahan"],
    ["Բանկերի զգուշացումներ", "Չեն աշխատում զանգի պահին", "Գործընկեր՝ բանկի գործիք"],
    ["Օպերատորի արգելափակում", "Նոր համար և մեսենջեր՝ չի օգնում", "Ստուգում է իրավիճակը, ոչ միայն համարը"],
    ["Միջազգային հավելվածներ", "Հայերեն չեն, տեղական բանկեր չգիտեն", "Հայերեն, տեղական, բանկի հետ"],
    ["Ընտանեկան պայմանավորվածություն", "Մոռացվում է, չկա ահազանգ", "Նույնը, բայց կառուցվածքով"],
], [3.6, 4.6, 3.9], 14, 0.55)
card(s, 0.6, 4.75, 5.9, 1.9, "Ուժեղ կողմեր", "Հայերեն · ընտանեկան մոդել · զանգեր չի լսում · պարզ ռեժիմ տարեցների համար", 16, 13)
card(s, 6.8, 4.75, 5.9, 1.9, "Հնարավորություն", "Նման ծառայություն Հայաստանում չկա, իսկ բանկերի վրա ճնշում կա խարդախությունը նվազեցնելու համար", 16, 13)

# 6 segments
s = frame("Ում համար ենք")
pers = [("Աննա, 38, Երևան", "Վճարողը", "Մայրը Վանաձորում է։ Հարևանին «թոռն» է զանգել ու 300 հազար խնդրել։ Ուզում է, որ մայրը իմանա՝ ինչ անել։"),
        ("Արամ, 34, Մոսկվա", "Սփյուռք", "Ամեն ամիս փող է ուղարկում ծնողներին։ Վախենում է, որ իր անունից կզանգեն։"),
        ("Սիրանուշ, 67, Գյումրի", "Պաշտպանվողը", "Viber և բանկի հավելված ունի, բայց վախենում է «սխալ կոճակ սեղմել»։"),
        ("Բանկի անվտանգության տնօրեն", "B2B", "Ունի բողոքներ և ճնշում կարգավորողից։ Ուզում է կոնկրետ քայլ ցույց տալ։")]
for i, (h, tag, b) in enumerate(pers):
    x = 0.6 + i * 3.05
    box(s, x, 1.55, 2.85, 4.9)
    txt(s, x + 0.2, 1.7, 2.5, 0.4, tag, 12, True, GOLD)
    txt(s, x + 0.2, 2.1, 2.5, 0.9, h, 17, True)
    txt(s, x + 0.2, 3.1, 2.5, 3.2, b, 13, col=GREY)

# 7 positioning & pricing
s = frame("Դիրքավորում և գին")
box(s, 0.6, 1.5, 12.1, 1.8, NAVY)
txt(s, 0.9, 1.6, 11.5, 1.6, "Չափահաս զավակների համար, ովքեր վախենում են, որ ծնողներին կխաբեն կեղծ ձայնով կամ կեղծ «բանկի» զանգով, Vahan-ը ընտանեկան հավելված է, որը հայերեն օգնում է զանգի պահին ստուգել՝ իսկապե՞ս հարազատն է կամ բանկն է զանգում։", 17, False, WHITE, anchor=MSO_ANCHOR.MIDDLE)
for i, (num, h, b) in enumerate([("0 դր", "Անվճար", "Ընտանեկան շրջանակ, գաղտնի հարց, դասեր, 3 ստուգում ամսական"),
                                  ("1,490 դր", "Ընտանեկան / ամիս", "Մինչև 5 անդամ, անսահմանափակ ստուգում, ահազանգ, պարզ ռեժիմ։ Տարեկան՝ 14,900 դր"),
                                  ("$4.99", "Սփյուռք / ամիս", "Վճարում է զավակը արտերկրից, պաշտպանվում են ծնողները Հայաստանում")]):
    card(s, 0.6 + i * 4.1, 3.6, 3.8, 2.9, h, b, 17, 13, num=num)

# 8 bank offer
s = frame("Առաջարկ բանկերին")
table(s, 0.6, 1.5, 6.4, [
    ["Բանկը ստանում է", "Ինչպես"],
    ["Ավելի քիչ խարդախություն", "Զանգի կոդ, ընտանիքի հաստատում"],
    ["Ավելի քիչ բողոքներ", "Հաճախորդը նախ ստուգում է Vahan-ում"],
    ["Պատասխան կարգավորողին", "Չափելի միջոցառում"],
    ["Նոր հաճախորդներ", "Զավակները գալիս են ծնողների բանկ"],
], [2.9, 3.5], 13, 0.6)
box(s, 7.3, 1.5, 5.4, 4.95, WHITE, GOLD)
txt(s, 7.55, 1.65, 5, 0.5, "Փորձնական ծրագիր", 20, True)
txt(s, 7.55, 2.25, 5, 4.1, "3 ամիս · մինչև 5,000 հաճախորդ (55+)\n\nԱռանց բանկի համակարգերին միանալու. կոդը երևում է Vahan-ի վեբ վահանակում, հետո՝ API\n\nԱրժեքը՝ 3 մլն դր\n\nՀաջողություն. ≥ 1,500 ակտիվ հաճախորդ, ≥ 80% գոհունակություն, բողոքների փոփոխություն", 14, col=GREY)

# 9 campaign idea
s = frame("Առաջին արշավը")
box(s, 0.6, 1.5, 12.1, 1.3, NAVY)
txt(s, 0.9, 1.55, 11.5, 1.2, "AI-ն խաբեբային տվել է զավակի ձայնը։ Բայց չի տվել ընտանիքի հիշողությունը։\nՄեծ գաղափար. ընտանեկան գաղտնի հարցը դարձնել նոր ընտանեկան սովորություն։", 17, False, WHITE, anchor=MSO_ANCHOR.MIDDLE)
for i, (num, h, b) in enumerate([("1", "Թիզեր. «Կճանաչե՞ս»", "2 շաբաթ։ «Մամ, ես եմ…» առանց բրենդի։ Կայքում թեստ. «Լսիր 2 ձայն, գուշակիր որն է իսկականը»"),
                                  ("2", "Մեկնարկ. «Կիրակնօրյա զանգ»", "6 շաբաթ։ 30 վրկ տեսանյութ, ռիլսեր, PR բանկի հետ։ «Այս կիրակի զանգիր ծնողներիդ և ընտրեք ձեր գաղտնի հարցը»"),
                                  ("3", "Պահպանում. «Ստուգիր այլ ուղիով»", "Դասեր, պատմություններ, թռուցիկներ մասնաճյուղերում, սփյուռք՝ Ամանորից և Զատիկից առաջ")]):
    card(s, 0.6 + i * 4.1, 3.05, 3.8, 3.4, h, b, 16, 13, num=num)

# 10 video script
s = frame("Գլխավոր տեսանյութ, 30 վրկ")
table(s, 0.6, 1.5, 12.1, [["Վրկ", "Կադր", "Ձայն / տեքստ"],
    ["0–4", "Մայրիկը տոլմա է փաթաթում, հեռախոսը զանգում է", "«Մամ, ես եմ… Մամ, լսո՞ւմ ես»"],
    ["4–10", "Ձեռքերը կանգ են առնում", "«Վթար եմ արել, շտապ 400 հազար է պետք։ Հայրիկին չասես»"],
    ["10–15", "Մայրիկը նստում է, լռում է", "Էկրանին. «Ձայնը նրանն է»"],
    ["15–21", "Հանգիստ հարցնում է", "«Ասա՝ ինչ էր մեր առաջին շան անունը»։ Լռություն։ Զանգն ընդհատվում է"],
    ["21–26", "Vahan-ով զանգում է Դավիթին", "«Մամ ջան, աշխատանքի եմ։ Ի՞նչ է եղել»"],
    ["26–30", "Լոգո", "«Բայց դա նա՞ է։ Ստուգիր այլ ուղիով։ Vahan»"]], [1.2, 4.6, 6.3], 14, 0.62)
txt(s, 0.6, 6.2, 12, 0.6, "Բոլորը դերասաններ են, ձայնի AI պատճենը՝ նրանց գրավոր համաձայնությամբ։ Չենք վախեցնում և չենք խոստանում «100% պաշտպանություն»։", 13, col=GREY)

# 11 media plan
s = frame("Մեդիա պլան. 6 մլն դր, 1-ին տարի")
cd = CategoryChartData()
cats = ["Թվային գովազդ", "Տեսանյութեր", "Բլոգերներ", "Բանկեր (B2B)", "PR, հանդիպումներ", "Բրենդ, կայք", "Telegram, դասեր", "Հետազոտություն", "Պահուստ"]
vals = [2400, 900, 700, 500, 400, 300, 300, 300, 200]
cd.categories = cats; cd.add_series("հազ. դր", vals)
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.6), Inches(1.45), Inches(7.4), Inches(5.3), cd)
ch = gf.chart; ch.has_legend = False; ch.has_title = False
pl = ch.plots[0]; pl.gap_width = 45; pl.has_data_labels = True
pl.data_labels.font.size = Pt(12); pl.data_labels.font.color.rgb = NAVY; pl.data_labels.number_format = '#,##0'; pl.data_labels.number_format_is_linked = False
pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb = NAVY
ca = ch.category_axis; ca.tick_labels.font.size = Pt(12); ca.reverse_order = True; ca.format.line.fill.background()
va = ch.value_axis; va.visible = False; va.has_major_gridlines = False
box(s, 8.3, 1.5, 4.4, 5.0)
txt(s, 8.55, 1.65, 4, 4.8, "Որտեղ է լսարանը\n\nFacebook՝ ~2.4 մլն, այստեղ են 55+ ծնողները\n\nInstagram՝ ~1.6 մլն, TikTok՝ զավակները\n\nYouTube՝ սփյուռքը\n\nViber՝ ոչ թե գովազդ, այլ հիշեցումներ, որոնք զավակն է փոխանցում ծնողին", 14, col=GREY)

# 12 finance
s = frame("Ֆինանսներ")
cd = CategoryChartData(); cd.categories = ["1-ին տարի", "2-րդ տարի"]
cd.add_series("Եկամուտ", (11.7, 56.4)); cd.add_series("Ծախսեր", (25.9, 43.1))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.45), Inches(6.2), Inches(5.0), cd)
ch = gf.chart; ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(12)
pl = ch.plots[0]; pl.gap_width = 60; pl.has_data_labels = True; pl.data_labels.font.size = Pt(13); pl.data_labels.number_format = '0.0'; pl.data_labels.number_format_is_linked = False
pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb = NAVY
pl.series[1].format.fill.solid(); pl.series[1].format.fill.fore_color.rgb = GOLD
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.category_axis.tick_labels.font.size = Pt(13)
txt(s, 0.6, 6.45, 6, 0.4, "մլն դր", 11, col=GREY)
for i, (num, h) in enumerate([("≈ 1,600", "վճարող ընտանիք՝ ինքնածածկման կետ"), ("≈ 4", "LTV / CAC (24,900 / 6,000 դր)"), ("15 մլն դր", "սկզբնական ֆինանսավորման կարիք")]):
    box(s, 7.2, 1.5 + i * 1.7, 5.5, 1.5)
    txt(s, 7.45, 1.6 + i * 1.7, 5, 0.7, num, 28, True, GOLD)
    txt(s, 7.45, 2.25 + i * 1.7, 5, 0.6, h, 14, col=NAVY)

# 13 control
s = frame("Վերահսկողություն և հաջորդ քայլեր")
table(s, 0.6, 1.5, 7.0, [["KPI", "1-ին տարի"], ["Ներբեռնումներ", "10,000"], ["Վճարող ընտանիքներ", "1,000"], ["Անցում վճարովիի", "10%"],
    ["Ամսական արտահոսք", "≤ 5%"], ["CAC", "≤ 6,000 դր"], ["Բանկի փորձնական ծրագիր", "1"], ["Ճանաչելիություն", "15%"]], [4.6, 2.4], 14, 0.6)
box(s, 7.9, 1.5, 4.8, 4.8, NAVY)
txt(s, 8.15, 1.65, 4.3, 4.5, "Հաջորդ 90 օրը\n\n1. Հարցում 300 զավակի և 20 ծնողի հետ\n2. Նախատիպի թեստ տարեցների հետ\n3. Հանդիպումներ 3–5 բանկի հետ\n4. Իրավական խորհրդատվություն տվյալների պաշտպանության մասին\n5. Թիզերի մեկնարկ", 15, False, WHITE)

p.save("Vahan_Ներկայացում.pptx")
print("slides", len(p.slides))
