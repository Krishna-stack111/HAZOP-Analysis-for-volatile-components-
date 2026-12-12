# 5. Consequence study (screening) and ALOHA plan

> **Status:** the numbers below come from `consequence/consequence_model.py`, an independent Python screening model. **They are not ALOHA output.**
> Run the same scenarios in ALOHA using `consequence/aloha_input_sheet.md`, then paste results into the `ALOHA_results` column of `consequence/consequence_results.csv`
> (and the `Consequence` sheet) and compare - differences of ±30-50 % between the two methods are normal; larger gaps need explanation.

## Scenarios
SC-01 T-102 25 mm bottom-nozzle leak (10 min) · SC-02 T-103 catastrophic failure (1,145 L of 70 % ethanol) · SC-03 unloading-hose rupture ·
SC-04 P-103 6 mm seal/flange leak · SC-05 hot ethanol release at the recovery column · SC-06 resin-eluent line leak · SC-07 T-103 headspace deflagration.
Weather: 30 C, wind 3 m/s, Pasquill D. Thresholds follow ALOHA defaults (thermal 10 / 5 / 2 kW/m², flash fire 60 % and 10 % LFL, overpressure 8 / 3.5 / 1 psi).

## Results (distances to thermal thresholds measured from the pool edge)
| ID | Scenario | Pool area m² | Heat release MW | Flame height m | 10 kW/m² | 5 kW/m² | 2 kW/m² | Flash fire 10 % LFL |
|---|---|---|---|---|---|---|---|---|
| SC-01 | T-102 bottom-nozzle leak (25 mm, 10 min) | 18 | 6.78 | 4.1 | 1.2 m | 2.8 m | 5.7 m | 0.0 m |
| SC-02 | T-103 catastrophic failure (1.145 m3) | 25 | 6.52 | 3.7 | 0.9 m | 2.5 m | 5.2 m | 0.0 m |
| SC-03 | Unloading hose rupture (P-102 6 m3/h, 120 s) | 18 | 6.78 | 4.1 | 1.2 m | 2.8 m | 5.7 m | 0.0 m |
| SC-04 | P-103 seal/flange leak (6 mm, 4 bar, 5 min) | 25 | 6.52 | 3.7 | 0.9 m | 2.5 m | 5.2 m | 0.0 m |
| SC-05 | C-101 reboiler/receiver release (400 L hot EtOH) | 10 | 3.77 | 3.4 | 0.8 m | 2.1 m | 4.3 m | 11.1 m |
| SC-06 | Resin eluent line leak (8 mm, 5 bar, 5 min) | 12 | 3.67 | 3.2 | 0.7 m | 2.0 m | 4.1 m | 0.0 m |

Headspace deflagration (SC-07): 0.095 kg ethanol vapour, 2.55 MJ, ≈0.109 kg TNT-equivalent (20 % yield assumption) →
overpressure 55 kPa at 2.1 m, 20.7 kPa at 3.8 m, 6.9 kPa at 8.4 m.

![thermal](../figures/thermal_hazard_distances.png)
![radiation](../figures/pool_fire_radiation_vs_distance.png)
![flash](../figures/flash_fire_footprints.png)
![plot plan](../figures/plot_plan_hazard_zones.png)

## What the screening shows
* A bunded pilot-scale ethanol pool fire is **locally severe but short-ranged**: ~6.5 MW, 5 kW/m² only ~2.5 m beyond the pool edge. The main life-safety risk is therefore **people working in or next to the bund, and escalation to adjacent equipment**, not off-site effects.
* Evaporation of ethanol at 30-45 C is small, so a flash fire from an ambient pool stays inside the bund area; the hot (78 C) release at the recovery column is the only case with a vapour cloud reaching beyond the pool (10 % LFL at ~11 m).
* The T-103 headspace deflagration is small in blast terms but would rupture an atmospheric tank — this is why N2 inerting (SIF-02) and the O2 analyser are critical.
* Because the radiated distances are short, **siting and bund design** (distance to control room, bund size, drainage to a remote sump) give the cheapest risk reduction; see `figures/plot_plan_hazard_zones.png`.

## Sensitivity of the pool-fire result (why the conclusion is not an artefact of one assumption)
The radiative fraction of an ethanol pool fire is uncertain (literature range ≈0.15-0.4). Re-running SC-01/SC-02 with larger values:

| Radiative fraction χr | SC-02: 5 kW/m² from pool edge | SC-02: 2 kW/m² | SC-01: 5 kW/m² | SC-01: 2 kW/m² |
|---|---|---|---|---|
| 0.20 (base case) | 2.5 m | 5.2 m | 2.8 m | 5.7 m |
| 0.30 | 3.5 m | 6.7 m | 4.0 m | 7.4 m |
| 0.40 | 4.4 m | 8.0 m | 4.9 m | 8.8 m |

Even at twice the base value the thermal hazard stays within ~9 m of the pool edge, so the *qualitative* conclusion (local, bund-scale effects; siting and ignition control dominate) is robust. Other simplifications: no wind tilt of the flame (increases downwind radiation), solid-flame cylinder, receiver at 1.5 m height, atmospheric transmissivity = 1. ALOHA results should be used as the reference once available.
