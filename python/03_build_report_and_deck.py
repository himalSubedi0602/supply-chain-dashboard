"""
Phase 8: make the first drafts of the Word report and the PowerPoint deck.

What it makes:
  - report/findings_report.docx       : 1-page report
  - presentation/capstone_deck.pptx   : 6 slides with speaker notes

All text and numbers come from report/FINDINGS.md.
The dashboard pictures come from powerbi/screenshots/.

These are drafts. Himal edits them by hand afterwards, so this script
will NOT overwrite a file that already exists.

Run from the project folder:
    .venv/bin/python python/03_build_report_and_deck.py
"""
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn as wqn
from docx.shared import Inches as WIn, Pt as WPt, RGBColor as WRGB
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.dml import MSO_THEME_COLOR as TC
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "powerbi" / "screenshots"
DOCX = ROOT / "report" / "findings_report.docx"
PPTX = ROOT / "presentation" / "capstone_deck.pptx"

# Same colors as the dashboard: navy and blue, with red only for "bad"
NAVY, BLUE, RED, TEAL, PALE, INK = "14213D", "1267C4", "C8323F", "1B8A70", "EEF3FA", "222B38"
CREDIT = ("Data: Constante, Silva and Pereira (2019), DataCo Smart Supply Chain, "
          "Mendeley Data, CC BY 4.0. Cleaned and translated for this project.")


# ---------------------------------------------------------------- Word report
def shade(cell, color):
    el = OxmlElement("w:shd")
    el.set(wqn("w:val"), "clear")
    el.set(wqn("w:color"), "auto")
    el.set(wqn("w:fill"), color)
    cell._tc.get_or_add_tcPr().append(el)


def build_report():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = WIn(8.5), WIn(11)
    sec.left_margin = sec.right_margin = WIn(0.85)
    sec.top_margin = sec.bottom_margin = WIn(0.75)

    def style(name, size, before, after, color=None, bold=None):
        st = doc.styles[name]
        st.font.name, st.font.size = "Calibri", WPt(size)
        fonts = st.element.get_or_add_rPr().get_or_add_rFonts()
        for key in list(fonts.attrib):       # drop theme fonts so Calibri is used
            if key.lower().endswith("theme"):
                del fonts.attrib[key]
        fonts.set(wqn("w:ascii"), "Calibri")
        fonts.set(wqn("w:hAnsi"), "Calibri")
        if color:
            st.font.color.rgb = WRGB.from_string(color)
        if bold is not None:
            st.font.bold = bold
        st.paragraph_format.space_before = WPt(before)
        st.paragraph_format.space_after = WPt(after)
        st.paragraph_format.line_spacing = 1.0

    style("Normal", 11, 0, 4)
    style("Title", 22, 0, 0, NAVY, True)
    style("Heading 1", 13, 8, 2, BLUE, True)
    style("List Bullet", 11, 0, 2)
    border = doc.styles["Title"].element.pPr.find(wqn("w:pBdr"))
    if border is not None:
        doc.styles["Title"].element.pPr.remove(border)

    doc.core_properties.title = "Supply Chain Performance: Findings Report"
    doc.core_properties.author = "Himal Subedi"

    doc.add_paragraph("Supply Chain Performance: Findings Report", style="Title")
    doc.add_paragraph("Himal Subedi · December 2026")

    doc.add_heading("Goal", 1)
    doc.add_paragraph("Find out why deliveries are late, which products make or lose money, "
                      "and what a company could do about both.")

    doc.add_heading("Data and method", 1)
    doc.add_paragraph(
        "The public DataCo dataset has 180,519 item rows from 65,752 orders (Jan 2015 to Jan 2018). "
        "I checked it in Python, explored a sample in Excel, cleaned it in Power Query, and built a "
        "star-schema model with 17 DAX measures and a 3-page dashboard in Power BI. Dashboard numbers "
        "were compared with separate Python calculations. Canceled orders are left out of delivery rates.")

    doc.add_heading("Findings and recommendations", 1)
    doc.add_paragraph("Overall, 57.3% of orders arrive late. Sales held steady at about $0.93M a month "
                      "through Sep 2017, with a 12.0% profit margin across all the data.")
    rows = [
        ("What I found", "The numbers", "What I recommend"),
        ("Shipping mode matters far more than region",
         "Late rates run from 39.8% to 100% by mode, but only 52.6% to 60.0% by region",
         "Fix First and Second Class before starting region projects"),
        ("First Class is always one day late",
         "All 9,602 orders were promised in 1 day and took 2",
         "Promise 2 days. On-time delivery would rise from 42.7% to 58.0%"),
        ("A few products make most of the profit",
         "8 of 118 products make 84.8%. The lowest 58 make 1.8%",
         "Protect supply of the top 8. Review the lowest earners"),
        ("Nearly 1 in 5 item sales loses money",
         "18.7% of rows lose $3.88M. The worst 3.5% of rows cause 53% of the losses",
         "Review those 6,301 sales first for pricing mistakes or unusual costs"),
    ]
    widths = [WIn(2.0), WIn(2.4), WIn(2.4)]
    table = doc.add_table(rows=len(rows), cols=3)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for col, w in zip(table.columns, widths):
        col.width = w
    for r, row in enumerate(rows):
        for c, text in enumerate(row):
            cell = table.cell(r, c)
            cell.width = widths[c]
            para = cell.paragraphs[0]
            para.paragraph_format.space_before = para.paragraph_format.space_after = WPt(2)
            run = para.add_run(text)
            run.bold = r == 0 or c == 0
            if r == 0:
                run.font.color.rgb = WRGB(255, 255, 255)
                shade(cell, NAVY)
    header = OxmlElement("w:tblHeader")
    table.rows[0]._tr.get_or_add_trPr().append(header)

    doc.add_heading("Limitations", 1)
    for text in (
        "The data looks computer-generated, so this shows a method, not facts about a real company.",
        "A 2-day promise would not make packages arrive sooner. Check how customers feel about it first.",
        "The data shows what goes together, not why. It gives no reasons for delays or losses.",
        "Data after Sep 2017 is incomplete, so trends stop there.",
    ):
        doc.add_paragraph(text, style="List Bullet")

    credit = doc.add_paragraph()
    credit.paragraph_format.space_before = WPt(6)
    run = credit.add_run(CREDIT)
    run.font.size = WPt(9)
    doc.settings.element.find(wqn("w:zoom")).set(wqn("w:percent"), "100")
    doc.save(DOCX)


