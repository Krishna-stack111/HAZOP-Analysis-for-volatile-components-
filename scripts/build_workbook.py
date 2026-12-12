import os, sys, csv
sys.path.insert(0, os.path.dirname(__file__))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter as L
from hazop_data import NODES, R, LOPA, SIFS, EQUIP
from design_basis import IN

ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "hazop", "Resveratrol_Pilot_Plant_HAZOP_Workbook.xlsx")
FN = "Arial"
thin = Side(style="thin", color="BBBBBB")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
HEAD = PatternFill("solid", fgColor="1B2A3A")
BLUE = Font(name=FN, size=10, color="0000FF")
BLACK = Font(name=FN, size=10)
BOLD = Font(name=FN, size=10, bold=True)
WHITE = Font(name=FN, size=10, bold=True, color="FFFFFF")
GREEN = Font(name=FN, size=10, color="008000")
CLASS_FILL = {"Low": "92D050", "Medium": "FFE699", "High": "F4B183", "Very High": "FF5050"}

wb = Workbook()


def header(ws, row, labels, widths=None):
    for i, t in enumerate(labels, 1):
        c = ws.cell(row=row, column=i, value=t)
        c.font, c.fill, c.border = WHITE, HEAD, BORDER
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[L(i)].width = w


def body(c, wrap=True, bold=False):
    c.font = BOLD if bold else BLACK
    c.alignment = Alignment(wrap_text=wrap, vertical="top")
    c.border = BORDER


def class_formula(ref):
    return f'=IF({ref}>=15,"Very High",IF({ref}>=10,"High",IF({ref}>=5,"Medium","Low")))'


def add_class_cf(ws, rng):
    for k, col in CLASS_FILL.items():
        ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[f'"{k}"'], fill=PatternFill("solid", bgColor=col, fgColor=col)))


# ------------------------------------------------------------------ README
ws = wb.active
ws.title = "README"
ws.column_dimensions["A"].width = 28
ws.column_dimensions["B"].width = 110
rows = [
    ("Title", "HAZOP workbook — Resveratrol extraction from grape pomace, 100 kg/day pilot plant (UEAE route)"),
    ("Study type", "Desktop HAZOP of a CONCEPTUAL design (P&ID Rev A), IEC 61882 / IS 15656 method, 11 nodes, guide-word x parameter deviations"),
    ("Analyst / scribe", "Krishna S. Malode (B.Tech Chemical Engineering, KKWIEER Nashik). Single-analyst desktop study — a multidisciplinary team review is recommended before any real design use."),
    ("Source documents", "Project handbook 'Extraction of Resveratrol and Phytochemicals from Grape Pomace' (Ch. 3, 7); HAZOP training guide; HAZOP template; Egbin boiler HAZOP paper (IJLTEMAS 2023); BPCL Piyala HAZOP report (RiskChem, 2018) — used only as methodology references."),
    ("Sheets", "Design_Basis (live formulas) · Nodes · HAZOP_Worksheet · Risk_Matrix · Summary · Action_Register · LOPA · SIF_List · Equipment · Consequence (screening results)"),
    ("Colour code", "Blue text = input / assumption you may change; black = formula or text; green = link to another sheet. Risk class colours: green Low, yellow Medium, orange High, red Very High."),
    ("Risk scoring", "Risk = Severity (1-5) x Likelihood (1-5). Low 1-4, Medium 5-9, High 10-14, Very High 15-25. 'Initial' = with design safeguards listed; 'Residual' = after the recommendation is implemented."),
    ("Severity scale", "1 Negligible (no injury, trivial loss) · 2 Minor (first aid, local contained release) · 3 Moderate (lost-time injury, contained fire/spill, batch loss) · 4 Major (serious injury/fatality possible on site, building damage, loss of area) · 5 Catastrophic (multiple fatalities / off-site effects)"),
    ("Likelihood scale", "1 <1e-4 /yr · 2 1e-4 to 1e-3 · 3 1e-3 to 1e-2 · 4 1e-2 to 1e-1 · 5 >1e-1 per year (frequency of the consequence with the stated safeguards; analyst judgement)"),
    ("ALOHA", "ALOHA (EPA/NOAA) is a desktop program and was NOT run to create this file. The Consequence sheet holds an independent Python screening model plus an empty column for ALOHA results to be filled by running consequence/aloha_input_sheet.md."),
    ("Data caveat", "Several handbook values are internally inconsistent (ultrasound power, resin column size, spray-dryer size, resveratrol yield). They are listed in docs/07_limitations_and_handbook_discrepancies.md; this study uses the corrected values shown in Design_Basis."),
]
for r, (a, b) in enumerate(rows, 1):
    ws.cell(row=r, column=1, value=a).font = BOLD
    c = ws.cell(row=r, column=2, value=b); c.font = BLACK; c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.cell(row=r, column=1).alignment = Alignment(vertical="top")
    ws.row_dimensions[r].height = 45 if len(b) > 110 else 20

