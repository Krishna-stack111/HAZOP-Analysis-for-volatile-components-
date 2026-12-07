# 7. Limitations and handbook discrepancies

## Limitations
1. Desktop study by one analyst of a conceptual P&ID (Rev A). No site, vendor data or operating experience.
2. Likelihood and LOPA frequencies are analyst-chosen screening values, not site data.
3. ALOHA was **not** run to produce this repository's numbers; the Python model is an independent screening tool (see `docs/05_consequence_study.md`).
4. Dust-explosion parameters (Kst, MIE, MEC) are assumed; they must be tested on the actual pomace and extract powder.
5. The pool-fire model ignores wind tilt and uses a radiative fraction of 0.20 for ethanol; flash-fire results use a simple Gaussian model (no dense-gas, no obstacles).

## Inconsistencies found in the source handbook (and how this study treats them)
| # | Handbook statement | Problem | Treatment here |
|---|---|---|---|
| 1 | U-05 ultrasonic reactor 2 kW total while 3.4.2 requires 150 W/L | 2 kW / 150 W/L = 13 L of liquid, far below the ~1.1 m3 batch | Sized 200 L of cells x 150 W/L = 30 kW (A-04); this creates the loss-of-cooling hazard in node N4 |
| 2 | 3.4.3 steps 70-71: 150 mL ethanol per 350 mL buffer ("30 %"), then "adjust to 70 %" | Reaching 70 % needs ~2.8 L of 95 % ethanol per L buffer, not 0.43 L; 7.3 mass balance uses 415 L of solvent | Used 70 % target: 844 L ethanol (worst case for HAZOP) |
| 3 | U-10 resin columns 1 m x 3 m (2.4 m3 resin each) | ~20x larger than needed for ~75 L concentrate | Resized to 0.30 m x 1.5 m (106 L) |
| 4 | U-09 column at "60 C atmospheric" | Ethanol-water boils ~78 C at 1 atm | Column at 78 C top / 99 C bottoms |
| 5 | U-12 spray dryer 10-15 kg/h for 200-400 g/day product | Oversized by >10x | 1-2 kg/h evaporation |
| 6 | 7.3: 10-40 g resveratrol/day (0.01-0.04 % of pomace) vs 5.3 yields of 4.9-15 ug/g dry pomace | 43 kg x 5-15 ug/g = 0.2-0.6 g/day; the stated 10-40 g is ~50-100x higher (and 5.5 'UAE 0.05-0.15 mg/g' contradicts '7-15 ug/g') | Not used in the safety study; flagged for the process-yield part of the project |
| 7 | U-04 50 kg pomace vs 7.3 mass balance 41.5 kg | Basis mismatch | Used 43.0 kg from dry-basis balance |
