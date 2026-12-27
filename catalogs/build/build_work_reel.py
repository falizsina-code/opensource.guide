# -*- coding: utf-8 -*-
"""FOXSSON FET — Work Reel Package technical catalogue (A4 PDF).

Scope: the tubing reel package only (skid, reel body, drive, guide,
depth counter, lubrication, swivel and high-pressure manifold).
Supplied without coiled tubing.
"""

import pymupdf
from reportlab.platypus import NextPageTemplate, PageBreak

from common import (P, S, h1, h2, bullets, make_table, table_title, CoverFlowable,
                    CatalogDoc, LOGO, CONTENT_W, DrawingFlowable)
from figures import reel_layout

OUT = "/home/user/opensource.guide/catalogs/FOXSSON_FET_Work_Reel_Package_Catalogue.pdf"
DOC_NO = "FX-WR-001"
REV = "A"
DATE = "December 2026"
HEADER_RIGHT = "Work Reel Package — Technical Catalogue"

SECTIONS = [
    "General Overview",
    "Design and Manufacturing Standards",
    "Package Specification",
    "Reel Body",
    "Reel Drive and Control",
    "Tubing Guide, Depth Counter and Lubrication",
    "Swivel and High-Pressure Manifold",
    "General Arrangement",
    "Operating Description",
    "Maintenance Schedule",
    "Component Brand Reference",
    "Two-Year Spare Parts",
]

W1 = 130          # label column width
W2 = CONTENT_W - 130   # value column width


def two_col(rows, w1=W1, w2=None):
    w2 = w2 or W2
    return make_table(rows, [w1, w2])