# ------------------------------------------------------------------ Design_Basis
db = wb.create_sheet("Design_Basis")
header(db, 1, ["Parameter", "Value", "Unit", "Source / assumption"], [52, 14, 10, 90])
ref = {}
r = 2


def sec(title):
    global r
    c = db.cell(row=r, column=1, value=title); c.font = WHITE; c.fill = PatternFill("solid", fgColor="2C3E50")
    for j in range(2, 5):
        db.cell(row=r, column=j).fill = PatternFill("solid", fgColor="2C3E50")
    r += 1


def put(key, label, val, unit, src, fmt="0.00", inp=False):
    global r
    db.cell(row=r, column=1, value=label).font = BLACK
    c = db.cell(row=r, column=2, value=val)
    c.font = BLUE if inp else BLACK
    c.number_format = fmt
    if inp:
        c.fill = PatternFill("solid", fgColor="FFFFE0")
    db.cell(row=r, column=3, value=unit).font = BLACK
    s = db.cell(row=r, column=4, value=src); s.font = BLACK; s.alignment = Alignment(wrap_text=True, vertical="top")
    ref[key] = f"$B${r}"
    r += 1


def f(expr):  # replace {key} with cell refs
    for k, v in ref.items():
        expr = expr.replace("{" + k + "}", v)
    return "=" + expr


sec("INPUTS (edit blue cells)")
put("fresh", "Fresh pomace feed", IN["fresh_kg"], "kg/day", "Handbook 7.1", "0.0", True)
put("mf", "Moisture, fresh pomace", IN["moist_fresh"], "fraction", "Handbook 7.3 (~60 %)", "0.00", True)
put("md", "Moisture, dried pomace", IN["moist_dry"], "fraction", "Handbook U-02 (<8 %)", "0.00", True)
put("ml", "Milling dust loss", IN["mill_loss"], "fraction", "Handbook 7.3", "0.000", True)
put("bpk", "Buffer per kg dry pomace", IN["buffer_L_per_kg"], "L/kg", "Handbook SOP step 65 (350 mL per 50 g)", "0.0", True)
put("enz", "Enzyme loading (pectinase+cellulase+hemicellulase)", IN["enzyme_frac"], "fraction", "Handbook 3.4.2 (0.5+0.3+0.2 %)", "0.000", True)
put("xf", "Ethanol feed strength", IN["etoh_feed_vv"], "v/v", "Handbook U-09 (95 %)", "0.00", True)
put("xt", "Target ethanol in extraction", IN["etoh_target_vv"], "v/v", "Handbook SOP step 71 (70 %) — worst case for flammable inventory", "0.00", True)
put("r95", "Density 95 % EtOH", IN["etoh_rho_95"], "kg/L", "Assumption A-01 (20 C)", "0.000", True)
put("r100", "Density pure EtOH", IN["etoh_rho_100"], "kg/L", "Physical property", "0.000", True)
put("usv", "Ultrasonic flow-cell liquid volume", IN["us_cell_L"], "L", "Assumption A-04 (design decision; handbook gives only 2 kW total)", "0", True)
put("wpl", "Power density", IN["us_wpl"], "W/L", "Handbook 3.4.2 (150 W/L)", "0", True)
put("teff", "Effective sonication time per litre", IN["us_t_eff_min"], "min", "Handbook 3.4.2 (20-25 min)", "0", True)
put("loop", "Recirculation flow", IN["us_loop_m3h"], "m3/h", "Assumption A-04", "0.0", True)
put("cp", "Slurry heat capacity (70 % EtOH)", IN["slurry_cp"], "kJ/kg.K", "Assumption A-05", "0.00", True)
put("rs", "Slurry density", IN["slurry_rho"], "kg/L", "Assumption A-05", "0.00", True)
put("t0", "Normal loop temperature", IN["t_start"], "C", "Handbook 3.4.2", "0", True)
put("ttrip", "High-high temperature trip", IN["t_trip"], "C", "Design decision (SIF-05)", "0", True)
put("tboil", "Boiling point 70 % EtOH-water (approx.)", IN["t_boil"], "C", "Ethanol-water boils ~78-80 C at 1 atm; 78 used (conservative: earlier boiling)", "0", True)
put("ret", "Liquid retained in marc", IN["marc_ret_L_per_kg"], "L/kg dry", "Assumption A-06", "0.0", True)
put("cf", "Evaporator concentration factor", IN["conc_factor"], "x", "Handbook SOP-03 (15-20x)", "0", True)
put("rec", "Overall ethanol recovery", IN["etoh_recovery"], "fraction", "Handbook 7.4 (~95 %)", "0.00", True)
put("bd", "Resin bed diameter", IN["bed_dia_m"], "m", "Assumption A-08 (handbook 1 m is ~20x oversized)", "0.00", True)
put("bh", "Resin bed height", IN["bed_h_m"], "m", "Assumption A-08", "0.00", True)
put("bv", "Bed volumes per elution fraction", IN["bv_per_fraction"], "BV", "Handbook 4.3.1", "0.0", True)
put("vt", "T-103 vessel volume", 2.0, "m3", "Design decision", "0.0", True)

