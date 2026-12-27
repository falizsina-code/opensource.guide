# -*- coding: utf-8 -*-
"""Shared layout helpers for the FOXSSON FET catalogues."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, PageBreak,
                                KeepTogether, Flowable)

# ---------------------------------------------------------------- fonts
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
pdfmetrics.registerFont(TTFont("DVS", f"{FONT_DIR}/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVS-B", f"{FONT_DIR}/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVS-M", f"{FONT_DIR}/DejaVuSansMono.ttf"))
pdfmetrics.registerFont(TTFont("DVS-M-B", f"{FONT_DIR}/DejaVuSansMono-Bold.ttf"))
pdfmetrics.registerFontFamily("DVS", normal="DVS", bold="DVS-B",
                              italic="DVS", boldItalic="DVS-B")

# ---------------------------------------------------------------- colours
NAVY = colors.HexColor("#0E5A44")     # deep corporate green (primary accent)
NAVY_2 = colors.HexColor("#17785C")
GREY = colors.HexColor("#5B6770")
LIGHT = colors.HexColor("#EAF2EE")
LINE = colors.HexColor("#C2D6CB")
ROW_ALT = colors.HexColor("#F3F7F4")
WHITE = colors.white
GOLD = colors.HexColor("#A8873B")

PAGE_W, PAGE_H = A4
M_L, M_R, M_T, M_B = 46, 46, 58, 52
CONTENT_W = PAGE_W - M_L - M_R

LOGO = "/home/user/opensource.guide/catalogs/assets/foxsson_logo.png"
LOGO_ASPECT = 830.0 / 99.0  # w/h


# ---------------------------------------------------------------- styles
def st(name, **kw):
    base = dict(fontName="DVS", fontSize=9.5, leading=13.5, textColor=colors.HexColor("#1D252B"),
                alignment=TA_JUSTIFY, spaceAfter=5, bulletFontName="DVS")
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "h1": st("h1", fontName="DVS-B", fontSize=14, leading=17, textColor=NAVY,
             spaceBefore=10, spaceAfter=6, alignment=TA_LEFT, keepWithNext=1),
    "h2": st("h2", fontName="DVS-B", fontSize=11, leading=14, textColor=NAVY_2,
             spaceBefore=8, spaceAfter=4, alignment=TA_LEFT, keepWithNext=1),
    "h3": st("h3", fontName="DVS-B", fontSize=9.8, leading=13, textColor=GREY,
             spaceBefore=6, spaceAfter=3, alignment=TA_LEFT, keepWithNext=1),
    "body": st("body"),
    "small": st("small", fontSize=8.3, leading=11.5, textColor=GREY),
    "cell": st("cell", fontSize=8.6, leading=11.2, alignment=TA_LEFT, spaceAfter=0),
    "cellb": st("cellb", fontName="DVS-B", fontSize=8.6, leading=11.2, alignment=TA_LEFT, spaceAfter=0),
    "cellc": st("cellc", fontSize=8.6, leading=11.2, alignment=TA_CENTER, spaceAfter=0),
    "head": st("head", fontName="DVS-B", fontSize=8.6, leading=11, textColor=WHITE,
               alignment=TA_LEFT, spaceAfter=0),
    "headc": st("headc", fontName="DVS-B", fontSize=8.6, leading=11, textColor=WHITE,
                alignment=TA_CENTER, spaceAfter=0),
    "bullet": st("bullet", leftIndent=13, bulletIndent=3, spaceAfter=2.5),
    "caption": st("caption", fontSize=8.2, leading=11, textColor=GREY, alignment=TA_CENTER,
                  spaceBefore=3, spaceAfter=8),
    "note": st("note", fontSize=8.4, leading=11.8, textColor=GREY, alignment=TA_LEFT),
    "cover_title": st("cover_title", fontName="DVS-B", fontSize=30, leading=34,
                      textColor=NAVY, alignment=TA_CENTER),
    "cover_sub": st("cover_sub", fontSize=13, leading=17, textColor=GREY, alignment=TA_CENTER),
    "cover_model": st("cover_model", fontName="DVS-B", fontSize=11, leading=14,
                      textColor=NAVY, alignment=TA_CENTER),
}


def P(text, style="body"):
    return Paragraph(text, S[style])


def bullets(items, style="bullet"):
    return [Paragraph(t, S[style], bulletText="•") for t in items]


def h1(text):
    return Paragraph(text, S["h1"])


def h2(text):
    return Paragraph(text, S["h2"])


# ---------------------------------------------------------------- tables
def make_table(rows, widths, header=True, align_center_cols=(), font_style="cell",
               header_style="head", pad=4.5, row_alt=True):
    """rows: list of list of str (first row header)."""
    data = []
    for r_i, row in enumerate(rows):
        line = []
        for c_i, cell in enumerate(row):
            if r_i == 0 and header:
                sty = S["headc"] if c_i in align_center_cols else S[header_style]
            else:
                if c_i in align_center_cols:
                    sty = S["cellc"]
                elif font_style == "cellb":
                    sty = S["cellb"]
                else:
                    sty = S[font_style]
            line.append(Paragraph(str(cell), sty))
        data.append(line)
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("GRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]
    if header:
        cmds += [("BACKGROUND", (0, 0), (-1, 0), NAVY)]
    if row_alt:
        start = 1 if header else 0
        for i in range(start, len(rows)):
            if (i - start) % 2 == 1:
                cmds.append(("BACKGROUND", (0, i), (-1, i), ROW_ALT))
    t.setStyle(TableStyle(cmds))
    return t


def table_title(text):
    return Paragraph(text, S["h3"])


# ---------------------------------------------------------------- flowables
class DrawingFlowable(Flowable):
    """Wrap a reportlab.graphics Drawing inside a platypus flowable."""

    def __init__(self, drawing, width, height, caption=None):
        super().__init__()
        self.drawing = drawing
        self.width = width
        self.height = height
        self.caption = caption

    def wrap(self, aw, ah):
        return (self.width, self.height)

    def draw(self):
        c = self.canv
        c.saveState()
        c.scale(self.width / float(self.drawing.width),
                self.height / float(self.drawing.height))
        self.drawing.drawOn(c, 0, 0)
        c.restoreState()


class CoverFlowable(Flowable):
    """Full-page cover drawn directly on the page canvas."""

    def __init__(self, logo, company, title, subtitle, model_lines, info_rows,
                 doc_no, accent=NAVY):
        super().__init__()
        self.logo = logo
        self.company = company
        self.title = title
        self.subtitle = subtitle
        self.model_lines = model_lines
        self.info_rows = info_rows
        self.doc_no = doc_no
        self.accent = accent

    def wrap(self, aw, ah):
        return (PAGE_W, PAGE_H)

    def draw(self):
        c = self.canv
        w, h = PAGE_W, PAGE_H
        accent = self.accent

        # top accent band
        c.setFillColor(accent)
        c.rect(0, h - 14, w, 14, stroke=0, fill=1)

        # bottom band
        c.setFillColor(accent)
        c.rect(0, 0, w, 54, stroke=0, fill=1)
        c.setFillColor(WHITE)
        c.setFont("DVS-B", 10)
        c.drawCentredString(w / 2.0, 30, self.company)
        c.setFont("DVS", 7.5)
        c.drawCentredString(w / 2.0, 16, "Technical Catalogue  |  " + self.doc_no)

        # logo
        lw = 250.0
        lh = lw / LOGO_ASPECT
        c.drawImage(self.logo, (w - lw) / 2.0, h - 160 - lh, width=lw, height=lh,
                    mask="auto")

        cx = w / 2.0
        c.setFillColor(NAVY)
        c.setFont("DVS-B", 21)
        c.drawCentredString(cx, h - 240, self.company)

        c.setFillColor(GREY)
        c.setFont("DVS", 9.5)
        c.drawCentredString(cx, h - 258, "Foxsson Energy Technology Co., Ltd.")

        c.setStrokeColor(accent)
        c.setLineWidth(1.1)
        c.line(cx - 130, h - 270, cx + 130, h - 270)

        c.setFillColor(NAVY)
        c.setFont("DVS-B", 29)
        c.drawCentredString(cx, h - 350, self.title)

        c.setFillColor(GREY)
        c.setFont("DVS", 12.5)
        c.drawCentredString(cx, h - 378, self.subtitle)

        # model box
        box_w, box_h = 430, 40
        box_y = h - 460
        c.setStrokeColor(accent)
        c.setLineWidth(1.2)
        c.roundRect(cx - box_w / 2.0, box_y, box_w, box_h, 4, stroke=1, fill=0)
        c.setFillColor(NAVY)
        c.setFont("DVS-B", 10.5)
        c.drawCentredString(cx, box_y + 24, self.model_lines[0])
        if len(self.model_lines) > 1:
            c.setFont("DVS", 9)
            c.setFillColor(GREY)
            c.drawCentredString(cx, box_y + 10, self.model_lines[1])

        # info table
        rows = self.info_rows
        col1, col2 = 190, 350
        y0 = box_y - 62
        rh = 24
        c.setStrokeColor(LINE)
        c.setLineWidth(0.6)
        for i, (k, v) in enumerate(rows):
            y = y0 - i * rh
            c.setFillColor(LIGHT)
            c.rect(cx - col1 / 2.0, y - rh + 8, col1, rh - 8, stroke=0, fill=1)
            c.rect(cx - col1 / 2.0 + col1, y - rh + 8, col2, rh - 8, stroke=0, fill=1)
            c.setFillColor(NAVY)
            c.setFont("DVS-B", 9)
            c.drawString(cx - col1 / 2.0 + 8, y - rh + 14, k)
            c.setFillColor(colors.HexColor("#1D252B"))
            c.setFont("DVS", 9)
            c.drawString(cx - col1 / 2.0 + col1 + 8, y - rh + 14, v)
        c.rect(cx - col1 / 2.0, y0 - len(rows) * rh + 8, col1 + col2,
               len(rows) * rh - 8, stroke=1, fill=0)


# ---------------------------------------------------------------- document
class CatalogDoc(BaseDocTemplate):
    def __init__(self, filename, header_left, header_right, doc_no, rev, title,
                 total_pages=None, **kw):
        super().__init__(filename, pagesize=A4,
                         leftMargin=M_L, rightMargin=M_R,
                         topMargin=M_T, bottomMargin=M_B,
                         title=title, author="FOXSSON FET", subject=title, **kw)
        self.header_left = header_left
        self.header_right = header_right
        self.doc_no = doc_no
        self.rev = rev
        self.total_pages = total_pages
        self.title = title

        cover_frame = Frame(0, 0, PAGE_W, PAGE_H, leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0, id="cover")
        content_frame = Frame(M_L, M_B, CONTENT_W, PAGE_H - M_T - M_B,
                              leftPadding=0, rightPadding=0, topPadding=0,
                              bottomPadding=0, id="content")

        self.addPageTemplates([
            PageTemplate(id="cover", frames=[cover_frame], onPage=self._cover_page),
            PageTemplate(id="content", frames=[content_frame], onPage=self._content_page),
        ])

    def _cover_page(self, canvas, doc):
        canvas.saveState()
        canvas.setFillColor(NAVY)
        canvas.rect(0, PAGE_H - 14, PAGE_W, 14, stroke=0, fill=1)
        canvas.restoreState()

    def _content_page(self, canvas, doc):
        canvas.saveState()
        # header
        lw = 96.0
        lh = lw / LOGO_ASPECT
        canvas.drawImage(self.logo if hasattr(self, "logo") else LOGO,
                         M_L, PAGE_H - 40 - lh, width=lw, height=lh, mask="auto")
        canvas.setFillColor(NAVY)
        canvas.setFont("DVS-B", 8.6)
        canvas.drawRightString(PAGE_W - M_R, PAGE_H - 34, "FOXSSON FET")
        canvas.setFillColor(GREY)
        canvas.setFont("DVS", 7.8)
        canvas.drawRightString(PAGE_W - M_R, PAGE_H - 46, self.header_right)
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.7)
        canvas.line(M_L, PAGE_H - 54, PAGE_W - M_R, PAGE_H - 54)
        # footer
        canvas.line(M_L, 44, PAGE_W - M_R, 44)
        canvas.setFillColor(GREY)
        canvas.setFont("DVS", 7.3)
        canvas.drawString(M_L, 32, f"Document No. {self.doc_no}  ·  Rev. {self.rev}")
        canvas.drawCentredString(PAGE_W / 2.0, 32, "© 2026 Foxsson Energy Technology Co., Ltd.")
        if self.total_pages:
            canvas.drawRightString(PAGE_W - M_R, 32,
                                   f"Page {canvas.getPageNumber()} of {self.total_pages}")
        else:
            canvas.drawRightString(PAGE_W - M_R, 32,
                                   f"Page {canvas.getPageNumber()}")
        canvas.restoreState()


def build(flowables, out_path, header_left, header_right, doc_no, rev, title):
    """Two-pass build so that 'Page x of y' is correct."""
    def _make(total):
        doc = CatalogDoc(out_path, header_left, header_right, doc_no, rev, title,
                         total_pages=total)
        doc.build(list(flowables))
        return doc

    import pymupdf
    _make(None)
    d = pymupdf.open(out_path)
    n = d.page_count
    d.close()
    _make(n)
    return out_path
