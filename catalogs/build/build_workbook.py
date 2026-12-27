# -*- coding: utf-8 -*-
"""Build the FOXSSON FET catalogues data workbook (.xlsx)."""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

NAVY = "013147"
ALT = "F6F9FA"

wb = Workbook()

thin = Side(style="thin", color="C7D2D9")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
HDR_FILL = PatternFill("solid", fgColor=NAVY)
HDR_FONT = Font(name="DejaVu Sans", bold=True, color="FFFFFF", size=10)
CELL_FONT = Font(name="DejaVu Sans", size=10)
BOLD_FONT = Font(name="DejaVu Sans", size=10, bold=True)
ALT_FILL = PatternFill("solid", fgColor=ALT)
WRAP = Alignment(vertical="center", wrap_text=True)
LEFT = Alignment(vertical="center", horizontal="left", wrap_text=True)


def add_sheet(title, headers, rows, widths, freeze="A2"):
    ws = wb.create_sheet(title)
    for c, h in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=c, value=h)
        cell.fill = HDR_FILL
        cell.font = HDR_FONT
        cell.border = BORDER
        cell.alignment = Alignment(vertical="center", horizontal="left", wrap_text=True)
    for r, row in enumerate(rows, start=2):
        for c, v in enumerate(row, start=1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.font = CELL_FONT
            cell.border = BORDER
            cell.alignment = WRAP
            if (r % 2) == 0:
                cell.fill = ALT_FILL
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = freeze
    ws.row_dimensions[1].height = 22
    return ws


# ---------------- Index ----------------
del wb["Sheet"]
add_sheet(
    "Index",
    ["Document", "Type", "Document No.", "Rev.", "Issue Date", "Pages / Sheets", "Notes"],
    [
        ["FOXSSON FET Work Reel Package — Technical Catalogue", "PDF catalogue",
         "FX-CTU-WR-80K-001", "A", "December 2026", "13",
         "Trailer-mounted CTU 80K · 1.50 in OD · 6,100 m; includes General Arrangement (open layout) page"],
        ["FOXSSON FET Diesel Power Pack — Technical Catalogue", "PDF catalogue",
         "FX-PP-C15-001", "A", "December 2026", "9",
         "CAT C15 · 540 HP @ 2,100 RPM; includes Hydraulic Schematic (Figure 1)"],
        ["FOXSSON FET Catalogues — Data Workbook", "Excel workbook", "—", "A",
         "December 2026", "7 sheets",
         "Editable data extracted from both catalogues"],
    ],
    [46, 16, 18, 6, 14, 14, 52],
)

# ---------------- Work Reel — Specifications ----------------
add_sheet(
    "Work Reel Specs",
    ["Section", "Parameter", "Value"],
    [
        ["Main technical parameters", "Maximum pulling force", "80,000 lb"],
        ["", "Maximum injecting force", "40,000 lb"],
        ["", "Maximum speed — high gear", "200 ft/min"],
        ["", "Maximum speed — low gear", "108 ft/min"],
        ["", "Minimum running speed", "3 ft/min"],
        ["", "Gooseneck radius", "72 in"],
        ["", "Injector head design load capacity", "95,000 lb"],
        ["", "Maximum reel capacity (1.50 in tubing)", "6,829 m"],
        ["", "Configured tubing capacity", "6,100 m"],
        ["", "Operating ambient temperature", "-29 to +55 °C"],
        ["Trailer chassis I", "Permitted gross weight", "55 t"],
        ["", "Overall dimensions (L×W×H)", "~14,500 × 2,500 × 1,700 mm"],
        ["", "Axles", "3 × BPW 14 t (tandem)"],
        ["", "Tires", "12.00R20 × 12"],
        ["", "Gross mass", "~31 t (excluding tubing)"],
        ["Trailer chassis II", "Permitted gross weight", "40 t"],
        ["", "Overall dimensions (L×W×H)", "~12,000 × 2,500 × 1,700 mm"],
        ["", "Axles", "2 × BPW 14 t (tandem)"],
        ["", "Tires", "12.00R20 × 8"],
        ["", "Fifth wheel kingpin", "JOST No. 90 kingpin with 3-1/2 in to 2-1/2 in adapter"],
        ["", "Gross mass", "~20 t"],
        ["Injector head", "Make", "FOXSSON product"],
        ["", "Gearbox", "Double planetary, high reduction ratio"],
        ["", "Hydraulic motor", "Swashplate-type variable-displacement piston motor"],
        ["", "Brake", "Spring-loaded / pressure-released, manual braking capability"],
        ["", "Tubing clamping", "3 independent hydraulic cylinders, each circuit with accumulator"],
        ["BOP", "Brand / bore", "FET (Vanoil) · 4-1/16 in"],
        ["", "Structure", "Integral four-ram (blind, shear, pipe-ram slips, pipe)"],
        ["", "Rated working / test pressure", "10,000 psi / 15,000 psi"],
        ["", "Operating temperature", "-20 °F to 250 °F"],
        ["", "Applicable tubing size", "1 in to 2-3/8 in"],
        ["Stripper", "Brand / bore", "FET (Vanoil) · 4-1/16 in, side-door single-stage"],
        ["", "Rated working / test pressure", "10,000 psi / 15,000 psi"],
        ["", "Applicable tubing size", "1 in to 2-7/8 in"],
        ["BOP riser (flow tube)", "Bore / working pressure", "4.06 in / 5,000 psi"],
        ["", "Quantity", "3 pcs of 6 ft and 6 pcs of 4 ft (CB44 pin × box)"],
        ["Tubing reel skid", "Overall dimensions (L×W×H)", "~4,800 × 2,500 × 3,500 mm"],
        ["", "Total weight", "~8 t (excluding tubing)"],
        ["", "Reel inner diameter (core)", "84 in"],
        ["", "Flange diameter", "135 in"],
        ["", "Reel internal width", "70 in"],
        ["", "Reel drive", "Hydraulic motor + gearbox (left side), quick-connect panel"],
        ["", "Skid base", "Drip pan with drain port; forklift pockets 300 × 150 mm at 1,830 mm c-c; lifting lugs × 4"],
        ["Swivel & manifold", "Piping", "2 in high-pressure piping, 10,000 psi working pressure"],
        ["", "Swivel", "1.75 in swivel, FET brand"],
        ["", "Flow meter", "Cameron 2 in liquid turbine flow meter"],
        ["", "Pressure sensors", "Honeywell set measuring circulation pressure"],
        ["Tubing guide", "Operation", "Automatic chain drive / manual forced guiding via hydraulic motor (clutch)"],
        ["", "Max. elevation angle", "87°"],
        ["Depth counter", "Type", "5-digit resettable mechanical + electronic encoder; suitable 1-1/4 in to 2-7/8 in OD"],
        ["Lubrication", "Tank capacity", "112 L, with pressure vessel inspection certificate"],
        ["Hose reels", "BOP control / injector control / injector power",
         "16 / 16 / 2 swivel connections · 3,000 psi · 40 m each"],
        ["Control cabin", "Dimensions (L×W×H)", "83 × 157 × 88 in, stainless steel body"],
        ["", "Lift stroke", "800–1,000 mm, mechanically locked"],
        ["", "Air conditioning", "2 × 12,000–18,000 BTU units"],
        ["Data acquisition", "Software", "TAS · FACT · DAS by MEDCO (3 systems), dongle + antivirus"],
        ["Painting", "System", "SA 2.5; epoxy polyamide primer; final film thickness 85–100 µm"],
    ],
    [26, 40, 72],
)

# ---------------- Work Reel — Accessories & Spares ----------------
add_sheet(
    "Work Reel Spares",
    ["Group", "No.", "Description", "Qty."],
    [
        ["Accessories (3 units)", "1", 'Adapter 7-1/16 in quick Otis union pin to 4-1/16 in quick union box (CB44)', "3"],
        ["", "2", "6 in-3,000 psi flange × 4-1/16 in union box", "3"],
        ["", "3", "3 in-3,000 psi flange × 4-1/16 in union box", "3"],
        ["", "4", "3 in-5,000 psi flange × 4-1/16 in union box", "3"],
        ["", "5", "6 in-5,000 psi flange × 4-1/16 in union box", "3"],
        ["", "6", "Gripper blocks set for 1-3/4 in (injector head)", "120"],
        ["", "7", "Gripper blocks set for 1-1/2 in (injector head)", "180"],
        ["", "8", "BOP conversion kit, 1-3/4 in", "3 sets"],
        ["", "9", "BOP conversion kit, 2-3/8 in", "2 sets"],
        ["", "10", "Stripper conversion kit, 1-3/4 in", "3 sets"],
        ["", "11", "Stripper conversion kit, 2-3/8 in", "2 sets"],
        ["Downhole tools (NOV)", "1", "Full-size dimple / slips connector for 1.5 in CT", "3"],
        ["", "2", "Knuckle joint for 1.5 in CT", "3"],
        ["", "3", "Centralizer (bow spring)", "3"],
        ["Two-year spares — coiled tubing reel", "1", "Slip tongue body", "3"],
        ["", "2", "Swivel repair kit", "3"],
        ["", "3", "Tubing lubrication sponge", "6"],
        ["", "4", "Clutch friction disc", "3"],
        ["", "5", "Mechanical counter friction", "3"],
        ["", "6", "Tubing lubrication retaining (1.5 in tubing)", "3"],
        ["Two-year spares — injector head", "1", "Gripper block cushion pad", "12"],
        ["", "2", "Gooseneck roller", "6"],
        ["", "3", "Load cell transmission fluid", "3"],
        ["", "4", "Load cell repair kit", "3"],
        ["Two-year spares — wellhead control", "1", "BOP repair kit", "3"],
        ["", "2", "Stripper repair kit", "3"],
    ],
    [38, 6, 72, 10],
)

# ---------------- Power Pack — Specifications ----------------
add_sheet(
    "Power Pack Specs",
    ["Section", "Parameter", "Value"],
    [
        ["Power unit skid", "Overall dimensions (L×W×H)", "~4,800 × 2,500 × 2,800 mm"],
        ["", "Total weight", "~10 t (excluding fluids)"],
        ["", "Mounted equipment", "Diesel engine · fuel tank · transfer case · hydraulic pumps · hydraulic tank · radiator · generator · batteries"],
        ["", "Skid base", "Drip pan with drain port; forklift pockets 300 × 150 mm at 1,830 mm c-c; lifting lugs × 4; enclosed base"],
        ["Diesel engine", "Model", "CAT C15"],
        ["", "Type", "Turbocharged diesel, 4-stroke, 6-cylinder"],
        ["", "Rated power", "540 HP @ 2,100 RPM"],
        ["", "Engine management", "Electronic engine management system"],
        ["", "Starting / charging", "24 V electric starter · 24 V 80 A DC alternator"],
        ["", "Exhaust", "Horizontal exhaust muffler system"],
        ["", "Air cleaner", "Heavy-duty with restriction indicator"],
        ["", "Emergency shutdown", "Intake shut-off valve"],
        ["", "Cooling", "Heavy-duty radiator, suitable for +55 °C ambient"],
        ["", "Flywheel housing", "SAE No. 1"],
        ["Engine air system", "Compressor", "BENDIX 31.4 CFM"],
        ["", "Air receiver", "100 L at 0.8 MPa, FRL units, safety valve, bleed valve, air pressure gauge"],
        ["Engine fuel system", "Fuel tank", "550 L stainless steel, baffle plate between suction and return, bottom drain valve"],
        ["Transfer case / pump drive", "Brand", "FUNK (alternative: STABLE)"],
        ["", "Mounting", "Direct to SAE No. 1 flywheel housing"],
        ["Hydraulic system", "Components", "Parker (Denison) pumps, valves and components"],
        ["", "Main injector circuit", "Closed loop; pumps, motors, valves and filters; stepless speed regulation"],
        ["", "Injector motor supply lines", "High-pressure filters with visual clogging indicators"],
        ["", "Backup", "Manual hand pump for BOP, stripper, chain clamping and chain tensioning"],
        ["", "Piping", "Bundled, labelled by system, tested at 1.5 × rated working pressure"],
        ["BOP accumulators", "BOP system", "4 × 10 US gal @ 3,000 psi, PED approved"],
        ["", "Priority system", "1 × 2.5 US gal @ 3,000 psi, PED approved"],
        ["Reservoir", "Features", "Suction strainers, clean-out covers, drain / isolation valves, level indicator, temperature gauge"],
        ["Cooling", "Heat exchanger", "Air-to-oil, separate from engine radiator, hydraulically driven fan"],
        ["Generator skid", "Rated power / voltage", "50 kW / 220 V, three-phase"],
        ["", "Dimensions / weight", "~1,880 × 900 × 1,300 mm · ~1,200 kg"],
        ["", "Ambient temperature", "60 °C"],
        ["", "Details", "Turbocharged with aftercooler · electronic governor · 24 V start · closed-loop water cooling"],
        ["Tool box skid", "Dimensions", "~5,000 × 2,500 × 2,400 mm, forklift pockets and lifting lugs"],
        ["Separate fuel tank", "Capacity", "2,000 L"],
    ],
    [26, 38, 78],
)

# ---------------- Power Pack — Circuit design ----------------
add_sheet(
    "Circuit Design",
    ["Circuit", "Design Flow", "Relief Setting"],
    [
        ["Injector (closed loop)", "Variable displacement, stepless", "—"],
        ["Reel", "32 gpm", "2,500 psi"],
        ["Levelwind", "19 gpm", "2,500 psi"],
        ["Cooling fan", "15 gpm", "—"],
        ["BOP", "15 gpm", "3,000 psi"],
        ["Priority", "15 gpm", "3,000 psi"],
        ["Auxiliary", "32 gpm", "2,500 psi"],
    ],
    [32, 34, 18],
)

# ---------------- Power Pack — Spares ----------------
add_sheet(
    "Power Pack Spares",
    ["Group", "No.", "Description", "Qty."],
    [
        ["Engine", "1", "C15 engine fuel filter", "3"],
        ["", "2", "C15 engine air filter", "3"],
        ["", "3", "C15 engine oil filter", "3"],
        ["Hydraulic system", "1", "Ball valve (2-way)", "3"],
        ["", "2", "Ball valve (3-way)", "3"],
        ["", "3", "Pressure gauge, 40 MPa", "3"],
        ["", "4", "Pressure gauge, 25 MPa", "3"],
        ["", "5", "Pressure gauge, 16 MPa", "3"],
        ["", "6", "Pressure gauge, 6 MPa", "3"],
        ["", "7", "Air pressure gauge, 0–200 psi", "3"],
        ["", "8", "Suction filter element", "3"],
        ["", "9", "Return filter element", "3"],
        ["", "10", "High-pressure filter element", "3"],
        ["", "11", "Charge filter", "3"],
        ["", "12", "Air filter element", "3"],
        ["", "13", "Quick-connect fitting, 3/8 in", "3"],
        ["", "14", "Quick-connect fitting, 3/4 in", "3"],
        ["", "15", "Quick-connect fitting, 1/2 in", "3"],
        ["", "16", "Nitrogen accumulator charging kit", "3"],
        ["", "17", "O-ring, 1/2 in flange connection", "6"],
        ["", "18", "O-ring, 3/4 in flange connection", "6"],
        ["", "19", "O-ring, 1 in flange connection", "6"],
        ["", "20", "O-ring, 1-1/4 in flange connection", "6"],
        ["", "21", "O-ring, 1-1/2 in flange connection", "6"],
        ["", "22", "O-ring, 2 in flange connection", "6"],
    ],
    [24, 6, 52, 10],
)

# ---------------- Brands ----------------
add_sheet(
    "Brands",
    ["Catalogue", "Brand", "Scope of Supply"],
    [
        ["Work Reel Package", "FOXSSON", "Injector head; tubing reel package"],
        ["", "FET (Vanoil)", "BOP; side-door stripper; BOP riser; swivel"],
        ["", "Cameron", "2 in liquid turbine flow meter"],
        ["", "Honeywell", "Circulation pressure sensors"],
        ["", "MD TOTCO", "Wellhead and circulation pressure gauges (15,000 psi)"],
        ["", "MEDCO", "TAS, FACT and Data Acquisition System software"],
        ["", "NOV", "Downhole tools"],
        ["", "Eaton (or equivalent)", "Hydraulic quick-connect fittings"],
        ["", "BPW", "Trailer axles (Trailer I and Trailer II)"],
        ["", "JOST", "Landing gear and fifth-wheel kingpin"],
        ["Diesel Power Pack", "CAT", "Diesel engine"],
        ["", "FUNK / STABLE", "Transfer case / pump drive"],
        ["", "Parker (Denison)", "Hydraulic pumps, valves and components"],
        ["", "BENDIX", "Air compressor and air system"],
        ["", "Eaton (or equivalent)", "Hydraulic quick-connect fittings"],
    ],
    [22, 26, 62],
)

OUT = "/home/user/opensource.guide/catalogs/FOXSSON_FET_Catalogues_Data_Workbook.xlsx"
wb.save(OUT)
print("workbook written:", OUT)
