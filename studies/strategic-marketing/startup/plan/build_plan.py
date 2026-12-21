# -*- coding: utf-8 -*-
import sys, subprocess, re, os, json
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image, ImageDraw, ImageFont
import content as C

FONT = "Sylfaen"
NAVY = RGBColor(0x0F, 0x1E, 0x3E); GOLD = RGBColor(0xE7, 0x95, 0x01); GOLD_D = RGBColor(0xB3, 0x6F, 0x00)
OUT = "Vahan_Մարքեթինգային_պլան.docx"
rows = C.months()

# ---------- chart ----------
def chart():
    W, H = 1800, 900
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 26)
    fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    L, R, T, B = 140, 60, 90, 120
    vals = [r[4] for r in rows] + [r[5] for r in rows]
    lo, hi = min(vals + [0]), max(vals + [0])
    lo = (int(lo / 2000) - 1) * 2000; hi = (int(hi / 2000) + 1) * 2000
    y = lambda v: T + (hi - v) / (hi - lo) * (H - T - B)
    for v in range(lo, hi + 1, 2000):
        d.line([(L, y(v)), (W - R, y(v))], fill=(225, 225, 225), width=2)
        d.text((L - 12, y(v)), f"{v/1000:.0f}", font=f, fill=(90, 90, 90), anchor="rm")
    d.line([(L, y(0)), (W - R, y(0))], fill=(120, 120, 120), width=3)
    n = len(rows); step = (W - L - R) / n
    pts = []
    for i, r in enumerate(rows):
        cx = L + step * (i + 0.5); v = r[4]
        col = (15, 30, 62) if v >= 0 else (231, 149, 1)
        d.rectangle([cx - step * 0.3, min(y(0), y(v)), cx + step * 0.3, max(y(0), y(v))], fill=col)
        d.text((cx, H - B + 30), str(r[0]), font=f, fill=(60, 60, 60), anchor="mm")
        pts.append((cx, y(r[5])))
    d.line(pts, fill=(15, 30, 62), width=6)
    for p in pts: d.ellipse([p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9], fill=(15, 30, 62))
    d.text((W / 2, 40), "Ամսական և կուտակային արդյունք, 1-ին տարի (մլն դրամ)", font=fb, fill=(15, 30, 62), anchor="mm")
    d.text((W / 2, H - 35), "Ամիս", font=f, fill=(60, 60, 60), anchor="mm")
    lx = W - R - 560
    d.rectangle([lx, T, lx + 26, T + 26], fill=(15, 30, 62)); d.text((lx + 36, T + 13), "ամսական (+)", font=f, fill=(60, 60, 60), anchor="lm")
    d.rectangle([lx, T + 40, lx + 26, T + 66], fill=(231, 149, 1)); d.text((lx + 36, T + 53), "ամսական (−)", font=f, fill=(60, 60, 60), anchor="lm")
    d.line([(lx + 280, T + 13), (lx + 320, T + 13)], fill=(15, 30, 62), width=6); d.text((lx + 330, T + 13), "կուտակային", font=f, fill=(60, 60, 60), anchor="lm")
    im.save("cashflow.png")
chart()

# ---------- helpers ----------
def pborder(par, side, color, sz=12, space=4):
    el = par._p if hasattr(par, "_p") else par.element; pPr = el.get_or_add_pPr(); b = pPr.find(qn("w:pBdr"))
    if b is None: b = OxmlElement("w:pBdr"); pPr.append(b)
    e = OxmlElement(f"w:{side}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(sz)); e.set(qn("w:space"), str(space)); e.set(qn("w:color"), color); b.append(e)

def tborders(t, color="D9DEE7"):
    tblPr = t._tbl.tblPr; bd = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{side}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:color"), color); bd.append(e)
    tblPr.append(bd)

def cborder(cell, side, color, sz=24):
    tcPr = cell._tc.get_or_add_tcPr(); b = tcPr.find(qn("w:tcBorders"))
    if b is None: b = OxmlElement("w:tcBorders"); tcPr.append(b)
    e = OxmlElement(f"w:{side}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(sz)); e.set(qn("w:color"), color); b.append(e)

def shade(cell, hexc):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexc); tcPr.append(s)

def no_split(row):
    trPr = row._tr.get_or_add_trPr(); e = OxmlElement("w:cantSplit"); trPr.append(e)

def rep_header(row):
    trPr = row._tr.get_or_add_trPr(); e = OxmlElement("w:tblHeader"); trPr.append(e)

def full_width(t, cm=16.4):
    tblPr = t._tbl.tblPr
    for e in tblPr.findall(qn("w:tblW")): tblPr.remove(e)
    w = OxmlElement("w:tblW"); w.set(qn("w:w"), str(int(cm * 567))); w.set(qn("w:type"), "dxa"); tblPr.append(w)
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    order = ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize", "tblStyleColBandSize", "tblW", "jc", "tblCellSpacing", "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar", "tblLook"]
    kids = list(tblPr)
    for k in kids: tblPr.remove(k)
    kids.sort(key=lambda e: order.index(e.tag.split("}")[1]) if e.tag.split("}")[1] in order else 99)
    for k in kids: tblPr.append(k)

def page_field(par):
    r = par.add_run()
    for t, v in (("begin", None), (None, "PAGE"), ("end", None)):
        if t:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t); r._r.append(e)
        else:
            e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = v; r._r.append(e)

