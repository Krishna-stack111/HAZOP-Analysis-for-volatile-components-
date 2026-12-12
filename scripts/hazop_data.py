"""HAZOP content (desktop study of the conceptual pilot-plant design).
Row = (node, guideword, parameter, deviation, causes, consequences, safeguards, S, L, recommendation, S_res, L_res, category)
S = severity 1-5, L = likelihood 1-5 WITH the listed design safeguards; *_res = after recommendation implemented.
"""

NODES = [
    ("N1", "Pomace receipt, drying & milling", "H-101, CV-101, D-101, E-100, M-101, CY-101, BH-101", "PID-06",
     "Receive ~100 kg/day wet pomace; dry to <=8 % moisture at <=55 C (never >70 C); mill to 0.5-1 mm under N2; transfer to R-101.",
     "55 C air; ambient pressure; O2 <8 % in mill circuit"),
    ("N2", "Buffer prep & enzymatic hydrolysis", "T-101, P-101, R-101, P-104", "PID-01",
     "Prepare 301 L citrate-phosphate buffer pH 4.8; hydrolyse 43 kg pomace with enzymes 3 h @ 48 C; inactivate 10 min @ 90 C; cool to 40 C; transfer.",
     "48 C / 90 C peak; atmospheric; steam jacket 3 bar(g)"),
    ("N3", "Ethanol storage & transfer to T-103", "T-102, P-102, XV-201, T-103", "PID-01",
     "Receive 95 % ethanol (<=2 m3), meter 844 L per batch into T-103 (N2 padded) to reach 70 % v/v; hydrolysate only <45 C.",
     "Ambient to 40 C; 1.5 barg transfer; ATEX Zone 1/2 bunded area"),
    ("N4", "Ultrasonic recirculation loop", "T-103, P-103, US-101A-D, E-101, UG-101", "PID-02",
     "Circulate ~1.15 m3 70 % EtOH slurry at 12 m3/h through 4 x 50 L flow cells (30 kW, 40 kHz) for ~143 min; T 40 C (alarm 50, trip 55).",
     "40 C; 2.5 barg; 30 kW heat input"),
    ("N5", "Solid-liquid separation", "DC-101, T-501, P-501, FP-101, T-104, P-502, MB-101", "PID-02",
     "Separate ~1.1 m3 extract from ~77 kg marc (decanter), polish on filter press, hold in N2-padded T-104.",
     "<=45 C; <=4 barg filter press"),
    ("N6", "Vacuum evaporation", "FFE-101, E-102, T-110, VP-101, E-601, P-601", "PID-03",
     "Concentrate extract ~15x at 80-100 mbar(a), 45 C using hot water <=60 C; condense ethanol-water for recovery.",
     "45 C; 80-100 mbar(a); hot water 60 C"),
    ("N7", "Ethanol recovery column", "C-101, E-103, E-104, V-102, P-701, P-702", "PID-03",
     "Distil ethanol-water condensate and eluents to 95 % v/v ethanol (~200 L/h) at atmospheric pressure; bottoms to waste.",
     "Top ~78 C, bottoms ~99 C; atmospheric; LP steam"),
    ("N8", "Resin adsorption / elution", "T-107, P-108, A-101A/B, EB-801, T-112, T-113", "PID-04",
     "Load ~150 L solution (~30 % EtOH, pH 4) on AB-8 resin; wash; step-elute 30/60/80/95 % EtOH; collect F3 (80 %).",
     "Ambient; <=4 barg; 2 BV/h"),
    ("N9", "Thin-film final concentration", "TFE-101, E-106, T-111, VP-102, P-109, P-110", "PID-04",
     "Concentrate F3 (~318 L) to ~6 L at 40 C and 50 mbar(a).",
     "40 C; 50 mbar(a)"),
    ("N10", "Spray drying & powder packing", "T-109, P-111, SD-101, CY-102, BF-102, ID-101, PK-101", "PID-05",
     "Dry ~6 L concentrate in co-current spray dryer (inlet 150 C / outlet 75 C); collect 0.2-0.4 kg powder/day.",
     "150 C inlet; slight vacuum; combustible dust"),
    ("N11", "Utilities & emergency shutdown", "B-101, CT-101, N2-101, AC-101, VH-101, WT-101, ESD", "PID-07",
     "Supply steam, cooling water, nitrogen, instrument air; vent and drain safely; provide ESD and fire protection.",
     "Steam 3 bar(g); CW 30 C; N2 7 bar; IA 7 bar"),
]

R = []
def add(*a): R.append(a)

# ---------------------------------------------------------------- N1
add("N1","MORE","Temperature","Dryer air temperature >70 C","TIC-100/TV-100 fails open; steam valve stuck; operator sets wrong set-point",
    "Trans- to cis-resveratrol isomerisation and anthocyanin loss (quality); scorching; ignition of dried bed in worst case",
    "TIC-100 with high alarm; TSHH-103 hard-wired steam cut-out (65 C); batch operator rounds",3,3,
    "Make TSHH-103 an independent SIF closing TV-100 on its own solenoid; log dryer outlet temperature per batch",3,1,"Quality / Fire")
