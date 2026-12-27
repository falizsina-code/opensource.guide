# -*- coding: utf-8 -*-
"""Engineering drawings for the FOXSSON FET catalogues.

Drawings are styled as CAD-produced sheets: zone border, title block,
dimension lines with arrowheads, centre lines, hatching and balloons.
Importing `common` first registers the DejaVu fonts used by the drawings.
"""

import math

from reportlab.graphics.shapes import (Drawing, Group, Rect, Circle, Line, String,
                                       Polygon, PolyLine)
from reportlab.lib import colors

import common  # noqa: F401  (registers fonts, defines palette)

INK = colors.HexColor("#1D252B")     # object / geometry lines
GREY = colors.HexColor("#5B6770")    # dimension text, secondary lines
GREEN = common.NAVY                  # corporate accent (title block, stamps)
LINEC = colors.HexColor("#9FB0BA")   # thin construction lines
WHITE = colors.white
LIGHT = common.LIGHT
FILL = colors.HexColor("#E7EEEA")    # section / component fill

OBJ = 1.25    # object line weight
THIN = 0.55   # dimension / extension line weight
SYM = 0.85    # symbol line weight


def T(x, y, s, size=6.4, font="DVS", color=INK, anchor="start"):
    t = String(x, y, s, fontName=font, fontSize=size, fillColor=color)
    t.textAnchor = anchor
    return t


def L(x1, y1, x2, y2, w=OBJ, color=INK, dash=None):
    l = Line(x1, y1, x2, y2)
    l.strokeWidth = w
    l.strokeColor = color
    if dash:
        l.strokeDashArray = dash
    return l


def R(x, y, w, h, fill=None, stroke=INK, sw=OBJ, dash=None):
    r = Rect(x, y, w, h, strokeWidth=sw)
    r.fillColor = fill if fill is not None else None
    r.strokeColor = stroke
    if dash:
        r.strokeDashArray = dash
    return r


def C(x, y, r, fill=WHITE, stroke=INK, sw=SYM):
    c = Circle(x, y, r, strokeWidth=sw)
    c.fillColor = fill
    c.strokeColor = stroke
    return c


CENTER_DASH = [7, 2.4, 1.6, 2.4]
HIDDEN_DASH = [4, 2]


def centreline(d, x1, y1, x2, y2):
    d.add(L(x1, y1, x2, y2, w=0.4, color=GREY, dash=CENTER_DASH))


def hiddenline(d, x1, y1, x2, y2):
    d.add(L(x1, y1, x2, y2, w=0.5, color=GREY, dash=HIDDEN_DASH))


def arrowhead(d, x, y, dx, dy, size=6.5, color=INK):
    """Filled drafting arrowhead pointing along (dx, dy)."""
    n = math.hypot(dx, dy)
    ux, uy = dx / n, dy / n
    px, py = -uy, ux
    d.add(Polygon([x, y,
                   x - size * ux + size * 0.28 * px, y - size * uy + size * 0.28 * py,
                   x - size * ux - size * 0.28 * px, y - size * uy - size * 0.28 * py],
                  fillColor=color, strokeColor=color, strokeWidth=0.1))


def dim_line(d, x1, y1, x2, y2, inside=True):
    """Dimension line with arrowheads at both ends."""
    d.add(L(x1, y1, x2, y2, w=THIN, color=GREY))
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy)
    ux, uy = dx / n, dy / n
    if inside:
        arrowhead(d, x1, y1, ux, uy, color=GREY)
        arrowhead(d, x2, y2, -ux, -uy, color=GREY)
    else:
        arrowhead(d, x1, y1, -ux, -uy, color=GREY)
        arrowhead(d, x2, y2, ux, uy, color=GREY)


def dim_h(d, xa, xb, y, text, ya, yb, size=6.0, outside=False):
    """Horizontal dimension: extension lines from (xa,ya)/(xb,yb) down to y."""
    d.add(L(xa, ya, xa, y + (2.5 if ya > y else -2.5), w=THIN, color=GREY))
    d.add(L(xb, yb, xb, y + (2.5 if yb > y else -2.5), w=THIN, color=GREY))
    dim_line(d, xa, y, xb, y, inside=not outside)
    cx = (xa + xb) / 2.0
    d.add(T(cx, y + 2.0, text, size=size, font="DVS-B", color=INK, anchor="middle"))