sec("MASS BALANCE (formulas)")
put("dry", "Dried pomace", f("{fresh}*(1-{mf})/(1-{md})"), "kg/day", "Dry-basis balance")
put("evap", "Water removed in dryer", f("{fresh}-{dry}"), "kg/day", "")
put("gr", "Ground pomace to R-101", f("{dry}*(1-{ml})"), "kg/day", "")
put("buf", "Buffer volume", f("{bpk}*{gr}"), "L", "")
put("enzk", "Enzyme cocktail", f("{enz}*{gr}"), "kg", "")
put("v95", "Ethanol 95 % to reach target strength", f("{xt}*{buf}/({xf}-{xt})"), "L", "V = target*B/(x_feed - target)")
put("etp", "Pure ethanol in extraction", f("{xf}*{v95}"), "L", "")
put("etk", "Pure ethanol mass", f("{etp}*{r100}"), "kg", "")
put("slv", "Extraction liquid volume", f("{buf}+{v95}"), "L", "Ideal mixing (no contraction)")
put("slk", "Slurry mass (liquid + solids)", f("{slv}*{rs}+{gr}"), "kg", "")
put("head", "T-103 headspace", f("{vt}-{slv}/1000-0.04"), "m3", "0.04 m3 = solids volume (assumed)")
put("mdry", "Dry marc", f("{gr}*0.95"), "kg", "5 % solubilised (assumption A-06)")
put("mliq", "Liquid retained in marc", f("{mdry}*{ret}"), "L", "")
put("mwet", "Wet marc", f("{mdry}+{mliq}*{rs}"), "kg", "")
put("ext", "Clarified extract", f("{slv}-{mliq}"), "L", "")
put("conc", "Evaporator concentrate", f("{ext}/{cf}"), "L", "")
put("ev", "Evaporated (to recovery)", f("{ext}-{conc}"), "L", "")
put("rc95", "Recovered ethanol (as 95 %)", f("{etp}*{rec}/{xf}"), "L/day", "")
put("mk", "Fresh ethanol make-up", f("{v95}-{rc95}"), "L/day", "")

sec("ULTRASONIC LOOP — THERMAL SAFETY (drives HAZOP N4)")
put("usk", "Installed ultrasonic power", f("{usv}*{wpl}/1000"), "kW", "Handbook's 2 kW total is inconsistent with 150 W/L")
put("frac", "Fraction of batch inside cells", f("{usv}/{slv}"), "-", "")
put("ttot", "Total sonication time for 25 min effective exposure", f("{teff}/{frac}"), "min", "")
put("pas", "Residence per pass in cells", f("{usv}/({loop}*1000)*60"), "min", "")
put("hr", "Temperature rise with NO cooling", f("{usk}*60/({slk}*{cp})"), "K/min", "All electrical power assumed to heat the liquid (conservative)")
put("mtr", "Time from 40 C to trip temperature", f("({ttrip}-{t0})/{hr}"), "min", "Time operators/SIF have after cooling is lost")
put("mbo", "Time from 40 C to boiling", f("({tboil}-{t0})/{hr}"), "min", "")