def story(toc):
    st = []
    st.append(CoverFlowable(
        LOGO, "FOXSSON FET", "WORK REEL PACKAGE",
        "Tubing Reel Package — Technical Catalogue",
        ["80K Class · 1.50 in OD · 6,829 m Reel Capacity",
         "Supplied without coiled tubing"],
        [("Document No.", DOC_NO), ("Revision", REV), ("Issue Date", DATE),
         ("Prepared by", "Technical Documentation Department"),
         ("Approved by", "Engineering Department")],
        DOC_NO))
    st.append(NextPageTemplate("content"))
    st.append(PageBreak())

    # ---------------- contents ----------------
    st.append(h1("Contents"))
    rows = [["Section", "Page"]]
    for i, s in enumerate(SECTIONS, start=1):
        rows.append(["%d.  %s" % (i, s), str(toc.get(s, "·"))])
    st.append(make_table(rows, [CONTENT_W - 70, 70], align_center_cols=(1,)))
    st.append(PageBreak())

    # ---------------- 1. general overview ----------------
    st.append(h1("1.  General Overview"))
    st.append(P("This catalogue describes the Work Reel Package supplied by "
                "Foxsson Energy Technology Co., Ltd. (FOXSSON FET). The package is a "
                "skid-mounted tubing reel package for coiled tubing workover "
                "equipment, rated for a maximum reel capacity of 6,829 m of 1.50 in OD "
                "tubing. The package is supplied without coiled tubing."))
    st.append(P("The tubing reel skid consists of the coiled tubing reel, reel drive, "
                "tubing guide, depth counter, lubrication oil tank and skid frame, "
                "with the swivel and high-pressure manifold. The skid base is equipped "
                "with a drip pan, 300 × 150 mm forklift pockets (1,830 mm "
                "centre-to-center) and lifting lugs at each corner; the base is "
                "enclosed and fitted with a drain port."))
    st.append(table_title("Table 1 — Package composition"))
    st.append(two_col([
        ["Module", "Contents"],
        ["Tubing reel skid",
         "Coiled tubing reel (core Ø 84 in · flange Ø 135 in · width 70 in) · "
         "reel drive (hydraulic motor + gearbox, left side) · tubing guide arm · "
         "adjustable depth counter · spray-type tubing lubrication device with "
         "112 L tank · swivel and high-pressure manifold · skid frame with drip pan"],
    ]))
    st.append(table_title("General requirements"))
    st.extend(bullets([
        "Operating ambient temperature: −29 to +55 °C.",
        "Design, manufacturing and quality control in accordance with the standards "
        "listed in Section 2.",
        "All hydraulic, pneumatic and electrical lines coded and labelled.",
        "Pre-paint surface preparation and primer coating; topcoat applied per the "
        "manufacturer's standard colour specification (SA 2.5; epoxy polyamide primer; "
        "final film thickness 85–100 µm).",
        "Documentation delivered with the package: product operation and O&amp;M "
        "manual (1 set); product certificate of conformity (1 set); packing list "
        "(2 copies).",
    ]))

    # ---------------- 2. standards ----------------
    st.append(h1("2.  Design and Manufacturing Standards"))
    st.append(P("The tubing reel package is designed and manufactured in accordance "
                "with, but not limited to, the following standards:"))
    st.append(two_col([
        ["Standard", "Title / Scope"],
        ["API Spec RP 5C7", "Recommended Practices for Coiled Tubing Operations"],
        ["API Spec Q1", "Quality Management System for Oil and Gas Product Supply "
                        "Organizations"],
        ["API Spec 6A", "Wellhead and Christmas Tree Equipment"],
        ["API Spec 16B", "Coiled Tubing, Pressure Control, and Wireline Well "
                         "Intervention Equipment"],
        ["NACE Spec MR-01-75", "Metallurgical Verification for Sulfide Stress Cracking "
                               "Resistance for Oilfield Equipment"],
        ["ISO 9001", "Full-process quality control during design, production and "
                     "manufacturing"],
    ]))

    # ---------------- 3. package specification ----------------
    st.append(h1("3.  Package Specification"))
    st.append(two_col([
        ["Item", "Specification"],
        ["Overall dimensions (L×W×H)", "~4,800 × 2,500 × 3,500 mm"],
        ["Total weight", "~8 t (excluding tubing)"],
        ["Maximum reel capacity", "6,829 m of 1.50 in OD tubing"],
        ["Reel drive supply (design basis)", "32 gpm @ 2,500 psi relief setting, from "
                                            "the power unit auxiliary hydraulic circuit"],
        ["Skid base", "Drip pan with corner drain port · forklift pockets 300 × 150 mm "
                      "at 1,830 mm centres · lifting lugs at each corner · enclosed base"],
        ["Operating ambient temperature", "−29 to +55 °C"],
        ["Painting", "Per SA 2.5; epoxy polyamide primer; final film thickness "
                     "85–100 µm"],
    ]))

    # ---------------- 4. reel body ----------------
    st.append(h1("4.  Reel Body"))
    st.append(two_col([
        ["Item", "Specification"],
        ["Reel inner diameter (core)", "84 in"],
        ["Flange diameter", "135 in"],
        ["Reel internal width", "70 in"],
        ["Maximum reel capacity", "6,829 m of 1.50 in OD tubing"],
    ]))
    st.extend(bullets([
        "The reel body is secured to the skid base by supports; a lifting frame is "
        "provided on the reel body for hoisting, enabling rapid installation and "
        "removal of the reel body.",
        "Steel lug plates on both sides of the reel with round-link chains and "
        "ratchet-type tensioners secure the reel body during transport.",
        "Ladders mounted on both sides of the reel for operator access during "
        "inspection and maintenance.",
        "Guards installed on all exposed parts of the drive system.",
    ]))

    # ---------------- 5. reel drive and control ----------------
    st.append(h1("5.  Reel Drive and Control"))
    st.append(P("The reel is directly driven by a hydraulic motor and gearbox mounted "
                "on the left side, with a quick-connect junction panel with "
                "quick-connect fittings for connecting the hydraulic motor and the "
                "hydraulic power supply."))
    st.extend(bullets([
        "Reel control hydraulic lines use quick-connect fittings for rapid connection "
        "and disconnection; hydraulic lines and quick-connect fittings are Eaton or "
        "equivalent brand.",
        "A quick-connection panel is provided for hydraulic lines and electrical/"
        "pneumatic circuits, enabling rapid connection and disconnection between the "
        "reel body and the hydraulic, electrical and pneumatic systems.",
        "Reel direction, speed, tension and brake are remotely controlled from the "
        "operator console; the reel directional control valve is fitted with a "
        "locking device.",
        "Reel drive and brake circuit pressures are indicated by the reel pressure "
        "gauge and the reel brake pressure gauge at the operator console.",
        "Reel drive power is supplied from the power unit auxiliary hydraulic system "
        "(32 gpm design flow at 2,500 psi relief setting; refer to the FOXSSON "
        "Diesel Power Pack catalogue).",
    ]))

    # ---------------- 6. guide, counter, lubrication ----------------
    st.append(h1("6.  Tubing Guide, Depth Counter and Lubrication"))
    st.extend(bullets([
        "The tubing guide performs automatic guiding via chain drive or manual forced "
        "guiding via a hydraulic motor; automatic/manual switching is achieved "
        "through a clutch.",
        "The guide arm elevation angle is adjusted by a hydraulic cylinder to "
        "accommodate different wellhead heights and different layers of coiled "
        "tubing on the reel; the maximum elevation angle is 87°.",
        "An adjustable depth counter is mounted on the guide, suitable for 1-1/4 in "
        "to 2-7/8 in OD coiled tubing; it has a 5-digit resettable mechanical "
        "counter, and an electronic encoder feeds signals to the data acquisition "
        "system; the display can toggle between the guide encoder and the upstream "
        "encoder signals.",
        "The depth counter is remotely controlled via the pneumatic control system.",
        "A spray-type coiled tubing lubrication device is installed behind the "
        "adjustable depth counter, remotely controlled via the pneumatic control "
        "system.",
        "The tubing lubrication oil tank has a capacity of 112 L and is provided "
        "with a pressure vessel inspection certificate.",
    ]))

    # ---------------- 7. swivel and manifold ----------------
    st.append(h1("7.  Swivel and High-Pressure Manifold"))
    st.extend(bullets([
        "The swivel and the internal and external manifolds use 2 in high-pressure "
        "piping rated for 10,000 psi working pressure.",
        "The manifold system is equipped with one 1.75 in swivel, one Cameron 2 in "
        "liquid turbine flow meter, two plug valves and one set of Honeywell pressure "
        "sensors measuring circulation pressure and transmitting data to the console.",
        "The swivel is FET brand.",
        "The internal manifold system includes 2 in FIG 1502 wing unions, plug "
        "valves, T-unions and plugs, with a ball injection port.",
    ]))

    # ---------------- 8. general arrangement ----------------
    st.append(h1("8.  General Arrangement"))
    d = reel_layout()
    fh = CONTENT_W * d.height / float(d.width)
    if fh > 690:
        fh = 690
        fw = fh * d.width / float(d.height)
    else:
        fw = CONTENT_W
    st.append(DrawingFlowable(d, fw, fh))
    st.append(P("Figure 1 — General arrangement drawing, tubing reel package "
                "(plan view, side elevation and skid-base section). Drawing No. "
                "FX-WR-GA-001, Rev. A.", "caption"))

    # ---------------- 9. operating description ----------------
    st.append(h1("9.  Operating Description"))
    st.append(h2("9.1  Checks before operation"))
    st.extend(bullets([
        "Verify that all reel controls are in the safe start-up position.",
        "Verify that all quick-disconnect couplings are properly connected.",
        "Check the fluid level in the tubing lubrication tank and fill when required.",
    ]))
    st.append(h2("9.2  Reel drive"))
    st.append(P("The reel is driven directly by the hydraulic motor and gearbox from "
                "the auxiliary hydraulic supply. Direction, speed, tension and braking "
                "are remotely controlled; the reel directional control valve is fitted "
                "with a locking device. Reel drive and brake circuit pressures are "
                "indicated by the reel pressure gauge and the reel brake pressure "
                "gauge."))
    st.append(h2("9.3  Tubing guide"))
    st.append(P("The guide operates in automatic mode via the chain drive or in manual "
                "forced-guiding mode via the hydraulic motor, selected with the clutch. "
                "The guide arm elevation angle is set by the hydraulic cylinder to suit "
                "the wellhead height and the coiled tubing layer on the reel, up to the "
                "maximum elevation angle of 87°."))
    st.append(h2("9.4  Depth measurement"))
    st.append(P("Tubing depth is indicated locally by the 5-digit resettable mechanical "
                "counter and transmitted electronically through the encoder to the data "
                "acquisition system. The depth display can toggle between the guide "
                "encoder and the upstream encoder signals."))
    st.append(h2("9.5  Tubing lubrication"))
    st.append(P("The spray-type lubrication device behind the depth counter lubricates "
                "the coiled tubing; it is remotely controlled via the pneumatic control "
                "system. Oil coverage through the tubing oiler is checked during "
                "operation and the needle valve on the lubrication tank is adjusted as "
                "necessary."))
    st.append(h2("9.6  After operation and transport"))
    st.append(P("After operation, the tubing lubrication tank is filled and the "
                "hydraulic system is inspected for leaks; fittings are tightened and "
                "O-rings replaced as required. For transport, the reel body is secured "
                "by the lug plates, round-link chains and ratchet-type tensioners; the "
                "reel body can be removed from the skid using the lifting frame."))

    # ---------------- 10. maintenance ----------------
    st.append(h1("10.  Maintenance Schedule"))
    st.append(P("The following schedule is for guidance only; the frequency of "
                "maintenance depends on the operating environment and on the age and "
                "condition of the unit. Clean grease fittings before greasing to "
                "prevent entrapping dirt or other contaminants; do not apply grease "
                "while the reel is rotating."))
    st.append(two_col([
        ["Interval", "Service items"],
        ["Daily — before operation",
         "Check fluid level in the tubing lubrication tank; fill when needed. Check "
         "that all reel controls are in the safe start-up position. Check that all "
         "quick-disconnects are properly connected."],
        ["Daily — after starting",
         "Check for leaks in the hydraulic and pneumatic systems. Check that all reel "
         "controls function properly. Check oil coverage through the tubing oiler; "
         "adjust the needle valve on the lubrication tank if necessary."],
        ["Every 10 hours of operation",
         "Check the fluid level in the lubrication tank; fill when needed. Check oil "
         "coverage through the tubing oiler. Ensure the drive chains carry an adequate "
         "coating of grease; grease the sprockets and the swivel bearings."],
        ["Daily — after operation",
         "Fill the tubing lubrication tank. Check for evidence of hydraulic leaks; "
         "tighten fittings and/or replace O-rings."],
        ["Weekly — every 60 hours of operation",
         "Check the oil level in the gearbox and top up with heavy-duty gear "
         "lubricant. Clean and grease the guide-arm chain drive and bearings. Tighten "
         "setscrews on bearings, set collars and sprockets. Check the tubing oiler "
         "wick for wear and replace if necessary. Inspect the depth counter drive and "
         "clutch."],
    ]))

    # ---------------- 11. brands ----------------
    st.append(h1("11.  Component Brand Reference"))
    st.append(two_col([
        ["Brand", "Scope of supply"],
        ["FOXSSON", "Tubing reel package"],
        ["FET (Vanoil)", "Swivel"],
        ["Cameron", "2 in liquid turbine flow meter"],
        ["Honeywell", "Circulation pressure sensors"],
        ["Eaton (or equivalent)", "Hydraulic quick-connect fittings"],
    ]))

    # ---------------- 12. spares ----------------
    st.append(h1("12.  Two-Year Spare Parts"))
    st.append(table_title("Coiled tubing reel"))
    st.append(make_table([
        ["No.", "Description", "Qty."],
        ["1", "Slip tongue body", "3"],
        ["2", "Swivel repair kit", "3"],
        ["3", "Tubing lubrication sponge", "6"],
        ["4", "Clutch friction disc", "3"],
        ["5", "Mechanical counter friction", "3"],
        ["6", "Tubing lubrication retaining (1.5 in tubing)", "3"],
    ], [40, CONTENT_W - 110, 70], align_center_cols=(0, 2)))

    st.append(h2("Revision record"))
    st.append(make_table([
        ["Rev.", "Date", "Description"],
        [REV, DATE, "Initial issue"],
    ], [60, 120, CONTENT_W - 180], align_center_cols=(0,)))
    return st


def render(toc, total=None):
    doc = CatalogDoc(OUT, "", HEADER_RIGHT, DOC_NO, REV,
                     "Work Reel Package — Technical Catalogue", total_pages=total)
    doc.build(story(toc))


if __name__ == "__main__":
    render({})  # pass 1 — placeholder TOC
    dd = pymupdf.open(OUT)
    n = dd.page_count
    toc = {}
    for idx in range(2, n):
        txt = dd[idx].get_text()
        for s in SECTIONS:
            if s not in toc and s in txt:
                toc[s] = idx + 1
    dd.close()
    render(toc, total=n)  # pass 2 — real TOC and page count
    dd = pymupdf.open(OUT)
    md = dd.metadata
    md["producer"] = "FOXSSON FET Technical Publications"
    md["creator"] = ""
    dd.set_metadata(md)
    dd.saveIncr()
    dd.close()
    print("work reel catalogue written:", OUT)
    print("pages:", n, "| toc:", toc)