def dim_v(d, ya, yb, x, text, xa, xb, size=6.0, outside=False):
    """Vertical dimension: extension lines from (xa,ya)/(xb,yb) across to x."""
    d.add(L(xa, ya, x + (2.5 if xa > x else -2.5), ya, w=THIN, color=GREY))
    d.add(L(xb, yb, x + (2.5 if xb > x else -2.5), yb, w=THIN, color=GREY))
    dim_line(d, x, ya, x, yb, inside=not outside)
    cy = (ya + yb) / 2.0
    d.add(T(x + 3.0, cy - 2.0, text, size=size, font="DVS-B", color=INK))


def dim_dia(d, cx, cy, r, text, size=6.0):
    """Diameter dimension drawn horizontally across a circular feature."""
    dim_line(d, cx - r, cy, cx + r, cy)
    d.add(T(cx + r + 4, cy - 2.0, text, size=size, font="DVS-B", color=INK))


def leader(d, x, y, tx, ty, text=None, side=1, size=5.6):
    """Leader line with start arrow to feature (x,y), landing at (tx,ty)."""
    arrowhead(d, x, y, tx - x, ty - y, size=5.0, color=GREY)
    d.add(L(x, y, tx, ty, w=THIN, color=GREY))
    if text:
        if side >= 0:
            d.add(T(tx + 3, ty - 2.0, text, size=size, color=GREY))
        else:
            d.add(T(tx - 3, ty - 2.0, text, size=size, color=GREY, anchor="end"))


def hatch(d, x, y, w, h, step=3.4, color=GREY):
    """45-degree section hatching clipped to the rectangle."""
    i = x - h
    while i < x + w:
        xa = max(x, i)
        ya = y + (xa - i)
        xb = min(x + w, i + h)
        yb = y + (xb - i)
        if xb > xa + 0.4:
            d.add(L(xa, ya, xb, yb, w=0.45, color=color))
        i += step


def balloon(d, x, y, n, tx=None, ty=None):
    """Numbered drafting balloon with an optional leader."""
    d.add(C(x, y, 7, fill=WHITE, stroke=INK, sw=SYM))
    d.add(T(x, y - 2.1, str(n), size=6.0, font="DVS-B", color=INK, anchor="middle"))
    if tx is not None:
        arrowhead(d, tx, ty, x - tx, y - ty, size=5.0, color=GREY)
        d.add(L(x, y - 7, tx, ty, w=THIN, color=GREY))


def junction(d, x, y):
    d.add(C(x, y, 1.7, fill=INK, stroke=INK, sw=0.2))


def sheet_frame(d, W, H, cols=8, rows=5):
    """CAD sheet border with zone grid (columns 1..N, rows A..E)."""
    d.add(R(4, 4, W - 8, H - 8, sw=1.6))
    d.add(R(14, 14, W - 28, H - 28, sw=0.7))
    cw, rh = (W - 28) / float(cols), (H - 28) / float(rows)
    for i in range(cols + 1):
        x = 14 + i * cw
        tick = L(x, H - 14, x, H - 9, w=0.5, color=GREY)
        d.add(tick)
        d.add(L(x, 9, x, 14, w=0.5, color=GREY))
        if i < cols:
            d.add(T(x + cw / 2, H - 12.4, str(i + 1), size=5.0, color=GREY,
                    anchor="middle"))
            d.add(T(x + cw / 2, 6.6, str(i + 1), size=5.0, color=GREY, anchor="middle"))
    for j in range(rows + 1):
        y = 14 + j * rh
        d.add(L(9, y, 14, y, w=0.5, color=GREY))
        d.add(L(W - 14, y, W - 9, y, w=0.5, color=GREY))
        if j < rows:
            d.add(T(11.5, y + rh / 2 - 1.8, chr(ord("A") + j), size=5.0, color=GREY,
                    anchor="middle"))
            d.add(T(W - 11.5, y + rh / 2 - 1.8, chr(ord("A") + j), size=5.0,
                    color=GREY, anchor="middle"))