sec("RESIN / SOLVENT THROUGHPUT")
put("bvl", "Resin bed volume (each column)", f("3.14159265/4*{bd}^2*{bh}*1000"), "L", "")
put("fr", "Volume per elution fraction", f("{bvl}*{bv}"), "L", "")
put("elu", "Pure ethanol in eluents (30/60/80/95 %)", f("{fr}*(0.3+0.6+0.8+0.95)"), "L/day", "")
put("thr", "Pure ethanol handled by recovery column", f("({etp}-{mliq}*{xt})+{elu}"), "L/day", "~8 h at 200 L/h")

sec("SCALE-UP OF FLAMMABLE INVENTORY")
r0 = r
db.cell(row=r, column=1, value="Scale factor vs pilot").font = BOLD
for j, sf in enumerate([0.005, 1, 10, 50]):
    c = db.cell(row=r, column=2 + j, value=sf); c.font = BLUE; c.number_format = "0.###"
db.cell(row=r, column=6, value="lab bench ≈ 0.5 kg pomace, pilot, 1 t/day, 5 t/day")
r += 1
db.cell(row=r, column=1, value="Ethanol 95 % per batch (L)").font = BLACK
for j in range(4):
    c = db.cell(row=r, column=2 + j, value=f"={ref['v95']}*{L(2+j)}{r0}"); c.number_format = "#,##0.0"; c.font = BLACK
r += 1
db.cell(row=r, column=1, value="Extraction liquid per batch (L)").font = BLACK
for j in range(4):
    c = db.cell(row=r, column=2 + j, value=f"={ref['slv']}*{L(2+j)}{r0}"); c.number_format = "#,##0.0"; c.font = BLACK
r += 1
db.cell(row=r, column=1, value="Pomace per day (kg fresh)").font = BLACK
for j in range(4):
    c = db.cell(row=r, column=2 + j, value=f"={ref['fresh']}*{L(2+j)}{r0}"); c.number_format = "#,##0.0"; c.font = BLACK
for col in "EF":
    db.column_dimensions[col].width = 14
db.freeze_panes = "A2"

# ------------------------------------------------------------------ Nodes
wn = wb.create_sheet("Nodes")
header(wn, 1, ["Node", "Name", "Main equipment", "Drawing", "Design intent", "Normal operating conditions"], [8, 34, 44, 11, 80, 40])
for i, n in enumerate(NODES, 2):
    for j, v in enumerate(n, 1):
        body(wn.cell(row=i, column=j, value=v))
wn.freeze_panes = "A2"

# ------------------------------------------------------------------ HAZOP worksheet
wh = wb.create_sheet("HAZOP_Worksheet")
cols = ["ID", "Node", "Guide word", "Parameter", "Deviation", "Possible causes", "Consequences", "Existing / design safeguards",
        "S", "L", "Risk (SxL)", "Risk class", "Recommendation", "Action ID", "S res.", "L res.", "Residual (SxL)", "Residual class", "Hazard category"]
header(wh, 1, cols, [9, 7, 12, 14, 30, 36, 42, 38, 5, 5, 8, 11, 48, 9, 6, 6, 9, 11, 14])
wh.row_dimensions[1].height = 32
cnt = {}
act = 0
row_of_id = {}
for i, rw in enumerate(R, 2):
    node, gw, par, dev, cause, cons, safe, S, Lk, rec, Sr, Lr, cat = rw
    cnt[node] = cnt.get(node, 0) + 1
    hid = f"H-{node[1:]}.{cnt[node]}"
    row_of_id[hid] = i
    has_rec = not rec.lower().startswith("none")
    if has_rec:
        act += 1
    vals = [hid, node, gw, par, dev, cause, cons, safe, S, Lk, f"=I{i}*J{i}", class_formula(f"K{i}"),
            rec if has_rec else "No further action — safeguards adequate for this scenario", f"A-{act:03d}" if has_rec else "—",
            Sr, Lr, f"=O{i}*P{i}", class_formula(f"Q{i}"), cat]
    for j, v in enumerate(vals, 1):
        c = wh.cell(row=i, column=j, value=v)
        body(c)
        if j in (9, 10, 15, 16):
            c.font = BLUE
            c.alignment = Alignment(horizontal="center", vertical="top")
        if j in (11, 12, 17, 18):
            c.alignment = Alignment(horizontal="center", vertical="top")
