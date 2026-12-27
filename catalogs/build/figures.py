# -*- coding: utf-8 -*-
"""Vector figures: hydraulic schematic and tubing-reel general arrangement.

Importing `common` first registers the DejaVu fonts used by the drawings.
Both drawings are sized so that they fit on one catalogue page together
with their section heading and caption.
"""

import math

from reportlab.graphics.shapes import (Drawing, Group, Rect, Circle, Line, String,
                                       Polygon, PolyLine)
from reportlab.lib import colors

import common  # noqa: F401  (registers fonts, defines palette)

NAVY = common.NAVY
INK = colors.HexColor("#1D252B")
GREY = common.GREY
LINE = colors.HexColor("#9FB0BA")
WHITE = colors.white
LIGHT = common.LIGHT

FS = 1.0  # drawings are sized 1:1 for the 503 pt content width


def T(x, y, s, size=7.2, font="DVS", color=INK, anchor="start"):
    t = String(x, y, s, fontName=font, fontSize=size, fillColor=color)
    t.textAnchor = anchor
    return t


def L(x1, y1, x2, y2, w=0.9, color=NAVY, dash=None):
    l = Line(x1, y1, x2, y2)
    l.strokeWidth = w
    l.strokeColor = color
    if dash:
        l.strokeDashArray = dash
    return l


def R(x, y, w, h, fill=None, stroke=NAVY, sw=0.9, dash=None):
    r = Rect(x, y, w, h, strokeWidth=sw)
    r.fillColor = fill if fill is not None else None
    r.strokeColor = stroke
    if dash:
        r.strokeDashArray = dash
    return r


def C(x, y, r, fill=WHITE, stroke=NAVY, sw=0.9):
    c = Circle(x, y, r, strokeWidth=sw)
    c.fillColor = fill
    c.strokeColor = stroke
    return c


def arrow(x1, y1, x2, y2, w=0.9, color=NAVY, size=3.0):
    g = Group()
    g.add(L(x1, y1, x2, y2, w=w, color=color))
    ang = math.atan2(y2 - y1, x2 - x1)
    a1 = ang + math.radians(150)
    a2 = ang - math.radians(150)
    g.add(Polygon([x2, y2,
                   x2 + size * 2 * math.cos(a1), y2 + size * 2 * math.sin(a1),
                   x2 + size * 2 * math.cos(a2), y2 + size * 2 * math.sin(a2)],
                  fillColor=color, strokeColor=color, strokeWidth=0.2))
    return g


def balloon(d, x, y, n, tx=None, ty=None):
    """Numbered drafting balloon; optional leader to (tx, ty)."""
    d.add(C(x, y, 7, fill=WHITE, stroke=NAVY, sw=0.9))
    d.add(T(x, y - 2.1, str(n), size=6.0, font="DVS-B", color=NAVY, anchor="middle"))
    if tx is not None:
        d.add(L(x, y - 7, tx, ty, w=0.6, color=GREY))


# ---------------------------------------------------------- ISO-style symbols
def sym_pump(x, y, r=12):
    g = Group()
    g.add(C(x, y, r))
    g.add(Polygon([x - 5, y + 5, x - 5, y - 5, x + 6, y], fillColor=NAVY,
                  strokeColor=NAVY, strokeWidth=0.2))
    return g


def sym_motor(x, y, r=12):
    g = Group()
    g.add(C(x, y, r))
    g.add(Polygon([x + 5, y + 5, x + 5, y - 5, x - 6, y], fillColor=WHITE,
                  strokeColor=NAVY, strokeWidth=0.9))
    return g


def sym_valve(x, y, w=34, h=20):
    g = Group()
    g.add(R(x - w / 2, y - h / 2, w, h))
    g.add(L(x - w / 6, y - h / 2, x - w / 6, y + h / 2, w=0.6))
    g.add(L(x + w / 6, y - h / 2, x + w / 6, y + h / 2, w=0.6))
    return g