def fmt(v): return f"{v:,.0f}"

def build(toc_pages=None):
    d = Document()
    st = d.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(12)
    rf = st.element.rPr.rFonts
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), FONT)
    st.paragraph_format.line_spacing = 1.5; st.paragraph_format.space_after = Pt(4)
    for lvl, size in ((1, 15), (2, 13)):
        h = d.styles[f"Heading {lvl}"]; h.font.name = FONT; h.font.size = Pt(size); h.font.bold = True
        h.font.color.rgb = NAVY
        rf = h.element.rPr.rFonts
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), FONT)
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            if qn(a) in rf.attrib: del rf.attrib[qn(a)]
        h.paragraph_format.space_before = Pt(12 if lvl == 1 else 10); h.paragraph_format.space_after = Pt(6)
        h.paragraph_format.keep_with_next = True
        if lvl == 1: h.paragraph_format.page_break_before = True
        if lvl == 1: pborder(h, "bottom", "E79501", 12, 4)
        if lvl == 2: h.font.color.rgb = GOLD_D
    sec = d.sections[0]
    sec.left_margin = Cm(3); sec.right_margin = Cm(1.5); sec.top_margin = sec.bottom_margin = Cm(2)
    sec.different_first_page_header_footer = True
    fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER; page_field(fp)
    cp = d.core_properties; cp.author = "Վարսինե Հովհաննիսյան"; cp.title = "Vahan — մարքեթինգային պլան"

    def c(text, size=12, bold=False, before=0, italic=False, color=None):
        p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(before)
        r = p.add_run(text); r.bold = bold; r.italic = italic; r.font.size = Pt(size)
        if color: r.font.color.rgb = color
        return p
    # title page
    c("ԵՐԵՎԱՆԻ ՊԵՏԱԿԱՆ ՀԱՄԱԼՍԱՐԱՆ", 14, True, 0, False, NAVY)
    c("Տնտեսագիտության և կառավարման ֆակուլտետ")
    c("«Մարքեթինգ» մագիստրոսական կրթական ծրագիր")
    c("ՌԱԶՄԱՎԱՐԱԿԱՆ ՄԱՐՔԵԹԻՆԳ", 13, True, 30, False, GOLD_D)
    c("Ստարտափի մարքեթինգային պլան", 12, False, 0, True)
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(18)
    p.add_run().add_picture("vahan_logo.png", width=Cm(4.2))
    pp = c(C.SUB, 13, True, 10, False, NAVY); pborder(pp, "bottom", "E79501", 18, 8)
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(60); p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.add_run("Կատարեց՝ ").bold = True; p.add_run("Վարսինե Հովհաննիսյան\n")
    p.add_run("Ծրագիր՝ ").bold = True; p.add_run("«Մարքեթինգ», մագիստրատուրա, 1-ին կուրս")
    c("Երևան, 2026", 12, False, 40)
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # TOC
    p = d.add_paragraph(); r = p.add_run("Բովանդակություն"); r.bold = True; r.font.size = Pt(15); r.font.color.rgb = NAVY
    toc = []
    for h, body in C.S:
        toc.append((1, h))
        for b in body:
            if isinstance(b, tuple) and b[0] == "h2": toc.append((2, b[1]))
    toc.append((1, "Օգտագործված աղբյուրներ"))
    for lvl, h in toc:
        p = d.add_paragraph(); pf = p.paragraph_format
        pf.tab_stops.add_tab_stop(Cm(16.5), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        pf.left_indent = Cm(0 if lvl == 1 else 0.8); pf.space_after = Pt(0); pf.line_spacing = 1.15
        run = p.add_run(h); run.bold = (lvl == 1); run.font.size = Pt(11)
        r2 = p.add_run("\t" + str((toc_pages or {}).get(h, ""))); r2.font.size = Pt(11)

    def table(header, data, widths, hc):
        t = d.add_table(rows=1, cols=len(header)); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, h in enumerate(header):
            cell = t.rows[0].cells[i]; cell.text = ""; r = cell.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(10.5)
            r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            shade(cell, "E79501" if hc == "FBE9C9" else "0F1E3E")
        rep_header(t.rows[0]); no_split(t.rows[0])
        for ri, row in enumerate(data):
            cells = t.add_row().cells; no_split(t.rows[-1])
            if ri % 2 == 1:
                for cc in cells: shade(cc, "F6F7FA")
            last = row[0] in ("Ընդամենը",)
            for i, v in enumerate(row):
                cells[i].text = ""
                lines = str(v).split("\n")
                for k, ln in enumerate(lines):
                    par = cells[i].paragraphs[0] if k == 0 else cells[i].add_paragraph()
                    par.paragraph_format.line_spacing = 1.15; par.paragraph_format.space_after = Pt(1)
                    rr = par.add_run(ln); rr.font.size = Pt(10.5); rr.bold = last
        t.autofit = False; tborders(t)
        tot = sum(widths); widths = [w * 16.4 / tot for w in widths]
        for i, w in enumerate(widths): t.columns[i].width = Cm(w)
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Cm(w)
        full_width(t)
        d.add_paragraph().paragraph_format.space_after = Pt(2)

    def para(text):
        p = d.add_paragraph(text); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; p.paragraph_format.first_line_indent = Cm(1)

    for h, body in C.S:
        d.add_heading(h, 1)
        for b in body:
            if isinstance(b, str):
                if b == "__MKTMONTHS__":
                    nm = lambda i: f"{i}-{'ին' if i == 1 else 'րդ'} ամիս"
                    data = [[nm(i), f"{C.MKT[i-1]*1000:,.0f} դրամ", nm(i + 6), f"{C.MKT[i+5]*1000:,.0f} դրամ"] for i in range(1, 7)]
                    data.append(["Ընդամենը", "1-ին տարի (12 ամիս)", "", f"{sum(C.MKT)*1000:,.0f} դրամ"])
                    table(["Ամիս", "Գումար", "Ամիս", "Գումար"], data, [4, 4, 4, 4], "DCE6F2")
                elif b == "__CASHTABLE__":
                    k = lambda v: fmt(round(v) * 1000)
                    data = [[str(r[0]), fmt(r[1]), k(r[2]), k(r[3]), k(r[4]), k(r[5])] for r in rows]
                    tot = [sum(r[2] for r in rows), sum(r[3] for r in rows), sum(r[4] for r in rows)]
                    data.append(["Ընդամենը", "", k(tot[0]), k(tot[1]), k(tot[2]), ""])
                    table(["Ամիս", "Վճարող ընտանիքներ", "Եկամուտ, դրամ", "Ծախսեր, դրամ", "Ամսական արդյունք, դրամ", "Կուտակային, դրամ"], data, [2.4, 2.2, 2.85, 2.85, 2.85, 2.85], "DCE6F2")
                elif b == "__CASHSUMMARY__":
                    tot_rev = sum(r[2] for r in rows); tot_cost = sum(r[3] for r in rows)
                    para("Աղյուսակը ցույց է տալիս առաջին տարվա 12 ամիսները, գումարները դրամով են։ Առաջին տարին վնասով է. թիմի և մարքեթինգի ծախսերը ավելի մեծ են, քան եկամուտը, որովհետև բաժանորդները դեռ քիչ են։ 10-րդ ամսին բանկի փորձնական ծրագիրը կրճատում է վնասը։ Երկրորդ տարում, միջինը 2,500 վճարող ընտանիքով և 3 բանկով, Vahan-ն արդեն շահույթ է ստանում։")
                elif b == "__BREAKEVEN__":
                    contrib = C.ARPU * 0.85 - 100
                    mk = round(sum(C.MKT) * 1000 / 12, -4); fixed = C.FIXED * 1000 + mk
                    be = fixed / contrib
                    para(f"Մեկ վճարող ընտանիքից ամեն ամիս մեզ մնում է {C.ARPU:,} × 85% − 100 ≈ {contrib:,.0f} դրամ (գինը՝ հանած խանութների միջնորդավճարը և սերվերի ծախսը)։ Ամսական մշտական ծախսերը {fixed:,.0f} դրամ են. թիմ և տեխնոլոգիա՝ 1,500,000 դրամ, մարքեթինգ՝ միջինը {mk:,.0f} դրամ։")
                    para(f"Անվնասաբերության կետ = մշտական ծախսեր / մեկ ընտանիքից մնացող գումար = {fixed:,.0f} դրամ ÷ {contrib:,.0f} դրամ ≈ {be:,.0f} վճարող ընտանիք։")
                    para(f"Այսինքն՝ եկամուտը սկսում է ծածկել ծախսերը, երբ վճարող ընտանիքները լինում են մոտ {round(be,-2):,.0f} (իսկ բանկերի հետ պայմանագրերով՝ ավելի շուտ)։ Ըստ մեր հաշվարկի՝ դա կլինի երկրորդ տարվա առաջին ամիսներին։")
                    table(["Ցուցանիշ", "Արժեք"], [
                        ["Միջին գինը մեկ ընտանիքի համար", f"ամսական {C.ARPU:,} դրամ"],
                        ["Փոփոխական ծախսեր", f"ամսական {C.ARPU*0.15+100:,.0f} դրամ"],
                        ["Մնում է մեկ ընտանիքից", f"ամսական {contrib:,.0f} դրամ"],
                        ["Մշտական ծախսեր", f"ամսական {fixed:,.0f} դրամ"],
                        ["Անվնասաբերության կետ", f"≈ {be:,.0f} վճարող ընտանիք"],
                    ], [8, 8], "DCE6F2")
                else:
                    para(b)
            elif b[0] == "h2":
                d.add_heading(b[1], 2)
            elif b[0] == "bul":
                for it in b[1]:
                    p = d.add_paragraph(it, style="List Bullet"); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            elif b[0] == "tbl":
                table(b[1], b[2], b[3], b[4])
            elif b[0] == "img":
                p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.add_run().add_picture(b[1], width=Cm(b[2]))
                cap = d.add_paragraph("Գծապատկեր 1. Ամսական և կուտակային արդյունքը առաջին տարվա 12 ամսում (մլն դրամ)")
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER; cap.runs[0].italic = True; cap.runs[0].font.size = Pt(10)
            elif b[0] == "note":
                t = d.add_table(rows=1, cols=1); t.autofit = False; t.columns[0].width = Cm(16.4); cell = t.rows[0].cells[0]; cell.width = Cm(16.4); full_width(t); shade(cell, "F3F5F9"); cborder(cell, "left", "E79501", 36)
                cell.text = ""; r = cell.paragraphs[0].add_run(b[1]); r.italic = True
                cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                d.add_paragraph()
    d.add_heading("Օգտագործված աղբյուրներ", 1)
    for i, rf_ in enumerate(C.REFS, 1):
        p = d.add_paragraph(f"{i}. {rf_}"); p.paragraph_format.left_indent = Cm(0.6); p.paragraph_format.first_line_indent = Cm(-0.6)
    d.save(OUT)

build()
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", OUT], capture_output=True)
pdf = OUT.replace(".docx", ".pdf")
pages = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout.split("\f")
heads = []
for h, body in C.S:
    heads.append(h)
    heads += [b[1] for b in body if isinstance(b, tuple) and b[0] == "h2"]
heads.append("Օգտագործված աղբյուրներ")
tp = {}
for h in heads:
    for i, pg in enumerate(pages[2:], 3):
        if any(line.strip().startswith(h) and '...' not in line for line in pg.splitlines()):
            tp[h] = i; break
if os.environ.get("TOC_JSON"): tp = json.load(open(os.environ["TOC_JSON"], encoding="utf-8"))  # page numbers from the Windows/Sylfaen PDF
build(tp)
print(len(pages) - 1, "pages;", tp)