last = len(R) + 1
add_class_cf(wh, f"L2:L{last}")
add_class_cf(wh, f"R2:R{last}")
dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", showErrorMessage=True, error="Enter 1-5")
wh.add_data_validation(dv)
for col in "IJOP":
    dv.add(f"{col}2:{col}{last}")
wh.freeze_panes = "F2"
wh.auto_filter.ref = f"A1:S{last}"
HW = "HAZOP_Worksheet"

# ------------------------------------------------------------------ Risk matrix
rm = wb.create_sheet("Risk_Matrix")
rm.column_dimensions["A"].width = 26
for c in "BCDEFGHIJKLM":
    rm.column_dimensions[c].width = 11
rm["A1"].value = "Number of HAZOP scenarios per risk cell (live COUNTIFS on HAZOP_Worksheet)"; rm["A1"].font = BOLD


def grid(top, left, title, sc, lc):
    rm.cell(row=top, column=left, value=title).font = BOLD
    rm.cell(row=top + 1, column=left, value="Severity \\ Likelihood").font = BOLD
    for l in range(1, 6):
        c = rm.cell(row=top + 1, column=left + l, value=l); c.font = WHITE; c.fill = HEAD; c.alignment = Alignment(horizontal="center")
    for k, s in enumerate(range(5, 0, -1)):
        c = rm.cell(row=top + 2 + k, column=left, value=s); c.font = WHITE; c.fill = HEAD; c.alignment = Alignment(horizontal="center")
        for l in range(1, 6):
            cell = rm.cell(row=top + 2 + k, column=left + l, value=f"=COUNTIFS({HW}!${sc}$2:${sc}${last},{s},{HW}!${lc}$2:${lc}${last},{l})")
            sc_ = s * l
            cls = "Very High" if sc_ >= 15 else "High" if sc_ >= 10 else "Medium" if sc_ >= 5 else "Low"
            cell.fill = PatternFill("solid", fgColor=CLASS_FILL[cls]); cell.font = BOLD
            cell.alignment = Alignment(horizontal="center", vertical="center"); cell.border = BORDER


grid(3, 1, "INITIAL RISK (with design safeguards)", "I", "J")
grid(3, 8, "RESIDUAL RISK (after recommendations)", "O", "P")
rm.cell(row=12, column=1, value="Class counts").font = BOLD
for k, cls in enumerate(["Low", "Medium", "High", "Very High"]):
    rm.cell(row=13 + k, column=1, value=cls).font = BLACK
    rm.cell(row=13 + k, column=1).fill = PatternFill("solid", fgColor=CLASS_FILL[cls])
    c1 = rm.cell(row=13 + k, column=2, value=f'=COUNTIF({HW}!$L$2:$L${last},"{cls}")')
    c2 = rm.cell(row=13 + k, column=3, value=f'=COUNTIF({HW}!$R$2:$R${last},"{cls}")')
    for c in (c1, c2):
        c.font = BLACK; c.alignment = Alignment(horizontal="center")
rm["B12"].value = "Initial"; rm["C12"].value = "Residual"; rm["B12"].font = BOLD; rm["C12"].font = BOLD
rm["A17"].value = "Total scenarios"; rm["B17"].value = f"=COUNTA({HW}!$A$2:$A${last})"; rm["A17"].font = BOLD

# ------------------------------------------------------------------ Summary
sm = wb.create_sheet("Summary")
header(sm, 1, ["Node", "Name", "Scenarios", "Low", "Medium", "High", "Very High", "Max initial risk", "Max residual risk", "Mean initial", "Mean residual", "Recommendations"],
       [8, 38, 10, 8, 9, 8, 10, 12, 12, 11, 11, 15])
