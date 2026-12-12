import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pidlib import Sheet
from design_basis import D, STREAMS

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "pfd")
os.makedirs(OUT, exist_ok=True)

W, H = 2000, 1470
s = Sheet(W, H, title="PFD-001  Overall Process Flow Diagram", drawing_no="RV-PFD-001",
          subtitle="Grape pomace -> UEAE -> recovery -> resin -> dry extract (11 HAZOP nodes shown)")

s.text(W / 2, 42, "PROCESS FLOW DIAGRAM — RESVERATROL EXTRACTION FROM GRAPE POMACE (UEAE ROUTE), 100 kg/day PILOT", 20, weight="bold")
s.text(W / 2, 64, "Basis: 1 batch/day · 43 kg dry pomace · 844 L ethanol (95 %) per extraction · stream numbers refer to table below", 12, fill="#555")

# ---------------- node zones (HAZOP nodes) -----------------
zones = [
    (30, 90, 470, 300, "N1  Receipt · drying · milling", "#8e6b2f"),
    (520, 90, 360, 300, "N2  Buffer + enzymatic hydrolysis", "#2e8b57"),
    (900, 90, 330, 300, "N3  Ethanol storage & transfer", "#e67e22"),
    (1250, 90, 450, 300, "N4  Ultrasonic recirculation loop", "#c0392b"),
    (1720, 90, 250, 300, "N5  Solid–liquid separation", "#8e44ad"),
    (30, 440, 470, 330, "N6  Evaporation (vacuum)", "#16a085"),
    (520, 440, 470, 330, "N7  Ethanol recovery column", "#d35400"),
    (1010, 440, 470, 330, "N8  Resin adsorption / elution", "#2980b9"),
    (1500, 440, 470, 330, "N9  Thin-film evaporator", "#7d3c98"),
    (1010, 800, 470, 250, "N10  Spray drying & packing", "#c0392b"),
    (30, 800, 960, 250, "N11  Utilities (steam · cooling water · N2 · instrument air · vent / drain)", "#555555"),
]
for x, y, w, h, lab, col in zones:
    s.zone(x, y, w, h, lab, col)

# ---------------- N1 -----------------
s.box(50, 150, 90, 70, "H-101", "Receiving\nhopper")
s.box(185, 150, 120, 70, "D-101", "Belt dryer 55 C")
s.box(345, 150, 100, 70, "M-101", "Hammer mill")
s.line([(140, 185), (185, 185)], "solid")
s.line([(305, 185), (345, 185)], "solid")
s.box(345, 260, 100, 50, "CY/BH-101", "cyclone+baghouse")
s.line([(395, 220), (395, 260)], "vent", arrow=True)
s.line([(245, 150), (245, 120), (320, 120)], "vent", arrow=True)
s.note(325, 123, "S02 exhaust")
s.line([(30, 185), (50, 185)], "solid")
s.note(34, 172, "S01")
s.note(150, 178, "S03")
s.note(312, 178, "S04")
s.line([(445, 185), (520, 185), (560, 185)], "solid")
s.note(470, 178, "S04")
s.note(60, 335, "N2 blanket on mill / cyclone / baghouse; explosion vents; magnet + stone trap")
s.note(60, 350, "Combustible dust: Zone 20/21 inside mill, cyclone, baghouse; Zone 22 outside — explosion isolation")

# ---------------- N2 -----------------
s.vessel(540, 130, 80, 130, "T-101", "Buffer\nprep")
s.vessel(690, 120, 120, 170, "R-101", "Enzyme reactor\n48 C / 3 h", jacket=True, agitator=True)
s.line([(620, 220), (690, 220)], "process")
s.note(626, 212, "S05")
s.line([(560, 185), (560, 150)], "solid", arrow=False)
s.line([(750, 105), (750, 96)], "process", arrow=False)
s.note(760, 108, "S06 enzyme")
s.line([(810, 250), (850, 250), (850, 330), (905, 330)], "process")
s.note(812, 244, "S07")
s.note(540, 320, "Steam jacket: 48 C hydrolysis, 90 C inactivation, cool to 40 C", 9)
s.note(540, 334, "Ethanol permissive: T < 45 C before S08 contact", 9, "#c0392b")