add("N1","NO","Flow","No drying-air flow with heater on","Fan trip; damper closed; blocked filter","Heater coil overheats, local hot spots, scorched product, fire risk in lint/dust on coil",
    "FSL-101 flow switch (alarm only); coil temperature limit on E-100",3,3,"Interlock FSL-101 to close TV-100 (air-flow proving before steam)",3,1,"Fire / Quality")
add("N1","MORE","Dust concentration","Combustible dust cloud in mill / cyclone / baghouse","Normal operation of milling; dust build-up; failure of baghouse cleaning",
    "Primary dust explosion, secondary explosion from settled dust; personnel injury; building damage",
    "N2 blanket in mill circuit; earthed metal; explosion vent panels EV-101/102/103 (concept)",5,3,
    "Test Kst/Pmax/MIE/MEC/MIT on pomace powder; size EV per NFPA 68; add rotary-valve explosion isolation; housekeeping SOP; Zone 22 equipment",5,1,"Explosion")
add("N1","OTHER THAN","Composition","Metal / stone in pomace feed","Vineyard debris, tool fragments, wire from presses","Spark or hot spot in hammer mill = ignition source for dust cloud; mill damage",
    "Magnet + stone trap MS-101 (concept); manual sorting",5,3,"Install magnetic separator plus stone trap upstream of M-101; mill motor-amps/vibration trip (VSH-106); inspect screens each batch",5,1,"Explosion")
add("N1","NO","Flow (nitrogen)","Loss of N2 blanket on mill circuit","N2 generator trip; receiver empty; XV-301 fails closed","O2 rises above limiting concentration; dust cloud explosion possible; oxidation of product",
    "AT-301/302 O2 analysers (alarm)",4,3,"Make O2 >8 % a SIF stopping M-101 and rotary valves (SIF-16); N2 receiver sized for 30 min",4,1,"Explosion")
add("N1","OTHER","Moisture","Pomace not dried to <=8 % moisture","Short residence time; wet feed; dryer belt overloaded","Mill screen blinding; caking; mould growth in storage; lower yield",
    "At-line moisture check (SOP-02); residence-time set-point",2,3,"Hold dried batch until moisture check passes (<=8 %); record in batch sheet",2,2,"Quality")
add("N1","AS WELL AS","Contamination","Mould, mycotoxins and spores in aged pomace; dust exposure","Pomace stored too long before receipt; open handling","Operator inhalation (allergic / toxic); product contamination",
    "SOP-01 visual and odour inspection; PPE",3,3,"Enclosed conveying with LEV; P3 respirators; reject mouldy lots; microbial test on dry pomace",3,2,"Health")
add("N1","OTHER","Fire","Smouldering / self-heating of dried pomace bed or stored powder","Residence time too long after stoppage; hot spots; oily seed fraction","Fire in dryer or powder drum; smoke; product loss",
    "TSH-104 bed temperature; fire extinguishers",4,2,"Add CO sensor in dryer exhaust; empty dryer on shutdown; no powder storage >48 h without temperature check",4,1,"Fire")

# ---------------------------------------------------------------- N2
add("N2","MORE","Temperature","Reactor slurry above 60 C during hydrolysis (enzyme denaturation)","TIC-101 fails; TV-101 sticks open; steam at 3 barg gives jacket ~144 C",
    "Enzyme loss -> low yield; scald hazard from hot surfaces; local scorching at wall",
    "TIC-101 and TT-101; jacket steam limited to 3 bar; agitator on",3,3,"Add independent TSHH on R-101 closing TV-101; use tempered water loop for 48 C step",3,2,"Quality / Burns")
add("N2","MORE","Pressure","Pressure build-up in R-101 jacket / vessel during 90 C step","Vent blocked by foam; jacket condensate trap fails; closed valve on vent",
    "Jacket or vessel overpressure; leak or rupture; steam release",
    "Open atmospheric vent; PSV-101 on jacket; steam trap",4,2,"Prove vent size for foaming; add vent pressure switch; no isolation valve in vent",4,1,"Mechanical")
add("N2","LESS","Temperature","Slurry not cooled to <40 C before ethanol addition","Cooling slow; operator rushes batch; TT-101 drift","Hot slurry meets 95 % ethanol: flash boiling, vapour release in classified area, loss of ethanol",
    "SOP step; operator reads TT-101",4,3,"Hard permissive TSH-102 (T<45 C) on XV-103 and XV-201 (ethanol cannot be added to warm slurry)",4,1,"Fire / Explosion")
add("N2","NO","Agitation","Agitator failure","Motor/gearbox failure; shaft coupling; power loss","Solids settle, poor heat transfer, local overheating at jacket wall, uneven enzyme action",
    "Operator observation; SS-101 speed indication",2,3,"Motor-current monitor with alarm and steam cut-out; spare drive",2,2,"Operability")