def title_block(d, x, y, w, h, title, dwg_no, scale, sheet="1 OF 1",
                company="FOXSSON FET", legal="Foxsson Energy Technology Co., Ltd.",
                date="DECEMBER 2026", proj="TUBING REEL PACKAGE"):
    """Standard CAD title block (bottom-right of the sheet)."""
    # outer cell + inner rule
    d.add(R(x, y, w, h, sw=1.2))
    r1, r2, r3 = h * 0.30, h * 0.52, h * 0.74   # internal row tops
    # row 1 — company band (green accent)
    d.add(R(x, y + r3, w, h - r3, fill=GREEN, sw=0))
    d.add(T(x + w / 2, y + r3 + (h - r3) / 2 - 2.2, company, size=9.5, font="DVS-B",
            color=WHITE, anchor="middle"))
    d.add(T(x + w / 2, y + r3 + (h - r3) / 2 - 11, legal, size=4.8, color=WHITE,
            anchor="middle"))
    # rows separated
    d.add(L(x, y + r3, x + w, y + r3, w=1.0))
    d.add(L(x, y + r2, x + w, y + r2, w=0.7))
    d.add(L(x, y + r1, x + w, y + r1, w=0.7))
    # row 2 — drawing title
    d.add(T(x + 5, y + r2 + (r3 - r2) / 2 - 2.4, title, size=7.4, font="DVS-B",
            color=INK, anchor="middle" if False else "start"))
    # row 3 — drawn / checked / approved
    cw3 = w / 3.0
    for i in range(1, 3):
        d.add(L(x + i * cw3, y + r1, x + i * cw3, y + r2, w=0.6))
    for i, (k, v) in enumerate([("DRAWN", "Tech. Documentation"),
                                ("CHECKED", "Engineering"),
                                ("APPROVED", "Engineering")]):
        cx0 = x + i * cw3
        d.add(T(cx0 + 4, y + r1 + 10, k, size=4.6, color=GREY))
        d.add(T(cx0 + 4, y + r1 + 3.2, v, size=5.4, color=INK))
    # row 4 — scale / date / dwg no / rev / sheet
    cw4 = [w * 0.16, w * 0.24, w * 0.34, w * 0.12, w * 0.14]
    cxx = x
    bounds = []
    for frac in cw4:
        cxx_next = cxx + frac
        bounds.append((cxx, cxx_next))
        if cxx_next < x + w - 0.5:
            d.add(L(cxx_next, y, cxx_next, y + r1, w=0.6))
        cxx = cxx_next
    cells = [("SCALE", scale), ("DATE", date), ("DWG NO.", dwg_no), ("REV", "A"),
             ("SHEET", sheet)]
    for (bx0, bx1), (k, v) in zip(bounds, cells):
        d.add(T(bx0 + 4, y + r1 - 8.5, k, size=4.6, color=GREY))
        if k == "DWG NO.":
            d.add(T((bx0 + bx1) / 2, y + 4, v, size=6.6, font="DVS-B", color=GREEN,
                    anchor="middle"))
        else:
            d.add(T((bx0 + bx1) / 2, y + 4, v, size=5.6, color=INK, anchor="middle"))
    # projection note above title block
    d.add(T(x, y + h + 5, "THIRD ANGLE PROJECTION · DIMENSIONS IN mm (in) UNLESS NOTED",
            size=5.0, color=GREY))


def notes_block(d, x, y_top, notes, title="NOTES:", width=250, gap=9.5, size=5.8):
    d.add(T(x, y_top, title, size=6.4, font="DVS-B", color=INK))
    yy = y_top - gap
    for i, n in enumerate(notes, start=1):
        lines = 1
        d.add(T(x, yy, "%d.  %s" % (i, n), size=size, color=INK))
        yy -= gap
    return yy


# ---------------------------------------------------------- ISO-style symbols
def sym_pump(x, y, r=12):
    g = Group()
    g.add(C(x, y, r, sw=SYM))
    g.add(Polygon([x - 5, y + 5, x - 5, y - 5, x + 6, y], fillColor=INK,
                  strokeColor=INK, strokeWidth=0.2))
    return g


def sym_motor(x, y, r=12):
    g = Group()
    g.add(C(x, y, r, sw=SYM))
    g.add(Polygon([x + 5, y + 5, x + 5, y - 5, x - 6, y], fillColor=WHITE,
                  strokeColor=INK, strokeWidth=SYM))
    return g


def sym_valve(x, y, w=34, h=20):
    g = Group()
    g.add(R(x - w / 2, y - h / 2, w, h, sw=SYM))
    g.add(L(x - w / 6, y - h / 2, x - w / 6, y + h / 2, w=0.6))
    g.add(L(x + w / 6, y - h / 2, x + w / 6, y + h / 2, w=0.6))
    return g


def sym_cylinder(x, y, w=36, h=18):
    g = Group()
    g.add(R(x - w / 2, y - h / 2, w, h, sw=SYM))
    g.add(L(x - 2, y - h / 2, x - 2, y + h / 2, w=1.0))
    g.add(L(x - 2, y, x + w / 2 + 12, y, w=1.3))
    return g


