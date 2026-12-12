<div align="center">

# HAZOP & Process-Safety Study
## Resveratrol Extraction from Grape Pomace — 100 kg/day Pilot Plant

**PFD · P&ID · HAZOP (Excel) · Risk Matrix · LOPA / SIF · Consequence Screening · Scale-up**

![License](https://img.shields.io/badge/license-MIT-blue) ![Study](https://img.shields.io/badge/study-desktop%20HAZOP%20(IEC%2061882)-1f6fb2) ![Nodes](https://img.shields.io/badge/nodes-11-2e8b57) ![Deviations](https://img.shields.io/badge/deviations-92-orange) ![Actions](https://img.shields.io/badge/recommendations-83-c0392b) ![ALOHA](https://img.shields.io/badge/ALOHA%20runs-pending-lightgrey)

*Krishna S. Malode · B.Tech Chemical Engineering, K. K. Wagh Institute of Engineering Education & Research, Nashik*

![Overall PFD](diagrams/pfd/PFD-001_overall_process_flow.png)

</div>

---

## How to read this repository

This README is a guided walk through the whole study, in the order the work was actually done. Every stage has (a) what was done, (b) why, (c) the drawing or spreadsheet evidence, and (d) the file to open.

| Stage | Question answered | Evidence |
|---|---|---|
| [0. Executive summary](#0-executive-summary) | What was found? | Headline numbers |
| [1. Scope and starting point](#1-scope-and-starting-point) | What process, what scale, what data? | Handbook, assumptions |
| [2. Process description (PFD)](#2-process-description--the-pfd-stage-by-stage) | What happens in each stage? | 1 overall PFD + 11 stage views |
| [3. Design basis and plant scale](#3-design-basis-and-taking-the-process-to-plant-scale) | How big is the plant, what inventories? | `Design_Basis` sheet |
| [4. P&ID development](#4-from-pfd-to-pid) | What valves, instruments, interlocks? | 7 P&IDs |
| [5. HAZOP methodology](#5-hazop-methodology) | How was the study run? | Workflow, nodes, scales |
| [6. The HAZOP worksheet](#6-the-hazop-worksheet--the-complete-process) | The study itself, column by column | 92 deviations, worked example |
| [7. Risk matrix and results](#7-risk-matrix-and-results) | How risky is it, before and after? | Matrices, charts |
| [8. Recommendations](#8-recommendations-and-action-register) | What must be done? | 83-item action register |
| [9. LOPA and safety instrumented functions](#9-lopa-and-safety-instrumented-functions) | How much protection is needed? | 8 LOPA cases, 16 SIFs |
| [10. Consequence study](#10-consequence-study-flammable-solvent) | How bad can an ethanol fire be? | Pool fire, flash fire, explosion |
| [11. Scale-up](#11-scale-up-from-lab-to-pilot-to-plant) | What changes at 10x and 50x? | Hazard distance vs scale |
| [12. Limitations and errata](#12-limitations-honest-scope-and-corrections-to-the-source-handbook) | What this study is *not* | Handbook inconsistencies |

---

## 0. Executive summary

**What.** A complete process-safety study of a conceptual 100 kg/day pilot plant that extracts resveratrol and other phytochemicals from grape pomace by **ultrasound + enzyme-assisted extraction (UEAE)** in 70 % v/v ethanol, with ethanol recovery, macroporous-resin purification, thin-film concentration and spray drying.

**Why.** The extraction chemistry is benign, but the *plant* handles ~850 L of ethanol per batch (flash point ≈ 13–21 C depending on strength), 30 kW of ultrasonic power, vacuum ethanol vapour, combustible dust and a spray dryer fed with residual solvent. Scale-up from lab glassware changes the hazard profile completely.

**How.** The handbook process was turned into a PFD → 7 P&IDs, divided into **11 HAZOP nodes**, studied with guide words (IEC 61882 / IS 15656), ranked on a 5×5 matrix, then taken further with **LOPA** (required risk reduction and SIF list) and a **consequence screening** of ethanol pool fire, flash fire and vessel-headspace explosion.

| Result | Value |
|---|---|
| Nodes studied | **11** |
| Credible deviations recorded | **92** |
| Recommendations (action register) | **83** |
| Initial risk (S×L) — Low / Medium / High / Very High | **5 / 53 / 20 / 14** |
| Residual risk after recommendations | **63 / 26 / 3 / 0** |
| LOPA scenarios / SIFs allocated | **8 / 16 (+1 permissive)** |
| Largest credible bunded ethanol pool fire (1.1 m³) | ≈ 6.5 MW; 5 kW/m² only ≈ 2.5 m beyond the pool edge (screening model, see §10) |

### The seven findings that matter most
1. **Loss of cooling on the ultrasonic loop is the plant-specific hazard.** 30 kW into ≈ 1.05 t of slurry heats it at **0.52 K/min**: 55 C trip in ≈ 29 min, boiling in ≈ 73 min. Needs an independent high-temperature + cooling-water-low-flow trip of the generators (SIF-05).
2. **Ultrasonic transducers, pump motors and the decanter are ignition sources inside an ethanol area** → Ex-rated equipment or generators outside the classified zone.
3. **T-103 headspace is inside the flammable range at operating temperature** (70 % ethanol flash point ≈ 21 C, operation 40 C) → continuous N₂ padding, O₂ analyser, flame arrestors (SIF-02).
4. **Hot slurry must never meet 95 % ethanol** (90 C enzyme inactivation, then ethanol addition) → hard permissive T < 45 C (PERM-01).
5. **Air ingress into vacuum evaporators** (N6, N9) → vacuum control by nitrogen bleed, never air, plus O₂ analyser (SIF-07, SIF-11).
6. **Combustible dust and residual solvent** in the mill circuit and spray dryer → N₂ inerting, explosion venting/isolation, ≤ 5 % ethanol in dryer feed, LEL monitoring (SIF-12, SIF-16).
7. **Common-cause utility loss** (cooling water, nitrogen) hits several nodes at once → ESD-2 philosophy and a 30-minute emergency cooling-water and N₂ buffer.

> **Scope in one sentence:** a *desktop, single-analyst HAZOP of a conceptual (Rev A) design* done as an engineering portfolio project — not a certified plant study. See [§12](#12-limitations-honest-scope-and-corrections-to-the-source-handbook).

---

## 1. Scope and starting point

* **Process source:** project handbook *"Extraction of Resveratrol and Phytochemicals from Grape Pomace — From Raw Material to Pilot Plant"* (Chapters 3, 4, 7): SOPs for SLE / UAE / MAE / **UEAE** / SFE, purification, QC and a 12-unit pilot-plant table.
* **Chosen route:** UEAE — enzymatic hydrolysis first, ultrasound second (Li et al., ACS Omega 2025, as cited in the handbook).
* **Method references used:** IEC 61882 HAZOP guide, a HAZOP training guide, a boiler-plant HAZOP paper (worksheet logic), and a petroleum-depot HAZOP report (worksheet layout, recommendation style).
* **What I added:** the plant-scale design decisions (sizes, utilities), nodes, drawings, all HAZOP content, risk ranking, LOPA/SIF list and consequence screening.

Where the handbook was internally inconsistent I corrected it and said so (list in [§12](#12-limitations-honest-scope-and-corrections-to-the-source-handbook)).

---

## 2. Process description — the PFD, stage by stage

The process runs as one batch per day (100 kg wet pomace). The overall PFD above shows the 11 HAZOP nodes as dashed zones and a 20-stream table. Below, each node is shown as a crop of the same PFD, with what happens and what makes it hazardous.

### Node N1 — Pomace receipt, drying and milling

![N1](docs/images/stages/PFD_N1.png)

100 kg wet pomace (60 % moisture) → belt dryer at 55 C (never > 70 C: trans-resveratrol isomerises) → 43.5 kg dry → hammer mill under N₂ → 43.0 kg ground powder (0.5–1 mm). **Hazards:** combustible dust, dryer overheating/self-heating, tramp metal sparks in the mill. Drawing:

[P&ID-06](diagrams/pid/PID-06_pomace_drying_milling.png).

### Node N2 — Buffer preparation and enzymatic hydrolysis

![N2](docs/images/stages/PFD_N2.png)

301 L citrate-phosphate buffer (pH 4.8) + powder + pectinase/cellulase/hemicellulase (1 % w/w): 3 h at 48 C, 10 min at 90 C to deactivate the enzymes, cool to 40 C. **Hazards:** steam jacket, enzyme dust (respiratory sensitiser), and the **temperature permissive** that stops hot slurry from reaching ethanol. Drawing: [P&ID-

01](diagrams/pid/PID-01_buffer_enzyme_ethanol_storage.png).

### Node N3 — Ethanol storage and transfer

![N3](docs/images/stages/PFD_N3.png)

2.0 m³ storage of 95 % ethanol; 844 L per batch metered into the 2.0 m³ extraction tank T-103 (N₂-padded) to reach 70 % v/v. **Hazards:** overfill, hose/flange leak, static, ignition sources, wrong solvent delivered.

### Node N4 — Ultrasonic recirculation loop

![N4](docs/images/stages/PFD_N4.png)

12 m³/h through four 50 L flow cells (40 kHz, 30 kW), ≈ 143 min total for 25 min effective exposure per litre, held at 40 C by loop cooler E-101. **Hazards:** heat input, ignition sources in a flammable zone, no-flow with generators on, flammable headspace.

### Node N5 — Solid–liquid separation

![N5](docs/images/stages/PFD_N5.png)

N₂-purged decanter (marc ≈ 77 kg wet, holds ≈ 29 L ethanol) → surge tank → filter press → 1.2 m³ clarified-extract tank. **Hazards:** aerosol/leaks of warm 70 % ethanol, rotating equipment, ethanol-wet marc.

### Node N6 — Vacuum evaporation

![N6](docs/images/stages/PFD_N6.png)
Falling-film evaporator at 80–100 mbar(a), 45 C (hot-water heating ≤ 60 C), 15× concentration (1,104 L → 74 L). **Hazards:** air ingress into ethanol vapour, loss of condenser cooling, foaming.

### Node N7 — Ethanol recovery column

![N7](docs/images/stages/PFD_N7.png)

Atmospheric packed column returns 95 % ethanol (≈ 1,600 L of pure ethanol/day handled, including resin eluents). **Hazards:** hot (78 C) flammable liquid, condenser cooling loss, flooding.

### Node N8 — Resin adsorption and elution

![N8](docs/images/stages/PFD_N8.png)

AB-8 macroporous resin (2 × 106 L beds): load, wash, step-elute at 30/60/80/95 % ethanol; fraction F3 (80 %) carries the stilbenes. **Hazards:** pressurised flammable eluent, wrong eluent strength, fraction mis-routing.

### Node N9 — Thin-film evaporator

![N9](docs/images/stages/PFD_N9.png)

F3 (318 L) → ≈ 6 L at 40 C, 50 mbar(a). **Hazards:** air ingress (near-pure ethanol vapour), rotor as ignition source, dry-running wipers.

### Node N10 — Spray drying and packing

![N10](docs/images/stages/PFD_N10.png)

≈ 6 L concentrate → 0.2–0.4 kg powder (inlet 150 C / outlet 75 C). **Hazards:** residual ethanol in the feed, dust explosion in cyclone/bag filter, bag-filter fire.

### Node N11 — Utilities and emergency shutdown

![N11](docs/images/stages/PFD_N11.png)

Steam, cooling water, nitrogen, instrument air, vent header, closed drains, ESD. **Hazards:** common-cause failure of cooling water or nitrogen, fire protection for a polar solvent (alcohol-resistant foam).

**Open the full-size drawings:

** [`diagrams/pfd/`](diagrams/pfd) · printable set: [`diagrams/Resveratrol_PFD_PID_Set_Blueprint.pdf`](diagrams/Resveratrol_PFD_PID_Set_Blueprint.pdf)

---

## 3. Design basis and taking the process to plant scale

A HAZOP needs numbers: inventories, temperatures, flows. They live on the `Design_Basis` sheet as **live formulas** (blue cells are inputs you can change).

![Design basis sheet](docs/images/excel/excel_02_Design_Basis.png)

Key outputs:

| Quantity | Value | Why it matters |
|---|---|---|
| Dry pomace to reactor | 43.0 kg/day | Basis of every other number |
| 95 % ethanol per batch | **844 L** (≈ 801 L pure) | Flammable inventory |
| Extraction liquid | 1,145 L | Sizes T-103 (2.0 m³) |
| Ultrasonic power | **30 kW** (200 L of flow-cell liquid × 150 W/L) | Heat-up rate → loss-of-cooling hazard |
| Heat-up without cooling | **0.52 K/min** | 55 C trip in ~29 min |
| Clarified extract → concentrate | 1,104 L → 74 L | Evaporator / column duties |
| Ethanol through recovery column | ≈ 1,616 L pure/day | ~8 h at 200 L/h |
| Fresh ethanol make-up | ≈ 42 L/day | 95 % recycle |

Taking the 100 kg/day pilot to plant scale changes the *inventory* more than the chemistry — see [§11](#11-scale-up-from-lab-to-pilot-to-plant). Full assumption list (A-01 … A-14): [`docs/02_design_basis_and_assumptions.md`](docs/02_design_basis_and_assumptions.md).

![Equipment list](docs/images/excel/excel_10_Equipment.png)

---

## 4. From PFD to P&ID

The P&IDs add what a PFD leaves out: isolation and control valves with **fail-safe positions**, instruments (field / panel / safety-instrumented), relief devices, N₂ and vent lines, gas detectors and the interlocks that protect each hazard. Each sheet carries a cause-and-effect box.

Line colours: process (white), ethanol/flammable (orange), steam (red dashed), cooling water (blue), nitrogen (green dash-dot), vent (grey dashed), solids (yellow). **Red-boxed bubbles = safety instrumented functions.**

| Sheet | Nodes | Drawing |
|---|---|---|
| P&ID-06 | N1 pomace drying and milling |

[PNG](diagrams/pid/PID-06_pomace_drying_milling.png) ·



[SVG](diagrams/pid/PID-06_pomace_drying_milling.svg) |

| P&ID-01 | N2 enzyme reactor · N3 ethanol storage/transfer | 

[PNG](diagrams/pid/PID-01_buffer_enzyme_ethanol_storage.png) ·

[SVG](diagrams/pid/PID-01_buffer_enzyme_ethanol_storage.svg) |

| P&ID-02 | N4 ultrasonic loop · N5 separation |

[PNG](diagrams/pid/PID-02_ultrasonic_loop_separation.png) · [SVG](diagrams/pid/PID-02_ultrasonic_loop_separation.svg) |

| P&ID-03 | N6 evaporation · N7 ethanol recovery | 

[PNG](diagrams/pid/PID-03_evaporation_ethanol_recovery.png) ·

[SVG](diagrams/pid/PID-03_evaporation_ethanol_recovery.svg) |

| P&ID-04 | N8 resin purification · N9 thin-film |

[PNG](diagrams/pid/PID-04_resin_purification_TFE.png) · 

[SVG](diagrams/pid/PID-04_resin_purification_TFE.svg) |
| P&ID-05 | N10 spray dryer | 

[PNG](diagrams/pid/PID-05_spray_dryer.png) ·

[SVG](diagrams/pid/PID-05_spray_dryer.svg) |
| P&ID-07 | N11 utilities and ESD | 

[PNG](diagrams/pid/PID-07_utilities_ESD.png) ·

[SVG](diagrams/pid/PID-07_utilities_ESD.svg) |

### P&ID-02 — the ultrasonic loop (the most safety-critical sheet)

![P&ID-02](diagrams/pid/PID-02_ultrasonic_loop_separation.png)

### P&ID-03 — vacuum evaporation and ethanol recovery

![P&ID-03](diagrams/pid/PID-03_evaporation_ethanol_recovery.png)

### P&ID-01 — enzyme reactor and ethanol storage

![P&ID-01](diagrams/pid/PID-01_buffer_enzyme_ethanol_storage.png)

### P&ID-04 — resin purification and thin-film evaporator

![P&ID-04](diagrams/pid/PID-04_resin_purification_TFE.png)

### P&ID-05 — spray dryer and powder handling

![P&ID-05](diagrams/pid/PID-05_spray_dryer.png)

### P&ID-06 — pomace drying, milling

![P&ID-06](diagrams/pid/PID-06_pomace_drying_milling.png)

### P&ID-07 — utilities and emergency shutdown

![P&ID-07](diagrams/pid/PID-07_utilities_ESD.png)

*Drawings are conceptual (Rev A, "for HAZOP"), not for construction.*

---

## 5. HAZOP methodology

![Workflow](figures/hazop_workflow.png)

1. **Define scope and design basis** (stage 3).
2. **Divide into nodes** — a node is a section with a clear design intent (11 nodes, listed below).
3. **Apply guide words** (NO, MORE, LESS, REVERSE, AS WELL AS, OTHER THAN) to parameters (flow, temperature, pressure, level, composition, plus special ones for this plant: dust, ignition source, headspace, leak, static, utilities).
4. **Record causes, consequences and existing (design) safeguards.**
5. **Rank risk** = Severity × Likelihood.
6. **Recommend actions**, re-rank the **residual risk**.
7. **Go deeper** on the worst cases: LOPA and consequence screening.
8. **Track actions** in a register.

![Nodes sheet](docs/images/excel/excel_03_Nodes.png)

**Scales used** (also on the workbook's `README` sheet):

| Score | Severity | Likelihood (per year, with safeguards) |
|---|---|---|
| 1 | Negligible | < 1e-4 |
| 2 | Minor: first aid, small contained release | 1e-4 – 1e-3 |
| 3 | Moderate: lost-time injury, contained fire/spill, batch loss | 1e-3 – 1e-2 |
| 4 | Major: serious injury/fatality possible on site, building damage | 1e-2 – 1e-1 |
| 5 | Catastrophic: multiple fatalities / off-site | > 1e-1 |

Risk class: **Low** 1–4 · **Medium** 5–9 · **High** 10–14 · **Very High** 15–25. Deeper explanation: [`docs/03_hazop_methodology.md`](docs/03_hazop_methodology.md).

---

## 6. The HAZOP worksheet — the complete process

The workbook [`hazop/Resveratrol_Pilot_Plant_HAZOP_Workbook.xlsx`](hazop/Resveratrol_Pilot_Plant_HAZOP_Workbook.xlsx) has 11 sheets and ≈ 1,150 live formulas (risk, class, counts, priorities, SIL class are all calculated, not typed).

![Workbook README sheet](docs/images/excel/excel_01_README.png)

### 6.1 How to read one row
| Column | Meaning |
|---|---|
| **ID** | `H-<node>.<n>`, e.g. H-4.3 |
| **Guide word / parameter / deviation** | e.g. MORE · Temperature · "Loop temperature rises above 55 C" |
| **Possible causes** | Credible reasons it could happen |
| **Consequences** | What follows if nothing stops it |
| **Existing / design safeguards** | Protection already in the design |
| **S, L → Risk, class** | Initial risk (formulas); inputs validated 1–5 |
| **Recommendation, Action ID** | What to add; links to the Action_Register |
| **S res., L res. → Residual** | Risk after the recommendation |
| **Hazard category** | Fire, Explosion, Health, Quality, Mechanical, Operability … |

### 6.2 Worked example — H-4.3, loss of cooling on the ultrasonic loop
*Deviation:* MORE / Temperature — loop temperature above 55 C.
*Cause:* cooling water to E-101 lost, or control valve TV-401 stuck, while the 30 kW generators keep running.
*Why it matters (calculation, `Design_Basis` sheet):* 30 kW ÷ (≈ 1,050 kg × 3.3 kJ/kg·K) = **0.52 K/min** → 55 C after ≈ 29 min, boiling (~78 C) after ≈ 73 min.

![Heat-up](figures/ultrasonic_loop_heat_up.png)

*Consequence:* ethanol vapour evolution, pressure rise, loss of product, release into a classified area.
*Existing safeguards:* TIC-401, TSH-402 alarm (50 C).
*Risk:* S5 × L3 = 15 → **Very High**.
*Recommendation:* independent TSHH-403 (55 C) and cooling-water low-flow FSL-402 that trip the generators and the pump (**SIF-05**, drawn on P&ID-02), plus a 30-minute emergency cooling-water tank.
*Residual:* S5 × L1 = 5 → Medium. LOPA ([§9](#9-lopa-and-safety-instrumented-functions)) sizes the required risk reduction for this scenario.

### 6.3 The worksheet, node by node
All 92 deviations, rendered from the workbook (open the `.xlsx` to filter, sort, and see the formulas).

**N1 and N2 — pomace handling; enzymatic hydrolysis**
![HAZOP N1 N2](docs/images/excel/excel_04a_Worksheet_N1_N2.png)

**N3 and N4 — ethanol storage/transfer; ultrasonic loop**
![HAZOP N3 N4](docs/images/excel/excel_04b_Worksheet_N3_N4.png)

**N5 and N6 — separation; vacuum evaporation**
![HAZOP N5 N6](docs/images/excel/excel_04c_Worksheet_N5_N6.png)

**N7 and N8 — ethanol recovery; resin purification**
![HAZOP N7 N8](docs/images/excel/excel_04d_Worksheet_N7_N8.png)

**N9, N10 and N11 — thin-film; spray dryer; utilities and ESD**
![HAZOP N9 N10 N11](docs/images/excel/excel_04e_Worksheet_N9_N10_N11.png)

A flat copy is in [`hazop/hazop_worksheet.csv`](hazop/hazop_worksheet.csv).

---

## 7. Risk matrix and results

![Risk matrices](figure/risk_matrix_before_after.png)

The same matrices as live `COUNTIFS` on the workbook's `Risk_Matrix` sheet:

![Risk_Matrix sheet](docs/images/excel/excel_05_Risk_Matrix.png)

**Reading it.** Initially 14 scenarios are Very High — all of the form *severity 4–5 (fire, explosion) with likelihood 3*. After the recommendations nothing remains Very High; three **High** residuals remain, all ethanol leaks (H-3.5 hose/flange at unloading, H-4.6 pump seal, H-7.8 hot-ethanol leak at the column) where detection and deluge reduce — but do not remove — the risk. The honest next step for those is inherently-safer design: welded construction, less inventory, pumps outside the bund.

![By node](figure/risk_by_node.png)
![Summary sheet](docs/images/excel/excel_06_Summary.png)

![Hazard categories](figure/hazard_categories.png)

![Top risks](figure/top_risks.png)

---

## 8. Recommendations and action register

83 recommendations are listed in the `Action_Register` sheet with **priority calculated from the risk**: P1 (risk ≥ 15) before detailed design, P2 (10–14) before commissioning, P3 (< 10) in operating procedures. Owner (role), status drop-down (Open / In progress / Closed / Rejected) and target date are inputs.

![Action register](docs/images/excel/excel_07_Action_Register.png)

---

## 9. LOPA and safety instrumented functions

For the 8 worst scenarios the question changes from *"is it risky?"* to *"how much more protection is needed?"*:

mitigated frequency = initiating event × Π(IPL PFDs) × P(ignition) × P(occupancy); required risk reduction = mitigated ÷ target (1e-5 /yr).

![LOPA sheet](docs/images/excel/excel_08_LOPA.png)

![LOPA chart](figures/lopa_gap.png)

Six scenarios need SIL-1-class protection (L-01, L-02, L-03, L-04, L-07, L-08); L-02 (loss of ultrasonic-loop cooling) sits exactly on the SIL-1 upper bound, so SIL-2-type design discipline is advisable for SIF-05. The resulting functions:

![SIF list](docs/images/excel/excel_09_SIF_List.png)

> LOPA initiating-event frequencies and IPL PFDs are generic screening values, to be replaced with site data in a real study.

---

## 10. Consequence study (flammable solvent)

Six ethanol release scenarios plus a vessel-headspace deflagration were screened with an independent Python model (pool fire: Babrauskas burning rate + solid-flame view factor; flash fire: Mackay–Matsugu evaporation + Gaussian dispersion; explosion: TNT-equivalent/Sadovsky).

![Thermal distances](figure/thermal_hazard_distances.png)
![Radiation vs distance](figure/pool_fire_radiation_vs_distance.png)

| Scenario | Pool fire | 5 kW/m² from pool edge |
|---|---|---|
| SC-02 T-103 catastrophic failure (1.145 m³, 25 m² bund) | 6.5 MW, flame ≈ 3.7 m | ≈ 2.5 m (2 kW/m²: 5.2 m) |
| SC-01 T-102 25 mm bottom-nozzle leak, 10 min (18 m² pool) | 6.8 MW, flame ≈ 4.1 m | ≈ 2.8 m (2 kW/m²: 5.7 m) |
| SC-05 hot ethanol at the column (400 L at 78 C, 10 m² pool) | 3.8 MW, flame ≈ 3.4 m | ≈ 2.1 m (2 kW/m²: 4.3 m); the only case where the 10 % LFL vapour cloud (≈ 11 m) extends beyond the pool |

**Conclusion:** thermal effects are bund-scale (and stay within ≈ 9 m even if the radiative fraction is doubled — sensitivity table in [`docs/05_consequence_study.md`](docs/05_consequence_study.md)). The risk to people is therefore *inside and around the bund*, and escalation to nearby equipment — which is why siting, ignition-source control, N₂ inerting and early detection dominate the recommendations.

![Flash fire](figure/flash_fire_footprints.png)
![Plot plan](figure/plot_plan_hazard_zones.png)

![Consequence sheet](docs/images/excel/excel_11_Consequence.png)

### ⚠ ALOHA status
**ALOHA (EPA/NOAA) has not been run for this repository.** The numbers above come from the Python screening model, which is a cross-check, not ALOHA output. Ready-to-run ALOHA inputs for all scenarios are in [`consequence/aloha_input_sheet.md`](consequence/aloha_input_sheet.md); results go into the empty `ALOHA_results` column. Until that is done, this repository claims *consequence screening*, not an ALOHA study.

---

## 11. Scale-up: from lab to pilot to plant

![Scale-up](figure/scale_up_hazard_distance.png)
| | Lab (0.5 kg) | Pilot (this study) | 1 t/day | 5 t/day |
|---|---|---|---|---|
| 95 % ethanol per batch | ≈ 4 L | 844 L | ≈ 8,400 L | ≈ 42,000 L |
| 5 kW/m² pool-fire distance (from edge) | ≈ 0 m | 2.5 m | 5.1 m | 8.9 m |

Lessons: (1) **inventory, not chemistry, sets the hazard class** — at 5 t/day the ethanol inventory (≈ 42 m³) brings storage licensing, tank-farm spacing and fixed foam systems; (2) **ultrasound does not scale linearly** — 30 kW at pilot would be ~300 kW at 1 t/day; a different extraction concept is advisable; (3) **dust and residual-solvent drying** are the hazards that do *not* shrink at lab scale. Details: [`docs/06_scale_up.md`](docs/06_scale_up.md).

---

## 12. Limitations, honest scope and corrections to the source handbook

* **Single-analyst desktop study of a conceptual design.** Safeguards are *design-intent* safeguards. A real HAZOP needs a facilitated multidisciplinary team (process, operations, maintenance, instrumentation, EHS) and vendor data.
* **Likelihoods and LOPA values are screening judgements**, not site data.
* **ALOHA not yet run** (see §10).
* **Dust-explosion parameters** (Kst, MIE, MEC) are assumed; they must be measured on the actual powders.
* **Regulatory items** (Indian Factories Act / MSIHC rules, state excise rules for ethanol, hazardous-area classification to IS/IEC 60079-10) were not assessed.

**Handbook inconsistencies found and how they were handled** (full table in [`docs/07_limitations_and_handbook_discrepancies.md`](docs/07_limitations_and_handbook_discrepancies.md)):

| Handbook | Problem | Used here |
|---|---|---|
| Ultrasonic reactor 2 kW vs 150 W/L requirement | 2 kW only treats ≈ 13 L | 30 kW on 200 L of cells |
| Reaching "70 % ethanol" from 350 mL buffer / 50 g | Needs ≈ 2.8 L of 95 % ethanol per L buffer | 844 L per batch (worst case) |
| Resin columns 1 m × 3 m | ≈ 20× oversized | 0.30 m × 1.5 m (106 L) |
| Column at "60 C, atmospheric" | Ethanol–water boils ≈ 78 C | 78 C top / 99 C bottoms |
| Spray dryer 10–15 kg/h for 0.2–0.4 kg/day | Oversized > 10× | 1–2 kg/h evaporation |
| 10–40 g resveratrol/day vs 4.9–15 µg/g yields | ≈ 50–100× inconsistent | Not used in the safety study |

---

## Repository map

```
diagrams/      PFD + 7 P&IDs (SVG/PNG, blueprint style) and the combined PDF
hazop/         HAZOP workbook (.xlsx, live formulas) + CSV export
consequence/   screening model, results CSVs, ALOHA input sheet
figures/       risk, LOPA, consequence, scale-up and plot-plan figures
docs/          numbered technical write-ups (01-07) + images used by this README
scripts/       Python that regenerates drawings, figures and the workbook
```

### Reproduce
```bash
pip install -r requirements.txt
bash scripts/build_all.sh           # drawings, consequence model, figures, workbook
python3 scripts/make_images.py      # per-stage crops + combined PDF
python3 scripts/make_excel_images.py  # needs LibreOffice + poppler (README sheet images)
```

### Skills demonstrated
HAZOP facilitation logic (nodes, guide words, safeguards), PFD/P&ID development, LOPA/SIF allocation, flammable-solvent consequence modelling, hazardous-area and dust-explosion awareness, scale-up reasoning, Excel (live formulas, validation, conditional formatting, charts), Python (numpy, scipy, matplotlib, openpyxl).

### Author, licence, citation
Krishna S. Malode — B.Tech Chemical Engineering (2023–2027), K. K. Wagh Institute of Engineering Education & Research, Nashik. Licence: MIT (see `LICENSE`; the study must not be used for design or safety decisions without independent professional review). Citation metadata: `CITATION.cff`.

### References
IEC 61882 *HAZOP studies — application guide* · IS 15656 *Hazard identification and risk analysis — code of practice* · CCPS *Layer of Protection Analysis* · NFPA 30, 68, 69, 652 · IS/IEC 60079-10-1/-2 · Madu et al., IJLTEMAS 2023 (boiler HAZOP) · RiskChem Engineering, BPCL Piyala HAZOP report (2018) · Li et al., ACS Omega 2025 (UEAE) · project handbook (this study's process basis).
