# -*- coding: utf-8 -*-
"""FOXSSON FET — Diesel Power Pack technical catalogue (A4 PDF)."""

import pymupdf
from reportlab.platypus import NextPageTemplate, PageBreak

from common import (P, S, h1, h2, bullets, make_table, CoverFlowable, CatalogDoc,
                    LOGO, CONTENT_W, DrawingFlowable)
from figures import hydraulic_schematic

OUT = "/home/user/opensource.guide/catalogs/FOXSSON_FET_Diesel_Power_Pack_Catalogue.pdf"
DOC_NO = "FX-PP-C15-001"
REV = "A"
DATE = "December 2026"
HEADER_RIGHT = "Diesel Power Pack — Technical Catalogue"

SECTIONS = [
    "General Overview",
    "Package Specification",
    "Diesel Engine — CAT C15",
    "Transfer Case / Pump Drive",
    "Hydraulic System",
    "Hydraulic Schematic",
    "Control Panel",
    "Operating Description",
    "Maintenance Schedule",
    "Component Brand Reference",
    "Two-Year Spare Parts",
]

W1 = 150
W2 = CONTENT_W - W1


def two_col(rows, w1=W1):
    return make_table(rows, [w1, CONTENT_W - w1])


def story(toc):
    st = []
    st.append(CoverFlowable(
        LOGO, "FOXSSON FET", "DIESEL POWER PACK",
        "Hydraulic Power Unit — Technical Catalogue",
        ["CAT C15 · 540 HP @ 2,100 RPM", "Skid-Mounted Diesel Hydraulic Power Unit"],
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
    st.append(P("This catalogue describes the Diesel Power Pack supplied by Foxsson "
                "Energy Technology Co., Ltd. (FOXSSON FET). The power pack is a "
                "skid-mounted diesel hydraulic power unit for coiled tubing workover "
                "packages. It provides all hydraulic power required to operate and "
                "control the coiled tubing reel, injector head, power hose reels and the "
                "BOP control system."))
    st.append(P("The power unit skid carries the diesel engine, fuel tank, transfer "
                "case, hydraulic pumps, hydraulic tank, radiator, generator and "
                "batteries. The skid base is equipped with a drip pan, 300 × 150 mm "
                "forklift pockets (1,830 mm centre-to-center) and lifting lugs at each "
                "corner; the base is enclosed and fitted with a drain port."))
    st.extend(bullets([
        "The hydraulic system is engine-driven through a transfer case, with complete "
        "hydraulic components, safety devices and auxiliary devices to ensure stable "
        "system operation.",
        "High-quality hydraulic oil suitable for all seasons is supplied.",
        "Piping is bundled and labelled by system and tested at 1.5 times the rated "
        "working pressure.",
        "All hydraulic components are arranged and installed in accordance with the "
        "relevant technical standards and are easy to disassemble, repair and replace.",
    ]))

    # ---------------- 2. package specification ----------------
    st.append(h1("2.  Package Specification"))

    st.append(h2("2.1  Power Unit Skid"))
    st.append(two_col([
        ["Item", "Specification"],
        ["Overall dimensions (L×W×H)", "~4,800 × 2,500 × 2,800 mm"],
        ["Total weight", "~10 t (excluding fluids)"],
        ["Mounted equipment", "Diesel engine · fuel tank · transfer case · hydraulic "
                              "pumps · hydraulic tank · radiator · generator · "
                              "batteries"],
        ["Skid base", "Drip pan with drain port · forklift pockets 300 × 150 mm at "
                      "1,830 mm centres · lifting lugs at each corner · enclosed base"],
    ]))

    st.append(h2("2.2  Companion Skids"))
    st.append(make_table([
        ["Item", "Specification"],
        ["Three-phase AC generator skid",
         "Rated power 50 kW · voltage 220 V · dimensions ~1,880 × 900 × 1,300 mm · "
         "weight ~1,200 kg · ambient temperature 60 °C · air intake turbocharged with "
         "aftercooler · electronic speed governor · 24 V electric start · closed-loop "
         "water cooling · skid base with lifting holes"],
        ["Tool box skid",
         "Dimensions ~5,000 × 2,500 × 2,400 mm · forklift pockets 300 × 150 mm "
         "(1,830 mm centre-to-center) · lifting lugs at each corner"],
        ["Diesel fuel tank", "Capacity 2,000 L (separate tank)"],
    ], [120, CONTENT_W - 120]))

    # ---------------- 3. diesel engine ----------------
    st.append(h1("3.  Diesel Engine — CAT C15"))
    st.append(P("The power pack is equipped with a CAT C15 turbocharged diesel engine, "
                "4-stroke, 6-cylinder, rated 540 HP at 2,100 RPM."))
    st.append(two_col([
        ["Item", "Specification"],
        ["Model", "CAT C15"],
        ["Type", "Turbocharged diesel engine, 4-stroke, 6-cylinder"],
        ["Rated power", "540 HP @ 2,100 RPM"],
        ["Engine management", "Electronic engine management system"],
        ["Starting", "24 V electric starter motor"],
        ["Charging", "24 V 80 A DC alternator"],
        ["Exhaust", "Horizontal exhaust muffler system"],
        ["Air cleaner", "Heavy-duty air cleaner with restriction indicator"],
        ["Emergency shutdown", "Intake shut-off valve for emergency engine shutdown"],
        ["Cooling", "Heavy-duty radiator, suitable for +55 °C ambient operating "
                    "conditions"],
        ["Flywheel housing", "SAE No. 1"],
        ["Engine control panel", "Start, stop, emergency stop and speed control; engine "
                                 "status indicators"],
    ]))

    st.append(h2("3.1  Engine Air System"))
    st.append(P("A BENDIX 31.4 CFM air compressor and air system is provided, including "
                "a 100 L air receiver, FRL units, safety valve, bleed valve, air pressure "
                "gauge and the necessary hose fittings. The compressor maintains 0.8 MPa "
                "pressure in the receiver."))

    st.append(h2("3.2  Engine Fuel System"))
    st.append(P("A 550 L stainless steel diesel fuel tank is provided. A baffle plate is "
                "installed between the suction and return lines inside the tank, with a "
                "drain valve at the tank bottom."))

    # ---------------- 4. transfer case ----------------
    st.append(h1("4.  Transfer Case / Pump Drive"))
    st.append(P("A FUNK transfer case / pump drive is mounted directly to the SAE No. 1 "
                "flywheel housing (STABLE transfer case available as an alternative). "
                "The pump drive powers the hydraulic pump sections described in "
                "Section 5; the pump configuration follows the hydraulic circuit design "
                "basis and the general arrangement shown in Figure 1."))

    # ---------------- 5. hydraulic system ----------------
    st.append(h1("5.  Hydraulic System"))
    st.append(P("The hydraulic system is engine-driven and equipped with complete "
                "hydraulic components, safety devices and auxiliary devices. Hydraulic "
                "pumps, valves and components are Parker (Denison)."))

    st.append(h2("5.1  Main Hydraulic System (Injector Drive)"))
    st.append(P("The main hydraulic system drives the injector head. It is a closed-loop "
                "system consisting of hydraulic pumps, hydraulic motors, hydraulic valves "
                "and filters, with stepless speed regulation. The two hydraulic lines "
                "supplying the injector motor are fitted with high-pressure filters with "
                "visual clogging indicators."))

    st.append(h2("5.2  Auxiliary Hydraulic System"))
    st.append(P("The auxiliary hydraulic system is powered by hydraulic pumps for the "
                "following equipment:"))
    st.extend(bullets([
        "Tubing reel drive motor",
        "Tubing guide motor",
        "Tubing guide height control cylinder",
        "Hose reel motors",
        "Control cabin lift cylinder",
        "BOP control",
        "Stripper control",
        "Injector head chain gripper clamping system",
        "Injector head chain tensioning system",
        "Hydraulic oil cooling fan",
    ]))

    st.append(h2("5.3  Circuit Design Basis"))
    st.append(P("The hydraulic circuits are designed to the following basis at the "
                "rated engine speed of 2,100 RPM:"))
    st.append(make_table([
        ["Circuit", "Design flow", "Relief setting"],
        ["Injector (closed loop)", "Variable displacement, stepless", "—"],
        ["Reel", "32 gpm", "2,500 psi"],
        ["Levelwind", "19 gpm", "2,500 psi"],
        ["Cooling fan", "15 gpm", "—"],
        ["BOP", "15 gpm", "3,000 psi"],
        ["Priority", "15 gpm", "3,000 psi"],
        ["Auxiliary", "32 gpm", "2,500 psi"],
    ], [CONTENT_W - 240, 120, 120], align_center_cols=(1, 2)))

    st.append(h2("5.4  BOP and Priority Accumulators"))
    st.append(P("Accumulators matched to the BOP control are installed in the hydraulic "
                "system to enable BOP operation and control in the event of hydraulic "
                "system failure. Four 10 US gal accumulators rated at 3,000 psi serve "
                "the BOP system and one 2.5 US gal accumulator rated at 3,000 psi serves "
                "the priority system; all accumulators are PED approved."))

    st.append(h2("5.5  Manual Hand-Pump Backup"))
    st.append(P("A manual hand-pump system is provided to supply backup power for the "
                "BOP, the stripper, the injector head chain clamping system and the "
                "injector head chain tensioning system."))

    st.append(h2("5.6  Reservoir, Filtration and Cooling"))
    st.extend(bullets([
        "Hydraulic oil reservoir with inlet suction strainers and accessible clean-out "
        "covers; drain and isolation valves integral to the filters on the suction "
        "side; visible level indicator mounted in-board; temperature gauge and drain "
        "valve fitted to the tank.",
        "Check valves installed between the tank / reservoir and the filters to "
        "facilitate easy filter changes.",
        "An air-to-oil heat exchanger mounted separately from the engine radiator, "
        "with a hydraulically driven cooling fan.",
        "Hydraulic oil, engine oil and fuel filters mounted together in easily "
        "accessible areas to facilitate filter changing.",
    ]))

    # ---------------- 6. hydraulic schematic ----------------
    st.append(h1("6.  Hydraulic Schematic"))
    d = hydraulic_schematic()
    fh = CONTENT_W * d.height / float(d.width)
    st.append(DrawingFlowable(d, CONTENT_W, fh))
    st.append(P("Figure 1 — Hydraulic schematic of the FOXSSON FET diesel power pack: "
                "CAT C15 engine, FUNK / STABLE transfer case, Parker (Denison) hydraulic "
                "components, Eaton (or equivalent) quick-connect fittings.", "caption"))
    st.append(P("Note: Before breaking any line in the BOP circuit, refer to the BOP "
                "pressure gauge on the power pack and ensure that the circuit pressure "
                "is zero.", "note"))

    # ---------------- 7. control panel ----------------
    st.append(h1("7.  Control Panel"))
    st.append(P("A stainless steel local control panel with a stainless steel lift-up "
                "door is mounted on the power pack skid; the door lifts above horizontal "
                "for extra head clearance and is supported on gas struts, one strut "
                "fitted with a mechanical lock to prevent accidental closing. The panel "
                "houses the controls and indicators for the engine and the hydraulic "
                "circuits:"))
    st.append(make_table([
        ["No.", "Control / Indicator", "Function"],
        ["1", "Engine control panel", "Start, stop, emergency stop and speed control; "
                                      "engine status indicators"],
        ["2", "Throttle system", "Engine speed control with remote / local select"],
        ["3", "Reel circuit control valve and pressure gauge", "Reel drive circuit "
                                                               "control and pressure"],
        ["4", "Levelwind circuit control valve and pressure gauge", "Levelwind circuit "
                                                                    "control and pressure"],
        ["5", "Auxiliary circuit control valve, pressure control valve and pressure "
              "gauge", "Auxiliary outlets"],
        ["6", "Priority circuit drain valve and pressure gauge", "Priority circuit"],
        ["7", "BOP circuit drain valve and pressure gauge", "BOP circuit"],
        ["8", "Injector in-hole pressure gauge", "Pre-set pressure for in-hole "
                                                 "direction"],
        ["9", "Injector out-hole pressure gauge", "Pre-set pressure for out-hole "
                                                  "direction"],
        ["10", "Charge pressure gauge", "Pump charge manifold pressure"],
        ["11", "Hydraulic oil temperature gauge", "Reservoir oil temperature"],
        ["12", "Air pressure gauge", "Pneumatic system pressure"],
        ["13", "Oil pressure gauge", "Engine oil pressure"],
        ["14", "Water temperature gauge", "Engine coolant temperature"],
        ["15", "Engine tachometer and voltmeter", "Engine speed and charging voltage"],
        ["16", "Emergency shutdown", "Air-operated engine air shut-off; shutdown for "
                                     "high water temperature and loss of oil pressure "
                                     "built into the engine management system"],
    ], [40, 215, CONTENT_W - 255], align_center_cols=(0,)))
    st.append(P("Relief valve pilot dump controls and gauges are positioned for easy "
                "access during engine start-up.", "note"))

    # ---------------- 8. operating description ----------------
    st.append(h1("8.  Operating Description"))

    st.append(h2("8.1  Unit Preparation"))
    st.append(P("Before starting the engine, verify that all cooling system drain cocks "
                "are installed and closed, that the coolant is filled to specification, "
                "and check the engine lubricating oil level, the hydraulic reservoir "
                "level, the fuel supply and the battery condition. Set all circuit "
                "control valves to the safe start-up position. Refer to the engine "
                "manufacturer's operating manual for full starting instructions."))

    st.append(h2("8.2  Start and Warm-Up"))
    st.append(P("Start the engine from the engine control panel and allow it to warm up "
                "at idle. Verify engine oil pressure, coolant temperature, charging "
                "voltage and air pressure on the panel gauges before applying hydraulic "
                "load. The relief valve pilot dump controls and gauges are accessible "
                "for engine start-up."))

    st.append(h2("8.3  Circuit Operation"))
    st.append(P("The injector circuit is a closed-loop system with stepless speed "
                "regulation. The reel, levelwind and auxiliary circuits are protected by "
                "relief valves at their design settings (Section 5.3). The BOP and "
                "priority pumps charge their accumulators; once the pre-set pressure is "
                "reached, the unloader valves return the pump flow to the reservoir. The "
                "auxiliary circuit is supplied through a diverter valve that allows flow "
                "to one circuit at a time."))
    st.append(P("The manual hand pump provides emergency backup supply for the BOP, the "
                "stripper and the injector head chain clamping and tensioning systems."))

    st.append(h2("8.4  Shutdown"))
    st.append(P("Stop the engine with the engine control panel stop control. In an "
                "emergency, actuate the emergency stop; the air-operated intake shut-off "
                "valve stops the engine by shutting off the intake air. The engine "
                "management system also shuts down the engine on high water temperature "
                "or loss of oil pressure."))

    # ---------------- 9. maintenance ----------------
    st.append(h1("9.  Maintenance Schedule"))
    st.append(P("The following schedule is for guidance only; engine service intervals "
                "are governed by the engine manufacturer's operating manual. Clean "
                "grease fittings before greasing; stop the engine before carrying out "
                "any service work."))
    X = "X"
    st.append(make_table([
        ["Item", "Daily", "100 h", "500 h", "1,000 h", "2,000 h"],
        ["Engine lubricating oil level", X, "", "", "", ""],
        ["Cooling system level and condition", X, "", "", "", ""],
        ["Fuel tank water and sediment drain", X, "", "", "", ""],
        ["Air cleaner restriction indicator", X, "", "", "", ""],
        ["Air receiver drain", X, "", "", "", ""],
        ["Visual leak inspection — fuel / hydraulic / air", X, "", "", "", ""],
        ["Hydraulic reservoir level and temperature", X, "", "", "", ""],
        ["Battery, connections and electrolyte", "", X, "", "", ""],
        ["Drive belts and flexible hoses", "", X, "", "", ""],
        ["Manual hand-pump function check", "", X, "", "", ""],
        ["Fuel filter / strainer elements", "", "", X, "", ""],
        ["Lubricating oil and filter change", "", "", X, "", ""],
        ["Hydraulic return filter element", "", "", X, "", ""],
        ["High-pressure filter elements (injector supply)", "", "", X, "", ""],
        ["Suction strainers cleaning", "", "", X, "", ""],
        ["Gauges and quick-connect fittings condition", "", "", X, "", ""],
        ["Generator engine service (per its manual)", "", "", X, "", ""],
        ["Air compressor / air system service", "", "", "", X, ""],
        ["Radiator and cooler core cleaning", "", "", "", X, ""],
        ["Accumulator nitrogen pre-charge check", "", "", "", X, ""],
        ["Emergency shutdown and safety system function test", "", "", "", X, ""],
        ["Engine mounts and structural fasteners", "", "", "", "", X],
        ["Hydraulic oil replacement (after oil analysis)", "", "", "", "", X],
    ], [CONTENT_W - 240, 48, 48, 48, 48, 48], align_center_cols=(1, 2, 3, 4, 5)))

    # ---------------- 10. brands ----------------
    st.append(h1("10.  Component Brand Reference"))
    st.append(two_col([
        ["Brand", "Scope of supply"],
        ["CAT", "Diesel engine"],
        ["FUNK / STABLE", "Transfer case / pump drive"],
        ["Parker (Denison)", "Hydraulic pumps, valves and components"],
        ["BENDIX", "Air compressor and air system"],
        ["Eaton (or equivalent)", "Hydraulic quick-connect fittings"],
    ]))

    # ---------------- 11. spares ----------------
    st.append(h1("11.  Two-Year Spare Parts"))

    st.append(h2("11.1  Engine"))
    st.append(make_table([
        ["No.", "Description", "Qty."],
        ["1", "C15 engine fuel filter", "3"],
        ["2", "C15 engine air filter", "3"],
        ["3", "C15 engine oil filter", "3"],
    ], [40, CONTENT_W - 110, 70], align_center_cols=(0, 2)))

    st.append(h2("11.2  Hydraulic system"))
    st.append(make_table([
        ["No.", "Description", "Qty."],
        ["1", "Ball valve (2-way)", "3"],
        ["2", "Ball valve (3-way)", "3"],
        ["3", "Pressure gauge, 40 MPa", "3"],
        ["4", "Pressure gauge, 25 MPa", "3"],
        ["5", "Pressure gauge, 16 MPa", "3"],
        ["6", "Pressure gauge, 6 MPa", "3"],
        ["7", "Air pressure gauge, 0–200 psi", "3"],
        ["8", "Suction filter element", "3"],
        ["9", "Return filter element", "3"],
        ["10", "High-pressure filter element", "3"],
        ["11", "Charge filter", "3"],
        ["12", "Air filter element", "3"],
        ["13", "Quick-connect fitting, 3/8 in", "3"],
        ["14", "Quick-connect fitting, 3/4 in", "3"],
        ["15", "Quick-connect fitting, 1/2 in", "3"],
        ["16", "Nitrogen accumulator charging kit", "3"],
        ["17", "O-ring, 1/2 in flange connection", "6"],
        ["18", "O-ring, 3/4 in flange connection", "6"],
        ["19", "O-ring, 1 in flange connection", "6"],
        ["20", "O-ring, 1-1/4 in flange connection", "6"],
        ["21", "O-ring, 1-1/2 in flange connection", "6"],
        ["22", "O-ring, 2 in flange connection", "6"],
    ], [40, CONTENT_W - 110, 70], align_center_cols=(0, 2)))
    return st


def render(toc, total=None):
    doc = CatalogDoc(OUT, "", HEADER_RIGHT, DOC_NO, REV,
                     "Diesel Power Pack — Technical Catalogue", total_pages=total)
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
    print("power pack catalogue written:", OUT)
    print("pages:", n, "| toc:", toc)