add("N2","AS WELL AS","Contamination","Wrong chemical in buffer (strong acid/base) or wrong enzyme","Mislabelled containers; manual dosing of HCl/NaOH","Chemical burns; off-spec batch",
    "pH check AT-101; PPE; labelled containers",3,2,"Dedicated dosing containers, eyewash/shower, SDS at point of use",3,1,"Health")
add("N2","MORE","Level","Reactor overfill","LT-102 failure; operator over-charges buffer or foam rises","Spill of warm aqueous slurry (slip hazard) to floor",
    "LT-102 high alarm; floor bund",2,3,"Add LSH independent high level",2,2,"Operability")
add("N2","OTHER","Dust","Operator inhalation of enzyme powder (respiratory sensitiser)","Open scoop charging of pectinase/cellulase","Occupational asthma and sensitisation",
    "Dust mask; weigh in booth",3,3,"Dust-tight charging with LEV; P3 respirator; health surveillance",3,1,"Health")

# ---------------------------------------------------------------- N3
add("N3","MORE","Flow","Ethanol over-charge to T-103","FQIC-201 fails; XV-201 passes; pump left running; wrong batch quantity","T-103 overfills; ethanol spill into bund; ignition possible (pool fire)",
    "FQIC-201 batch total; LSHH-302; bund",4,3,"SIF-01: hard-wired LSHH-302 closes XV-201 and stops P-102 (independent of FQIC)",4,1,"Fire")
add("N3","MORE","Level","T-103 or T-102 overfill","LT-301 failure; unloading beyond tank capacity","Spill of ethanol; vapour cloud near ignition sources",
    "LT-301/201 alarms; bund",4,3,"Independent LSHH-202/302 SIFs; truck unloading only against LSHH permissive",4,1,"Fire")
add("N3","NO","Flow","Transfer pump deadheaded or dry","HV closed; LSLL-203 low; XV-201 closed","Diaphragm pump damage; seal leak",
    "Air-operated diaphragm pump is self-limiting; PSV-202; LSLL-203",3,2,"None beyond safeguards; add pressure gauge and relief to tank",3,1,"Mechanical")
add("N3","REVERSE","Flow","Backflow from T-103 to T-102 or slurry into ethanol line","Siphon; pump stopped with line open","Contamination of stored ethanol",
    "NRV-202; XV-201 fail-closed",2,3,"Dip-leg with siphon break on T-103 inlet",2,1,"Quality")
add("N3","OTHER","Leak","Hose or flange leak during IBC / tanker unloading or transfer","Hose wear; wrong coupling; impact; gasket failure","Ethanol pool fire / flash fire; burns; fatality potential",
    "Dry-break couplings; bund; GD-301/302 LEL alarms; manual call points",5,3,"Link GD > 40 % LEL to ESD-1 (pump stop, XV close, ignition-source isolation); AR-foam/water-spray deluge; weekly hose inspection; unloading SOP with operator present",5,2,"Fire")
add("N3","AS WELL AS","Ignition source","Static discharge during filling/transfer","Splash filling; unbonded IBC/hose; plastic container; low-conductivity grade","Ignition of flammable vapour; flash fire",
    "Earth clamp; metal piping",5,2,"Bond/earth interlock before unloading; bottom/dip-leg filling; metal IBCs only; conductivity check",5,1,"Fire")
add("N3","OTHER THAN","Material","Wrong solvent delivered (e.g. methanol / IPA)","Supplier error; mislabelled drum","Toxic exposure (methanol), wrong product quality, wrong flammability",
    "Supplier CoA",3,2,"Incoming identity test (density/refractive index) before unloading",3,1,"Health / Quality")
add("N3","MORE","Temperature","Ethanol meets hot slurry or tank heated by sun (>40 C)","Skip of cooling permissive; storage in direct sun","Vapour release; PVRV lifting; flammable atmosphere near vents",
    "PVRV-102 with flame arrester",3,3,"Shade/insulate T-102; vent to safe location; see N2 permissive",3,1,"Fire")
add("N3","MORE","Pressure","T-102 over/under-pressure","Thermal expansion; blocked vent; pump-out with blocked vent","Tank damage; vapour release",
    "PVRV-102 with flame arrester",4,2,"Annual PVRV test; flame-arrester inspection",4,1,"Mechanical")
add("N3","LESS","Level","T-102 low level","Unplanned usage; leak","Pump runs dry, seal damage",
    "LSLL-203",2,2,"None",2,2,"Operability")
add("N3","OTHER","Ignition source","Non-Ex equipment, hot work or vehicles in classified area","Maintenance; forklift; mobile phone","Ignition of vapour from any release",
    "Hazardous-area classification drawing (to be made); permit-to-work",5,2,"Zone 1/2 drawing; Ex equipment register; hot-work permit with gas test",5,1,"Fire")

# ---------------------------------------------------------------- N4
add("N4","NO","Flow","No flow in sonication loop with generators on","P-103 trip; solids plug; HV-401/402 closed","Transducers overheat, local boiling of ethanol, ignition source in flammable atmosphere",
    "FT-401 low flow alarm",5,3,"SIF-05: FSL interlock trips generators UG-101 on low flow",5,1,"Fire")
