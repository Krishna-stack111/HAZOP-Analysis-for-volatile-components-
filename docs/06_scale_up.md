# 6. Lab → pilot → plant scale-up: what changes for safety

| Item | Lab (0.5 kg pomace) | Pilot (this study) | 1 t/day (10x) | 5 t/day (50x) |
|---|---|---|---|---|
| Ethanol 95 % per batch | ~4 L | 844 L | 8,437 L | 42,183 L |
| Extraction liquid | ~6 L | 1,145 L | 11,450 L | 57,250 L |
| Ultrasonic power (150 W/L on 17 % of batch) | bath/probe | 30 kW | 300 kW → ultrasound becomes impractical; use hydrodynamic cavitation or enzyme + stirred extraction | – |
| Heat-up without cooling | n/a | 0.52 K/min | needs process cooling design | – |
| Pool-fire 5 kW/m² (from edge) | 0 m | 2.5 m | 5.1 m | 8.9 m |
| Pool-fire 2 kW/m² | 0.4 m | 5.2 m | 10.7 m | 18.8 m |

| Scale | Spilled volume L | Bund m² | Pool Ø m | Heat release MW | 5 kW/m² (from edge) | 2 kW/m² |
|---|---|---|---|---|---|---|
| Lab bench (0.5 L) | 0.5 | 0.1 | 0.36 | 0.03 | 0.0 m | 0.0 m |
| Pilot (this plant) | 1145 | 25 | 5.64 | 6.52 | 2.5 m | 5.2 m |
| 10x (1 t/day) | 11450 | 120 | 12.36 | 31.28 | 5.1 m | 10.7 m |
| 50x (5 t/day) | 57250 | 400 | 22.57 | 104.27 | 8.9 m | 18.8 m |

![scale](../figures/scale_up_hazard_distance.png)

Key lessons to carry to scale-up
1. **Inventory, not chemistry, changes the hazard class**: at 50x the ethanol inventory is ~42 m3 — storage licensing, tank-farm spacing and fixed foam systems become mandatory (check local Petroleum Rules / NFPA 30 / OISD requirements).
2. **Ultrasound does not scale linearly**: the 30 kW loop already needs trip logic and ~40 L/min of cooling water; at plant scale, replace with a safer extraction concept before building.
3. **Dust and residual-solvent drying** (nodes N1, N10) is the hazard that does *not* shrink at lab scale — test powders early.
4. Move from a desktop HAZOP to a facilitated team HAZOP + LOPA/SIL verification before each scale step.