def sym_cylinder(x, y, w=36, h=18):
    g = Group()
    g.add(R(x - w / 2, y - h / 2, w, h))
    g.add(L(x - 2, y - h / 2, x - 2, y + h / 2, w=1.1))
    g.add(L(x - 2, y, x + w / 2 + 12, y, w=1.4))
    return g


def sym_accumulator(x, y, r=8, label=True):
    g = Group()
    g.add(C(x, y, r))
    g.add(L(x - r, y - 2, x + r, y - 2, w=0.8))
    if label:
        g.add(T(x, y + r + 3, "N₂", size=5.0, font="DVS-B", color=GREY,
                anchor="middle"))
    return g


def sym_filter(x, y, w=10, h=16):
    g = Group()
    g.add(R(x - w / 2, y - h / 2, w, h))
    g.add(L(x, y - h / 2, x, y + h / 2, w=0.6, dash=[1.6, 1.6]))
    return g


def sym_cooler(x, y, w=34, h=18):
    g = Group()
    g.add(R(x - w / 2, y - h / 2, w, h))
    pts = []
    n = 5
    for i in range(n + 1):
        px = x - w / 2 + 5 + i * (w - 10) / float(n)
        py = y - 4 if i % 2 == 0 else y + 4
        pts += [px, py]
    g.add(PolyLine(pts, strokeColor=NAVY, strokeWidth=0.8))
    return g


def sym_relief(x, y, w=12, h=16):
    g = Group()
    g.add(R(x - w / 2, y - h / 2, w, h))
    g.add(L(x - w / 2 + 2, y + h / 2 - 2, x + w / 2 - 2, y - h / 2 + 2, w=0.7))
    return g


