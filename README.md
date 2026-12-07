# HAZOP & Process-Safety Study — Resveratrol Extraction from Grape Pomace (100 kg/day Pilot Plant)

**Process & Safety project · Krishna S. Malode · B.Tech Chemical Engineering, KKWIEER Nashik**

> Desktop HAZOP (Excel), PFD + 7 P&IDs, LOPA/SIF list and flammable-solvent consequence study of a UEAE (ultrasound + enzyme-assisted extraction) resveratrol pilot plant,
> taking the lab process of my handbook to a 100 kg/day plant. Status: HAZOP, drawings, LOPA ✔ · Python consequence screening ✔ · **ALOHA runs: pending (inputs ready in `consequence/aloha_input_sheet.md`)**.

![PFD](diagrams/pfd/PFD-001_overall_process_flow.png)

## What is in this repository
| Folder | Contents |
|---|---|
| `diagrams/pfd` | Overall PFD with 11 HAZOP node boundaries and a 20-stream table (SVG + PNG) |
| `diagrams/pid` | P&ID-01 … 07: enzyme reactor & ethanol storage · ultrasonic loop & separation · evaporation & ethanol recovery · resin & thin-film · spray dryer · pomace drying/milling · utilities & ESD |
| `hazop/` | `Resveratrol_Pilot_Plant_HAZOP_Workbook.xlsx` (10 sheets, ~1,150 live formulas) + CSV export |
| `consequence/` | Screening model (pool fire, flash fire, headspace explosion), results CSVs, **ALOHA input sheet** |
| `figures/` | 14 figures: risk matrices, risk by node, LOPA, hazard distances, plot plan, scale-up, heat-up curve |
| `docs/` | Process description, design basis & assumptions, methodology, findings, consequence study, scale-up, limitations |
| `scripts/` | Everything is reproducible: `bash scripts/build_all.sh` |

## Headline results
* **92 credible deviations** over **11 nodes** → **83 recommendations**.
* Risk (S×L): initial **5 Low / 53 Medium / 20 High / 14 Very High** → residual **63 / 26 / 3 / 0**.

![matrix](figures/risk_matrix_before_after.png)

* **Loss of cooling on the ultrasonic loop** is the most plant-specific hazard: 30 kW into ~1.05 t of slurry = **0.52 K/min** → 55 °C trip in ~29 min, boiling in ~73 min (`figures/ultrasonic_loop_heat_up.png`).
* Ethanol pool fire of the largest vessel (1.1 m³, bunded, 25 m²): ~6.5 MW, 5 kW/m² only ~2.5 m from the pool edge (screening model) → risk is local to the bund area; **siting, N2 inerting, Ex equipment and ignition-source control** dominate risk reduction.
* **LOPA:** 8 scenarios, 16 safety instrumented functions; six need SIL-1-class risk reduction.
* Scale-up (10× → 5 kW/m² at ~5 m, 50× → ~9 m from pool edge) and why ultrasound stops being viable at plant scale: `docs/06_scale_up.md`.

![by node](figures/risk_by_node.png)

##  point of reference for  HAZOP for this project
IEC 61882 / IS 15656 guide-word method; worksheet columns follow the Egbin and BPCL-Piyala reports (node, guide word, parameter, deviation, cause, consequence, safeguard, recommendation) with added risk ranking, residual risk, action ID and hazard category.
See `docs/03_hazop_methodology.md`. Workbook sheets: `README · Design_Basis · Nodes · HAZOP_Worksheet · Risk_Matrix · Summary · Action_Register · LOPA · SIF_List · Equipment · Consequence`.

## Honest scope (please read)
* This is a **single-analyst desktop study of a conceptual (Rev A) design**, done as an academic/portfolio project; it is not a certified plant HAZOP. A real study needs a facilitated multidisciplinary team.
* The handbook contained internal inconsistencies (ultrasound power, resin column size, column temperature, dryer size, yield). I corrected them with stated assumptions A-01…A-14 — see `docs/02_design_basis_and_assumptions.md` and `docs/07_limitations_and_handbook_discrepancies.md`.
* LOPA frequencies are generic screening values. ALOHA results are **not** included yet; the Python screening model is a cross-check, not a substitute.

## run 
```bash
pip install -r requirements.txt
bash scripts/build_all.sh        # drawings, consequence model, figures, workbook
```

## Skills utilized in this study  
HAZOP (guide-word, node selection, safeguards), P&ID/PFD development, LOPA/SIL allocation, consequence modelling (pool/flash fire, explosion), hazardous-area classification concepts, scale-up reasoning, Excel (live formulas, conditional formatting, charts), Python (numpy, scipy, matplotlib, openpyxl).

## References
Handbook "Extraction of Resveratrol and Phytochemicals from Grape Pomace" (this project) · IEC 61882 · IS 15656 · CCPS LOPA guidance · NFPA 30/68/69/652 · Madu et al., IJLTEMAS 2023 (boiler HAZOP) · BPCL Piyala HAZOP, RiskChem 2018 (worksheet layout) · Li et al., ACS Omega 2025 (UEAE).
