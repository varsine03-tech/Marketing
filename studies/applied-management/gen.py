import sys, json, re, subprocess, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FONT = "Times New Roman"

def set_cell_bg(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)

def page_field(par):
    r = par.add_run()
    for t, v in (("begin", None), (None, "PAGE"), ("end", None)):
        if t:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t); r._r.append(e)
        else:
            e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = v; r._r.append(e)

def build(R, out, toc_pages=None):
    d = Document()
    st = d.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    st.paragraph_format.line_spacing = 1.5; st.paragraph_format.space_after = Pt(0)
    for lvl, size in ((1, 14), (2, 12)):
        h = d.styles[f"Heading {lvl}"]; h.font.name = FONT; h.font.size = Pt(size); h.font.bold = True
        h.font.color.rgb = RGBColor(0, 0, 0); h.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        rf = h.element.rPr.rFonts; rf.set(qn("w:ascii"), FONT); rf.set(qn("w:hAnsi"), FONT); rf.set(qn("w:cs"), FONT)
        for a in ("w:asciiTheme","w:hAnsiTheme","w:eastAsiaTheme","w:cstheme"):
            k=qn(a)
            if k in rf.attrib: del rf.attrib[k]
        h.paragraph_format.space_before = Pt(12 if lvl == 1 else 8); h.paragraph_format.space_after = Pt(6)
        h.paragraph_format.line_spacing = 1.5; h.paragraph_format.keep_with_next = True
        if lvl == 1: h.paragraph_format.page_break_before = True
    sec = d.sections[0]
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Cm(2.5)
    sec.different_first_page_header_footer = True
    fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER; page_field(fp)

    def c(text, size=12, bold=False, before=0, italic=False):
        p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(before)
        r = p.add_run(text); r.bold = bold; r.italic = italic; r.font.size = Pt(size); return p
    # title page
    c("YEREVAN STATE UNIVERSITY", 14, True)
    c("Faculty of Economics and Management")
    c("Master’s Educational Program in “Marketing”")
    c("APPLIED MANAGEMENT", 13, True, 90)
    c("Second Mid-Term Exam: Project Report", 12, False, 6, True)
    c(R["title"], 18, True, 30)
    c(R["subtitle"], 13, False, 8, True)
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(110); p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.line_spacing = 1.5
    p.add_run("Prepared by: ").bold = True; p.add_run(R["author"] + "\n")
    p.add_run("Program: ").bold = True; p.add_run("Marketing, Master’s, 1st year\n")
    p.add_run("Lecturer: ").bold = True; p.add_run("M. Arakelyan")
    c("Yerevan, 2026", 12, False, 70)
    d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    # TOC (static, with page numbers from a first render)
    p = d.add_paragraph(); r = p.add_run("Table of Contents"); r.bold = True; r.font.size = Pt(14)
    p.paragraph_format.space_after = Pt(8)
    heads = [(1, h) for h, _ in R["sections"]]
    toc = []
    for h, body in R["sections"]:
        toc.append((1, h))
        for b in body:
            if isinstance(b, (list, tuple)) and b[0] == "h2": toc.append((2, b[1]))
    toc.append((1, "References"))
    for lvl, h in toc:
        p = d.add_paragraph(); pf = p.paragraph_format
        pf.tab_stops.add_tab_stop(Cm(16), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        pf.left_indent = Cm(0 if lvl == 1 else 0.8); pf.line_spacing = 1.5
        run = p.add_run(h); run.bold = (lvl == 1)
        pg = (toc_pages or {}).get(h, "")
        p.add_run("\t" + str(pg))

    tcount = [0]
    def body_par(t):
        p = d.add_paragraph(t); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Cm(1.25); p.paragraph_format.space_after = Pt(6)
    for h, body in R["sections"]:
        d.add_heading(h, level=1)
        for b in body:
            if isinstance(b, str):
                if b.startswith("• "):
                    q = d.add_paragraph(style="List Bullet"); q.paragraph_format.space_after = Pt(3)
                    m = re.match(r"• \*\*(.+?)\*\*(.*)", b)
                    if m: q.add_run(m.group(1)).bold = True; q.add_run(m.group(2))
                    else: q.add_run(b[2:])
                    q.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                else:
                    body_par(b)
            elif b[0] == "h2":
                d.add_heading(b[1], level=2)
            elif b[0] == "table":
                _, cap, hdr, rows, widths = b
                tcount[0] += 1
                cp = d.add_paragraph(); cp.paragraph_format.space_before = Pt(6); cp.paragraph_format.keep_with_next = True
                rr = cp.add_run(f"Table {tcount[0]}. "); rr.bold = True; cp.add_run(cap).italic = True
                t = d.add_table(rows=1, cols=len(hdr)); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
                for i, x in enumerate(hdr):
                    cell = t.rows[0].cells[i]; cell.text = ""; run = cell.paragraphs[0].add_run(x); run.bold = True; run.font.size = Pt(10.5)
                    set_cell_bg(cell, "D9E2F3")
                for row in rows:
                    cs = t.add_row().cells
                    for i, x in enumerate(row):
                        cs[i].text = ""; pp = cs[i].paragraphs[0]; pp.paragraph_format.line_spacing = 1.0
                        m = re.match(r"\*\*(.+?)\*\*(.*)", x, re.S)
                        if m: rr = pp.add_run(m.group(1)); rr.bold = True; rr.font.size = Pt(10.5); r2 = pp.add_run(m.group(2)); r2.font.size = Pt(10.5)
                        else: rr = pp.add_run(x); rr.font.size = Pt(10.5)
                for row in t.rows:
                    for i, w in enumerate(widths): row.cells[i].width = Cm(w)
                    for cell in row.cells: cell.paragraphs[0].paragraph_format.line_spacing = 1.0
                for row in t.rows:
                    trPr = row._tr.get_or_add_trPr(); cs_ = OxmlElement("w:cantSplit"); trPr.append(cs_)
                for row in t.rows[:-1]:
                    for cell in row.cells: cell.paragraphs[0].paragraph_format.keep_with_next = True
                sp = d.add_paragraph(); sp.paragraph_format.space_after = Pt(4)
                src = d.paragraphs[-1]
                if len(b) > 5: pass
    d.add_heading("References", level=1)
    for ref in sorted(R["refs"]):
        p = d.add_paragraph(ref); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; p.paragraph_format.left_indent = Cm(1.25); p.paragraph_format.first_line_indent = Cm(-1.25)
        p.paragraph_format.space_after = Pt(4); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    # appendix: presentation summary
    if R.get("appendix", True):
        d.add_heading("Appendix. Key Findings for the Oral Presentation", level=1)
        for x in R["summary"]:
            q = d.add_paragraph(style="List Number"); q.add_run(x); q.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    cp = d.core_properties; cp.author = R["author"]; cp.last_modified_by = R["author"]; cp.title = R["title"]; cp.comments = ""
    d.save(out)

def pdf(docx, outdir):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", docx, "--outdir", outdir], capture_output=True)
    return os.path.join(outdir, os.path.basename(docx)[:-5] + ".pdf")

def find_pages(pdfp, names):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdfp], capture_output=True, text=True).stdout).group(1))
    res = {}
    for pg in range(3, n + 1):
        txt = subprocess.run(["pdftotext", "-f", str(pg), "-l", str(pg), "-layout", pdfp, "-"], capture_output=True, text=True).stdout
        lines = [re.sub(r"\s+", " ", l).strip() for l in txt.splitlines()]
        for h in names:
            if h not in res and any(l.startswith(h[:45]) for l in lines): res[h] = pg
    return res, n

if __name__ == "__main__":
    R = json.load(open(sys.argv[1])); out = sys.argv[2]; od = os.path.dirname(os.path.abspath(out))
    build(R, out)
    names = [h for h, _ in R["sections"]] + [b[1] for _, body in R["sections"] for b in body if isinstance(b, list) and b[0] == "h2"] + ["References"]
    pages, n = find_pages(pdf(out, od), names)
    build(R, out, pages)
    p = pdf(out, od); pages2, n2 = find_pages(p, names)
    print(n2, "pages", pages2 == pages, pages2)