# =====================================================================
# Hydraulic schematic — diesel power pack  (520 × 660)
# =====================================================================
def hydraulic_schematic():
    W, H = 520, 660
    d = Drawing(W, H)

    d.add(T(W / 2, H - 20, "HYDRAULIC SCHEMATIC — DIESEL POWER PACK",
            size=9.6, font="DVS-B", color=NAVY, anchor="middle"))
    d.add(T(W / 2, H - 33,
            "CAT C15 engine · FUNK / STABLE transfer case · Parker (Denison) hydraulic components",
            size=7.0, color=GREY, anchor="middle"))
    d.add(L(30, H - 42, W - 30, H - 42, w=0.8, color=LINE))

    # ---- engine + transfer case
    d.add(R(30, H - 102, 118, 40, fill=LIGHT))
    d.add(T(89, H - 80, "CAT C15", size=8.2, font="DVS-B", color=NAVY, anchor="middle"))
    d.add(T(89, H - 92, "540 HP @ 2,100 RPM", size=6.0, color=GREY, anchor="middle"))
    d.add(R(172, H - 102, 122, 40, fill=LIGHT))
    d.add(T(233, H - 80, "FUNK / STABLE", size=7.4, font="DVS-B", color=NAVY, anchor="middle"))
    d.add(T(233, H - 92, "TRANSFER CASE", size=6.0, color=GREY, anchor="middle"))
    d.add(arrow(148, H - 82, 172, H - 82))
    d.add(T(320, H - 82, "SAE No. 1 FLYWHEEL HOUSING", size=5.6, color=GREY))

    # PTO vertical drive line
    pto_x = 233
    d.add(L(pto_x, H - 102, pto_x, 150, w=1.1))
    d.add(T(pto_x + 5, H - 114, "PUMP DRIVE", size=5.6, color=GREY))

    # suction header
    suc_x = 198
    d.add(L(suc_x, 60, suc_x, H - 146, w=1.0, color=GREY))
    d.add(sym_filter(suc_x, 96))
    d.add(T(206, 106, "SUCTION STRAINER", size=5.0, color=GREY))

    # reservoir
    d.add(R(30, 20, 460, 44, fill=LIGHT))
    d.add(T(260, 46, "HYDRAULIC RESERVOIR", size=7.5, font="DVS-B", color=NAVY,
            anchor="middle"))
    d.add(T(260, 34, "suction strainers · clean-out covers · drain / isolation valves",
            size=5.2, color=GREY, anchor="middle"))
    d.add(T(260, 25, "visible level indicator · temperature gauge",
            size=5.2, color=GREY, anchor="middle"))

    # return header
    ret_x = 490
    d.add(L(ret_x, 154, ret_x, 68, w=0.7, color=GREY, dash=[3, 2.4]))
    d.add(sym_filter(ret_x, 136))
    d.add(sym_cooler(ret_x, 104))
    d.add(T(482, 148, "RETURN FILTER", size=5.0, color=GREY, anchor="end"))
    d.add(T(482, 92, "AIR-TO-OIL COOLER", size=5.0, color=GREY, anchor="end"))
    d.add(L(ret_x, 96, ret_x, 64, w=0.7, color=GREY, dash=[3, 2.4]))

    # rows: (y, code, name, flow, kind, act_label, extra)
    rows = [
        (H - 158, "P1", "INJECTOR PUMP", "closed loop",
         "motor", "INJECTOR MOTOR", "stepless speed regulation"),
        (H - 214, "P2", "REEL PUMP", "32 gpm @ 2,500 psi",
         "motor", "REEL MOTOR", "hydraulic motor + gearbox drive"),
        (H - 270, "P3", "LEVELWIND PUMP", "19 gpm @ 2,500 psi",
         "motor", "LEVELWIND MOTOR", "guide arm lift cylinder"),
        (H - 326, "P4", "FAN PUMP", "15 gpm",
         "motor", "FAN MOTOR", "air-to-oil heat exchanger"),
        (H - 382, "P5", "BOP PUMP", "15 gpm @ 3,000 psi",
         "accum", "BOP CIRCUIT", "4 × 10 US gal · PED"),
        (H - 438, "P6", "PRIORITY PUMP", "15 gpm @ 3,000 psi",
         "accum1", "PRIORITY", "1 × 2.5 US gal · PED"),
        (H - 494, "P7", "AUXILIARY PUMP", "32 gpm @ 2,500 psi",
         "aux", "AUX. OUTLETS", "quick-connect outlets"),
    ]

    for (y, code, name, flow, kind, act_label, extra) in rows:
        # branch from pump drive
        d.add(L(pto_x, y, 244, y, w=0.8))
        d.add(sym_pump(244, y))
        d.add(T(244, y + 15, code, size=7.2, font="DVS-B", color=NAVY, anchor="middle"))
        d.add(T(244, y - 22, name, size=6.0, font="DVS-B", color=INK, anchor="middle"))
        # suction branch
        d.add(L(suc_x, y, 232, y, w=0.7, color=GREY))
        # pressure line to valve
        d.add(arrow(256, y, 283, y))
        d.add(sym_valve(300, y))
        d.add(T(300, y + 15, flow, size=5.6, color=GREY, anchor="middle"))
        # relief (pressure-limited circuits)
        if code in ("P2", "P3", "P7"):
            d.add(L(300, y + 10, 300, y + 21, w=0.7, dash=[2, 1.6]))
            d.add(sym_relief(300, y + 27))
        # valve to actuator
        if kind == "motor":
            d.add(L(317, y, 378, y, w=0.9))
            d.add(sym_motor(390, y))
            d.add(T(390, y + 17, act_label, size=6.0, font="DVS-B", color=INK,
                    anchor="middle"))
            d.add(T(390, y - 22, extra, size=5.2, color=GREY, anchor="middle"))
            d.add(L(402, y - 12, ret_x, y - 12, w=0.7, color=GREY, dash=[3, 2.4]))
        elif kind == "accum":
            d.add(L(317, y, 328, y, w=0.9))
            for i in range(4):
                d.add(sym_accumulator(336 + i * 18, y, r=6, label=(i == 0)))
            d.add(sym_cylinder(428, y))
            d.add(T(428, y + 17, act_label, size=6.0, font="DVS-B", color=INK,
                    anchor="middle"))
            d.add(T(418, y - 22, extra, size=5.2, color=GREY, anchor="middle"))
            d.add(L(450, y, ret_x, y, w=0.7, color=GREY, dash=[3, 2.4]))
        elif kind == "accum1":
            d.add(L(317, y, 338, y, w=0.9))
            d.add(sym_accumulator(348, y, r=8))
            d.add(R(396, y - 10, 82, 20))
            d.add(T(437, y + 2, act_label, size=5.8, font="DVS-B", color=INK,
                    anchor="middle"))
            d.add(T(437, y - 22, extra, size=5.2, color=GREY, anchor="middle"))
            d.add(L(478, y, ret_x, y, w=0.7, color=GREY, dash=[3, 2.4]))
        elif kind == "aux":
            d.add(L(317, y, 377, y, w=0.9))
            d.add(sym_valve(390, y, w=26, h=16))
            d.add(T(390, y + 17, act_label, size=6.0, font="DVS-B", color=INK,
                    anchor="middle"))
            d.add(T(390, y - 22, extra, size=5.2, color=GREY, anchor="middle"))
            d.add(L(403, y, ret_x, y, w=0.7, color=GREY, dash=[3, 2.4]))
        # return header vertical
        d.add(L(ret_x, y - 12, ret_x, y, w=0.7, color=GREY))

    # hand-pump backup note
    d.add(T(30, 158, "Manual hand-pump backup: BOP, stripper, injector",
            size=5.0, color=GREY))
    d.add(T(30, 149, "chain clamping / tensioning.", size=5.0, color=GREY))

    # legend
    lx, ly, lw, lh = 28, 70, 160, 72
    d.add(R(lx, ly, lw, lh, fill=WHITE, stroke=LINE, sw=0.8))
    d.add(T(lx + 10, ly + lh - 12, "LEGEND", size=6.2, font="DVS-B", color=NAVY))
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
        ix = lx + 16 + col * 82
        iy = ly + lh - 26 - row * 12
        if fn in (sym_pump, sym_motor):
            g = fn(ix, iy, r=5)
        elif fn is sym_accumulator:
            g = fn(ix, iy, r=5, label=False)
        elif fn is sym_valve:
            g = fn(ix, iy, w=18, h=11)
        elif fn is sym_cylinder:
            g = fn(ix, iy, w=16, h=10)
        elif fn is sym_cooler:
            g = fn(ix, iy, w=18, h=10)
        else:
            g = fn(ix, iy, w=9, h=12)
        d.add(g)
        off = 24 if fn is sym_cylinder else 12
        d.add(T(ix + off, iy - 1.8, label, size=5.2, color=INK))
    return d


