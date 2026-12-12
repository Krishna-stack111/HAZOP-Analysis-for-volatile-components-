import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pidlib import Sheet
from draw_pid import hdr, ce_box, OUT, W, H


# =========================================================================================
# P&ID-04  Resin adsorption (N8) + thin-film evaporator (N9)
# =========================================================================================
def pid04():
    s = Sheet(W, H, "P&ID-04  Resin Purification & Thin-Film Evaporator", "RV-PID-004",
              subtitle="HAZOP Nodes N8 and N9 (T-107, A-101A/B, EB-801, TFE-101)")
    hdr(s, "P&ID-04 — MACROPOROUS-RESIN PURIFICATION (AB-8) AND THIN-FILM CONCENTRATION",
        "Nodes N8 (load, wash, 30/60/80/95 % EtOH step elution on 2 x 106 L beds) and N9 (final concentration at 40 C / 50 mbar(a))")
    s.zone(40, 80, 960, 790, "NODE N8 — Resin adsorption / elution (flammable eluents under pressure)", "#2980b9")
    s.zone(1020, 80, 540, 790, "NODE N9 — Thin-film evaporator", "#7d3c98")
    # load tank & pump
    s.vessel(70, 250, 100, 140, "T-107", "Load tank\n0.3 m3")
    s.line([(40, 180), (120, 180), (120, 250)], "process", label="S12 conc. + dilution", lpos=(95, 172))
    s.inst(205, 300, "AT", "801\npH", "panel"); s.line([(190, 300), (170, 300)], "signal", arrow=False)
    s.inst(205, 350, "LT", "801", "panel"); s.line([(190, 350), (170, 350)], "signal", arrow=False)
    s.line([(120, 390), (120, 470), (230, 470)], "process")
    s.pump(250, 470, "P-108")
    s.line([(267, 470), (330, 470)], "process")
    s.valve(300, 470, "NRV-801", kind="check")
    s.inst(330, 520, "FT", "802", "field"); s.line([(330, 505), (330, 470)], "signal", arrow=False)
    s.inst(380, 520, "PT", "802", "panel"); s.line([(365, 520), (350, 470)], "signal", arrow=False)
    s.inst(430, 520, "PSHH", "803", "sif"); s.line([(415, 520), (400, 470)], "signal", arrow=False)
    s.note(380, 560, "trip P-108 at 4 barg (SIF-09)", 8.5, "#c0392b")
    s.psv(450, 470, "PSV-801", "5 barg -> T-107", up=False)
    # eluent blending
    s.box(60, 620, 120, 70, "EB-801", "Eluent blending skid")
    s.line([(30, 640), (60, 640)], "ethanol", label="EtOH 95 % (T-102)", lpos=(95, 622))
    s.line([(30, 680), (60, 680)], "water", label="RO water", lpos=(75, 700))
    s.valve(45, 640, "XV-801", kind="xv", fail="FC")
    s.inst(215, 620, "FFIC", "801", "panel"); s.line([(200, 620), (180, 640)], "signal", arrow=False)
    s.inst(215, 675, "AT", "802\ndens.", "sif"); s.line([(200, 675), (180, 668)], "signal", arrow=False)
    s.note(240, 672, "density check = eluent identity", 8.5, "#c0392b")
    s.line([(180, 655), (330, 655), (330, 600)], "ethanol")
    s.line([(330, 600), (500, 600)], "ethanol")
    # columns
    s.column(500, 160, 80, 280, "A-101A", "AB-8 resin\n106 L")
    s.column(640, 160, 80, 280, "A-101B", "AB-8 resin\n106 L")
    s.line([(330, 470), (420, 470), (420, 130), (540, 130), (540, 160)], "process")
    s.line([(420, 130), (680, 130), (680, 160)], "process")
    s.valve(480, 130, "XV-802A", kind="xv", fail="FC"); s.valve(620, 130, "XV-802B", kind="xv", fail="FC")
    s.line([(500, 600), (540, 600), (540, 440)], "ethanol"); s.line([(540, 600), (680, 600), (680, 440)], "ethanol")
    s.valve(540, 540, "XV-803A", kind="xv", fail="FC"); s.valve(680, 540, "XV-803B", kind="xv", fail="FC")
    s.psv(665, 160, "PSV-802", "5 barg", up=True)
    s.line([(665, 132), (665, 100), (760, 100)], "vent")
    s.text(770, 104, "to T-107 / vent", 9, anchor="start")
    s.inst(780, 200, "PT", "804", "panel"); s.inst(780, 250, "AT", "803\nUV/dens", "panel")
    s.line([(580, 200), (765, 200)], "signal", arrow=False)
    s.inst(780, 330, "GD", "801\nLEL", "sif"); s.note(740, 360, "LEL detector (spray release)", 8.5, "#c0392b")
    # outlet manifold + diverters
    s.line([(540, 440), (540, 470)], "ethanol", arrow=False)
    s.line([(760, 400), (860, 400), (860, 470)], "ethanol")
    s.line([(580, 400), (610, 400), (610, 430), (760, 430), (760, 400)], "ethanol", arrow=False)
    s.valve(860, 470, "FV-805", kind="xv", fail="FC")
    s.note(790, 500, "3-way diverter by AT-803/AT-802 + timer", 8.5)
    s.line([(860, 495), (860, 540), (960, 540)], "ethanol", label="F3 (80 %) -> T-112", lpos=(900, 532))
    s.line([(860, 495), (860, 600), (960, 600)], "ethanol", label="wash/F1/F2/F4 -> T-113 -> C-101", lpos=(905, 616))
    s.vessel(960, 505, 70, 70, "T-112", "F3 tank")
    s.vessel(960, 600, 70, 70, "T-113", "to recovery")
    # TFE
    s.line([(1030, 540), (1110, 540), (1110, 420)], "ethanol")
    s.pump(1110, 440, "", r=0)
    s.pump(1065, 540, "P-109", kind="diaphragm")
    s.valve(1110, 480, "XV-901", kind="xv", fail="FC")
    s.vessel(1140, 200, 130, 280, "TFE-101", "Thin-film evaporator\nrotor + wiper blades", jacket=True)
    s.line([(1110, 420), (1110, 260), (1140, 260)], "ethanol")
    s.line([(1090, 215), (1090, 300), (1140, 300)], "steam")
    s.text(1000, 208, "hot water <= 55 C", 9, anchor="start", fill="#c0392b")
    s.inst(1305, 250, "ZSH/I", "901\nM amps", "sif"); s.note(1330, 248, "rotor stall / dry-run", 8.5, "#c0392b")
    s.inst(1305, 310, "TT", "901", "panel"); s.line([(1290, 310), (1270, 310)], "signal", arrow=False)
    s.inst(1305, 370, "PT", "901", "panel"); s.line([(1290, 370), (1270, 340)], "signal", arrow=False)
    s.inst(1305, 430, "LT", "901", "panel")
    s.note(1320, 466, "double mech. seal + N2 barrier", 8.5)
    s.line([(1205, 200), (1205, 150), (1330, 150)], "ethanol")
    s.hx(1330, 135, "E-106", "condenser", w=90)
    s.line([(1420, 150), (1470, 150), (1470, 190)], "ethanol")
    s.vessel(1430, 190, 80, 90, "T-111", "Cond.\nreceiver")
    s.box(1330, 80, 90, 36, "VP-102", "vacuum pump (N2)")
    s.line([(1375, 116), (1375, 135)], "vent")
    s.psv(1230, 200, "RD-901", "0.5 barg", up=True)
    s.inst(1470, 320, "AT", "901\nO2", "sif"); s.line([(1470, 305), (1470, 280)], "signal", arrow=False)
    s.line([(1205, 480), (1205, 560)], "process")
    s.pump(1205, 580, "P-110", kind="diaphragm")
    s.line([(1205, 597), (1205, 660), (1480, 660)], "process", label="S19 conc. (~6 L) -> T-109 (P&ID-05)", lpos=(1330, 652))
    s.line([(1470, 280), (1470, 300), (1540, 300), (1540, 600)], "ethanol")
    s.text(1500, 612, "to T-113", 9, anchor="start")
    ce_box(s, 40, 730, [
        "SIF-09  PSHH-803 (P-108 discharge, 4 barg) / PT-804 high (column)  ->  trip P-108, close XV-802A/B, XV-803A/B  (over-pressure, resin fines blockage)",
        "SIF-10  AT-802 density mismatch (wrong eluent)  ->  stop EB-801, divert to T-113; no flow to TFE until identity confirmed",
        "SIF-11  ZSH/I-901 (rotor stall / low amps)  or  AT-901 O2 > 5 %  ->  stop feed XV-901, hot water off, vacuum break with N2",
        "ESD-1    GD-801 > 40 % LEL (20 % alarm)  ->  stop P-108, EB-801; close all XV; AR-foam deluge permissive"])
    s.titleblock(["Handbook sizes A-101 at 1 m x 3 m (2.4 m3 resin each) for ~75 L feed -> resized 0.30 m x 1.5 m (106 L).",
                  "Eluent volumes per day: 4 x 318 L fractions (30/60/80/95 %) + 318 L wash -> ~840 L pure ethanol.",
                  "Low-ethanol fractions to recovery column; F3 only goes to TFE-101.",
                  "Final concentrate must meet residual-EtOH limit before spray drying (SIF-12, P&ID-05).",
                  "Resin regeneration (dilute acid/base): chemical-splash PPE; neutralise before drain."])
    s.save(os.path.join(OUT, "PID-04_resin_purification_TFE.svg"))