add("N4","LESS","Flow","Partial blockage of flow cells","Seeds / skins accumulate; strainer fouling","Hot spots, reduced extraction, high loop pressure",
    "PT-401; PSV-401",3,3,"Strainer upstream of cells with dP alarm; periodic flush",3,2,"Operability")
add("N4","MORE","Temperature","Loop temperature rises above 55 C","Loss of cooling to E-101; TV-401 stuck; 30 kW heat input (+0.52 K/min)","Ethanol vapour evolution, pressure rise, loss of resveratrol, boiling at ~78 C within ~73 min",
    "TIC-401; TSH-402 alarm (50 C)",5,3,"SIF-05: TSHH-403 (55 C) trips generators and P-103; CW low-flow FSL-402; emergency CW tank",5,1,"Fire / Explosion")
add("N4","MORE","Pressure","Loop overpressure","Dead-head of P-103; plug in cell; blocked return","Piping or seal failure; ethanol spray",
    "PSV-401 to T-103",4,2,"PT-401 high trip of P-103; pressure-rated flow cells",4,1,"Fire")
add("N4","REVERSE","Flow","Reverse flow on pump stop","Trip with open return","Backflow, air hammer",
    "NRV-401",2,2,"None",2,2,"Operability")
add("N4","OTHER","Leak","Seal leak or spray from P-103, cells or flanges","Mechanical seal wear; cavitation vibration; gasket failure","Ethanol spray/pool fire near ignition sources",
    "GD-401; bund; mag-drive concept",5,3,"Magnetic-drive or double seal with barrier fluid; spray shields; GD-401 into ESD-1; vibration monitoring",5,2,"Fire")
add("N4","AS WELL AS","Ignition source","Transducers / generators / pump motor as ignition source in Zone 1","Non-Ex equipment installed for convenience","Ignition of vapour in headspace or leak",
    "UG-101 in safe area (concept)",5,2,"Ex-rated transducers or purged enclosures; generators outside classified zone; ATEX certification file",5,1,"Fire")
add("N4","OTHER","Headspace","T-103 headspace in flammable range (70 % EtOH at 40 C, FP ~21 C)","Normal operation; air ingress when N2 pad lost","Internal deflagration; vessel rupture; blast in building",
    "N2 pad PCV-301; PVRV-103; AT-301",5,3,"SIF-02: O2 >8 % stops loop; flame arrester on vent; design T-103 for deflagration or inert continuously",5,1,"Explosion")
add("N4","LESS","Level","T-103 low level exposes pump suction / cells run dry","Over-withdrawal; leak","Cavitation, transducer damage, ignition source",
    "LSLL-303",3,3,"LSLL-303 trips P-103 and generators",3,1,"Mechanical / Fire")

# ---------------------------------------------------------------- N5
add("N5","NO","Flow","Filter-press cloth blinded","Fines; polyphenol precipitate","Pressure rise, long cycle",
    "PT-501; PSV-501",2,4,"Pre-coat or bag filter before press; differential-pressure alarm",2,3,"Operability")
add("N5","MORE","Pressure","Filter press overpressured","Blinding with pump running; blocked outlet","Plate leakage; spray of warm 70 % ethanol",
    "PSV-501; PSHH-502 trip",4,3,"Pressure rating check; spray shields; interlock verified monthly",4,1,"Fire")
add("N5","OTHER","Leak","Decanter seal / bowl vent leaks ethanol vapour","Seal wear; negative pressure; vent open","Vapour accumulation, ignition source in decanter (rotating)",
    "N2 purge; GD-501",4,3,"Gas-tight decanter, N2-purged, Ex motor, vent to header",4,1,"Fire")
add("N5","MORE","Vibration","Decanter imbalance","Uneven feed; wear","Mechanical failure, spark, projectile",
    "VSHH-501 trip",4,2,"Vibration trip tested; foundation design",4,1,"Mechanical")
add("N5","AS WELL AS","Residue","Marc retains ~29 L ethanol","Normal operation","Vapour from marc bin; fire if ignited",
    "MB-101 vented bin",3,3,"Closed ventilated marc bin in classified area; flash-off before disposal",3,2,"Fire")
add("N5","OTHER","Static","Static on non-conductive hoses / plates","Plastic filter-press plates; hoses","Spark in ethanol vapour",
    "Earthing of metal parts",4,2,"Conductive hoses; bonding verification",4,1,"Fire")
add("N5","MORE","Level","T-104 overfill","LT-504 failure","Spill in classified area",
    "LSHH-505",3,2,"None",3,2,"Fire")

# ---------------------------------------------------------------- N6
add("N6","LESS","Pressure","Loss of vacuum / air ingress into ethanol vapour system","Gasket or seal leak; vacuum controller using air; break of sight glass","Flammable mixture inside evaporator/condenser with hot surfaces and static; internal deflagration",
    "PIC-601; RD-601",5,3,"SIF-07: N2 bleed (not air) for vacuum control; O2 analyser AT-601; leak test before each batch",5,1,"Explosion")