# ------------------------------------------------------------ PowerPoint deck
def set_theme(prs):
    """Put our colors and font into the deck's theme, so it can be restyled in one place."""
    part = next(r.target_part for r in prs.slide_master.part.rels.values()
                if r.reltype.endswith("/theme"))
    from lxml import etree
    root = etree.fromstring(part.blob)
    ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
    colors = {"dk1": INK, "lt1": "FFFFFF", "dk2": NAVY, "lt2": PALE, "accent1": BLUE,
              "accent2": RED, "accent3": TEAL, "accent4": "8A94A6", "accent5": "5B9BE6", "accent6": "B9C3D3"}
    for name, value in colors.items():
        node = root.find(f".//a:clrScheme/a:{name}", ns)
        for child in list(node):
            node.remove(child)
        etree.SubElement(node, qn("a:srgbClr")).set("val", value)
    for kind in ("majorFont", "minorFont"):
        root.find(f".//a:{kind}/a:latin", ns).set("typeface", "Arial")  # on both Mac and Windows
    part._blob = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def register_notes(prs):
    """List the notes master in the presentation. python-pptx leaves this out,
    and then Keynote and the Mac preview can't open a deck with speaker notes."""
    part, pres = prs.part, prs.part._element
    if pres.find(qn("p:notesMasterIdLst")) is None:
        r_id = part.relate_to(part.notes_master_part, RT.NOTES_MASTER)
        lst = pres.makeelement(qn("p:notesMasterIdLst"), {})
        lst.append(lst.makeelement(qn("p:notesMasterId"), {qn("r:id"): r_id}))
        pres.find(qn("p:sldMasterIdLst")).addnext(lst)


