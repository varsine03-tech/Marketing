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
NAVY = RGBColor(0x1F, 0x38, 0x64)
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
        col = (79, 129, 189) if v >= 0 else (192, 80, 77)
        d.rectangle([cx - step * 0.3, min(y(0), y(v)), cx + step * 0.3, max(y(0), y(v))], fill=col)
        d.text((cx, H - B + 30), str(r[0]), font=f, fill=(60, 60, 60), anchor="mm")
        pts.append((cx, y(r[5])))
    d.line(pts, fill=(31, 56, 100), width=6)
    for p in pts: d.ellipse([p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9], fill=(31, 56, 100))
    d.text((W / 2, 40), "Ամսական զուտ և կուտակային դրամական հոսք (մլն դր)", font=fb, fill=(31, 56, 100), anchor="mm")
    d.text((W / 2, H - 35), "Ամիս", font=f, fill=(60, 60, 60), anchor="mm")
    lx = W - R - 560
    d.rectangle([lx, T, lx + 26, T + 26], fill=(79, 129, 189)); d.text((lx + 36, T + 13), "զուտ, ամիս (+)", font=f, fill=(60, 60, 60), anchor="lm")
    d.rectangle([lx, T + 40, lx + 26, T + 66], fill=(192, 80, 77)); d.text((lx + 36, T + 53), "զուտ, ամիս (−)", font=f, fill=(60, 60, 60), anchor="lm")
    d.line([(lx + 280, T + 13), (lx + 320, T + 13)], fill=(31, 56, 100), width=6); d.text((lx + 330, T + 13), "կուտակային", font=f, fill=(60, 60, 60), anchor="lm")
    im.save("cashflow.png")
chart()

