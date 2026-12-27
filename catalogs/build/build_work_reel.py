# -*- coding: utf-8 -*-
"""FOXSSON FET — Work Reel Package technical catalogue (A4 PDF)."""

import pymupdf
from reportlab.platypus import NextPageTemplate, PageBreak, KeepTogether

from common import (P, S, h1, h2, bullets, make_table, table_title, CoverFlowable,
                    CatalogDoc, LOGO, CONTENT_W, DrawingFlowable)
from figures import reel_layout

OUT = "/home/user/opensource.guide/catalogs/FOXSSON_FET_Work_Reel_Package_Catalogue.pdf"
DOC_NO = "FX-CTU-WR-80K-001"
REV = "A"
DATE = "December 2026"
HEADER_RIGHT = "Work Reel Package — Technical Catalogue"

SECTIONS = [
    "General Overview",
    "Design and Manufacturing Standards",
    "Package Specification",
    "Tubing Reel Body",
    "Reel Drive and Control",
    "Tubing Guide, Depth Counter and Lubrication",
    "Swivel and High-Pressure Manifold",
    "General Arrangement",
    "Operating Description",
    "Maintenance Schedule",
    "Component Brand Reference",
    "Accessories and Two-Year Spare Parts",
]

W1 = 130          # label column width
W2 = CONTENT_W - 130   # value column width
W3 = 90           # three-col label
W4 = (CONTENT_W - W3) / 2.0


def two_col(rows, w1=W1, w2=None):
    w2 = w2 or W2
    return make_table(rows, [w1, w2])


