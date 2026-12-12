import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pidlib import Sheet

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "pid")
os.makedirs(OUT, exist_ok=True)
W, H = 1600, 1000


def hdr(s, text, sub):
    s.text(W / 2, 38, text, 18, weight="bold")
    s.text(W / 2, 58, sub, 11.5, fill="#555")


def ce_box(s, x, y, rows, title="SAFETY INTERLOCKS (cause -> effect)"):
    w = max(560, int(max(len(r) for r in rows) * 4.6 + 24))
    s.rect(x, y, w, 18 + 14 * len(rows) + 8, fill="#fff8f6", stroke="#c0392b", sw=1.3)
    s.text(x + 8, y + 14, title, 10, anchor="start", weight="bold", fill="#c0392b")
    for i, r in enumerate(rows):
        s.text(x + 8, y + 30 + i * 14, r, 9, anchor="start")


# =========================================================================================
# P&ID-01  Buffer prep + enzymatic reactor (N2) + ethanol storage/transfer + extraction tank (N3)
# =========================================================================================
def pid01():
    s = Sheet(W, H, "P&ID-01  Buffer · Enzyme Reactor · Ethanol Storage & Transfer", "RV-PID-001",
              subtitle="HAZOP Nodes N2 and N3 (T-101, R-101, T-102, P-102, T-103)")
    hdr(s, "P&ID-01 — BUFFER PREPARATION, ENZYMATIC REACTOR, ETHANOL STORAGE & TRANSFER",
        "Nodes N2 (enzymatic hydrolysis) and N3 (ethanol receipt, storage, transfer to extraction tank T-103)")
    s.zone(40, 80, 600, 790, "NODE N2 — Buffer + enzymatic hydrolysis (aqueous, steam-heated)", "#2e8b57")
    s.zone(660, 80, 900, 790, "NODE N3 — Ethanol storage & transfer (BUNDED, ATEX Zone 1/2)", "#e67e22")

    # ---- T-101 buffer prep
    s.vessel(80, 250, 110, 160, "T-101", "Buffer prep\n0.5 m3", agitator=True)
    s.line([(60, 150), (60, 232), (80, 262)], "water", label="DM water", lpos=(60, 142))
    s.valve(60, 190, "HV-101")
    s.inst(60, 330, "LT", "101", "panel"); s.line([(75, 330), (80, 330)], "signal", arrow=False)
    s.inst(215, 300, "AT", "101\npH", "panel"); s.line([(200, 300), (190, 300)], "signal", arrow=False)
    s.note(60, 128, "Salts + acid/base via manual charge")
    s.pump(215, 470, "P-101")
    s.line([(135, 410), (135, 470), (198, 470)], "process")
    s.line([(232, 470), (260, 470), (260, 270), (360, 270)], "process")
    s.valve(150, 470, "", 0); s.valve(290, 470, "NRV-101", 0, kind="check")
    # ---- R-101
    s.vessel(360, 230, 150, 230, "R-101", "Enzyme reactor\n0.5 m3 · 48 C", jacket=True, agitator=True)
    s.line([(435, 150), (435, 205)], "process", arrow=False)
    s.text(435, 142, "S06 enzyme dust-tight dosing (LEV)", 9)
    s.inst(318, 380, "TT", "101", "field"); s.line([(333, 380), (360, 380)], "signal", arrow=False)
    s.inst(300, 330, "TIC", "101", "panel"); s.line([(318, 366), (310, 345)], "signal", arrow=False)
    s.line([(300, 315), (300, 190), (545, 190), (545, 205)], "signal")
    s.inst(560, 400, "LT", "102", "panel"); s.line([(545, 400), (510, 400)], "signal", arrow=False)
    s.inst(318, 430, "SS", "101", "panel"); s.note(280, 455, "agitator speed", 8)
    # steam
    s.line([(300, 168), (600, 168)], "steam", arrow=False, label="LP steam 3 bar(g) header", lpos=(450, 160))
    s.line([(545, 168), (545, 310), (516, 310)], "steam")
    s.valve(545, 245, "TV-101", kind="control", fail="FC")
    s.line([(516, 440), (600, 440), (600, 470)], "steam")
    s.note(560, 485, "steam trap /", 8.5); s.note(560, 497, "condensate return", 8.5)
    s.psv(574, 330, "PSV-101", "3.5 barg (jacket)", up=True)
    s.line([(574, 330), (574, 322)], "vent", arrow=False)
    # vent
    s.line([(480, 230), (480, 212), (610, 212)], "vent", label="vent (open, breather)", lpos=(540, 205))
    # transfer to T-103
    s.line([(435, 460), (435, 560)], "process")
    s.valve(435, 505, "HV-102")
    s.pump(520, 590, "P-104")
    s.line([(435, 560), (435, 590), (503, 590)], "process")
    s.line([(537, 590), (560, 590)], "process")
    s.valve(585, 590, "XV-103", kind="xv", fail="FC")
    s.line([(594, 590), (640, 590)], "process")
    s.inst(520, 540, "TSH", "102", "panel"); s.note(540, 538, "T<45C permissive", 8.5, "#c0392b")
    s.line([(520, 525), (520, 506), (585, 506), (585, 560)], "signal")

    # ---- Ethanol side
    s.htank(780, 195, 220, 70, "T-102", "Ethanol 95 % storage 2.0 m3")
    s.line([(700, 150), (700, 170), (850, 170), (850, 195)], "ethanol", label="from tanker / IBC", lpos=(740, 143))
    s.valve(740, 170, "HV-201"); s.note(690, 205, "dry-break coupling", 8.5)
    s.text(704, 225, "⏚ earth clamp", 9, anchor="start", fill="#2e8b57", weight="bold")
    s.psv(930, 195, "PVRV-102", "+/-20 mbar", up=True)
    s.line([(930, 167), (930, 150), (1010, 150)], "vent")
    s.text(1030, 154, "FA-102 -> vent header", 9, anchor="start")
    s.inst(1030, 215, "LT", "201", "panel"); s.line([(1015, 215), (1000, 215)], "signal", arrow=False)
    s.inst(1030, 255, "LSHH", "202", "sif"); s.line([(1015, 255), (1000, 250)], "signal", arrow=False)
    s.inst(780, 300, "LSLL", "203", "sif"); s.line([(780, 285), (800, 265)], "signal", arrow=False)
    s.line([(890, 265), (890, 340)], "ethanol")
    s.valve(890, 300, "HV-202"); s.valve(890, 335, "", 0)
    s.pump(890, 375, "P-102", kind="diaphragm")
    s.note(826, 405, "air-operated, Ex-rated; self-limiting", 8.5)
    s.line([(907, 375), (1000, 375)], "ethanol")
    s.valve(940, 375, "NRV-202", kind="check")
    s.inst(1000, 335, "FT", "201", "field"); s.line([(1000, 350), (1000, 375)], "signal", arrow=False)
    s.inst(1070, 330, "FQIC", "201", "panel"); s.line([(1015, 335), (1055, 330)], "signal", arrow=False)
    s.line([(1000, 375), (1100, 375), (1100, 330), (1210, 330), (1210, 260), (1290, 260)], "ethanol")
    s.valve(1160, 330, "XV-201", kind="xv", fail="FC")
    s.psv(1100, 400, "PSV-202", "6 barg -> T-102", up=False)
    s.line([(1070, 315), (1070, 300), (1160, 300), (1160, 310)], "signal")
    s.line([(1030, 273), (1070, 290)], "signal", arrow=False)
    # ---- T-103
    s.vessel(1290, 200, 150, 280, "T-103", "Extraction tank\n2.0 m3 · 40 C · N2")
    s.line([(640, 590), (1240, 590), (1240, 360), (1290, 360)], "process")
    s.note(900, 583, "S07 hydrolysate <45 C only (via XV-103)", 9, "#c0392b")
    s.line([(1180, 120), (1365, 120), (1365, 200)], "n2", label="N2 pad", lpos=(1250, 113))
    s.valve(1280, 120, "PCV-301", kind="control", fail="FO")
    s.psv(1420, 200, "PVRV-103", "+/-20 mbar", up=True)
    s.line([(1420, 172), (1420, 150), (1500, 150)], "vent"); s.text(1500, 154, "FA-103 -> VH-101", 9, anchor="start")
    s.inst(1500, 250, "LT", "301", "panel"); s.line([(1485, 250), (1440, 250)], "signal", arrow=False)
    s.inst(1500, 300, "LSHH", "302", "sif"); s.line([(1485, 300), (1440, 290)], "signal", arrow=False)
    s.inst(1500, 350, "LSLL", "303", "sif"); s.line([(1485, 350), (1440, 350)], "signal", arrow=False)
    s.inst(1500, 400, "TT", "103", "panel"); s.line([(1485, 400), (1440, 400)], "signal", arrow=False)
    s.inst(1500, 450, "AT", "301\nO2", "sif"); s.line([(1485, 450), (1440, 440)], "signal", arrow=False)
    s.line([(1365, 480), (1365, 540), (1420, 540)], "ethanol", label="to P-103 (P&ID-02)", lpos=(1365, 555))
    s.valve(1365, 515, "HV-301")
    # bund + gas detection
    s.rect(710, 150, 760, 460, fill="none", stroke="#e67e22", sw=1.6, dash="3 4")
    s.text(722, 625, "BUND 25 m² (>=110 % of largest vessel T-102 = 2.2 m³); sloped to sump; AR-foam / water-spray deluge", 9.5, anchor="start", fill="#e67e22", weight="bold")
    s.inst(1210, 440, "GD", "301\nLEL", "sif"); s.note(1180, 470, "gas detector (20 / 40 % LEL)", 8.5, "#c0392b")
    s.inst(760, 330, "GD", "302\nLEL", "sif")

    ce_box(s, 40, 690, [
        "SIF-01  LSHH-302 / LSHH-202 or FQIC-201 total  ->  close XV-201, stop P-102 air supply (overfill of T-103)",
        "SIF-02  AT-301 O2 > 8 %  or  LSLL-303  ->  stop P-103 + US generators (see P&ID-02)",
        "SIF-03  GD-301/302 > 40 % LEL  ->  ESD-1: stop pumps, close XV-201/103, isolate steam & power to non-Ex items",
        "PERMISSIVE  TSH-102 (T < 45 C)  ->  open XV-103 (prevents hot slurry meeting ethanol; HAZOP H-2.3, H-3.8)",
        "SIF-04  LSLL-203 low-low  ->  stop P-102 (dry-run / seal damage)"])
    s.titleblock(["Normal batch: 301 L buffer + 43 kg pomace + enzymes -> R-101 (3 h @ 48 C, 10 min @ 90 C, cool to 40 C).",
                  "Then 844 L ethanol (95 %) metered to T-103; slurry brought to 70 % v/v EtOH.",
                  "Open vent on R-101 (aqueous). Jacket steam T-limited by TIC-101 + independent TSHH.",
                  "Ethanol area: bonding/earthing of IBC/tanker/T-102/T-103/piping; dip-leg fill.",
                  "FC = fail closed, FO = fail open; red square = safety instrumented function."])
    s.save(os.path.join(OUT, "PID-01_buffer_enzyme_ethanol_storage.svg"))