# =========================================================================================
# P&ID-05  Spray dryer (N10)
# =========================================================================================
def pid05():
    s = Sheet(W, H, "P&ID-05  Spray Dryer & Powder Handling", "RV-PID-005",
              subtitle="HAZOP Node N10 (T-109, SD-101, CY-102, BF-102, PK-101)")
    hdr(s, "P&ID-05 — SPRAY DRYING AND POWDER PACKING",
        "Node N10: inlet air 150 C, outlet 75 C; feed contains residual ethanol -> flammable vapour AND combustible-dust hazards")
    s.zone(40, 80, 1520, 790, "NODE N10 — Spray drying (dust: Zone 20 inside / 22 outside; residual solvent in feed)", "#c0392b")
    s.vessel(80, 260, 110, 150, "T-109", "Dryer feed\n0.05 m3", agitator=True)
    s.line([(40, 190), (135, 190), (135, 236)], "process", label="S19 conc.", lpos=(75, 182))
    s.inst(215, 300, "AT", "1005\nEtOH", "sif"); s.line([(200, 300), (190, 300)], "signal", arrow=False)
    s.note(240, 300, "residual EtOH <= 5 % w/w (lab check + online density)", 8.5, "#c0392b")
    s.inst(215, 350, "LT", "1001", "panel"); s.line([(200, 350), (190, 350)], "signal", arrow=False)
    s.line([(135, 410), (135, 480), (210, 480)], "process")
    s.pump(230, 480, "P-111", kind="diaphragm")
    s.line([(247, 480), (330, 480)], "process")
    s.inst(300, 540, "FT", "1002", "field"); s.line([(300, 525), (300, 480)], "signal", arrow=False)
    s.inst(350, 540, "FIC", "1002", "panel"); s.line([(335, 540), (315, 540)], "signal", arrow=False)
    s.valve(380, 480, "XV-1002", kind="xv", fail="FC")
    s.line([(330, 480), (560, 480), (560, 400), (640, 400)], "process")
    # air side
    s.line([(40, 650), (140, 650)], "process", label="ambient air", lpos=(70, 642))
    s.box(140, 620, 90, 60, "FD-101", "Inlet fan + HEPA")
    s.hx(290, 630, "E-107", "air heater (steam / Ex elec.)", w=110)
    s.line([(230, 650), (290, 645)], "process")
    s.line([(400, 645), (700, 645), (700, 540)], "process")
    s.inst(520, 600, "TT", "1003", "panel"); s.line([(520, 615), (520, 645)], "signal", arrow=False)
    s.inst(570, 600, "TIC", "1003", "panel"); s.line([(555, 600), (535, 600)], "signal", arrow=False)
    s.inst(620, 600, "TSHH", "1004", "sif"); s.line([(620, 615), (620, 645)], "signal", arrow=False)
    s.note(520, 575, "inlet 150 C (limit 165 C trip)", 8.5, "#c0392b")
    s.line([(345, 600), (345, 613)], "signal", arrow=False)
    s.line([(570, 585), (570, 560), (345, 560), (345, 600)], "signal")
    s.inst(750, 590, "FSL", "1005", "sif"); s.note(770, 588, "air flow low -> heater off", 8.5, "#c0392b")
    s.line([(750, 605), (750, 645)], "signal", arrow=False)
    # dryer
    s.vessel(640, 200, 190, 350, "SD-101", "Spray dryer chamber\nco-current, 2-fluid nozzle", fill="#fdf2f0")
    s.line([(560, 400), (640, 400)], "process")
    s.inst(880, 300, "TT", "1006", "panel"); s.line([(865, 300), (830, 300)], "signal", arrow=False)
    s.inst(880, 350, "TSH", "1007", "sif"); s.note(905, 348, "outlet 75 C / hi 90 C trip", 8.5, "#c0392b")
    s.inst(880, 400, "PDT", "1008", "panel"); s.note(905, 398, "chamber dP", 8.5)
    s.inst(880, 450, "AT", "1009\nLEL", "sif"); s.note(905, 448, "LEL on exhaust (20/40 %)", 8.5, "#c0392b")
    s.line([(865, 450), (830, 440)], "signal", arrow=False)
    s.line([(690, 200), (690, 120), (760, 120)], "vent")
    s.text(770, 124, "EV-1001 explosion vent panel -> safe location", 9, anchor="start", fill="#c0392b")
    s.valve(690, 160, "", 0)
    s.line([(830, 220), (950, 220), (950, 250)], "solid")
    s.box(930, 250, 120, 80, "CY-102", "Cyclone\n(Ex-vent, earthed)")
    s.line([(990, 330), (990, 390)], "solid")
    s.box(1100, 250, 130, 80, "BF-102", "Bag filter\n(antistatic, earthed)")
    s.line([(1050, 280), (1100, 280)], "solid")
    s.psv(1165, 250, "EV-1002", "vent -> outdoors", up=True)
    s.inst(1260, 300, "PDT", "1010", "panel"); s.line([(1245, 300), (1230, 300)], "signal", arrow=False)
    s.inst(1260, 350, "AT", "1011\nCO", "sif"); s.note(1285, 348, "CO fire detect -> N2 / stop", 8.5, "#c0392b")
    s.line([(1165, 330), (1165, 390), (1300, 390), (1300, 470)], "vent")
    s.box(1260, 470, 90, 50, "ID-101", "Exhaust fan (Ex)")
    s.line([(1350, 495), (1450, 495)], "vent", label="exhaust -> scrubber/outdoors", lpos=(1450, 487))
    s.valve(990, 420, "RV-1001", kind="gate"); s.note(1010, 420, "rotary airlock (explosion isolation)", 8.5, "#c0392b")
    s.line([(990, 390), (990, 520)], "solid")
    s.line([(1165, 330), (1165, 340)], "solid")
    s.box(930, 560, 150, 60, "PK-101", "Powder collection /\nweigh + pack (N2 blanket)")
    s.line([(990, 520), (990, 560)], "solid")
    s.line([(1165, 330), (1165, 345), (1020, 345)], "solid", arrow=False)
    s.line([(1005, 620), (1005, 700)], "solid", label="S20 powder", lpos=(1050, 690))
    s.inst(1130, 590, "GD", "1001\nLEL", "sif"); s.note(1090, 620, "LEL at powder station", 8.5, "#c0392b")
    ce_box(s, 40, 740, [
        "SIF-12  AT-1005 (feed EtOH > limit) / AT-1009 > 40 % LEL / TSHH-1004 (165 C) / TSH-1007 (90 C)  ->  XV-1002 closed, heater off, fan to purge",
        "SIF-13  FSL-1005 (air flow low)  ->  heater off, feed XV-1002 closed (prevents overheating of dry chamber)",
        "SIF-14  AT-1011 (CO)  or  PDT-1010 high  ->  stop feed + heater, isolate with RV-1001, N2 / CO2 flood of BF-102",
        "Dust: Kst / MIE / MEC / MIT test of the actual powder required before detailed design (EV sized to NFPA 68)."])
    s.titleblock(["Handbook sizes SD-101 at 10-15 kg/h for 200-400 g/day product -> lab/pilot dryer (1-2 kg/h evaporation) adequate.",
                  "Residual ethanol in the 6 L concentrate is the key ignition-prevention parameter (HAZOP 10.4).",
                  "Option: closed-loop N2 spray drier with solvent condenser (recommended before scale-up).",
                  "Resveratrol degrades above 70 C product temperature: outlet limit 75 C is a product-quality compromise.",
                  "Powder = combustible dust (assumed St1 until tested). Area class: IS/IEC 60079-10-2."])
    s.save(os.path.join(OUT, "PID-05_spray_dryer.svg"))