for i, n in enumerate(NODES, 2):
    sm.cell(row=i, column=1, value=n[0]).font = BLACK
    sm.cell(row=i, column=2, value=f"=Nodes!B{i}").font = GREEN
    sm.cell(row=i, column=3, value=f"=COUNTIF({HW}!$B$2:$B${last},A{i})")
    for k, cls in enumerate(["Low", "Medium", "High", "Very High"]):
        sm.cell(row=i, column=4 + k, value=f'=COUNTIFS({HW}!$B$2:$B${last},$A{i},{HW}!$L$2:$L${last},"{cls}")')
    sm.cell(row=i, column=8, value=f"=SUMPRODUCT(MAX(({HW}!$B$2:$B${last}=A{i})*{HW}!$K$2:$K${last}))")
    sm.cell(row=i, column=9, value=f"=SUMPRODUCT(MAX(({HW}!$B$2:$B${last}=A{i})*{HW}!$Q$2:$Q${last}))")
    sm.cell(row=i, column=10, value=f"=AVERAGEIF({HW}!$B$2:$B${last},A{i},{HW}!$K$2:$K${last})")
    sm.cell(row=i, column=11, value=f"=AVERAGEIF({HW}!$B$2:$B${last},A{i},{HW}!$Q$2:$Q${last})")
    sm.cell(row=i, column=12, value=f'=COUNTIFS({HW}!$B$2:$B${last},A{i},{HW}!$N$2:$N${last},"A-*")')
    for j in range(3, 13):
        sm.cell(row=i, column=j).font = BLACK
        sm.cell(row=i, column=j).alignment = Alignment(horizontal="center")
    for j in (10, 11):
        sm.cell(row=i, column=j).number_format = "0.0"
tr = len(NODES) + 2
sm.cell(row=tr, column=1, value="Total").font = BOLD
for j in (3, 4, 5, 6, 7, 12):
    c = sm.cell(row=tr, column=j, value=f"=SUM({L(j)}2:{L(j)}{tr-1})"); c.font = BOLD; c.alignment = Alignment(horizontal="center")
ch = BarChart(); ch.type = "col"; ch.grouping = "stacked"; ch.overlap = 100
ch.title = "Initial risk classes by node"; ch.y_axis.title = "Scenarios"; ch.x_axis.title = "Node"
ch.add_data(Reference(sm, min_col=4, max_col=7, min_row=1, max_row=tr - 1), titles_from_data=True)
ch.set_categories(Reference(sm, min_col=1, min_row=2, max_row=tr - 1))
for s_, col in zip(ch.series, ["92D050", "FFE699", "F4B183", "FF5050"]):
    s_.graphicalProperties.solidFill = col
ch.height, ch.width = 9, 20
ch.roundedCorners = False; ch.legend.overlay = False; ch.title.overlay = False
ch.x_axis.delete = False; ch.y_axis.delete = False
sm.add_chart(ch, f"A{tr+3}")
ch2 = BarChart(); ch2.type = "col"
ch2.title = "Mean risk score: initial vs residual"; ch2.y_axis.title = "Mean S x L"
ch2.add_data(Reference(sm, min_col=10, max_col=11, min_row=1, max_row=tr - 1), titles_from_data=True)
ch2.set_categories(Reference(sm, min_col=1, min_row=2, max_row=tr - 1))
ch2.height, ch2.width = 9, 20
ch2.roundedCorners = False; ch2.legend.overlay = False; ch2.title.overlay = False
ch2.x_axis.delete = False; ch2.y_axis.delete = False
sm.add_chart(ch2, f"H{tr+3}")

# ------------------------------------------------------------------ Action register
ar = wb.create_sheet("Action_Register")
header(ar, 1, ["Action ID", "HAZOP ID", "Node", "Recommendation", "Initial risk", "Priority", "Owner (role)", "Target phase", "Status", "Target date", "Closed on / remarks"],
       [10, 10, 7, 70, 10, 30, 28, 26, 10, 12, 30])
owner = {"Fire": "Process safety engineer", "Explosion": "Process safety engineer", "Quality": "Process engineer", "Health": "EHS officer",
         "Mechanical": "Mechanical / instrument engineer", "Operability": "Process engineer", "Environment": "EHS officer", "Burns": "EHS officer"}
