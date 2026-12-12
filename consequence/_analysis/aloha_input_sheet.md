# ALOHA input sheet (run these in ALOHA 5.4.7, then paste results)

ALOHA is a free Windows/macOS program from US EPA/NOAA. Chemical: **ETHANOL** (library). Atmospheric inputs for all runs:
wind 3 m/s from a fixed direction (measured at 10 m, open country), stability class **D**, air temperature **30 C**, humidity 50 %, cloud cover 5/10 (ground roughness: open country, no inversion).
Thresholds: thermal radiation 10 / 5 / 2 kW/m²; flammable area 60 % and 10 % LFL; overpressure 8.0 / 3.5 / 1.0 psi.

| Run | Source choice in ALOHA | Inputs | Record |
|---|---|---|---|
| SC-01 | Tank → horizontal cylindrical; *leaking tank, chemical is a liquid; hole in the bottom* | T-102: 2.0 m3 (diameter 1.2 m, length 1.8 m), 95 % ethanol -> choose pure ethanol, 81 % full, ambient temp 30 C, circular opening 25 mm, 1.5 m below liquid. Pool bounded: puddle area 18 m² | Max burn rate, pool-fire kW/m² distances, flammable area LFL |
| SC-02 | Tank → vertical cylinder; *tank rupture (instantaneous)* | T-103: 1.145 m3 liquid, 40 C, 70 % ethanol (use ethanol, then note dilution), puddle 25 m² (bund) | Pool fire distances, flash fire |
| SC-03 | Direct source → pipe leak / use *Puddle* with rate | 50 mm hose, 1.35 kg/s for 120 s (160 kg), puddle 18 m² | Distances |
| SC-04 | Direct source → *Puddle* | 0.46 kg/s for 300 s (~138 kg), 45 C, puddle 25 m² | Distances |
| SC-05 | Direct source → *Puddle* | 300 kg hot ethanol, 78 C, puddle 10 m² | LFL distances (hot pool) |
| SC-06 | Direct source → *Puddle* | 0.89 kg/s for 300 s (~268 kg), 30 C, puddle 12 m² | Distances |
| SC-07 | Not directly modelled by ALOHA (confined vessel). Optional: VCE source with ~0.1 kg fuel | Compare with 6.9 kPa at 8 m | Overpressure |

## Where to save
* Screenshots of each ALOHA threat zone → `consequence/aloha_screenshots/SC-0x_threat_zone.png`
* Fill the `ALOHA_results` column in `consequence/consequence_results.csv` and the `Consequence` sheet of the workbook.
* In README, replace the "ALOHA pending" badge text once done.