# =========================================================================================
# P&ID-06  Pomace receipt, drying, milling (N1)
# =========================================================================================
def pid06():
    s = Sheet(W, H, "P&ID-06  Pomace Receipt, Drying & Milling", "RV-PID-006",
              subtitle="HAZOP Node N1 (H-101, CV-101, D-101, M-101, CY-101, BH-101)")
    hdr(s, "P&ID-06 — POMACE RECEIPT, DRYING AND MILLING",
        "Node N1: 100 kg/day wet pomace -> <= 8 % moisture at <= 55 C -> 0.5–1 mm powder under nitrogen blanket")
    s.zone(40, 80, 1520, 790, "NODE N1 — Solids handling (combustible dust: Zone 20/21 inside mill, cyclone, baghouse; Zone 22 around)", "#8e6b2f")
    s.box(70, 250, 120, 90, "H-101", "Receiving hopper\n500 kg")
    s.line([(30, 200), (130, 200), (130, 250)], "solid", label="S01 wet pomace (sampling: SOP-01/02)", lpos=(110, 192))
    s.line([(190, 295), (260, 295)], "solid")
    s.box(260, 270, 110, 50, "CV-101", "Screw / belt\nconveyor")
    s.inst(300, 360, "MS", "101", "field"); s.note(325, 362, "magnet + stone trap", 8.5)
    s.line([(370, 295), (440, 295)], "solid")
    s.box(440, 220, 300, 150, "D-101", "Belt dryer  55 C · 60–90 min", fill="#f9efe0")
    s.line([(480, 410), (480, 380)], "steam"); s.line([(480, 410), (330, 410)], "steam", arrow=False)
    s.hx(250, 395, "E-100", "air heater (steam)", w=80)
    s.valve(400, 410, "TV-100", kind="control", fail="FC")
    s.line([(300, 440), (300, 480)], "steam", arrow=False, label="LP steam", lpos=(320, 478))
    s.inst(600, 410, "TT", "100", "panel"); s.inst(650, 410, "TIC", "100", "panel")
    s.inst(700, 410, "TSHH", "103", "sif"); s.note(580, 440, "air 55 C; trip 65 C (limit 70 C)", 8.5, "#c0392b")
    s.line([(600, 395), (600, 370)], "signal", arrow=False)
    s.inst(780, 300, "FSL", "101", "sif"); s.note(800, 298, "air flow low", 8.5, "#c0392b")
    s.line([(740, 295), (765, 300)], "signal", arrow=False)
    s.inst(780, 250, "TSH", "104", "sif"); s.note(800, 248, "bed CO / temp (self-heating)", 8.5, "#c0392b")
    s.line([(600, 220), (600, 150), (900, 150)], "vent", label="S02 exhaust (humid air) -> stack", lpos=(760, 142))
    s.line([(740, 345), (850, 345), (850, 480)], "solid", label="S03 dried (<=8 %)", lpos=(830, 337))
    s.inst(900, 410, "AT", "102\nmoisture", "panel"); s.note(925, 408, "at-line moisture check", 8.5)
    s.box(800, 480, 120, 60, "RV-102", "rotary valve\n(airlock)")
    s.line([(860, 540), (860, 600)], "solid")
    s.box(790, 600, 140, 90, "M-101", "Hammer mill\n1 mm screen, Ex motor", fill="#f9efe0")
    s.line([(930, 645), (1030, 645)], "solid")
    s.box(1030, 590, 120, 110, "CY-101", "Cyclone")
    s.line([(1150, 620), (1250, 620)], "solid")
    s.box(1250, 580, 150, 80, "BH-101", "Baghouse\n(conductive media)")
    s.line([(1090, 700), (1090, 760)], "solid")
    s.box(1030, 760, 120, 60, "RV-103", "rotary valve ->\nN2 drum")
    s.line([(1150, 790), (1250, 790)], "solid", label="S04 ground pomace -> R-101 (N2 blanket, amber)", lpos=(1330, 782))
    s.psv(1040, 590, "EV-101", "explosion vent", up=True)
    s.psv(1320, 580, "EV-102", "explosion vent", up=True)
    s.psv(860, 600, "EV-103", "explosion vent", up=True)
    s.inst(1450, 620, "PDT", "105", "panel"); s.line([(1435, 620), (1400, 620)], "signal", arrow=False)
    s.line([(1400, 640), (1480, 640), (1480, 700)], "vent")
    s.box(1430, 700, 90, 50, "ID-102", "Fan (Ex) -> outdoors")
    s.line([(60, 740), (860, 740), (860, 690)], "n2", label="N2 blanket (mill, cyclone, baghouse, drum)", lpos=(400, 732))
    s.valve(200, 740, "XV-301", kind="xv", fail="FO")
    s.inst(960, 740, "AT", "301\nO2", "sif"); s.note(985, 738, "O2 > 8 % -> stop M-101", 8.5, "#c0392b")
    s.inst(1020, 560, "AT", "302\nO2", "sif")
    s.inst(700, 650, "VSH", "106", "sif"); s.line([(715, 650), (790, 650)], "signal", arrow=False)
    s.note(570, 665, "mill vibration / motor amps trip", 8.5, "#c0392b")
    ce_box(s, 40, 795, [
        "SIF-15  TSHH-103 (65 C) / FSL-101 (air flow)  ->  close TV-100 steam, keep fan running (avoid scorching + isomerisation > 70 C)",
        "SIF-16  AT-301/302 O2 > 8 %  or  N2 flow low  ->  stop M-101 + RV-102/103 (mill only runs inerted); EV vents on mill/cyclone/baghouse",
        "Dust: Kst/MIE test on pomace powder; ground & bond all metal; no plastic hoses; hot-work permit; housekeeping SOP."])
    s.titleblock(["Handbook: dry <= 55-60 C (never > 70 C); mill under N2; amber storage.",
                  "Aged pomace may carry mould/mycotoxins and spores: enclosed conveying, LEV, P3 respirators.",
                  "Moisture check (SOP-02) before milling: wet feed clogs the screen and mould grows in storage.",
                  "Metal/stone removal upstream of mill = primary ignition-source control (sparks).",
                  "Explosion vents must discharge to a safe, non-occupied outdoor location."])
    s.save(os.path.join(OUT, "PID-06_pomace_drying_milling.svg"))