add("N6","NO","Flow (cooling)","Condenser E-102 cooling lost","CW failure; valve closed","Uncondensed ethanol vapour to vacuum pump and vent; release",
    "TT-603; FSL-602",4,3,"SIF-06: close hot water, trip pump on CW low flow",4,1,"Fire")
add("N6","MORE","Temperature","Heating medium too hot / boiling in tubes","Hot-water set-point error; direct steam","Resveratrol degradation, bumping, foaming",
    "Hot water loop capped at 60 C",3,3,"TSHH-602 (65 C) trips heater",3,1,"Quality")
add("N6","MORE","Level","Separator carry-over / foaming","Saponins and proteins foam","Contaminated condensate, vacuum pump flooding",
    "LT-601; antifoam",2,4,"Foam breaker, antifoam trial, high level trip",2,2,"Operability")
add("N6","LESS","Flow","Film break / dry-out in falling film","Low feed; fouling","Burn-on of polyphenols, hot spots",
    "FT-601 low flow",2,3,"Low-flow trip of heating",2,1,"Quality")
add("N6","OTHER","Leak","Flange leak on vent/vacuum break repressurisation","Aged gaskets","Ethanol vapour release to room",
    "GD-701; ventilation",4,2,"Welded construction where possible; vacuum leak test",4,1,"Fire")
add("N6","MORE","Pressure","Overpressure (blocked vapour line, condenser flooded)","Valve closed; fouling","Vessel rupture",
    "RD-601 rupture disc",4,2,"Disc discharge to safe location, tell-tale",4,1,"Mechanical")
add("N6","REVERSE","Flow","Vacuum break with wrong sequence","Operator error","Air or condensate drawn back",
    "SOP",2,3,"Automated vacuum-break sequence with N2",2,1,"Operability")

# ---------------------------------------------------------------- N7
add("N7","NO","Flow","No reflux","P-701 trip; FCV-701 closed","Column overhead high T, off-spec ethanol, vapour overloading condenser",
    "TIC-701; standby pump",3,3,"TIC-701 low-high alarms; spare pump",3,2,"Operability")
add("N7","NO","Flow (cooling)","Condenser E-104 cooling lost","CW supply failure; valve closed","Uncondensed vapour vents through PVRV-701; ethanol release outdoors",
    "FSL-702; PVRV-701",5,3,"SIF-08: close steam TV-702 on CW low flow; vent to safe location; flare/condenser on vent",5,1,"Fire")
add("N7","MORE","Temperature","Reboiler over-heating, flooding","TV-702 fails open","Flooding, entrainment, loss of separation",
    "TIC-701; TSHH-703",3,3,"TSHH-703 closes steam",3,1,"Operability")
add("N7","MORE","Pressure","Overpressure on column","Vent blocked; flooding","Column damage; release of hot ethanol vapour",
    "PVRV-701",4,2,"PVRV-701 sized for loss of cooling; inspect",4,1,"Fire")
add("N7","LESS","Pressure","Vacuum on cooling (cold column / rain)","Steam off while cold feed still entering","Column collapse",
    "PVRV-701 vacuum side",4,3,"Vacuum rating or N2 padding",4,1,"Mechanical")
add("N7","MORE","Level","Reflux drum / bottoms high level","LT failure","Liquid carryover to condenser",
    "LT-701",2,2,"None",2,2,"Operability")
add("N7","LESS","Level","Reboiler level low-low","Bottoms pump over-withdrawal","Tube overheating; tube leak",
    "LSLL-702",3,3,"LSLL-702 trips steam (SIF-08)",3,1,"Mechanical")
add("N7","OTHER","Leak","Leak of hot (78 C) ethanol from flange / pump seal","Seal wear; gasket","Pool fire / flash fire; burns",
    "GD-701; bund",5,3,"Double seal; AR-foam/water spray; GD into ESD-1; steam isolation",5,2,"Fire")
add("N7","AS WELL AS","Composition","Light-end build-up in recycled ethanol","Repeated recycling; aldehydes/esters","Off-spec solvent affecting product quality",
    "Batch test of recycle ethanol",2,3,"Test recovered ethanol each batch; bleed to waste",2,2,"Quality")

# ---------------------------------------------------------------- N8
add("N8","MORE","Pressure","Column overpressure","Fines blockage; closed valve; resin swelling","Fittings fail; ethanol spray",
    "PSV-801/802; PSHH-803",4,3,"SIF-09 trip tested; spray shields",4,1,"Fire")
add("N8","OTHER THAN","Composition","Wrong eluent strength sent (e.g. 80 % instead of 30 %)","Blend ratio FFIC failure; valve mis-sequence","Product loss; resveratrol to waste stream",
    "AT-802 density",2,3,"SIF-10: density interlock; automated sequence",2,1,"Quality")