# ---------------- N3 -----------------
s.htank(920, 140, 130, 55, "T-102", "EtOH 95 %\n2.0 m3")
s.pump(985, 250, "P-102", kind="diaphragm")
s.line([(985, 195), (985, 233)], "ethanol")
s.line([(985, 267), (985, 300), (1130, 300)], "ethanol")
s.note(1000, 290, "S08  844 L/batch")
s.line([(950, 120), (1060, 120)], "ethanol")
s.note(955, 113, "tanker / IBC unloading (bonded, dry-break)")
s.vessel(1135, 160, 70, 100, "T-103", "Extract\n2.0 m3")
s.line([(1130, 300), (1170, 300), (1170, 260)], "ethanol")
s.line([(905, 330), (1170, 330), (1170, 300)], "process", arrow=False)

# ---------------- N4 -----------------
s.pump(1290, 300, "P-103")
s.box(1360, 150, 150, 70, "US-101", "4 x 50 L flow cells\n40 kHz, 30 kW")
s.hx(1360, 270, "E-101", "loop cooler 30 kW", w=100)
s.line([(1205, 215), (1250, 215), (1250, 300), (1273, 300)], "ethanol")
s.line([(1307, 300), (1340, 300), (1340, 185), (1360, 185)], "ethanol")
s.line([(1510, 185), (1560, 185), (1560, 285), (1460, 285)], "ethanol")
s.line([(1360, 285), (1330, 285), (1330, 128), (1170, 128), (1170, 160)], "ethanol")
s.note(1250, 122, "recirc 12 m3/h  (S09)")
s.line([(1560, 285), (1640, 285), (1640, 330), (1730, 330)], "ethanol")
s.note(1565, 277, "S09 to separation")
s.note(1265, 355, "40 C normal; 50 C alarm; 55 C trip of US generators", 9, "#c0392b")
s.note(1265, 369, "Transducers in Ex zone -> Ex-rated or remote generators", 9, "#c0392b")

# ---------------- N5 -----------------
s.box(1740, 140, 100, 60, "DC-101", "Decanter\n(N2 purged)")
s.box(1740, 240, 100, 60, "FP-101", "Plate & frame\nfilter press")
s.vessel(1880, 150, 75, 120, "T-104", "Clarified\nextract")
s.line([(1840, 170), (1880, 190)], "ethanol")
s.line([(1790, 200), (1790, 240)], "ethanol")
s.line([(1840, 270), (1880, 245)], "ethanol")
s.line([(1790, 140), (1790, 118)], "solid")
s.note(1800, 128, "S10 marc")
s.line([(1730, 330), (1790, 330), (1790, 300)], "ethanol", arrow=False)
s.note(1790, 372, "S11 extract to N6 via T-104", 9)
s.line([(1917, 270), (1917, 415), (30, 415), (30, 520)], "ethanol", arrow=False)

# ---------------- N6 -----------------
s.vessel(60, 500, 85, 120, "FFE-101", "Falling-film\nevaporator")
s.hx(200, 520, "E-102", "condenser", w=90)
s.vessel(330, 520, 70, 90, "T-110", "Cond.\nreceiver")
s.box(200, 640, 90, 50, "VP-101", "Vacuum pump")
s.line([(30, 520), (60, 520)], "ethanol")
s.note(34, 512, "S11")
s.line([(145, 540), (200, 535)], "ethanol")
s.line([(290, 535), (330, 535)], "ethanol")
s.line([(245, 550), (245, 640)], "vent")
s.line([(102, 620), (102, 700), (150, 700)], "process")
s.note(60, 716, "S12 concentrate (≈74 L)", 9)
s.note(200, 730, "80-100 mbar(a), 45 C; hot-water heating (≤60 C)", 9, "#c0392b")
s.note(200, 744, "N2 bleed for vacuum control (not air)", 9, "#c0392b")
s.line([(400, 565), (520, 565)], "ethanol")
s.note(410, 558, "S13 condensate")