def sym_accumulator(x, y, r=8, label=True):
    g = Group()
    g.add(C(x, y, r, sw=SYM))
    g.add(L(x - r, y - 2, x + r, y - 2, w=0.8))
    if label:
        g.add(T(x, y + r + 3, "N₂", size=5.0, font="DVS-B", color=GREY,
                anchor="middle"))
    return g


def sym_filter(x, y, w=10, h=16):
    g = Group()
    g.add(R(x - w / 2, y - h / 2, w, h, sw=SYM))
    g.add(L(x, y - h / 2, x, y + h / 2, w=0.6, dash=[1.6, 1.6]))
    return g


def sym_cooler(x, y, w=34, h=18):
    g = Group()
    g.add(R(x - w / 2, y - h / 2, w, h, sw=SYM))
    pts = []
    n = 5
    for i in range(n + 1):
        px = x - w / 2 + 5 + i * (w - 10) / float(n)
        py = y - 4 if i % 2 == 0 else y + 4
        pts += [px, py]
    g.add(PolyLine(pts, strokeColor=INK, strokeWidth=0.8))
    return g


def sym_relief(x, y, w=12, h=16):
    g = Group()
    g.add(R(x - w / 2, y - h / 2, w, h, sw=SYM))
    g.add(L(x - w / 2 + 2, y + h / 2 - 2, x + w / 2 - 2, y - h / 2 + 2, w=0.7))
    return g