add("N8","OTHER THAN","Destination","High-ethanol fraction routed to non-classified aqueous waste tank","Diverter valve error","Flammable atmosphere in waste tank; environmental release",
    "Colour-coded lines",4,3,"Interlocked diverter; waste tank classified; no direct sewer",4,1,"Fire / Environment")
add("N8","OTHER","Leak","Spray release of 80-95 % EtOH from flanges at 4 bar","Gasket failure","Flash fire from spray",
    "GD-801",4,3,"Flange shields; welded where possible; GD into ESD-1",4,2,"Fire")
add("N8","MORE","Flow","Over-flow compresses bed / channels","FFIC drift","Poor separation",
    "FT-802",2,3,"Flow high alarm",2,2,"Quality")
add("N8","LESS","Level","Eluent source low / pump runs dry","Supply error","Pump damage",
    "LT-801; LSLL on EB-801",2,3,"None",2,2,"Operability")
add("N8","OTHER","Chemical","Resin regeneration with acid/base","Manual handling","Chemical burns; unneutralised waste",
    "PPE; eyewash",3,3,"Neutralisation tank; closed transfer",3,1,"Health / Environment")

# ---------------------------------------------------------------- N9
add("N9","LESS","Pressure","Air ingress into TFE under vacuum","Seal leak; gasket","Flammable mixture with nearly pure ethanol vapour; rotor ignition",
    "PT-901; RD-901",5,3,"SIF-11: O2 analyser AT-901 and N2 vacuum break; leak test",5,1,"Explosion")
add("N9","MORE","Temperature","Wall too hot","Hot water set-point","Product degradation / isomerisation",
    "TT-901; hot water <=55 C",2,3,"TSHH on hot water loop",2,1,"Quality")
add("N9","NO","Flow","Feed lost, wipers run dry","Pump trip; empty tank","Friction heat, blade wear, ignition source in vapour",
    "ZSH/I-901 amps",4,3,"SIF-11 stops rotor and heating",4,1,"Fire")
add("N9","OTHER","Seal","Rotor seal failure","Wear","Loss of vacuum, leak of ethanol vapour",
    "Double seal with N2 barrier",4,3,"Barrier pressure alarm",4,2,"Fire")
add("N9","MORE","Level","Receiver overfill backs into condenser","LT failure","Contamination, vacuum pump flooding",
    "LT-901",2,2,"None",2,2,"Operability")
add("N9","OTHER","Fouling","Concentrate bakes on wall","High viscosity; low temperature","Blockage, shutdown",
    "Wiper blades",2,4,"Cleaning protocol",2,3,"Operability")
add("N9","MORE","Pressure","Vapour line blocked","Foam, solids","Pressurisation of TFE",
    "RD-901",3,2,"None",3,1,"Mechanical")

# ---------------------------------------------------------------- N10
add("N10","MORE","Temperature","Inlet air above 150 C","TIC-1003 fails; heater welded on","Product degradation; ignition of deposits/dust",
    "TSHH-1004 at 165 C",4,3,"SIF-12 independent trip; heater element temperature limit",4,1,"Fire / Quality")
add("N10","LESS","Temperature","Outlet below 70 C","Feed too high or air low","Sticky powder, deposits",
    "TIC-1003",2,4,"Feed-rate interlock to outlet T",2,2,"Quality")
add("N10","NO","Flow","Feed lost, hot air continues","Pump trip; nozzle blocked","Outlet temperature rises; scorching; ignition of deposits",
    "TSH-1007",3,3,"SIF-12 closes heater on low feed",3,1,"Fire")
add("N10","MORE","Concentration","Ethanol content in feed above limit","Incomplete TFE stripping; sample missed","Flammable vapour in dryer chamber with 150 C air; deflagration",
    "AT-1005; AT-1009 LEL",5,3,"SIF-12: feed ethanol limit <=5 % w/w verified before start; closed-loop N2 dryer before scale-up",5,1,"Explosion")
add("N10","MORE","Dust","Dust cloud in cyclone/bag filter","Normal operation","Dust explosion; filter housing rupture",
    "EV-1001/1002; earthed",5,3,"Kst/MIE tests; vent sizing NFPA 68; rotary valve isolation",5,1,"Explosion")
add("N10","NO","Flow","Atomising air failure","Compressor trip","Wet powder deposits, blockage",
    "FSL",1,3,"None",1,3,"Operability")
add("N10","MORE","Pressure","Exhaust blocked / filter blinded","Moist powder; no pulse","Dryer puff; powder release; overpressure",
    "PDT-1010; EV",3,3,"PDT-1010 trips feed",3,1,"Mechanical")
add("N10","OTHER","Fire","Smouldering in bag filter","Hot particles","Filter fire, CO",
    "AT-1011 CO",4,2,"N2/CO2 flood; isolation",4,1,"Fire")
add("N10","AS WELL AS","Moisture","Hygroscopic powder absorbs water","Pack in humid air","Clumps, microbial growth",
    "Dry room",2,3,"Desiccant, sealed bags",2,1,"Quality")