# =========================================================================================
# P&ID-02  Ultrasonic loop (N4) + separation (N5)
# =========================================================================================
def pid02():
    s = Sheet(W, H, "P&ID-02  Ultrasonic Recirculation Loop & Separation", "RV-PID-002",
              subtitle="HAZOP Nodes N4 and N5 (T-103, P-103, US-101, E-101, DC-101, FP-101, T-104)")
    hdr(s, "P&ID-02 — ULTRASONIC RECIRCULATION LOOP, SOLID–LIQUID SEPARATION",
        "Nodes N4 (UAE loop: 12 m3/h, 4 x 50 L flow cells, 30 kW, 40 C) and N5 (decanter, filter press, clarified-extract tank)")
    s.zone(40, 80, 940, 790, "NODE N4 — Ultrasonic loop (flammable slurry, ignition-source equipment)", "#c0392b")
    s.zone(1000, 80, 560, 790, "NODE N5 — Separation (N2-purged decanter, filter press)", "#8e44ad")

    s.vessel(90, 220, 150, 280, "T-103", "Extraction tank\n(see P&ID-01)")
    s.line([(165, 500), (165, 560), (230, 560)], "ethanol")
    s.valve(165, 530, "HV-401")
    s.pump(250, 560, "P-103")
    s.note(205, 596, "mag-drive / double mech. seal", 8.5)
    s.line([(267, 560), (330, 560)], "ethanol")
    s.valve(300, 560, "NRV-401", kind="check")
    s.inst(300, 615, "FT", "401", "field"); s.line([(300, 600), (300, 560)], "signal", arrow=False)
    s.inst(350, 615, "PT", "401", "panel"); s.line([(335, 615), (330, 560)], "signal", arrow=False)
    s.inst(410, 625, "FSL", "401", "sif"); s.line([(400, 612), (310, 562)], "signal", arrow=False); s.note(432, 623, "loop no-flow", 8.5, "#c0392b")
    s.psv(380, 560, "PSV-401", "4 barg -> T-103", up=False)
    # cells
    for i in range(4):
        s.box(430 + i * 105, 450, 90, 90, f"US-101{chr(65+i)}", "50 L cell\n40 kHz")
    s.line([(330, 560), (400, 560), (400, 495), (430, 495)], "ethanol")
    for i in range(3):
        s.line([(520 + i * 105, 495), (535 + i * 105, 495)], "ethanol", arrow=False)
    s.line([(850, 495), (900, 495), (900, 640), (700, 640)], "ethanol")
    s.hx(600, 625, "E-101", "loop cooler 30 kW", w=100)
    s.line([(600, 640), (560, 640), (560, 700), (120, 700), (120, 500)], "ethanol")
    s.valve(300, 700, "HV-402")
    s.note(260, 715, "return via dip-pipe below liquid level", 8.5)
    s.line([(630, 680), (630, 740)], "water", arrow=False)
    s.line([(680, 740), (680, 680)], "water", arrow=False)
    s.valve(630, 725, "TV-401", kind="control", fail="FO")
    s.note(560, 760, "CW supply 30 C", 9, "#1f6fb2"); s.note(690, 760, "CW return", 9, "#1f6fb2")
    s.inst(740, 612, "TT", "401", "panel"); s.line([(727, 622), (700, 640)], "signal", arrow=False)
    s.inst(740, 662, "TIC", "401", "panel"); s.line([(740, 627), (740, 647)], "signal", arrow=False)
    s.line([(725, 662), (660, 662), (660, 700)], "signal")
    s.inst(700, 560, "TSH", "402", "sif"); s.note(720, 558, "50 C alarm", 8.5, "#c0392b")
    s.inst(800, 560, "TSHH", "403", "sif"); s.note(820, 558, "55 C trip", 8.5, "#c0392b")
    s.line([(700, 545), (700, 495)], "signal", arrow=False); s.line([(800, 545), (800, 495)], "signal", arrow=False)
    s.inst(900, 560, "FSL", "402", "sif"); s.note(918, 558, "CW low flow", 8.5, "#c0392b")
    s.line([(900, 575), (900, 640)], "signal", arrow=False)
    s.box(430, 340, 420, 60, "UG-101  Ultrasonic generators (4 x 7.5 kW)", "located in safe area / Ex-p cabinet; Ex-rated transducers", fill="#fdeaea")
    s.line([(475, 400), (475, 450)], "signal", arrow=False); s.line([(580, 400), (580, 450)], "signal", arrow=False)
    s.line([(685, 400), (685, 450)], "signal", arrow=False); s.line([(790, 400), (790, 450)], "signal", arrow=False)
    s.inst(900, 300, "GD", "401\nLEL", "sif"); s.note(870, 335, "LEL detector at P-103 / loop", 8.5, "#c0392b")
    # separation
    s.line([(900, 640), (960, 640), (960, 300), (1060, 300)], "ethanol")
    s.valve(960, 470, "XV-402", kind="xv", fail="FC"); s.note(912, 450, "to separation", 8.5)
    s.box(1060, 250, 140, 100, "DC-101", "Decanter\n(N2-purged, gas-tight)")
    s.inst(1230, 240, "VSHH", "501", "sif"); s.note(1250, 238, "vibration trip", 8.5, "#c0392b")
    s.line([(1215, 245), (1200, 270)], "signal", arrow=False)
    s.line([(1130, 250), (1130, 130), (1200, 130)], "solid", label="marc (S10) -> closed bin", lpos=(1250, 123))
    s.box(1200, 110, 110, 40, "MB-101", "marc bin (vented)", fill="#fff4dc")
    s.line([(1130, 350), (1130, 420)], "ethanol")
    s.vessel(1070, 420, 120, 100, "T-501", "Decanter\nfeed/surge")
    s.pump(1130, 570, "P-501", kind="diaphragm")
    s.line([(1130, 520), (1130, 553)], "ethanol")
    s.line([(1147, 570), (1260, 570), (1260, 450)], "ethanol")
    s.box(1210, 370, 140, 80, "FP-101", "Plate & frame\nfilter press")
    s.inst(1235, 500, "PT", "501", "panel"); s.line([(1235, 485), (1250, 450)], "signal", arrow=False)
    s.inst(1300, 500, "PSHH", "502", "sif"); s.line([(1300, 485), (1300, 450)], "signal", arrow=False)
    s.note(1215, 530, "trip P-501 at 4 bar", 8.5, "#c0392b")
    s.psv(1180, 570, "PSV-501", "5 barg", up=False)
    s.line([(1280, 370), (1280, 330), (1440, 330), (1440, 360)], "ethanol")
    s.vessel(1380, 360, 110, 170, "T-104", "Clarified extract\n1.2 m3 · N2")
    s.inst(1520, 400, "LT", "504", "panel"); s.line([(1505, 400), (1490, 400)], "signal", arrow=False)
    s.inst(1520, 450, "LSHH", "505", "sif"); s.line([(1505, 450), (1490, 450)], "signal", arrow=False)
    s.psv(1435, 360, "PVRV-504", "+/-20 mbar", up=True)
    s.line([(1435, 332), (1435, 320)], "vent", arrow=False)
    s.line([(1435, 530), (1435, 600), (1500, 600)], "ethanol", label="to N6 (P&ID-03)", lpos=(1440, 615))
    s.pump(1435, 630, "P-502", kind="diaphragm")
    s.line([(1435, 600), (1435, 613)], "ethanol")
    s.line([(1435, 647), (1435, 700), (1500, 700)], "ethanol")
    s.inst(1330, 560, "GD", "501\nLEL", "sif"); s.note(1290, 590, "LEL detector (filter press)", 8.5, "#c0392b")
    s.line([(1070, 330), (1030, 330), (1030, 740), (1060, 740)], "n2")
    s.note(1020, 760, "N2 purge: DC-101 bowl, T-104 pad", 9, "#2e8b57")
    ce_box(s, 40, 790, [
        "SIF-05  TSHH-403 (55 C) / FSL-402 (CW low) / FSL-401 (loop no-flow) / GD-401, GD-501 > 40 % LEL  ->  trip UG-101 generators, stop P-103 / P-501",
        "ALARM   TSH-402 (50 C) -> operator; TIC-401 modulates TV-401 (CW).   Without cooling: +0.52 K/min -> 55 C in ~29 min",
        "ESD-1    gas detection / manual call point -> close XV-402, XV-201, stop all pumps, isolate non-Ex electrics"])
    s.titleblock(["Ignition sources inside Zone 1: transducers / pump motor -> Ex-rated or relocated.",
                  "T-103 headspace at 40 C is within the flammable range -> N2 pad + O2 analyser (SIF-02).",
                  "No-flow on P-103 while transducers energised = localised boiling -> FSL-401 interlock.",
                  "Decanter/filter-press are leak points for hot 70 % ethanol (aerosol).",
                  "Marc retains ~29 L EtOH: store in vented, closed bin in classified area."])
    s.save(os.path.join(OUT, "PID-02_ultrasonic_loop_separation.svg"))