# =====================================================================
# Hydraulic schematic — diesel power pack (CAD sheet 520 × 700)
# =====================================================================
def hydraulic_schematic():
    W, H = 520, 700
    d = Drawing(W, H)
    sheet_frame(d, W, H, cols=8, rows=6)

    # ---- engine + transfer case (top area)
    d.add(R(34, H - 102, 118, 40, fill=LIGHT, sw=SYM))
    d.add(T(93, H - 80, "CAT C15", size=8.2, font="DVS-B", color=INK, anchor="middle"))
    d.add(T(93, H - 92, "540 HP @ 2,100 RPM", size=6.0, color=GREY, anchor="middle"))
    d.add(R(176, H - 102, 122, 40, fill=LIGHT, sw=SYM))
    d.add(T(237, H - 80, "FUNK / STABLE", size=7.4, font="DVS-B", color=INK,
            anchor="middle"))
    d.add(T(237, H - 92, "TRANSFER CASE", size=6.0, color=GREY, anchor="middle"))
    dim_line(d, 152, H - 82, 176, H - 82)
    arrowhead(d, 176, H - 82, 1, 0, size=5.5)
    d.add(T(320, H - 82, "SAE No. 1 FLYWHEEL HOUSING", size=5.4, color=GREY))

    # PTO vertical drive line
    pto_x = 237
    d.add(L(pto_x, H - 102, pto_x, 178, w=1.0))
    d.add(T(pto_x + 5, H - 114, "PUMP DRIVE", size=5.4, color=GREY))

    # suction header
    suc_x = 200
    d.add(L(suc_x, 106, suc_x, H - 146, w=0.9, color=GREY))
    d.add(sym_filter(suc_x, 118))
    d.add(T(suc_x + 8, 130, "SUCTION STRAINER", size=4.8, color=GREY))

    # reservoir (kept clear of the title-block zone on the right)
    d.add(R(30, 62, 300, 34, fill=LIGHT, sw=SYM))
    d.add(T(180, 82, "HYDRAULIC RESERVOIR", size=7.0, font="DVS-B", color=INK,
            anchor="middle"))
    d.add(T(180, 71, "suction strainers · clean-out covers · drain / isolation valves · level & temperature indicators",
            size=4.5, color=GREY, anchor="middle"))
    d.add(L(34, 70, 326, 70, w=0.4, color=GREY, dash=[6, 2.4]))

    # return header
    ret_x = 486
    d.add(L(ret_x, 180, ret_x, 102, w=0.6, color=GREY, dash=[3, 2.2]))
    d.add(sym_filter(ret_x, 164))
    d.add(sym_cooler(ret_x, 132))
    d.add(T(ret_x - 7, 176, "RETURN FILTER", size=4.8, color=GREY, anchor="end"))
    d.add(T(ret_x - 7, 122, "AIR-TO-OIL COOLER", size=4.8, color=GREY, anchor="end"))

    # rows: (y, code, name, flow, kind, act_label, extra)
    rows = [
        (H - 168, "P1", "INJECTOR PUMP", "closed loop",
         "motor", "INJECTOR DRIVE", "stepless speed regulation"),
        (H - 224, "P2", "REEL PUMP", "32 gpm @ 2,500 psi",
         "motor", "REEL DRIVE", "pressure-limited outlet"),
        (H - 280, "P3", "LEVELWIND PUMP", "19 gpm @ 2,500 psi",
         "motor", "LEVELWIND DRIVE", "pressure-limited outlet"),
        (H - 336, "P4", "FAN PUMP", "15 gpm",
         "motor", "COOLING FAN", "air-to-oil heat exchanger"),
        (H - 392, "P5", "BOP PUMP", "15 gpm @ 3,000 psi",
         "accum", "BOP CIRCUIT", "4 × 10 US gal · PED"),
        (H - 448, "P6", "PRIORITY PUMP", "15 gpm @ 3,000 psi",
         "accum1", "PRIORITY", "1 × 2.5 US gal · PED"),
        (H - 504, "P7", "AUXILIARY PUMP", "32 gpm @ 2,500 psi",
         "aux", "AUX. OUTLETS", "quick-connect, 1 circuit at a time"),
    ]

    line_no = 201
    for (y, code, name, flow, kind, act_label, extra) in rows:
        # branch from pump drive
        d.add(L(pto_x, y, 246, y, w=0.7))
        d.add(sym_pump(246, y))
        d.add(T(246, y + 15, code, size=7.0, font="DVS-B", color=INK, anchor="middle"))
        d.add(T(246, y - 22, name, size=5.8, font="DVS-B", color=INK, anchor="middle"))
        # suction branch with junction dot
        d.add(L(suc_x, y, 234, y, w=0.6, color=GREY))
        junction(d, suc_x, y)
        # pressure line to valve with line number
        d.add(L(258, y, 285, y, w=0.8))
        arrowhead(d, 285, y, 27, 0, size=5.5)
        d.add(T(271, y + 5.4, str(line_no), size=4.4, color=GREY, anchor="middle"))
        line_no += 1
        d.add(sym_valve(302, y))
        d.add(T(302, y + 15, flow, size=5.4, color=GREY, anchor="middle"))
        # relief (pressure-limited circuits) with dash-dot pilot line
        if code in ("P2", "P3", "P7"):
            d.add(L(302, y + 10, 302, y + 21, w=0.5, color=GREY, dash=CENTER_DASH))
            d.add(sym_relief(302, y + 27))
        # valve to actuator
        if kind == "motor":
            d.add(L(319, y, 380, y, w=0.8))
            d.add(sym_motor(392, y))
            d.add(T(392, y + 17, act_label, size=5.8, font="DVS-B", color=INK,
                    anchor="middle"))
            d.add(T(392, y - 22, extra, size=5.0, color=GREY, anchor="middle"))
            d.add(L(404, y - 12, ret_x, y - 12, w=0.6, color=GREY, dash=[3, 2.2]))
            junction(d, ret_x, y - 12)
        elif kind == "accum":
            d.add(L(319, y, 330, y, w=0.8))
            for i in range(4):
                d.add(sym_accumulator(338 + i * 18, y, r=6, label=(i == 0)))
            d.add(sym_cylinder(430, y))
            d.add(T(430, y + 17, act_label, size=5.8, font="DVS-B", color=INK,
                    anchor="middle"))
            d.add(T(420, y - 22, extra, size=5.0, color=GREY, anchor="middle"))
            d.add(L(452, y, ret_x, y, w=0.6, color=GREY, dash=[3, 2.2]))
            junction(d, ret_x, y)
        elif kind == "accum1":
            d.add(L(319, y, 340, y, w=0.8))
            d.add(sym_accumulator(350, y, r=8))
            d.add(R(398, y - 10, 82, 20, sw=SYM))
            d.add(T(439, y + 2, act_label, size=5.6, font="DVS-B", color=INK,
                    anchor="middle"))
            d.add(T(439, y - 22, extra, size=5.0, color=GREY, anchor="middle"))
            d.add(L(480, y, ret_x, y, w=0.6, color=GREY, dash=[3, 2.2]))
            junction(d, ret_x, y)
        elif kind == "aux":
            d.add(L(319, y, 379, y, w=0.8))
            d.add(sym_valve(392, y, w=26, h=16))
            d.add(T(392, y + 17, act_label, size=5.8, font="DVS-B", color=INK,
                    anchor="middle"))
            d.add(T(392, y - 22, extra, size=5.0, color=GREY, anchor="middle"))
            d.add(L(405, y, ret_x, y, w=0.6, color=GREY, dash=[3, 2.2]))
            junction(d, ret_x, y)
        # return header vertical
        d.add(L(ret_x, y - 12, ret_x, y, w=0.6, color=GREY))

    # legend (bottom-left, clear of all circuit rows)
    lx, ly, lw, lh = 34, 108, 150, 74
    d.add(R(lx, ly, lw, lh, fill=WHITE, stroke=LINEC, sw=0.7))
    d.add(T(lx + 8, ly + lh - 10, "LEGEND", size=6.0, font="DVS-B", color=GREEN))
    items = [
        (sym_pump, "Pump"),
        (sym_motor, "Motor"),
        (sym_valve, "Directional valve"),
        (sym_cylinder, "Cylinder"),
        (sym_accumulator, "Accumulator (N₂)"),
        (sym_filter, "Filter"),
        (sym_cooler, "Cooler"),
        (sym_relief, "Relief valve"),
    ]
    for i, (fn, label) in enumerate(items):
        col = i % 2
        row = i // 2
        ix = lx + 12 + col * 76
        iy = ly + lh - 24 - row * 12
        if fn in (sym_pump, sym_motor):
            g = fn(ix, iy, r=5)
        elif fn is sym_accumulator:
            g = fn(ix, iy, r=5, label=False)
        elif fn is sym_valve:
            g = fn(ix, iy, w=17, h=10)
        elif fn is sym_cylinder:
            g = fn(ix, iy, w=16, h=10)
        elif fn is sym_cooler:
            g = fn(ix, iy, w=17, h=10)
        else:
            g = fn(ix, iy, w=9, h=11)
        d.add(g)
        off = 23 if fn is sym_cylinder else 11
        d.add(T(ix + off, iy - 1.8, label, size=5.0, color=INK))

    # title block (bottom-right)
    title_block(d, 270, 20, 244, 62,
                "HYDRAULIC SCHEMATIC — DIESEL POWER PACK", "FX-PP-HS-001",
                "NTS", proj="DIESEL POWER PACK")
    return d