# ---------- helpers ----------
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
    c("ԵՐԵՎԱՆԻ ՊԵՏԱԿԱՆ ՀԱՄԱԼՍԱՐԱՆ", 14, True)
    c("Տնտեսագիտության և կառավարման ֆակուլտետ")
    c("«Մարքեթինգ» մագիստրոսական կրթական ծրագիր")
    c("ՌԱԶՄԱՎԱՐԱԿԱՆ ՄԱՐՔԵԹԻՆԳ", 13, True, 30)
    c("Ստարտափի մարքեթինգային պլան", 12, False, 0, True)
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(18)
    p.add_run().add_picture("vahan_logo.png", width=Cm(4.2))
    c(C.SUB, 13, True, 10, False, NAVY)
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
        pf.left_indent = Cm(0 if lvl == 1 else 0.8); pf.space_after = Pt(0)
        run = p.add_run(h); run.bold = (lvl == 1)
        p.add_run("\t" + str((toc_pages or {}).get(h, "")))

    def table(header, data, widths, hc):
        t = d.add_table(rows=1, cols=len(header)); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, h in enumerate(header):
            cell = t.rows[0].cells[i]; cell.text = ""; r = cell.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(10.5)
            shade(cell, hc)
        rep_header(t.rows[0]); no_split(t.rows[0])
        for row in data:
            cells = t.add_row().cells; no_split(t.rows[-1])
            last = row[0] in ("Ընդամենը",)
            for i, v in enumerate(row):
                cells[i].text = ""
                lines = str(v).split("\n")
                for k, ln in enumerate(lines):
                    par = cells[i].paragraphs[0] if k == 0 else cells[i].add_paragraph()
                    par.paragraph_format.line_spacing = 1.15; par.paragraph_format.space_after = Pt(1)
                    rr = par.add_run(ln); rr.font.size = Pt(10.5); rr.bold = last
        t.autofit = False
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
                if b == "__CASHTABLE__":
                    data = [[str(r[0]), fmt(r[1]), fmt(r[2]), fmt(r[3]), fmt(r[4]), fmt(r[5])] for r in rows]
                    tot = [sum(r[2] for r in rows), sum(r[3] for r in rows), sum(r[4] for r in rows)]
                    data.append(["Ընդամենը", "", fmt(tot[0]), fmt(tot[1]), fmt(tot[2]), ""])
                    table(["Ամիս", "Վճարողներ", "Եկամուտ", "Ծախսեր", "Զուտ հոսք", "Կուտակային"], data, [2, 2.6, 2.8, 2.8, 2.8, 3], "DCE6F2")
                elif b == "__CASHSUMMARY__":
                    tot_rev = sum(r[2] for r in rows); tot_cost = sum(r[3] for r in rows)
                    para(f"Աղյուսակը հազար դրամով է։ 1-ին տարում եկամուտը կազմում է մոտ {tot_rev/1000:.1f} մլն դր, ծախսերը՝ {tot_cost/1000:.1f} մլն դր, իսկ զուտ դրամական հոսքը՝ {(tot_rev-tot_cost)/1000:.1f} մլն դր։ Առաջին տարին բնականաբար վնասով է, քանի որ ծախսվում է մեկնարկի և ճանաչելիության վրա։ Այդ պատճառով անհրաժեշտ է մոտ 15 մլն դր սկզբնական ֆինանսավորում (դրամաշնորհ, ստարտափների աջակցության ծրագիր կամ անհատ ներդրող)։ 2-րդ տարում՝ 4,000 վճարողով և 3 բանկով, եկամուտը կանխատեսվում է մոտ 56 մլն դր, ծախսերը՝ մոտ 43 մլն դր, և ծառայությունը դառնում է շահութաբեր։")
                elif b == "__BREAKEVEN__":
                    contrib = C.ARPU * 0.85 - 100
                    fixed = C.FIXED * 1000 + 500000
                    be = fixed / contrib
                    para(f"Մեկ վճարող ընտանիքից ամսական ներդրումային եկամուտը (գին՝ հանած փոփոխական ծախսերը) կազմում է {C.ARPU:,} × 85% − 100 ≈ {contrib:,.0f} դր։ Ամսական հաստատուն ծախսերը՝ թիմ և տեխնոլոգիա 1.5 մլն դր + միջին մարքեթինգ 0.5 մլն դր = 2 մլն դր։")
                    para(f"Ինքնածածկման կետ = հաստատուն ծախսեր / ներդրում մեկ վճարողից = 2,000,000 / {contrib:,.0f} ≈ {be:,.0f} վճարող ընտանիք։")
                    para("Սա նշանակում է, որ Vahan-ը ինքնածածկվում է, երբ ունի մոտ 1,600 վճարող ընտանիք (կամ ավելի քիչ, եթե բանկային պայմանագրերը ծածկում են ծախսերի մի մասը)։ Ըստ կանխատեսման՝ դա տեղի կունենա 2-րդ տարվա առաջին կեսին։")
                    table(["Ցուցանիշ", "Արժեք"], [
                        ["Միջին գին (ARPU)", f"{C.ARPU:,} դր/ամիս"],
                        ["Փոփոխական ծախսեր", f"{C.ARPU*0.15+100:,.0f} դր/ամիս"],
                        ["Ներդրում մեկ վճարողից", f"{contrib:,.0f} դր/ամիս"],
                        ["Հաստատուն ծախսեր", "2,000,000 դր/ամիս"],
                        ["Ինքնածածկման կետ", f"≈ {be:,.0f} վճարող ընտանիք"],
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
                cap = d.add_paragraph("Գծապատկեր 1. Ամսական զուտ և կուտակային դրամական հոսք, 1-ին տարի (մլն դր)")
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER; cap.runs[0].italic = True; cap.runs[0].font.size = Pt(10)
            elif b[0] == "note":
                t = d.add_table(rows=1, cols=1); t.autofit = False; t.columns[0].width = Cm(16.4); cell = t.rows[0].cells[0]; cell.width = Cm(16.4); full_width(t); shade(cell, "F2F3F5")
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
        if any(line.strip().startswith(h) for line in pg.splitlines()):
            tp[h] = i; break
build(tp)
print(len(pages) - 1, "pages;", tp)