# =====================================================================
# Tubing reel skid — general arrangement  (590 × 462)
# =====================================================================
def reel_layout():
    W, H = 590, 462
    d = Drawing(W, H)

    d.add(T(W / 2, H - 14, "TUBING REEL SKID — GENERAL ARRANGEMENT (OPEN LAYOUT)",
            size=9.2, font="DVS-B", color=NAVY, anchor="middle"))
    d.add(T(W / 2, H - 26, "Plan view and side elevation · dimensions in mm (inch)",
            size=7.0, color=GREY, anchor="middle"))
    d.add(L(30, H - 36, W - 30, H - 36, w=0.8, color=LINE))

    # ---------------- PLAN VIEW ----------------
    d.add(T(34, H - 52, "PLAN VIEW (TOP)", size=7.4, font="DVS-B", color=NAVY))
    sx, sy, sw, sh = 34, 234, 268.8, 140          # 4,800 × 2,500 mm @ 0.056
    d.add(R(sx, sy, sw, sh, fill=colors.HexColor("#F8FAFB"), stroke=NAVY, sw=1.1))
    cx, cy = sx + sw / 2.0, sy + sh / 2.0         # 168.4, 304

    # reel body (flange Ø 3,429 along skid length, width 1,778 across)
    rl, rw = 3429 * 0.056, 1778 * 0.056           # 192.0 × 99.6
    d.add(R(cx - rl / 2, cy - rw / 2, rl, rw, fill=colors.HexColor("#E7EDF1")))
    d.add(R(cx - 2134 * 0.056 / 2, cy - rw / 2, 2134 * 0.056, rw, fill=WHITE))
    d.add(L(cx, cy - rw / 2, cx, cy + rw / 2, w=0.6, dash=[2, 2]))

    # drive (left side)
    d.add(R(42, cy - 20, 24, 40, fill=LIGHT))
    # guide arm (right of reel)
    d.add(R(266, cy - 8, 32, 16, fill=LIGHT))
    # skid-base strip items
    d.add(R(44, 356, 28, 14, fill=WHITE))         # lube tank
    d.add(T(58, 360.5, "LUBE 112 L", size=4.2, font="DVS-B", color=INK, anchor="middle"))
    d.add(R(268, 356, 22, 14, fill=WHITE))        # quick-connect panel
    d.add(T(279, 361, "QUICK-", size=4.0, font="DVS-B", color=INK, anchor="middle"))
    d.add(T(279, 357, "CONNECT", size=4.0, font="DVS-B", color=INK, anchor="middle"))
    d.add(R(120, 362, 32, 8, fill=WHITE))         # ladders
    d.add(R(200, 362, 32, 8, fill=WHITE))
    d.add(R(92, 240, 36, 9, fill=WHITE, dash=[2, 1.6]))    # forklift pockets
    d.add(R(212, 240, 36, 9, fill=WHITE, dash=[2, 1.6]))
    for (lx, ly) in ((39, 239), (298, 239), (39, 369), (298, 369)):
        d.add(C(lx, ly, 3.5))                     # lifting lugs

    # balloons — plan
    balloon(d, 54, 266, 1, 58, 283)
    balloon(d, 120, 304, 2)
    balloon(d, 312, 332, 3, 297, 314)
    balloon(d, 58, 390, 4, 58, 372)
    balloon(d, 136, 390, 6, 136, 371)
    balloon(d, 278, 390, 5, 278, 371)
    balloon(d, 170, 244, 7)
    balloon(d, 310, 386, 8, 299, 371)

    # plan length dimension
    dy = 216
    d.add(L(sx, dy, sx + sw, dy, w=0.7, color=GREY))
    d.add(L(sx, dy - 4, sx, dy + 4, w=0.7, color=GREY))
    d.add(L(sx + sw, dy - 4, sx + sw, dy + 4, w=0.7, color=GREY))
    d.add(T(cx, dy + 5, "4,800 mm (15.7 ft)", size=6.2, font="DVS-B", color=NAVY,
            anchor="middle"))

    # ---------------- SIDE ELEVATION ----------------
    d.add(T(380, H - 52, "SIDE ELEVATION", size=7.4, font="DVS-B", color=NAVY))
    ex, ey, el, eh = 380, 250, 192, 140           # 4,800 × 3,500 mm @ 0.040
    ccx, ccy = ex + el / 2.0, ey + eh / 2.0       # 476, 320
    # skid base + drip pan
    d.add(R(ex - 14, ey - 12, el + 28, 12, fill=LIGHT))
    d.add(T(ccx, ey - 8, "SKID BASE — DRIP PAN WITH DRAIN PORT", size=4.6,
            color=INK, anchor="middle"))
    # reel body
    cr = 3429 * 0.040 / 2.0                       # 68.6
    d.add(C(ccx, ccy, cr, fill=colors.HexColor("#F8FAFB")))
    d.add(C(ccx, ccy, cr * 0.62, fill=colors.HexColor("#E7EDF1")))
    d.add(C(ccx, ccy, cr * 0.42, fill=WHITE))
    d.add(C(ccx, ccy, 3, fill=NAVY, stroke=NAVY))
    # drive (left)
    d.add(R(ccx - cr - 24, ccy - 17, 20, 34, fill=LIGHT))
    # guide arm
    d.add(L(ccx + cr * 0.50, ccy + cr * 0.86, ccx + cr * 0.93 + 26, ccy + cr + 10,
            w=1.2))
    balloon(d, ccx + 96, ccy + 86, 3)

    # elevation dimensions
    hx = 356
    d.add(L(hx, ey, hx, ey + eh, w=0.7, color=GREY))
    d.add(L(hx - 4, ey, hx + 4, ey, w=0.7, color=GREY))
    d.add(L(hx - 4, ey + eh, hx + 4, ey + eh, w=0.7, color=GREY))
    d.add(T(352, ccy + 2, "3,500 mm", size=6.2, font="DVS-B", color=NAVY,
            anchor="end"))
    d.add(T(352, ccy - 7, "(11.5 ft)", size=5.2, color=GREY, anchor="end"))
    dy2 = ey - 24
    d.add(L(ex, dy2, ex + el, dy2, w=0.7, color=GREY))
    d.add(L(ex, dy2 - 4, ex, dy2 + 4, w=0.7, color=GREY))
    d.add(L(ex + el, dy2 - 4, ex + el, dy2 + 4, w=0.7, color=GREY))
    d.add(T(ccx, dy2 + 5, "4,800 mm (15.7 ft)", size=6.2, font="DVS-B", color=NAVY,
            anchor="middle"))

    # ---------------- KEY ----------------
    d.add(T(34, 196, "Key:", size=6.4, font="DVS-B", color=NAVY))
    key1 = [
        (1, "Hydraulic motor + gearbox (left side)"),
        (2, "Reel body — flange Ø 3,429 · core Ø 2,134 · width 1,778"),
        (3, "Tubing guide arm — max. elevation 87°"),
        (4, "Tubing lubrication tank 112 L"),
        (5, "Quick-connect junction panel"),
    ]
    key2 = [
        (6, "Access ladders (both sides of reel)"),
        (7, "Forklift pockets 300 × 150 (1,830 c-c)"),
        (8, "Lifting lugs (4 corners)"),
        (9, "Skid base — drip pan with drain port"),
    ]
    for i, (n, txt) in enumerate(key1):
        yy = 184 - i * 11
        d.add(C(40, yy + 2, 5, fill=WHITE, stroke=NAVY, sw=0.8))
        d.add(T(40, yy - 0.2, str(n), size=5.0, font="DVS-B", color=NAVY,
                anchor="middle"))
        d.add(T(50, yy, txt, size=5.8, color=INK))
    for i, (n, txt) in enumerate(key2):
        yy = 184 - i * 11
        d.add(C(306, yy + 2, 5, fill=WHITE, stroke=NAVY, sw=0.8))
        d.add(T(306, yy - 0.2, str(n), size=5.0, font="DVS-B", color=NAVY,
                anchor="middle"))
        d.add(T(316, yy, txt, size=5.8, color=INK))

    # notes
    d.add(T(34, 128, "Overall dimensions 4,800 × 2,500 × 3,500 mm; weight ≈ 8 t (excluding tubing); reel capacity 1.50 in OD × 6,829 m (configured 6,100 m).",
            size=5.8, color=INK))
    d.add(T(34, 118, "Reel drive hydraulic motor + gearbox with quick-connect panel; lug plates with round-link chains and ratchet tensioners secure the reel for transport.",
            size=5.8, color=INK))

    # crop the empty band below the notes: shift contents down 112 pt
    g = Group()
    g.contents = list(d.contents)
    g.translate(0, -112)
    d2 = Drawing(W, H - 112)
    d2.add(g)
    return d2