rr = 2
for hid, rowi in row_of_id.items():
    rec = R[rowi - 2][9]
    if rec.lower().startswith("none"):
        continue
    cat = R[rowi - 2][12]
    ow = owner.get(cat.split(" / ")[0], "Process engineer")
    ar.cell(row=rr, column=1, value=f"={HW}!N{rowi}").font = GREEN
    ar.cell(row=rr, column=2, value=hid)
    ar.cell(row=rr, column=3, value=f"={HW}!B{rowi}").font = GREEN
    ar.cell(row=rr, column=4, value=f"={HW}!M{rowi}").font = GREEN
    ar.cell(row=rr, column=5, value=f"={HW}!K{rowi}").font = GREEN
    ar.cell(row=rr, column=6, value=f'=IF(E{rr}>=15,"P1 - before detailed design",IF(E{rr}>=10,"P2 - before commissioning","P3 - operating procedure"))')
    ar.cell(row=rr, column=7, value=ow)
    ar.cell(row=rr, column=8, value=f'=IF(E{rr}>=10,"Detailed engineering","Commissioning / SOP")')
    st = ar.cell(row=rr, column=9, value="Open"); st.font = BLUE
    for j in range(1, 12):
        c = ar.cell(row=rr, column=j); c.border = BORDER
        c.alignment = Alignment(wrap_text=True, vertical="top")
        if c.font != BLUE and j not in (1, 3, 4, 5):
            c.font = BLACK
    rr += 1
dv2 = DataValidation(type="list", formula1='"Open,In progress,Closed,Rejected"', allow_blank=False)
ar.add_data_validation(dv2); dv2.add(f"I2:I{rr-1}")
ar.freeze_panes = "E2"; ar.auto_filter.ref = f"A1:K{rr-1}"

# ------------------------------------------------------------------ LOPA
lp = wb.create_sheet("LOPA")
header(lp, 1, ["ID", "Scenario", "Consequence", "Initiating event", "IE freq (/yr)", "IPL 1", "PFD 1", "IPL 2", "PFD 2", "IPL 3", "PFD 3",
               "P(ignition)", "P(occupied)", "Mitigated freq (/yr)", "Target freq (/yr)", "Gap (mitig./target)", "Extra RRF needed", "Required PFD of SIF", "SIL class"],
       [7, 32, 30, 30, 10, 28, 8, 28, 8, 18, 8, 10, 10, 14, 12, 12, 11, 12, 22])
for i, row in enumerate(LOPA, 2):
    (idd, sc, con, ie, f_ie, i1, p1, i2, p2, i3, p3, pig, poc, tgt) = row
    vals = [idd, sc, con, ie, f_ie, i1, p1, i2, p2, i3, p3, pig, poc, f"=E{i}*G{i}*I{i}*K{i}*L{i}*M{i}", tgt, f"=N{i}/O{i}",
            f"=MAX(1,P{i})", f"=1/Q{i}",
            f'=IF(Q{i}<=1,"Target met",IF(Q{i}<=10,"RRF<=10 (non-SIL / BPCS)",IF(Q{i}<=100,"SIL 1",IF(Q{i}<=1000,"SIL 2",IF(Q{i}<=10000,"SIL 3",">SIL 3")))))']
    for j, v in enumerate(vals, 1):
        c = lp.cell(row=i, column=j, value=v); body(c)
        if j in (5, 7, 9, 11, 12, 13, 15):
            c.font = BLUE
        if j in (5, 14, 15):
            c.number_format = "0.0E+00"
        if j in (7, 9, 11, 12, 13, 18):
            c.number_format = "0.0##"
        if j in (16, 17):
            c.number_format = "0.0"
n_l = len(LOPA) + 1
lp.cell(row=n_l + 2, column=1, value="Notes").font = BOLD
for k, t in enumerate([
    "Initiating-event frequencies and IPL PFDs are generic CCPS-style screening values chosen by the analyst — replace with site data before any design use.",
    "Mitigated frequency = IE x PFD1 x PFD2 x PFD3 x P(ignition) x P(occupied). Target = 1E-5 /yr for a serious injury/fatality scenario (analyst's screening criterion).",
    "Extra RRF needed = max(1, mitigated/target). SIL bands: RRF 10-100 -> SIL 1, 100-1000 -> SIL 2, 1000-10000 -> SIL 3."]):
    c = lp.cell(row=n_l + 3 + k, column=1, value=t); c.font = BLACK