add("N10","OTHER","Exposure","Inhalation of fine extract powder","Open handling","Nuisance dust, sensitisation",
    "PPE",2,3,"Contained packing",2,1,"Health")

# ---------------------------------------------------------------- N11
add("N11","NO","Cooling water","Common-cause loss of CW","Tower/pump failure; power loss","Simultaneous loss of E-101, E-102, E-104, E-106: ultrasonic heating, vapour breakthrough",
    "Individual FSL on each cooler",5,3,"ESD-2: header FSL trips heat sources; emergency CW tank 30 min",5,1,"Fire")
add("N11","NO","Instrument air","Loss of instrument air","Compressor trip","Valves to fail positions, pumps air-operated stop",
    "Receiver; fail-safe valves",3,2,"Air receiver >=30 min",3,1,"Operability")
add("N11","NO","Nitrogen","Loss of N2 supply","Generator trip; receiver empty","Loss of inerting: mill, T-103, T-104, dryer purge",
    "Receiver; O2 analysers",4,3,"N2 receiver >=30 min; ESD-2 trips mill and dryer heater",4,1,"Explosion")
add("N11","NO","Electricity","Power failure","Grid outage","Pumps/agitators/US stop; residual heat",
    "UPS for PLC",3,3,"No auto-restart; UPS for SIS/gas detection",3,1,"Operability")
add("N11","MORE","Pressure","Steam pressure above 3 bar","PRV failure","Overpressure of jackets / reboiler",
    "PSV on each header",4,2,"PSV test schedule",4,1,"Mechanical")
add("N11","OTHER","Fire","Fire in ethanol area","Any ignition","Escalation, injuries; polar solvent defeats ordinary foam",
    "Extinguishers; manual call points",5,2,"AR-foam / water spray; fire detection; emergency plan with drills",5,1,"Fire")
add("N11","OTHER","Vent","Flame propagation through common vent header","Ignition at vent outlet","Flashback into tanks",
    "FAs at each tank",4,2,"Detonation-type flame arresters",4,1,"Fire")
add("N11","OTHER","Drains","Ethanol/water to open drain","Spill washed to drain","Vapour in sewers; COD load",
    "Closed drains",3,3,"Waste tank, no open sewer link",3,1,"Environment")
add("N11","OTHER","ESD","ESD not initiated or incomplete","Single-point failure; bypass","Escalation of release to fire",
    "ESD buttons",5,2,"Independent SIS; proof-test schedule",5,1,"Fire")

# ---------------------------------------------------------------- LOPA / SIF / equipment
LOPA = [
    # id, scenario, consequence, IE desc, IE freq, IPL1 desc, PFD1, IPL2 desc, PFD2, IPL3 desc, PFD3, P_ign, P_occ, target freq
    ("L-01","T-103 overfill during ethanol charge","Ethanol spill to bund, ignition, pool fire","Operator/FQIC fails to stop transfer",0.1,"BPCS alarm LAH-301 + operator",0.1,"Bund limits pool area",0.5,"-",1.0,0.1,0.5,1e-5),
    ("L-02","Loss of cooling on ultrasonic loop","Boiling ethanol, vapour release, ignition","CW supply failure / TV-401 stuck",0.2,"TIC/alarm TSH-402 + operator",0.1,"Operator manual shutdown",1.0,"-",1.0,0.1,0.5,1e-5),
    ("L-03","Air ingress to evaporator vacuum system","Internal deflagration of vapour","Gasket/seal leak",0.1,"PIC-601 alarm + leak test",0.1,"Rupture disc RD-601",0.1,"-",1.0,0.5,0.5,1e-5),
    ("L-04","Hammer-mill dust explosion","Primary dust explosion","Tramp metal spark / O2 high",0.1,"Magnet and stone trap",0.1,"Explosion vent",0.1,"-",1.0,0.5,1.0,1e-5),
    ("L-05","Hose rupture at ethanol unloading","Pool fire at unloading","Hose/coupling failure",0.1,"Operator present, quick stop",0.1,"Dry-break coupling",0.1,"-",1.0,0.1,0.5,1e-5),
    ("L-06","Loss of condenser cooling on column C-101","Vapour release at vent; fire","CW loss",0.2,"FSL-702 alarm + operator",0.1,"PVRV-701 to safe location",0.1,"-",1.0,0.1,0.5,1e-5),
    ("L-07","Residual ethanol in spray-dryer feed","Flammable atmosphere; deflagration","Feed ethanol exceeds limit (sampling error)",0.1,"Lab check of feed",0.1,"EV-1001 vent",0.1,"-",1.0,0.5,0.5,1e-5),
    ("L-08","Hot slurry meets 95 % ethanol","Flash boiling and vapour release","Operator skips cooldown",0.1,"SOP + TT-101 read-out",0.1,"Area ventilation (PERM-01 is the added IPL)",0.5,"-",1.0,0.1,0.5,1e-5),
]

