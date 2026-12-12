# 2. Design basis and assumptions

Numbers come from three sources: **handbook** (project handbook Ch. 3-7), **assumption** (A-xx, below; analyst's engineering judgement - change them in the workbook's blue cells) and **calculation**.

| ID | Assumption | Why |
|---|---|---|
| A-01 | 95 % v/v ethanol density 0.81 kg/L at 20 C | Property data |
| A-02 | Extraction at 70 % v/v ethanol (handbook step 71), 95 % feed | Worst case for flammable inventory; handbook also mentions 30 % at step 70 |
| A-03 | Ethanol and buffer volumes add ideally (no contraction) | Conservative for volume, simple |
| A-04 | Ultrasonic skid: 200 L of flow-cell liquid x 150 W/L = **30 kW**, loop 12 m3/h | Handbook's 2 kW total cannot deliver its own 150 W/L for this batch (see doc 07) |
| A-05 | Slurry cp 3.3 kJ/kg.K, density 0.88 kg/L | Typical 70 % ethanol-water |
| A-06 | Decanter leaves 1.0 L liquid per kg dry marc; 5 % of solids dissolve | Typical decanter performance |
| A-07 | Hot-water (<=60 C) heating for FFE/TFE instead of direct 3 bar steam | Caps wall temperature, protects resveratrol |
| A-08 | Resin columns 0.30 m x 1.5 m (106 L) instead of the handbook's 1 m x 3 m | ~4 kg phenolics/day at ~100 mg/g resin -> ~40 kg resin |
| A-09 | Ethanol column designed at atmospheric pressure, top ~78 C, bottoms ~99 C | Handbook's 60 C at 1 atm is not possible for ethanol-water |
| A-10 | Spray dryer sized 1-2 kg/h water evaporation (handbook: 10-15 kg/h) | Feed is only ~6 L/day |
| A-11 | Resin load solution ~2x the concentrate volume (dilution to ~30 % EtOH) | Handbook 4.3.1 loading guidance |
| A-12 | TFE concentrate ~6 L/day | 318 L F3 concentrated ~50x |
| A-13 | Powder treated as combustible dust (St1) until tested | Typical for organic extracts |
| A-14 | Ambient 30 C, wind 3 m/s, stability D for consequence screening | Typical Indian plain site, neutral weather |

Calculated key numbers: dry pomace 43.5 kg, ethanol (95 %) 844 L/batch (~801 L pure), extraction volume 1,145 L, clarified extract 1,104 L, concentrate 74 L,
recovery column duty ~1,616 L pure ethanol/day, ultrasonic loop heat-up 0.52 K/min (55 C in 29 min, boiling in 73 min without cooling).