# ---------------- N7 -----------------
s.column(560, 470, 70, 220, "C-101", "Packed\ncolumn")
s.hx(700, 480, "E-104", "condenser", w=90)
s.vessel(830, 480, 70, 80, "V-102", "Reflux\ndrum")
s.hx(560, 715, "E-103", "reboiler (steam)", w=90)
s.pump(740, 650, "P-701")
s.line([(520, 565), (560, 565)], "ethanol")
s.line([(630, 495), (700, 495)], "ethanol")
s.line([(790, 495), (830, 495)], "ethanol")
s.line([(865, 560), (865, 650), (757, 650)], "ethanol")
s.line([(723, 650), (595, 650), (595, 640)], "ethanol")
s.line([(865, 560), (950, 560), (950, 425)], "ethanol")
s.note(870, 552, "S14 95 % EtOH")
s.note(956, 520, "S14 -> T-102 (N3)\nrecycled ethanol")
s.line([(595, 690), (595, 715)], "process")
s.line([(560, 745), (530, 745), (530, 770)], "process")
s.note(500, 760, "S15 bottoms")

# ---------------- N8 -----------------
s.vessel(1030, 500, 70, 100, "T-107", "Load tank")
s.column(1190, 470, 80, 220, "A-101A", "AB-8 resin\n106 L")
s.column(1300, 470, 80, 220, "A-101B", "AB-8 resin\n(standby)")
s.pump(1140, 640, "P-108")
s.line([(1065, 600), (1065, 640), (1123, 640)], "process")
s.line([(1157, 640), (1190, 640)], "process")
s.note(1032, 480, "S16 load (≈30 % EtOH, pH 4)")
s.box(1030, 700, 130, 55, "EB-801", "Eluent blending\n(EtOH + water, 4 steps)")
s.line([(1160, 725), (1230, 725), (1230, 690)], "ethanol")
s.note(1170, 718, "30/60/80/95 %")
s.line([(1230, 470), (1230, 440), (1420, 440)], "ethanol", arrow=False)
s.note(1250, 455, "S17 / S18 fractions (diverter)", 9)
s.line([(150, 700), (150, 785), (1003, 785), (1003, 550), (1030, 550)], "process")
s.note(160, 779, "S12 -> S16 (dilute to ~30 % EtOH, pH 4.0)", 9)

# ---------------- N9 -----------------
s.vessel(1530, 490, 90, 130, "TFE-101", "Thin-film\nevaporator")
s.hx(1670, 510, "E-106", "condenser", w=80)
s.vessel(1790, 510, 70, 80, "T-111", "Cond. to\nrecovery")
s.line([(1420, 520), (1530, 530)], "ethanol")
s.note(1425, 512, "S18  F3")
s.line([(1620, 525), (1670, 525)], "ethanol")
s.line([(1750, 525), (1790, 525)], "ethanol")
s.line([(1575, 620), (1575, 680), (1560, 700)], "process")
s.note(1500, 665, "S19 conc. (~6 L)", 9)
s.note(1510, 745, "40 C, 50 mbar(a); double mechanical seal w/ N2 barrier", 9, "#c0392b")

# ---------------- N10 -----------------
s.vessel(1030, 840, 80, 100, "T-109", "Dryer feed")
s.vessel(1190, 830, 100, 140, "SD-101", "Spray dryer\n150/75 C")
s.box(1330, 850, 90, 50, "CY/BF-102", "cyclone + filter")
s.box(1330, 930, 90, 40, "PK-101", "powder pack")
s.line([(1110, 890), (1190, 890)], "process")
s.line([(1290, 875), (1330, 875)], "solid")
s.line([(1375, 900), (1375, 930)], "solid")
s.line([(1560, 700), (1560, 790), (1070, 790), (1070, 840)], "process")
s.note(1380, 783, "S19 feed (EtOH-limit check)", 9, "#c0392b")
s.note(1330, 985, "S20 powder 0.2–0.4 kg/day")
s.note(1330, 1000, "Combustible dust: Zone 20 inside / 22 outside; LEL on exhaust", 9, "#c0392b")