# =========================================================================================
# P&ID-07  Utilities & common-cause schematic (N11)
# =========================================================================================
def pid07():
    s = Sheet(W, H, "P&ID-07  Utilities & Emergency Shutdown", "RV-PID-007",
              subtitle="HAZOP Node N11 (steam, cooling water, N2, instrument air, vent, drains, ESD)")
    hdr(s, "P&ID-07 — UTILITIES DISTRIBUTION AND EMERGENCY SHUTDOWN (SCHEMATIC)",
        "Node N11: common-cause utility failures and ESD philosophy for the ethanol area")
    s.zone(40, 80, 1520, 790, "NODE N11 — Utilities and ESD", "#555555")
    ut = [("B-101", "Steam boiler\n3 bar(g), fire-tube", "steam", "R-101 jacket · E-103 reboiler\nhot-water loops · E-100 / E-107"),
          ("CT-101 / CH-101", "Cooling tower\n+ chiller", "water", "E-101 (30 kW) · E-102 · E-104 · E-106\nbackup: emergency CW tank 30 min"),
          ("N2-101", "N2 generator (PSA)\n+ 1 m3 receiver", "n2", "mill/cyclone · T-103 · T-104 · DC-101\nSD-101 purge · seal barriers · vacuum bleed"),
          ("AC-101", "Instrument air\n7 bar + receiver", "process", "all control valves / XVs (fail-safe positions)\nair-operated diaphragm pumps"),
          ("VH-101", "Vent header\n+ flame arresters", "vent", "T-102 · T-103 · T-104 · C-101 · FFE/TFE vacuum exhaust"),
          ("WT-101", "Closed drain +\nwaste tank (Ex)", "process", "bund sump · column bottoms · resin regeneration\n(pH / COD check before disposal)")]
    for i, (tag, nm, kind, cons) in enumerate(ut):
        x = 70 + (i % 3) * 500
        y = 130 + (i // 3) * 220
        s.box(x, y, 180, 90, tag, nm)
        s.line([(x + 180, y + 45), (x + 260, y + 45)], kind, label="header", lpos=(x + 220, y + 38))
        s.rect(x + 260, y + 10, 220, 70, fill="#fff", sw=1.2)
        s.text(x + 370, y + 36, "consumers:", 9, weight="bold")
        for j, ln in enumerate(cons.split("\n")):
            s.text(x + 370, y + 50 + j * 11, ln, 8.2)
    s.box(110, 600, 220, 90, "ESD-1  (fire / gas)", "GD LEL > 40 % · manual call points\nfire detector -> PLC/SIS (UPS)", fill="#fdeaea")
    s.box(450, 600, 220, 90, "ESD-2  (utility loss)", "CW low · N2 low · IA low\n-> heat/power sources trip", fill="#fdeaea")
    s.box(790, 600, 220, 90, "ESD-3  (process)", "temperature / pressure / level SIFs\nSIF-01 … SIF-16", fill="#fdeaea")
    s.line([(330, 645), (450, 645)], "signal", arrow=False)
    s.line([(670, 645), (790, 645)], "signal", arrow=False)
    ce_box(s, 1060, 560, [
        "ESD-1: close XV-201/402/601/701/801/901/1002; stop all pumps;",
        "       trip US generators, heaters, steam to non-essential users; start deluge",
        "ESD-2: loss of CW -> stop US generators, close steam; loss of N2 -> stop mill,",
        "       stop spray dryer heater; loss of IA -> all valves to fail-safe",
        "Power failure: no auto-restart; UPS for PLC/SIS, gas detection, alarms (30 min)"], "ESD LOGIC (summary)")
    s.titleblock(["Fail-safe positions: steam valves FC, CW valves FO, ethanol isolation XVs FC, N2 pad PCV FO.",
                  "Fire protection: AR-foam / water-spray for ethanol (polar solvent); CO2 for electrical rooms.",
                  "Control room sited outside the 2 kW/m2 contour of any bund fire (figures/plot_plan_hazard_zones.png).",
                  "Closed drains only in the ethanol area (no open sewer connection).",
                  "SIS: independent hard-wired logic solver for SIL-rated functions."])
    s.save(os.path.join(OUT, "PID-07_utilities_ESD.svg"))


if __name__ == "__main__":
    pid04(); pid05(); pid06(); pid07()
    print("P&IDs 04-07 written")