def text(slide, x, y, w, h, paras, size=16, color=TC.TEXT_1, bold=False, after=0,
         align=None, anchor=MSO_ANCHOR.TOP, name=None):
    """Add a text box. Each item in paras is one paragraph."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        box.name = name
    tf = box.text_frame
    tf.word_wrap, tf.vertical_anchor = True, anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, item in enumerate([paras] if isinstance(paras, str) else paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(after)
        if align:
            p.alignment = align
        run = p.add_run()
        run.text = item
        run.font.size, run.font.bold = Pt(size), bold
        run.font.color.theme_color = color
    return box


def panel(slide, x, y, w, h, color=TC.BACKGROUND_2, shape=MSO_SHAPE.ROUNDED_RECTANGLE, name="Panel"):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.name = name
    s.fill.solid()
    s.fill.fore_color.theme_color = color
    s.line.fill.background()
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.04
    return s


def stat(slide, x, y, w, number, label, color):
    text(slide, x, y, w, 0.75, number, 44, color, True, name=f"Number {number}")
    text(slide, x, y + 0.77, w, 0.6, label, 16, name=f"Label {number}")


def picture(slide, file, x, y, w, alt):
    pic = slide.shapes.add_picture(str(SHOTS / file), Inches(x), Inches(y), width=Inches(w))
    pic._element.nvPicPr.cNvPr.set("descr", alt)
    pic.line.color.theme_color = TC.ACCENT_6
    return pic


def build_deck():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    prs.part._element.find(qn("p:sldSz")).attrib.pop("type", None)   # the template says 4:3
    set_theme(prs)
    prs.core_properties.title = "Supply Chain Performance"
    prs.core_properties.author = prs.core_properties.last_modified_by = "Himal Subedi"

    # One layout for all slides: the title position, size and color are set here only.
    layout = prs.slide_layouts.get_by_name("Title Only")
    for ph in list(layout.placeholders):
        if ph.placeholder_format.type == 1 or ph.placeholder_format.idx == 0:
            ph.left, ph.top, ph.width, ph.height = Inches(0.6), Inches(0.4), Inches(12.13), Inches(0.95)
            body = ph.text_frame._txBody
            body.bodyPr.set("anchor", "ctr")
            body.bodyPr.set("lIns", "0")
            lst = body.find(qn("a:lstStyle"))
            for child in list(lst):
                lst.remove(child)
            lvl = lst.makeelement(qn("a:lvl1pPr"), {"algn": "l"})
            rpr = lvl.makeelement(qn("a:defRPr"), {"sz": "3600", "b": "1"})
            fill = rpr.makeelement(qn("a:solidFill"), {})
            fill.append(fill.makeelement(qn("a:schemeClr"), {"val": "tx2"}))
            rpr.append(fill)
            lvl.append(rpr)
            lst.append(lvl)
        else:
            ph._element.getparent().remove(ph._element)
    # The default template is 4:3, so remove the unused layouts that no longer fit
    for other in list(prs.slide_layouts):
        if other.name != "Title Only":
            prs.slide_layouts.remove(other)
    for ph in prs.slide_master.placeholders:      # stretch the master to 16:9
        ph.left, ph.width = int(ph.left * 4 / 3), int(ph.width * 4 / 3)

    def new(title, notes):
        s = prs.slides.add_slide(layout)
        s.shapes.title.text_frame.text = title
        s.notes_slide.notes_text_frame.text = notes
        return s

    # 1. Problem and questions
    s = new("Why are orders late, and what drives profit?",
            "Hi, I'm Himal. I analyzed about 66,000 orders from a public supply chain dataset. "
            "More than half of the orders arrive late. I wanted to know why, and also where the profit comes from. "
            "These are the four questions I answered. The 90% target is my own assumption.")
    panel(s, 0.6, 1.7, 4.9, 4.9, TC.TEXT_2, name="Big number panel")
    text(s, 1.0, 2.25, 4.1, 1.5, "57.3%", 88, TC.BACKGROUND_1, True, name="Big number")
    text(s, 1.0, 3.9, 4.1, 0.9, "of orders arrive late", 28, TC.BACKGROUND_1, name="Big number label")
    text(s, 1.0, 4.95, 4.1, 1.1, "On-time delivery is 42.7%, against an assumed goal of 90%", 18,
         TC.BACKGROUND_1, name="Goal")
    qs = ["Why are deliveries late, and where is it worst?",
          "Which products make or lose money?",
          "How are sales and delivery changing?",
          "What actions would help most?"]
    for i, q in enumerate(qs):
        y = 1.85 + i * 1.02
        c = panel(s, 6.1, y, 0.6, 0.6, TC.ACCENT_1, MSO_SHAPE.OVAL, f"Circle {i+1}")
        c.text_frame.text = str(i + 1)
        c.text_frame.margin_left = c.text_frame.margin_right = 0
        p = c.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.runs[0].font.size, p.runs[0].font.bold = Pt(18), True
        p.runs[0].font.color.theme_color = TC.BACKGROUND_1
        text(s, 6.95, y, 5.78, 0.6, q, 20, anchor=MSO_ANCHOR.MIDDLE, name=f"Question {i+1}")
    text(s, 6.1, 6.2, 6.6, 0.4, "Himal Subedi · Supply Chain Performance Dashboard", 16, name="Author")

    # 2. Data and approach
    s = new("From 180,519 raw rows to a checked dashboard",
            "I started with a raw file of about 180,000 item rows. I checked it in Python, explored a sample in Excel, "
            "cleaned it with Power Query, connected the tables in a star schema, and built the dashboard in Power BI. "
            "The most important cleaning choice was leaving out canceled orders, because they were never delivered. "
            "Counting them would make the late rate look like 54.8% instead of 57.3%.")
    steps = [("Check", "Python", "Find problems in the raw data"),
             ("Explore", "Excel", "Pivot tables on a 5,000-row sample"),
             ("Clean", "Power Query", "Fix dates, names and extra spaces"),
             ("Model", "Power BI, DAX", "6 linked tables, 17 measures"),
             ("Show", "Power BI", "3 pages with slicers")]
    for i, (verb, tool, what) in enumerate(steps):
        x = 0.6 + i * 2.48
        panel(s, x, 1.75, 2.2, 2.35, name=f"Step {i+1}")
        text(s, x + 0.2, 1.95, 1.85, 0.5, verb, 24, TC.TEXT_2, True, name=f"Step {i+1} name")
        text(s, x + 0.2, 2.45, 1.85, 0.4, tool, 16, TC.ACCENT_1, True, name=f"Step {i+1} tool")
        text(s, x + 0.2, 2.95, 1.85, 1.0, what, 16, name=f"Step {i+1} detail")
        if i < 4:
            panel(s, x + 2.24, 2.82, 0.2, 0.22, TC.ACCENT_1, MSO_SHAPE.RIGHT_ARROW, f"Arrow {i+1}")
    facts = [("65,752", "orders, Jan 2015 to Jan 2018"),
             ("2,855", "canceled orders left out of delivery rates"),
             ("Sep 2017", "is where trends stop, because later data is incomplete")]
    for i, (n, l) in enumerate(facts):
        stat(s, 0.6 + i * 4.15, 4.6, 3.7, n, l, TC.TEXT_2)
    text(s, 0.6, 6.75, 12.1, 0.3, CREDIT, 12, name="Data credit")

    # 3. Delivery
    s = new("How it ships matters far more than where it ships",
            "This is the delivery page. In the table on the right of the dashboard, look down a column: regions are all similar. "
            "Look across a row: shipping modes are very different. First Class is late every time, because it is promised in "
            "1 day and always takes 2. First and Second Class are about a third of orders, but more than half of the late ones.")
    picture(s, "delivery.png", 0.6, 1.75, 8.2,
            "Delivery page of the dashboard. First Class is 100% late in every region.")
    text(s, 0.6, 6.5, 8.2, 0.4, "On-time delivery stayed at 42–43% every year, so this is not a new problem.", 16, name="Trend")
    stat(s, 9.2, 1.75, 3.53, "100%", "of First Class orders are late. Promised in 1 day, they take 2", TC.ACCENT_2)
    stat(s, 9.2, 3.45, 3.53, "54%", "of late orders are First or Second Class (35% of all orders)", TC.TEXT_2)
    stat(s, 9.2, 5.15, 3.53, "53–60%", "late in every region, so no region stands out", TC.TEXT_2)

    # 4. Profit
    s = new("Eight products make 85% of the profit",
            "This is the profit page. The chart at the top lines up products from most to least profit. "
            "After only 8 products, we already have 85% of the profit. "
            "I first thought we should cut the products with the biggest losses. But those are the same 8 products that earn the most, "
            "because they sell the most. A small number of very bad sales causes about half of the losses, so I would check those first.")
    picture(s, "product_profit.png", 4.53, 1.75, 8.2,
            "Product and profit page of the dashboard. The top 8 products reach 85% of profit.")
    text(s, 4.53, 6.5, 8.2, 0.4, "Sales held steady at about $0.93M a month through Sep 2017.", 16, name="Trend")
    stat(s, 0.6, 1.75, 3.53, "1.8%", "of profit comes from the 58 lowest-earning products", TC.TEXT_2)
    stat(s, 0.6, 3.45, 3.53, "18.7%", "of item sales lose money, $3.88M in total", TC.ACCENT_2)
    stat(s, 0.6, 5.15, 3.53, "53%", "of those losses come from just 6,301 sales", TC.ACCENT_2)

    # 5. Recommendations
    s = new("Start with the First Class promise",
            "I recommend four actions. The first is the simplest: promise First Class in 2 days. "
            "On-time delivery would go from about 43% to 58%. To be honest, packages would not arrive sooner. "
            "It only makes the promise true, so I would check with customers first. "
            "Then look into Second Class, protect the top 8 products, and review the worst sales.")
    recs = [("Promise First Class in 2 days, not 1", "All 9,602 orders already take exactly 2 days"),
            ("Find out why Second Class is slow", "80% are late: promised in 2 days, they take 4 on average"),
            ("Protect supply of the top 8 products", "Then review the lowest earners one by one"),
            ("Review the 6,301 worst sales", "Look for pricing mistakes or unusual costs")]
    for i, (a, b) in enumerate(recs):
        y = 1.75 + i * 1.25
        panel(s, 0.6, y, 7.2, 1.05, name=f"Action {i+1}")
        text(s, 0.85, y, 0.5, 1.05, str(i + 1), 32, TC.ACCENT_1, True, anchor=MSO_ANCHOR.MIDDLE, name=f"Action {i+1} number")
        text(s, 1.45, y + 0.14, 6.2, 0.42, a, 20, TC.TEXT_2, True, name=f"Action {i+1} title")
        text(s, 1.45, y + 0.57, 6.2, 0.36, b, 16, name=f"Action {i+1} reason")
    data = CategoryChartData(number_format='0.0"%"')
    data.categories = ["Today", "With a 2-day promise"]
    data.add_series("On-time delivery %", (42.7, 58.0))
    text(s, 8.3, 1.75, 4.43, 0.4, "On-time delivery", 20, TC.TEXT_2, True, name="Chart title")
    gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(8.3), Inches(2.2), Inches(4.43), Inches(3.6), data)
    gf.name = "On-time chart"
    gf._element.nvGraphicFramePr.cNvPr.set("descr", "On-time delivery: 42.7% today, 58.0% with a 2-day promise")
    ch = gf.chart
    ch.has_legend = ch.has_title = False
    ch.font.size = Pt(16)
    ch.value_axis.visible = ch.value_axis.has_major_gridlines = False
    ch.value_axis.minimum_scale, ch.value_axis.maximum_scale = 0, 70
    plot = ch.plots[0]
    plot.gap_width = 60
    plot.has_data_labels = True
    plot.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
    plot.data_labels.font.size, plot.data_labels.font.bold = Pt(24), True
    for i, color in enumerate((TC.ACCENT_4, TC.ACCENT_3)):
        pt = plot.series[0].points[i].format.fill
        pt.solid()
        pt.fore_color.theme_color = color
    text(s, 8.3, 5.9, 4.43, 0.7, "Assumes delivery times stay the same. Packages would not arrive sooner.", 14, name="Chart note")

    # 6. Limits and next steps
    s = new("What this can't tell us, and what comes next",
            "I want to be clear about the limits. The data looks computer-generated, so these are not facts about a real company. "
            "It also does not say why orders are late. With a real company, I would ask customers about the 2-day promise, "
            "follow some Second Class orders step by step, and check the worst sales with the pricing team. Thank you. Any questions?")
    cols = [("Limits", TC.BACKGROUND_2, TC.TEXT_2, TC.TEXT_1,
             ["The data looks computer-generated, so this shows a method, not facts about a real company",
              "It shows what goes together, not why orders are late",
              "Most months have orders from one market only, so markets can't be compared over time"]),
            ("Next steps", TC.TEXT_2, TC.BACKGROUND_1, TC.BACKGROUND_1,
             ["Ask customers how they feel about a 2-day First Class promise",
              "Follow Second Class orders to find where the extra days go",
              "Check the worst sales with the pricing team"])]
    for i, (head, bg, hc, tc, items) in enumerate(cols):
        x = 0.6 + i * 6.215
        panel(s, x, 1.75, 5.915, 4.9, bg, name=head)
        text(s, x + 0.4, 2.1, 5.1, 0.5, head, 28, hc, True, name=f"{head} heading")
        text(s, x + 0.4, 2.95, 5.1, 3.4, items, 20, tc, after=14, name=f"{head} list")
    register_notes(prs)
    prs.save(PPTX)


if __name__ == "__main__":
    for path, build in ((DOCX, build_report), (PPTX, build_deck)):
        if path.exists():
            print(f"Skipped, already exists: {path.relative_to(ROOT)}")
        else:
            path.parent.mkdir(exist_ok=True)
            build()
            print(f"Made {path.relative_to(ROOT)}")