# =====================================================================
# Tubing reel package — general arrangement (CAD sheet 520 × 640)
# =====================================================================
def reel_layout():
    W, H = 520, 640
    d = Drawing(W, H)
    sheet_frame(d, W, H, cols=8, rows=5)

    # ---------------- PLAN VIEW (top-left) ----------------
    d.add(T(34, H - 34, "PLAN VIEW", size=7.6, font="DVS-B", color=INK))
    d.add(T(34, H - 42, "SCALE 1 : 22", size=5.2, color=GREY))
    s = 0.046
    sx, sy = 36, 380
    sw, sh = 4800 * s, 2500 * s                    # 220.8 × 115
    cx, cy = sx + sw / 2.0, sy + sh / 2.0          # 146.4 · 437.5

    d.add(R(sx, sy, sw, sh, fill=colors.HexColor("#FBFCFB"), sw=OBJ))
    # reel: flange bars + wrap band + core band
    rl, rw = 3429 * s, 1778 * s                    # 157.7 × 81.8
    fl = 6.5
    d.add(R(cx - rl / 2, cy + rw / 2 - fl, rl, fl, fill=FILL, sw=0.7))
    d.add(R(cx - rl / 2, cy - rw / 2, rl, fl, fill=FILL, sw=0.7))
    d.add(R(cx - rl / 2, cy - rw / 2 + fl, rl, rw - 2 * fl, fill=FILL, sw=0.7))
    d.add(R(cx - 2134 * s / 2, cy - rw / 2 + fl, 2134 * s, rw - 2 * fl,
            fill=WHITE, sw=0.7))
    centreline(d, sx + 12, cy, sx + sw - 12, cy)
    centreline(d, cx, cy - rw / 2 - 6, cx, cy + rw / 2 + 6)

    # drive (left side)
    d.add(R(42, cy - 20, 24, 40, fill=LIGHT, sw=SYM))
    # guide arm (right of reel)
    d.add(R(232, cy - 8, 30, 16, fill=LIGHT, sw=SYM))
    # skid-base strip items
    d.add(R(42, 383, 28, 11, fill=WHITE, sw=0.7))            # lube tank
    d.add(R(214, 383, 24, 11, fill=WHITE, sw=0.7))           # quick-connect panel
    for lx0 in (100, 168):                                    # ladders with rungs
        d.add(R(lx0, 486, 30, 8, fill=WHITE, sw=0.7))
        for rx in range(1, 4):
            d.add(L(lx0 + rx * 7.5, 486, lx0 + rx * 7.5, 494, w=0.5))
    d.add(R(70, 383, 32, 9, fill=WHITE, sw=0.7, dash=HIDDEN_DASH))   # pockets
    d.add(R(180, 383, 32, 9, fill=WHITE, sw=0.7, dash=HIDDEN_DASH))
    for (bx, by) in ((40, 384), (253, 384), (40, 491), (253, 491)):
        d.add(C(bx, by, 3.5, sw=SYM))                         # lifting lugs

    # balloons
    balloon(d, 54, 470, 1, 54, 458)
    balloon(d, 120, 498, 2, 120, 479)
    balloon(d, 284, 437, 3, 262, 437)
    balloon(d, 46, 366, 4, 52, 382)
    balloon(d, 100, 366, 7, 100, 382)
    balloon(d, 248, 366, 5, 240, 382)
    balloon(d, 183, 505, 6, 183, 495)
    balloon(d, 262, 498, 8, 253, 491)

    # dimensions
    dim_h(d, sx, sx + sw, 356, "4,800 (15.7 ft)", sy, sy)
    dim_v(d, sy, sy + sh, 272, "2,500 (98.4 in)", sx + sw, sx + sw)
    dim_h(d, cx - rl / 2, cx + rl / 2, 528, "Ø 3,429 (135 in)",
          cy + rw / 2, cy + rw / 2, size=5.4)

    # ---------------- SIDE ELEVATION (top-right) ----------------
    d.add(T(330, H - 34, "SIDE ELEVATION", size=7.6, font="DVS-B", color=INK))
    d.add(T(330, H - 42, "SCALE 1 : 26", size=5.2, color=GREY))
    e = 0.038
    ex, ey = 304, 388
    el, eh = 4800 * e, 3500 * e                    # 182.4 × 133
    ccx, ccy = ex + el / 2.0, ey + eh / 2.0        # 395.2 · 454.5
    cr = 3429 * e / 2.0                            # 65.1

    # skid base with hatched end rails
    d.add(R(ex - 14, ey - 12, el + 28, 12, fill=FILL, sw=SYM))
    hatch(d, ex - 14, ey - 12, 26, 12)
    hatch(d, ex + el - 12, ey - 12, 26, 12)
    d.add(T(ccx, ey - 8.6, "SKID BASE — DRIP PAN WITH DRAIN PORT", size=4.6,
            color=INK, anchor="middle"))
    # reel body: flange + wrap + core
    d.add(C(ccx, ccy, cr, fill=colors.HexColor("#FBFCFB"), sw=OBJ))
    d.add(C(ccx, ccy, cr * 0.62, fill=FILL, sw=0.7))
    d.add(C(ccx, ccy, cr * 0.42, fill=WHITE, sw=0.7))
    d.add(C(ccx, ccy, 3, fill=INK, stroke=INK, sw=0.2))
    centreline(d, ccx - cr - 8, ccy, ccx + cr + 8, ccy)
    centreline(d, ccx, ccy - cr - 6, ccx, ccy + cr + 10)
    # guide arm stub (87 degrees from horizontal, near vertical)
    d.add(L(ccx + 2, ccy + cr, ccx + 4, ccy + cr + 12, w=1.1))
    d.add(T(ccx + 7, ccy + cr + 5, "GUIDE ARM 87°", size=4.6, color=GREY))
    # drive (left)
    d.add(R(ccx - cr - 26, ccy - 17, 22, 34, fill=LIGHT, sw=SYM))

    # labels above reel
    d.add(T(ccx, ccy + cr + 26, "FLANGE Ø 3,429 (135 in)", size=5.8, font="DVS-B",
            color=INK, anchor="middle"))
    d.add(T(ccx, ccy + cr + 16, "CORE Ø 2,134 (84 in)", size=5.2, color=GREY,
            anchor="middle"))

    # dimensions
    dim_h(d, ex, ex + el, ey - 26, "4,800 (15.7 ft)", ey - 12, ey - 12)
    dim_v(d, ey, ey + eh, 284, "3,500 (11.5 ft)", ex - 14, ex - 14)

    # ---------------- SECTION B-B (skid base at forklift pocket) ----------------
    d.add(T(34, 326, "SECTION B-B", size=7.0, font="DVS-B", color=INK))
    d.add(T(34, 318, "SCALE 1 : 5 · SKID BASE AT FORKLIFT POCKET", size=5.0,
            color=GREY))
    bx, by, bw, bh = 34, 268, 180, 24
    rail = 56
    d.add(R(bx, by, rail, bh, fill=FILL, sw=0.7))
    hatch(d, bx, by, rail, bh)
    d.add(R(bx + bw - rail, by, rail, bh, fill=FILL, sw=0.7))
    hatch(d, bx + bw - rail, by, rail, bh)
    d.add(PolyLine([bx + rail, by + bh - 4, bx + rail + 10, by + 5,
                    bx + bw - rail - 10, by + 5, bx + bw - rail, by + bh - 4],
                   strokeColor=INK, strokeWidth=0.8))
    d.add(R(bx + bw / 2 - 6, by - 6, 12, 6, fill=WHITE, sw=0.7))
    centreline(d, bx + bw / 2, by - 10, bx + bw / 2, by + bh)
    leader(d, bx + bw / 2 + 8, by + 9, bx + bw + 18, by + 24, "DRIP PAN", side=1)
    leader(d, bx + bw / 2, by - 4, bx + bw + 18, by - 16, "DRAIN PORT", side=1)
    dim_h(d, bx + rail, bx + bw - rail, by - 26, "POCKET 300 × 150",
          by, by, size=5.2)
    d.add(T(bx + bw + 36, by + bh / 2 + 6, "B-B", size=5.2, font="DVS-B",
            color=GREY, anchor="middle"))
    d.add(L(bx + bw + 32, by + bh / 2 + 12, bx + bw + 40, by + bh / 2, w=0.8))

    # ---------------- NOTES (left column) ----------------
    notes_block(d, 34, 236, [
        "Tubing reel package supplied without coiled tubing.",
        "Reel drive: hydraulic motor + gearbox, left side,",
        "    with quick-connect junction panel.",
        "Tubing guide: chain drive with hydraulic override;",
        "    maximum elevation 87°.",
        "Reel capacity 6,829 m of 1.50 in OD tubing.",
        "Skid weight ≈ 8 t (excluding tubing).",
        "Forklift pockets 300 × 150 at 1,830 mm c-c;",
        "    lifting lugs at each corner.",
    ], title="NOTES:", gap=8.4, size=5.4)

    # ---------------- KEY ----------------
    d.add(T(264, 178, "KEY", size=6.4, font="DVS-B", color=GREEN))
    key = [
        (1, "Hydraulic motor + gearbox (left side)"),
        (2, "Reel body — flange Ø 3,429 · core Ø 2,134"),
        (3, "Tubing guide arm — max. elevation 87°"),
        (4, "Tubing lubrication tank 112 L"),
        (5, "Quick-connect junction panel"),
        (6, "Access ladders (both sides)"),
        (7, "Forklift pockets 300 × 150 (1,830 c-c)"),
        (8, "Lifting lugs (4 corners)"),
    ]
    for i, (n, txt) in enumerate(key):
        col = 0 if i < 4 else 1
        row = i % 4
        xx = 264 + col * 126
        yy = 166 - row * 10.5
        d.add(C(xx, yy + 1.8, 4.6, fill=WHITE, stroke=INK, sw=0.7))
        d.add(T(xx, yy - 0.1, str(n), size=4.8, font="DVS-B", color=INK,
                anchor="middle"))
        d.add(T(xx + 8, yy, txt, size=5.4, color=INK))

    # ---------------- REVISION TABLE ----------------
    rx, ry, rw2, rh2 = 270, 96, 244, 26
    d.add(R(rx, ry, rw2, rh2, sw=0.7))
    d.add(L(rx, ry + rh2 * 0.62, rx + rw2, ry + rh2 * 0.62, w=0.6))
    cols = [rw2 * 0.12, rw2 * 0.24, rw2 * 0.52, rw2 * 0.12]
    hdrs = ["REV", "DATE", "DESCRIPTION", "BY"]
    vals = ["A", "DEC 2026", "INITIAL ISSUE", "ENG"]
    cxx = rx
    for frac in cols[:-1]:
        cxx += frac
        d.add(L(cxx, ry, cxx, ry + rh2, w=0.6))
    cxx = rx
    for frac, hk, vk in zip(cols, hdrs, vals):
        mid = cxx + frac / 2
        d.add(T(mid, ry + rh2 * 0.62 + 3.4, hk, size=4.6, color=GREY, anchor="middle"))
        d.add(T(mid, ry + rh2 * 0.62 - 9.5, vk, size=5.4, color=INK, anchor="middle"))
        cxx += frac

    # ---------------- TITLE BLOCK ----------------
    title_block(d, 270, 20, 244, 62,
                "TUBING REEL PACKAGE — GENERAL ARRANGEMENT", "FX-WR-GA-001",
                "AS NOTED", proj="WORK REEL PACKAGE")
    return d