def story(toc):
    st = []
    st.append(CoverFlowable(
        LOGO, "FOXSSON FET", "WORK REEL PACKAGE",
        "Trailer-Mounted Coiled Tubing Unit — Technical Catalogue",
        ["80K · 1.50 in OD · 6,100 m", "Dual-Trailer Coiled Tubing Workover Package"],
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
                "trailer-mounted coiled tubing workover unit rated for a maximum pulling "
                "force of 80,000 lb with 1.50 in OD coiled tubing and a configured tubing "
                "capacity of 6,100 m (maximum reel capacity 6,829 m). The equipment is "
                "supplied brand new, suitable for oilfield site environments."))
    st.append(P("The complete equipment consists of Trailer I and Trailer II. Trailer I "
                "carries the coiled tubing injector head, tubing reel skid, control cabin "
                "skid, hydraulic hose reels and pressure control equipment. Trailer II "
                "carries the power unit skid, three-phase generator, diesel fuel tank and "
                "tool box; the diesel power unit is described in the separate FOXSSON "
                "Diesel Power Pack catalogue."))
    st.append(table_title("Table 1 — Unit composition"))
    st.append(two_col([
        ["Module", "Contents"],
        ["Trailer I",
         "Trailer chassis I · control cabin skid · tubing reel skid · hydraulic hose "
         "reels · injector head with 72 in gooseneck · BOP · side-door stripper · BOP riser"],
        ["Trailer II",
         "Trailer chassis II · power unit skid (CAT C15) · 50 kW three-phase generator "
         "skid · 2,000 L diesel fuel tank · tool box skid"],
    ]))
    st.append(table_title("General requirements"))
    st.extend(bullets([
        "Operating ambient temperature: −29 to +55 °C.",
        "Design, manufacturing and quality control in accordance with the standards "
        "listed in Section 2.",
        "Control system, instrument boxes and related devices sealed with rainproof, "
        "sandproof and shock-resistant capability.",
        "Operating platforms, walkways, ladders and warning signs provided; all exposed "
        "moving parts and high-temperature components fitted with safety guards; two "
        "8 kg fire extinguishers provided for the complete unit.",
        "Instrumentation in SI and Imperial units; all gauges meet the applicable "
        "anti-vibration requirements.",
        "All hydraulic, pneumatic and electrical lines coded and labelled.",
        "Pre-paint surface preparation and primer coating; topcoat applied per the "
        "manufacturer's standard colour specification (SA 2.5; epoxy polyamide primer; "
        "final film thickness 85–100 µm).",
        "Equipment complies with HSE regulations regarding operator protection.",
        "Documentation delivered with the unit: product operation and O&amp;M manual "
        "(1 set); product certificate of conformity (1 set); packing list (2 copies); "
        "operation manuals for major purchased components (1 set).",
    ]))

    # ---------------- 2. standards ----------------
    st.append(h1("2.  Design and Manufacturing Standards"))
    st.append(P("The coiled tubing unit is designed and manufactured in accordance with, "
                "but not limited to, the following standards:"))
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

    st.append(h2("3.1  Main Technical Parameters"))
    st.append(two_col([
        ["Parameter", "Value"],
        ["Maximum pulling force", "80,000 lb"],
        ["Maximum injecting force", "40,000 lb"],
        ["Maximum speed — high gear", "200 ft/min"],
        ["Maximum speed — low gear", "108 ft/min"],
        ["Minimum running speed", "3 ft/min"],
        ["Gooseneck radius", "72 in"],
        ["Injector head design load capacity", "95,000 lb"],
        ["Maximum reel capacity (1.50 in tubing)", "6,829 m"],
        ["Configured tubing capacity", "6,100 m"],
        ["Operating ambient temperature", "−29 to +55 °C"],
    ]))

    st.append(h2("3.2  Trailer Chassis"))
    st.append(make_table([
        ["Parameter", "Trailer I", "Trailer II"],
        ["Permitted gross weight", "55 t", "40 t"],
        ["Overall dimensions (L×W×H)", "~14,500 × 2,500 × 1,700 mm",
         "~12,000 × 2,500 × 1,700 mm"],
        ["Axles", "3 × BPW 14 t (tandem)", "2 × BPW 14 t (tandem)"],
        ["Tires", "12.00R20 × 12", "12.00R20 × 8"],
        ["Leaf springs", "8 leaves", "8 leaves"],
        ["Brake system", "Brakes, brake shoes, ABS, parking brake",
         "Brakes, brake shoes, ABS, parking brake"],
        ["Landing gear", "30 t hydraulic landing gear; JOST A441-S-TAB single-acting "
                         "landing gear; max static load 60 t, max dynamic load 30 t",
         "30 t hydraulic landing gear; JOST A441-S-TAB single-acting landing gear"],
        ["Fifth wheel kingpin", "—", "JOST No. 90 kingpin with 3-1/2 in to 2-1/2 in "
                                     "adapter"],
        ["Frame material", "Q690CF (yield strength 690 MPa), CO<sub>2</sub> shielded arc "
                           "welded", "Q690CF, CO<sub>2</sub> shielded arc welded"],
        ["Electrical system", "24 V; LED lights (side marker, tail, turn signals, rear "
                              "fog); CCC certified", "24 V; LED lights; CCC certified"],
        ["Painting", "Per SA 2.5; epoxy polyamide primer; final film thickness "
                     "85–100 µm", "Per SA 2.5; epoxy polyamide primer; 85–100 µm"],
        ["Gross mass", "~31 t (excluding tubing)", "~20 t"],
    ], [120, (CONTENT_W - 120) / 2.0, (CONTENT_W - 120) / 2.0]))
    st.append(P("Spare tire: 1 pc (Trailer II).", "note"))

    st.append(h2("3.3  Injector Head"))
    st.append(P("The injector head is a FOXSSON product, equipped with a 72 in gooseneck "
                "suitable for 1.50 in OD coiled tubing."))
    st.append(two_col([
        ["Parameter", "Value"],
        ["Maximum pulling force", "80,000 lb"],
        ["Maximum injecting force", "40,000 lb"],
        ["Maximum speed — high gear", "200 ft/min"],
        ["Maximum speed — low gear", "108 ft/min"],
        ["Minimum running speed", "3 ft/min"],
        ["Gooseneck radius", "72 in (flared design, adjustable, foldable)"],
        ["Design load capacity (structural and auxiliary systems)", "95,000 lb"],
    ]))
    st.append(table_title("Construction"))
    st.extend(bullets([
        "Double planetary gearbox with high reduction ratio; each side has an input "
        "shaft, brake and power output sprocket; the integral drive sprocket ensures "
        "precise alignment and enhanced strength.",
        "Powered by a high-speed, high-pressure, swashplate-type variable-displacement "
        "piston hydraulic motor.",
        "Brake installed between the motor and gearbox; spring-loaded / "
        "pressure-released with manual braking capability.",
        "Hydraulic motor directly connected to two counterbalance valves to prevent "
        "runaway in case of power loss.",
        "The two hydraulic lines supplying the motor fitted with high-pressure filters "
        "with visual clogging indicators.",
        "Quick-change tubing gripping system; heavy-duty chains with quick-connect "
        "gripper block carriers; integral semi-circular grooved gripper blocks; each "
        "carrier has two lifetime-lubricated heavy-duty bearings, enabling gripper "
        "block changes for different tubing sizes without chain replacement.",
        "Tubing clamping by three independent hydraulic cylinders, each circuit "
        "equipped with an accumulator; clamping through a pair of integral, reversible, "
        "hardened and polished steel slide plates; the self-centering slide plate "
        "system ensures uniform loading on the gripper blocks and tubing; remotely "
        "controlled via valves on the control cabin panel.",
        "Chain tensioning by a tensioning hydraulic cylinder, remotely controlled from "
        "the control cabin.",
        "Chain lubrication by a pressurized spray system, remotely controlled via "
        "valves on the control cabin panel.",
        "Gooseneck position adjustable; flared design with 72 in bending radius; can "
        "be folded and disassembled for storage and transport.",
        "Double-acting hydraulic load cell indicating tubing weight (over-pull) and "
        "slack.",
        "Stripper connection flange at the injector head base, pin-type connection for "
        "quick disassembly.",
        "Outer frame with 4 lifting lugs for shipment and rig-up lifting of the "
        "injector head only.",
        "Short support legs (injector head with stripper installed) and a set of long, "
        "adjustable-length aluminium support legs for wellhead support.",
        "Folding work platform.",
        "Electronic and mechanical depth counters; depth displayed locally and "
        "remotely transmitted to the control console.",
    ]))

    st.append(h2("3.4  Pressure Control Equipment"))
    st.append(table_title("Table — Blowout Preventer (BOP)"))
    st.append(two_col([
        ["Item", "Specification"],
        ["Brand", "FET (Vanoil)"],
        ["Bore", "4-1/16 in"],
        ["Structure", "Integral, four-ram; from top to bottom: blind (full-seal), "
                      "shear, pipe-ram slips and pipe (half-seal) rams; hydraulically "
                      "controlled; hydraulic cylinder rated working pressure 3,000 psi"],
        ["Rated working / test pressure", "10,000 psi / 15,000 psi"],
        ["Operating temperature", "−20 °F to 250 °F"],
        ["Service environment", "H<sub>2</sub>S (H<sub>2</sub>S ≤ 0.5 psi)"],
        ["Applicable tubing size", "1 in to 2-3/8 in"],
        ["Top connection", "4-1/16 in-10K BX155 bolted flange, with 2 pcs 4-1/16 in-10K "
                           "BX155 flange × CB44 box adapters"],
        ["Bottom connection", "4-1/16 in-10K BX155 blind bore flange, with 1 pc "
                              "4-1/16 in-10K BX155 flange × CB44 pin adapter"],
        ["Side connection", "BX 2-1/16 in-10K BX152 bolted flange × Fig 2 in 1502 box"],
        ["Hydraulic connection", "NPT 1/2 in"],
        ["Rams", "Interchangeable by replacing the ram blocks; blind, slips and pipe "
                 "rams equipped with locking devices for mechanical locking after "
                 "hydraulic closure"],
        ["Configuration", "Configured for 1.50 in OD coiled tubing"],
    ]))
    st.append(table_title("Table — Side-Door Stripper"))
    st.append(two_col([
        ["Item", "Specification"],
        ["Brand", "FET (Vanoil)"],
        ["Bore", "4-1/16 in"],
        ["Structure", "Side-door, single-stage; hydraulically controlled; hydraulic "
                      "cylinder rated working pressure 3,000 psi"],
        ["Rated working / test pressure", "10,000 psi / 15,000 psi"],
        ["Operating temperature", "−20 °F to 250 °F"],
        ["Service environment", "H<sub>2</sub>S (H<sub>2</sub>S ≤ 0.5 psi)"],
        ["Applicable tubing size", "1 in to 2-7/8 in"],
        ["Top connection", "8 × 1-1/14 in-7UNC"],
        ["Bottom connection", "CB44 pin"],
        ["Side connection", "BX 2-1/16 in-10K BX152 bolted flange × Fig 2 in 1502 box"],
        ["Hydraulic connections", "Side-door opening NPT 3/8 in; ram opening NPT 1/2 in"],
        ["Configuration", "Configured for 1.50 in OD coiled tubing"],
    ]))
    st.append(table_title("Table — BOP Riser (Flow Tube)"))
    st.append(two_col([
        ["Item", "Specification"],
        ["Bore", "4.06 in"],
        ["Working pressure", "5,000 psi"],
        ["Quantity", "3 pcs of 6 ft and 6 pcs of 4 ft"],
        ["Connections", "Threaded at both ends: one end CB44 pin, other end CB44 box"],
    ]))

    st.append(h2("3.5  Hydraulic Hose Reels"))
    st.append(make_table([
        ["Reel", "Swivel connections", "Hose rating", "Hose length"],
        ["BOP control hose reel", "16", "3,000 psi", "40 m"],
        ["Injector head control hose reel", "16", "3,000 psi", "40 m"],
        ["Injector head power hose reel", "2", "3,000 psi", "40 m"],
    ], [CONTENT_W - 260, 90, 85, 85], align_center_cols=(1, 2, 3)))
    st.extend(bullets([
        "Hose reels driven by hydraulic motors, operated through directional and speed "
        "control valves.",
        "Reels located behind the coiled tubing reel; BOP and injector head control "
        "hose reels equipped with multi-port hydraulic swivels, directly connected to "
        "the quick-connection junction panel; nameplates installed on all bulkhead "
        "fittings.",
        "A 4-spool control valve located on the right side of the control cabin "
        "operates the hose reels (one spool per reel); an additional single-spool valve "
        "operates the cabin lift cylinder.",
        "Stainless steel hose clamps at hose bundle ends; stainless steel hose tags "
        "with 6 mm tall numbers on both sides; injector head and BOP hose bundles have "
        "chain and ring connection points.",
        "All hoses equipped with quick-connect fittings; fitting caps and plugs "
        "securely attached.",
    ]))

    st.append(h2("3.6  Control Cabin Skid"))
    st.append(P("The control cabin skid enables centralized monitoring and control of "
                "the key operating parameters of the coiled tubing equipment. The cabin "
                "measures 83 × 157 × 88 in (L×W×H) and is mounted on a skid with 4-point "
                "lifting lugs, a pin-type removable guard frame and 300 × 150 mm forklift "
                "pockets (1,830 mm centre-to-center). The cabin body is made of "
                "stainless steel."))
    st.extend(bullets([
        "Lifting-type cabin raised by hydraulic cylinders (stroke 800–1,000 mm) with "
        "mechanical locking in the raised position; pivot points with grease fittings "
        "and stainless steel pins.",
        "Fully enclosed, insulated cabin; swing-type sealed exterior door with "
        "300 × 300 mm observation window; emergency escape window at the rear; access "
        "ladder for roof access and emergency evacuation.",
        "5° slanted front window spanning the full cabin width with pneumatic "
        "windshield wipers and stainless steel guards; high-strength impact-resistant "
        "glass; two 450 × 600 mm sliding side windows with stainless steel protective "
        "bars.",
        "Pull-out entry platform parallel to the cabin; handrails on ladder and "
        "platform (stainless steel); fiberglass anti-slip grating on treads and "
        "platform.",
        "Roof with 4 × 220 VAC exterior floodlights (2 front, 2 rear) and 2 × 220 VAC "
        "interior lights; interior lights with 30-minute emergency battery backup; "
        "supply 220 VAC, 50 Hz.",
        "Two 12,000–18,000 BTU air conditioning units suitable for tropical climates.",
        "15,000 psi dual-pen circular chart recorder for wellhead and circulation "
        "pressure; air horn below the cabin front; marine-grade cables (12 V power, "
        "tachometer, engine control), 24 m long, stored on reels; four cable "
        "feed-through modules in the cabin floor.",
        "Operator seat (height-, tilt- and rotation-adjustable), full-width rear bench "
        "seat and side-wall work desk; two 8 kg fire extinguishers.",
    ]))
    st.append(table_title("Table — Principal controls and indicators"))
    st.append(two_col([
        ["Group", "Controls / indicators"],
        ["Injector head",
         "Emergency chain tensioning supply · chain lubrication selector switch · "
         "weight indicator (analog and digital display) · tubing clamping and chain "
         "tensioning controls"],
        ["BOP",
         "BOP supply switch · BOP manual emergency switch · BOP supply and system "
         "pressure gauges · blind ram control (with lock and latching device) · shear "
         "ram control (with lock and latching device) · pipe ram control (with lock and "
         "latching device) · slips ram control (with lock and latching device) · "
         "auxiliary BOP control (2 sets, with lock and latching device)"],
        ["Stripper",
         "No. 1 and No. 2 stripper pressure gauges · stripper selector control valve "
         "(No. 1 / No. 2) · stripper quick-clamp valve · stripper pressure relief valve "
         "· No. 1 and No. 2 stripper directional control valves · pneumatic hand pump "
         "air pressure regulating valve and pressure gauge"],
        ["Pressure measurement",
         "Wellhead pressure gauge (MD TOTCO, 15,000 psi) · circulation pressure gauge "
         "(MD TOTCO, 15,000 psi)"],
        ["Data displays",
         "Coiled tubing flow rate electronic display · coiled tubing depth electronic "
         "display · weight indicator (analog and digital)"],
        ["Tubing reel",
         "Reel brake control · reel tension control · reel directional control (with "
         "locking device) · reel pressure gauge · reel brake pressure gauge · guide arm "
         "lift/lower control (with locking device) · forced tubing guide control · "
         "tubing lubrication control"],
        ["Lighting and auxiliary",
         "Front and rear light switches · cabin interior light switch · console panel "
         "lighting switch · air horn control · windshield wiper control"],
    ]))
    st.append(P("All emergency levers are red in colour.", "note"))

    st.append(h2("3.7  Data Acquisition and Analysis Software"))
    st.append(P("The data acquisition and analysis software comprises the Tubing Analysis "
                "System (TAS), the Fatigue Analysis System (FACT) and the Data "
                "Acquisition System (DAS); three systems in total. Software by MEDCO, "
                "supplied with dongle and antivirus; compatible with Microsoft Windows "
                "and installable on multiple computers."))
    st.append(P("<b>TAS</b> — the Tubing Analysis System is a computer program for the "
                "simulations frequently required in coiled tubing applications. It serves "
                "as a coiled tubing operations simulator, enabling the design of flow "
                "rate strings, drillpipe applications, underbalanced drilling, cementing "
                "and line simulations; the fluid circulation module covers coiled tubing, "
                "drillpipe, underbalanced drilling and other fluid circulation "
                "applications."))
    st.append(P("<b>FACT</b> — the Fatigue Analysis System optimizes the safe use of "
                "coiled tubing strings. It tracks and analyses the life consumption of a "
                "single coiled tubing string or string sections operating in a well or at "
                "the oilfield site and returns consumption data, helping to determine the "
                "maximum number of operating cycles before fatigue failure as a function "
                "of internal pressure and gooseneck/reel dimensions."))
    st.append(P("<b>DAS</b> — the Data Acquisition System collects and displays the "
                "following parameters:"))
    st.append(make_table([
        ["No.", "Parameter", "No.", "Parameter"],
        ["A", "Over-pull (tubing weight)", "K", "Injector head hydraulic motor pressure"],
        ["B", "Slack (tubing light)", "L", "Reel hydraulic motor pressure"],
        ["C", "Circulation pressure", "M", "Reel brake pressure"],
        ["D", "Wellhead pressure", "N", "Stripper pressure"],
        ["E", "Coiled tubing speed", "O", "Injector head brake pressure"],
        ["F", "Coiled tubing depth", "P", "Over-pull"],
        ["G", "Flow rate", "Q", "Engine running hours"],
        ["H", "BOP hydraulic pressure", "R", "Power unit engine oil pressure"],
        ["I", "Chain gripping pressure", "", ""],
        ["J", "Chain tensioning pressure", "", ""],
    ], [45, (CONTENT_W - 90) / 2.0, 45, (CONTENT_W - 90) / 2.0],
        align_center_cols=(0, 2)))

    # ---------------- 4. tubing reel body ----------------
    st.append(h1("4.  Tubing Reel Body"))
    st.append(P("The tubing reel skid consists of the coiled tubing reel, lubrication "
                "oil tank and skid frame. The skid base is equipped with a drip pan, "
                "300 × 150 mm forklift pockets (1,830 mm centre-to-center) and lifting "
                "lugs at each corner; the base is enclosed and fitted with a drain port."))
    st.append(two_col([
        ["Item", "Specification"],
        ["Overall dimensions (L×W×H)", "~4,800 × 2,500 × 3,500 mm"],
        ["Total weight", "~8 t (excluding tubing)"],
        ["Reel inner diameter (core)", "84 in"],
        ["Flange diameter", "135 in"],
        ["Reel internal width", "70 in"],
        ["Maximum reel capacity", "6,829 m of 1.50 in OD tubing"],
        ["Configured tubing capacity", "6,100 m of 1.50 in OD tubing"],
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
    st.append(P("The reel is directly driven by a hydraulic motor and gearbox mounted on "
                "the left side, with a quick-connect junction panel with quick-connect "
                "fittings for connecting the hydraulic motor and the hydraulic power "
                "supply."))
    st.extend(bullets([
        "Reel control hydraulic lines use quick-connect fittings for rapid connection "
        "and disconnection; hydraulic lines and quick-connect fittings are Eaton or "
        "equivalent brand.",
        "A quick-connection panel is provided for hydraulic lines and electrical/"
        "pneumatic circuits, enabling rapid connection and disconnection between the "
        "reel body and the hydraulic, electrical and pneumatic systems.",
        "Reel direction, speed, tension and brake are controlled from the control "
        "cabin: reel brake control, reel tension control, reel directional control "
        "(with locking device), reel pressure gauge and reel brake pressure gauge.",
        "Reel drive power is supplied from the power unit auxiliary hydraulic system "
        "(32 gpm design flow at 2,500 psi relief setting; refer to the FOXSSON Diesel "
        "Power Pack catalogue).",
    ]))

    # ---------------- 6. guide, counter, lubrication ----------------
    st.append(h1("6.  Tubing Guide, Depth Counter and Lubrication"))
    st.extend(bullets([
        "The tubing guide performs automatic guiding via chain drive or manual forced "
        "guiding via a hydraulic motor; automatic/manual switching is achieved through "
        "a clutch.",
        "The guide arm elevation angle is adjusted by a hydraulic cylinder to "
        "accommodate different wellhead heights and different layers of coiled tubing "
        "on the reel; the maximum elevation angle is 87°.",
        "An adjustable depth counter is mounted on the guide, suitable for 1-1/4 in to "
        "2-7/8 in OD coiled tubing; it has a 5-digit resettable mechanical counter, and "
        "an electronic encoder feeds signals to the data acquisition system; the "
        "display can toggle between the guide encoder and the injector head encoder "
        "signals.",
        "The depth counter is remotely controlled from the control cabin via the "
        "pneumatic control system.",
        "A spray-type coiled tubing lubrication device is installed behind the "
        "adjustable depth counter, remotely controlled from the control cabin via the "
        "pneumatic control system.",
        "The tubing lubrication oil tank has a capacity of 112 L and is provided with "
        "a pressure vessel inspection certificate.",
    ]))

    # ---------------- 7. swivel and manifold ----------------
    st.append(h1("7.  Swivel and High-Pressure Manifold"))
    st.extend(bullets([
        "The swivel and the internal and external manifolds use 2 in high-pressure "
        "piping rated for 10,000 psi working pressure.",
        "The manifold system is equipped with one 1.75 in swivel, one Cameron 2 in "
        "liquid turbine flow meter, two plug valves and one set of Honeywell pressure "
        "sensors measuring circulation pressure and transmitting data to the control "
        "cabin.",
        "The swivel is FET brand.",
        "The internal manifold system includes 2 in FIG 1502 wing unions, plug valves, "
        "T-unions and plugs, with a ball injection port.",
    ]))

    # ---------------- 8. general arrangement ----------------
    st.append(h1("8.  General Arrangement"))
    d = reel_layout()
    fh = CONTENT_W * d.height / float(d.width)
    if fh > 700:
        fh = 700
        fw = fh * d.width / float(d.height)
    else:
        fw = CONTENT_W
    st.append(DrawingFlowable(d, fw, fh))
    st.append(P("Figure 1 — Tubing reel skid general arrangement (open layout): plan "
                "view and side elevation. Dimensions in mm (inch).", "caption"))

    # ---------------- 9. operating description ----------------
    st.append(h1("9.  Operating Description"))
    st.append(h2("9.1  Checks before operation"))
    st.extend(bullets([
        "Verify that all reel controls are in the safe start-up position.",
        "Verify that all quick-disconnect couplings are properly connected.",
        "Check the fluid level in the tubing lubrication tank and fill when required.",
    ]))
    st.append(h2("9.2  Reel drive"))
    st.append(P("The reel is driven directly by the hydraulic motor and gearbox from the "
                "auxiliary hydraulic system. Direction, speed, tension and braking are "
                "controlled from the control cabin; the reel directional control valve is "
                "fitted with a locking device. Reel drive and brake circuit pressures are "
                "indicated by the reel pressure gauge and the reel brake pressure gauge "
                "on the cabin panel."))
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
                "encoder and the injector head encoder signals."))
    st.append(h2("9.5  Tubing lubrication"))
    st.append(P("The spray-type lubrication device behind the depth counter lubricates "
                "the coiled tubing; it is remotely controlled from the control cabin via "
                "the pneumatic control system. Oil coverage through the tubing oiler is "
                "checked during operation and the needle valve on the lubrication tank is "
                "adjusted as necessary."))
    st.append(h2("9.6  After operation and transport"))
    st.append(P("After operation, the tubing lubrication tank is filled and the hydraulic "
                "system is inspected for leaks; fittings are tightened and O-rings "
                "replaced as required. For transport, the reel body is secured by the "
                "lug plates, round-link chains and ratchet-type tensioners; the reel body "
                "can be removed from the skid using the lifting frame."))

    # ---------------- 10. maintenance ----------------
    st.append(h1("10.  Maintenance Schedule"))
    st.append(P("The following schedule is for guidance only; the frequency of "
                "maintenance depends on the operating environment and on the age and "
                "condition of the unit. Clean grease fittings before greasing to prevent "
                "entrapping dirt or other contaminants; do not apply grease while the "
                "reel is rotating."))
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
         "Check the oil level in the gearbox and top up with heavy-duty gear lubricant. "
         "Clean and grease the guide-arm chain drive and bearings. Tighten setscrews on "
         "bearings, set collars and sprockets. Check the tubing oiler wick for wear and "
         "replace if necessary. Inspect the depth counter drive and clutch."],
    ]))

    # ---------------- 11. brands ----------------
    st.append(h1("11.  Component Brand Reference"))
    st.append(two_col([
        ["Brand", "Scope of supply"],
        ["FOXSSON", "Injector head; tubing reel package"],
        ["FET (Vanoil)", "BOP; side-door stripper; BOP riser; swivel"],
        ["Cameron", "2 in liquid turbine flow meter"],
        ["Honeywell", "Circulation pressure sensors"],
        ["MD TOTCO", "Wellhead and circulation pressure gauges (15,000 psi)"],
        ["MEDCO", "TAS, FACT and Data Acquisition System software"],
        ["NOV", "Downhole tools"],
        ["Eaton (or equivalent)", "Hydraulic quick-connect fittings"],
        ["BPW", "Trailer axles (Trailer I and Trailer II)"],
        ["JOST", "Landing gear and fifth-wheel kingpin"],
    ]))

    # ---------------- 12. accessories and spares ----------------
    st.append(h1("12.  Accessories and Two-Year Spare Parts"))

    st.append(h2("12.1  Accessories (quantity: 3 units)"))
    st.append(make_table([
        ["No.", "Description", "Qty."],
        ["1", "Adapter 7-1/16 in quick Otis union pin to 4-1/16 in quick union box "
              "(CB44)", "3"],
        ["2", "6 in-3,000 psi flange × 4-1/16 in union box", "3"],
        ["3", "3 in-3,000 psi flange × 4-1/16 in union box", "3"],
        ["4", "3 in-5,000 psi flange × 4-1/16 in union box", "3"],
        ["5", "6 in-5,000 psi flange × 4-1/16 in union box", "3"],
        ["6", "Gripper blocks set for 1-3/4 in (injector head)", "120"],
        ["7", "Gripper blocks set for 1-1/2 in (injector head)", "180"],
        ["8", "BOP conversion kit, 1-3/4 in", "3 sets"],
        ["9", "BOP conversion kit, 2-3/8 in", "2 sets"],
        ["10", "Stripper conversion kit, 1-3/4 in", "3 sets"],
        ["11", "Stripper conversion kit, 2-3/8 in", "2 sets"],
    ], [40, CONTENT_W - 110, 70], align_center_cols=(0, 2)))

    st.append(h2("12.2  Downhole tools (NOV brand)"))
    st.append(make_table([
        ["No.", "Description", "Qty."],
        ["1", "Full-size dimple / slips connector for 1.5 in CT", "3"],
        ["2", "Knuckle joint for 1.5 in CT", "3"],
        ["3", "Centralizer (bow spring)", "3"],
    ], [40, CONTENT_W - 110, 70], align_center_cols=(0, 2)))

    st.append(h2("12.3  Two-year spare parts"))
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
    st.append(table_title("Injector head"))
    st.append(make_table([
        ["No.", "Description", "Qty."],
        ["1", "Gripper block cushion pad", "12"],
        ["2", "Gooseneck roller", "6"],
        ["3", "Load cell transmission fluid", "3"],
        ["4", "Load cell repair kit", "3"],
    ], [40, CONTENT_W - 110, 70], align_center_cols=(0, 2)))
    st.append(table_title("Wellhead control equipment"))
    st.append(make_table([
        ["No.", "Description", "Qty."],
        ["1", "BOP repair kit", "3"],
        ["2", "Stripper repair kit", "3"],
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
    keys = {s: s for s in SECTIONS}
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