# ---------------- N11 utilities -----------------
ux = 60
for i, (tag, nm) in enumerate([("B-101", "Steam boiler\n3 bar(g)"), ("CT-101", "Cooling tower\n+ chiller"), ("N2-101", "N2 generator\n+ receiver"),
                               ("AC-101", "Instrument air\n7 bar"), ("VH-101", "Vent header +\nflame arresters"), ("WT-101", "Closed drain /\nwaste tank")]):
    s.box(ux + i * 155, 850, 135, 70, tag, nm)
s.note(60, 960, "Steam: R-101 jacket, E-103 reboiler, hot-water loops (FFE / TFE) and air heater (D-101).", 10)
s.note(60, 976, "Cooling water: E-101 (30 kW), E-102, E-104, E-106.   Nitrogen: M-101, T-103, T-104, DC-101, SD-101 purge, seal barriers.", 10)
s.note(60, 992, "Common-cause failure of cooling water or N2 is analysed as Node 11 (ESD-2, see P&ID-07).", 10, "#c0392b")

# ---------------- stream table -----------------
ty = 1070
s.text(30, ty, "STREAM TABLE (per daily batch; values from scripts/design_basis.py — handbook basis + assumptions A-xx)", 12, anchor="start", weight="bold")
cols = [("ID", 30, 40), ("Description", 70, 300), ("Phase", 370, 80), ("Quantity", 450, 215), ("T °C", 665, 45),
        ("P barg", 710, 55), ("Note", 765, 245)]
col2 = [("ID", 1360, 50), ("Description", 1410, 300), ("Phase", 1710, 70), ("Quantity", 1780, 200)]
half = (len(STREAMS) + 1) // 2

def draw_table(rows, cols_, y0):
    s.rect(cols_[0][1] - 2, y0, sum(c[2] for c in cols_) + 4, 18, fill="#1b2a3a")
    for name, x, w in cols_:
        s.text(x + 4, y0 + 13, name, 10, anchor="start", weight="bold", fill="#fff")
    for r, row in enumerate(rows):
        yy = y0 + 18 + r * 17
        if r % 2 == 0:
            s.rect(cols_[0][1] - 2, yy, sum(c[2] for c in cols_) + 4, 17, fill="#f1f5f9", stroke="none", sw=0)
        for (name, x, w), val in zip(cols_, row):
            s.text(x + 4, yy + 12, str(val)[:44], 9.2, anchor="start")

draw_table([r for r in STREAMS[:half]], cols, ty + 10)
cols_b = [("ID", 1015, 40), ("Description", 1055, 290), ("Qty", 1345, 150), ("T", 1495, 40), ("P", 1535, 50), ("Note", 1585, 380)]
rows_b = [(r[0], r[1], r[3], r[4], r[5], r[6]) for r in STREAMS[half:]]
draw_table(rows_b, cols_b, ty + 10)
s.note(30, 1290, "Ethanol inventory in battery limits (max): T-102 2.0 m3 + T-103 ~1.15 m3 + T-104 ~1.1 m3 + recovery/eluent holdup ≈ 5–6 m3 -> Zone 1/2, bunded flammable area (NFPA 30; IS/IEC 60079-10-1 area classification).", 10)
s.note(30, 1306, "Handbook inconsistencies resolved in this design: see docs/07_limitations_and_handbook_discrepancies.md (US-101 power, resin column size, spray-dryer size, column temperature).", 10, "#c0392b")
s.titleblock(["Batch = 1 per day. Node boundaries (dashed) = HAZOP study nodes N1–N11.",
              "All ethanol-service equipment is in a bunded, Zone-1/2 classified area.",
              "Streams S08-S19 contain flammable liquid; S20 is combustible dust.",
              "SIF = safety instrumented function (see hazop workbook, sheet SIF_List).",
              "Assumptions A-xx: docs/02_design_basis_and_assumptions.md"])
s.save(os.path.join(OUT, "PFD-001_overall_process_flow.svg"))
print("PFD written")