lp.freeze_panes = "C2"

# ------------------------------------------------------------------ SIF list
sf = wb.create_sheet("SIF_List")
header(sf, 1, ["SIF", "Initiator (sensor)", "Final element / action", "Scenario protected", "LOPA ref", "Required class (from LOPA)", "Proof-test interval (suggested)"],
       [9, 42, 34, 34, 9, 26, 24])
for i, s_ in enumerate(SIFS, 2):
    for j, v in enumerate(s_, 1):
        body(sf.cell(row=i, column=j, value=v))
    c = sf.cell(row=i, column=6, value=f'=IF(E{i}="—","To be assigned",IFERROR(INDEX(LOPA!$S$2:$S${n_l},MATCH(E{i},LOPA!$A$2:$A${n_l},0)),"—"))')
    body(c); c.font = GREEN
    body(sf.cell(row=i, column=7, value="12 months (1 month for gas detectors: bump test)"))
sf.freeze_panes = "A2"

# ------------------------------------------------------------------ Equipment
eq = wb.create_sheet("Equipment")
header(eq, 1, ["Tag", "Service", "Size / capacity", "Material", "Design P / T", "Main hazard", "Area classification (concept)"], [11, 38, 22, 20, 24, 34, 28])
for i, e in enumerate(EQUIP, 2):
    for j, v in enumerate(e, 1):
        body(eq.cell(row=i, column=j, value=v))
eq.freeze_panes = "A2"

# ------------------------------------------------------------------ Consequence
cq = wb.create_sheet("Consequence")
cq["A1"].value = "Screening consequence results (independent Python model; NOT ALOHA output). Distances for thermal radiation are from the pool edge."
cq["A1"].font = BOLD
with open(os.path.join(ROOT, "consequence", "consequence_results.csv")) as fh:
    data = list(csv.reader(fh))
for j, h in enumerate(data[0], 1):
    c = cq.cell(row=3, column=j, value=h); c.font, c.fill, c.border = WHITE, HEAD, BORDER
    c.alignment = Alignment(wrap_text=True, horizontal="center", vertical="center")
    cq.column_dimensions[L(j)].width = 14
cq.column_dimensions["B"].width = 46; cq.column_dimensions["C"].width = 20
for i, row in enumerate(data[1:], 4):
    for j, v in enumerate(row, 1):
        try:
            v = float(v)
        except ValueError:
            pass
        c = cq.cell(row=i, column=j, value=v); c.font = BLACK; c.border = BORDER
        if j == len(row):
            c.fill = PatternFill("solid", fgColor="FFFFE0"); c.font = BLUE
cq.row_dimensions[3].height = 48
base = len(data) + 4
with open(os.path.join(ROOT, "consequence", "scale_up_pool_fire.csv")) as fh:
    d2 = list(csv.reader(fh))
cq.cell(row=base, column=1, value="Scale-up of the 70 % ethanol pool fire").font = BOLD
for j, h in enumerate(d2[0], 1):
    c = cq.cell(row=base + 1, column=j, value=h); c.font, c.fill = WHITE, HEAD
for i, row in enumerate(d2[1:], base + 2):
    for j, v in enumerate(row, 1):
        try:
            v = float(v)
        except ValueError:
            pass
        cq.cell(row=i, column=j, value=v).font = BLACK
base2 = base + len(d2) + 3
with open(os.path.join(ROOT, "consequence", "headspace_explosion.csv")) as fh:
    d3 = list(csv.reader(fh))
cq.cell(row=base2, column=1, value="Headspace deflagration (T-103)").font = BOLD
for j, h in enumerate(d3[0], 1):
    c = cq.cell(row=base2 + 1, column=j, value=h); c.font, c.fill = WHITE, HEAD
for j, v in enumerate(d3[1], 1):
    try:
        v = float(v)
    except ValueError:
        pass
    cq.cell(row=base2 + 2, column=j, value=v).font = BLACK

wb.save(OUT)
print("saved", OUT, "rows:", len(R), "actions:", act)