# =========================================================================================
# P&ID-03  Evaporation (N6) + ethanol recovery (N7)
# =========================================================================================
def pid03():
    s = Sheet(W, H, "P&ID-03  Falling-Film Evaporation & Ethanol Recovery", "RV-PID-003",
              subtitle="HAZOP Nodes N6 and N7 (FFE-101, E-102, VP-101, C-101, E-103, E-104, V-102)")
    hdr(s, "P&ID-03 — VACUUM EVAPORATION AND ETHANOL RECOVERY COLUMN",
        "Nodes N6 (80–100 mbar(a), 45 C, hot-water heated) and N7 (atmospheric packed column, 95 % v/v ethanol product)")
    s.zone(40, 80, 740, 790, "NODE N6 — Evaporation under vacuum (air-ingress hazard)", "#16a085")
    s.zone(800, 80, 760, 790, "NODE N7 — Ethanol recovery (hot flammable liquid, steam)", "#d35400")
    # N6
    s.line([(60, 200), (160, 200)], "ethanol", label="S11 from P-502", lpos=(100, 192))
    s.pump(110, 200, "", r=0)
    s.valve(95, 200, "XV-601", kind="xv", fail="FC")
    s.vessel(160, 160, 110, 300, "FFE-101", "Falling-film\nevaporator")
    s.line([(160, 215), (140, 215), (140, 200)], "ethanol", arrow=False)
    s.inst(100, 280, "FT", "601", "field"); s.line([(115, 280), (160, 280)], "signal", arrow=False)
    s.inst(305, 400, "LT", "601", "panel"); s.line([(290, 400), (270, 400)], "signal", arrow=False)
    s.line([(215, 460), (215, 520)], "process")
    s.pump(215, 545, "P-601", kind="diaphragm")
    s.line([(215, 562), (215, 620), (140, 620)], "process", label="S12 concentrate -> P&ID-04", lpos=(140, 640))
    # hot water loop
    s.hx(40, 495, "E-601", "hot-water heater", w=90)
    s.line([(130, 510), (175, 510)], "steam", arrow=False)
    s.line([(40, 510), (30, 510), (30, 340), (160, 340)], "steam")
    s.text(34, 330, "hot water <= 60 C (steam/HW exchanger)", 9, anchor="start", fill="#c0392b")
    s.inst(60, 440, "TT", "602", "sif"); s.note(80, 440, "TSHH 65 C", 8.5, "#c0392b")
    # vapour line
    s.line([(270, 175), (360, 175), (360, 230)], "ethanol")
    s.hx(320, 230, "E-102", "condenser", w=90)
    s.inst(440, 215, "TT", "603", "sif"); s.note(460, 213, "T-out > 35 C", 8.5, "#c0392b")
    s.line([(410, 245), (470, 245), (470, 300)], "ethanol")
    s.vessel(430, 300, 80, 100, "T-110", "Condensate\nreceiver")
    s.line([(365, 275), (365, 340)], "water", arrow=False)
    s.inst(365, 360, "FSL", "602", "sif"); s.note(385, 358, "CW flow low", 8.5, "#c0392b")
    s.line([(410, 255), (440, 255), (440, 130), (560, 130)], "vent")
    s.text(450, 124, "non-condensables ->", 9, anchor="start")
    s.box(560, 110, 100, 50, "VP-101", "Dry / liquid-ring\nvacuum pump (N2)")
    s.line([(660, 135), (730, 135)], "vent", label="to VH-101 via FA", lpos=(700, 128))
    s.valve(515, 130, "PCV-601", kind="control", fail="FC")
    s.inst(520, 190, "PIC", "601", "panel"); s.line([(520, 175), (520, 145)], "signal")
    s.inst(480, 190, "PT", "601", "panel")
    s.line([(480, 175), (480, 255)], "signal", arrow=False)
    s.line([(600, 40), (600, 100)], "n2")
    s.text(610, 70, "N2 bleed (vacuum control, not air)", 9, anchor="start", fill="#2e8b57")
    s.inst(610, 230, "AT", "601\nO2", "sif"); s.note(630, 228, "O2 on vac-pump exhaust", 8.5, "#c0392b")
    s.line([(610, 215), (610, 160)], "signal", arrow=False)
    s.psv(300, 175, "RD-601", "rupture disc 0.5 barg", up=True)
    s.line([(300, 147), (300, 120), (340, 120)], "vent")
    s.line([(510, 350), (560, 350), (560, 560), (780, 560)], "ethanol", label="S13 condensate -> C-101", lpos=(620, 552))
    s.pump(600, 560, "P-602", kind="diaphragm")
    # N7
    s.column(1000, 160, 80, 360, "C-101", "Packed column\n(atmospheric)")
    s.line([(780, 560), (950, 560), (950, 330), (1000, 330)], "ethanol")
    s.valve(900, 560, "XV-701", kind="xv", fail="FC")
    s.inst(960, 380, "FT", "701", "field")
    s.line([(1080, 180), (1180, 180)], "ethanol")
    s.hx(1180, 165, "E-104", "overhead condenser", w=100)
    s.line([(1280, 180), (1340, 180), (1340, 235)], "ethanol")
    s.vessel(1300, 235, 80, 100, "V-102", "Reflux drum")
    s.line([(1340, 335), (1340, 400)], "ethanol")
    s.pump(1340, 420, "P-701")
    s.line([(1340, 437), (1340, 470)], "ethanol")
    s.valve(1340, 470, "FCV-701", kind="control", fail="FC")
    s.line([(1340, 495), (1340, 520), (1520, 520)], "ethanol", label="S14 95 % EtOH -> T-102 (N3 recycle)", lpos=(1430, 512))
    s.line([(1340, 470), (1180, 470), (1180, 285), (1055, 285), (1055, 200)], "ethanol")
    s.note(1190, 462, "reflux", 9)
    s.inst(1400, 300, "TT", "702", "panel"); s.line([(1385, 300), (1380, 290)], "signal", arrow=False)
    s.inst(1230, 235, "TT", "701", "panel")
    s.line([(1215, 235), (1080, 215)], "signal", arrow=False)
    s.line([(1230, 250), (1230, 330), (1250, 330)], "signal")
    s.inst(1250, 345, "TIC", "701", "panel")
    s.psv(1030, 160, "PVRV-701", "+/-30 mbar", up=True)
    s.line([(1030, 132), (1030, 110), (1100, 110)], "vent"); s.text(1110, 114, "FA-701 -> VH-101", 9, anchor="start")
    s.line([(1230, 195), (1230, 230)], "water", arrow=False)
    s.inst(1230, 110, "FSL", "702", "sif"); s.note(1250, 108, "CW low", 8.5, "#c0392b")
    # reboiler
    s.hx(950, 640, "E-103", "reboiler (steam)", w=110)
    s.line([(1040, 520), (1040, 600), (1005, 600), (1005, 640)], "process")
    s.line([(960, 655), (910, 655), (910, 460), (1000, 460)], "process")
    s.line([(1060, 655), (1120, 655)], "steam", arrow=False)
    s.valve(1120, 655, "TV-702", kind="control", fail="FC")
    s.line([(1150, 655), (1220, 655)], "steam", arrow=False, label="LP steam", lpos=(1190, 648))
    s.inst(1120, 740, "TSHH", "703", "sif"); s.note(1140, 738, "bottoms high T trip", 8.5, "#c0392b")
    s.inst(840, 690, "LT", "701", "panel"); s.inst(840, 745, "LSLL", "702", "sif")
    s.note(865, 745, "reboiler level low-low", 8.5, "#c0392b")
    s.line([(1005, 685), (1005, 760)], "process")
    s.pump(1005, 780, "P-702", kind="diaphragm"); s.note(1030, 800, "bottoms to WT-101 (pH/COD check)", 8.5)
    s.inst(1450, 640, "GD", "701\nLEL", "sif"); s.note(1410, 675, "LEL detectors C-101 area", 8.5, "#c0392b")
    ce_box(s, 40, 690, [
        "SIF-06  FSL-602 / TT-603 (E-102) or PT-601 high  ->  close hot-water supply, trip VP-101, close XV-601",
        "SIF-07  AT-601 O2 > 5 % (vacuum system)  ->  N2 purge, stop heating, break vacuum with N2 only",
        "SIF-08  FSL-702 (E-104 CW low) / TSHH-703 / LSLL-702  ->  close TV-702 (steam) and XV-701 (column feed)",
        "ESD-1    GD-701 > 40 % LEL  ->  steam off, all pumps stop, XV-601/701 closed"])
    s.titleblock(["Handbook lists C-101 at 60 C 'atmospheric': EtOH–water boils ~78 C at 1 atm -> designed at 78 / 99 C.",
                  "Vacuum is controlled with N2 bleed so any leak introduces inert, not air.",
                  "Falling-film wall temperature limited by hot-water heating (<= 60 C): protects resveratrol too.",
                  "Column vents via PVRV + flame arrester to a safe location; bottoms checked for COD/pH.",
                  "AR-foam / water-spray protection over C-101 and reboiler pit."])
    s.save(os.path.join(OUT, "PID-03_evaporation_ethanol_recovery.svg"))


if __name__ == "__main__":
    pid01(); pid02(); pid03()
    print("P&IDs 01-03 written")