SIFS = [
    ("SIF-01","LSHH-302 / LSHH-202 / FQIC-201 total","Close XV-201, stop P-102","T-103 overfill","L-01"),
    ("SIF-02","AT-301 O2 >8 % or LSLL-303","Stop P-103 and generators","Headspace flammable / pump dry-run","—"),
    ("SIF-03","GD-301/302 >40 % LEL","ESD-1","Ethanol release","L-05"),
    ("SIF-04","LSLL-203","Stop P-102","Dry run","—"),
    ("SIF-05","TSHH-403 55 C / FSL-402 / FSL-401","Trip generators and P-103","Loss of cooling / no flow","L-02"),
    ("SIF-06","FSL-602 / TT-603","Hot water off, VP-101 stop","Condenser loss (N6)","—"),
    ("SIF-07","AT-601 O2 >5 %","N2 purge, heating off","Vacuum system air ingress","L-03"),
    ("SIF-08","FSL-702 / TSHH-703 / LSLL-702","Close TV-702 (steam) and XV-701 (feed)","Condenser loss (N7)","L-06"),
    ("SIF-09","PSHH-803 / PT-804 high","Trip P-108, close XV","Column overpressure","—"),
    ("SIF-10","AT-802 density","Stop EB-801, divert","Wrong eluent","—"),
    ("SIF-11","ZSH/I-901 / AT-901","Stop feed, heating off","TFE rotor/air ingress","—"),
    ("SIF-12","AT-1005 / AT-1009 / TSHH-1004 / TSH-1007","XV-1002 closed, heater off","Spray-dryer ethanol/over-temperature","L-07"),
    ("SIF-13","FSL-1005","Heater off, feed off","Air flow low","—"),
    ("SIF-14","AT-1011 CO / PDT-1010","Stop feed + heater, isolate, inert","Bag-filter fire","—"),
    ("SIF-15","TSHH-103 / FSL-101","Close TV-100","Dryer overheating","—"),
    ("SIF-16","AT-301/302 O2 >8 %","Stop M-101 and valves","Mill dust explosion","L-04"),
    ("PERM-01","TSH-102 T < 45 C (permissive)","Allows XV-103 / XV-201 to open","Hot slurry meets ethanol","L-08"),
]

EQUIP = [
    ("H-101","Receiving hopper","500 kg","SS304","Atm / ambient","Combustible dust / biological","Zone 22"),
    ("D-101","Belt dryer","100 kg/h","SS304","Atm / 55 C","Hot surfaces, dust","Zone 22 inside"),
    ("M-101","Hammer mill + CY-101 + BH-101","200 kg/h","SS316 / Ex","Atm / 50 C","Combustible dust","Zone 20/21 inside"),
    ("T-101","Buffer prep tank","0.5 m3","SS316L","Atm / 40 C","Mild acid","Safe"),
    ("R-101","Enzyme reactor (jacketed)","0.5 m3","SS316L","Jacket 3.5 barg / 155 C","Steam, hot slurry","Safe"),
    ("T-102","Ethanol storage","2.0 m3","SS304 horizontal","Atm / 40 C","Flammable liquid (FP 13 C)","Zone 1 inside / Zone 2 around"),
    ("P-102","Ethanol transfer pump","6 m3/h","Air diaphragm Ex","6 barg","Flammable","Zone 1/2"),
    ("T-103","Extraction tank","2.0 m3","SS316L","Atm / 55 C","Flammable 70 % EtOH","Zone 1 inside"),
    ("P-103","Recirculation pump","12 m3/h","SS316L mag-drive","4 barg / 60 C","Flammable","Zone 1/2"),
    ("US-101A-D","Ultrasonic flow cells","4 x 50 L, 7.5 kW each","SS316L","4 barg / 60 C","Ignition source","Ex-rated"),
    ("E-101","Loop cooler","30 kW","SS316L / CW","6 barg / 60 C","Flammable","Zone 2"),
    ("DC-101","Decanter centrifuge","0.5 m3/h","SS316L N2-purged","Atm / 45 C","Flammable, rotating","Zone 1"),
    ("FP-101","Plate & frame filter press","1 m2","PP plates","4 barg","Flammable spray","Zone 2"),
    ("T-104","Clarified extract tank","1.2 m3","SS316L","Atm / 45 C","Flammable","Zone 1 inside"),
    ("FFE-101","Falling film evaporator","500 L/h","SS316L","FV / 60 C","Flammable vapour under vacuum","Zone 1 inside"),
    ("C-101","Ethanol recovery column","200 L/h","SS316L packed","0.3 barg / 110 C","Hot flammable","Zone 1 inside"),
    ("A-101A/B","Resin columns","106 L bed each","SS316L","6 barg","Flammable eluent","Zone 2"),
    ("TFE-101","Thin-film evaporator","50 L","SS316L","FV / 60 C","Flammable vapour","Zone 1 inside"),
    ("SD-101","Spray dryer","1-2 kg/h water","SS316L","-20 mbar / 160 C","Dust + residual solvent","Zone 20/22"),
    ("B-101","Steam boiler","~150 kg/h","CS","3 bar(g)","Steam","Safe"),
]
