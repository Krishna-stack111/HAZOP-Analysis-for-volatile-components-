# 1. Process description

Route: **Ultrasound + Enzyme-Assisted Extraction (UEAE)** of resveratrol and phytochemicals from grape pomace, 100 kg/day fresh pomace, one batch per day
(handbook Ch. 3.4 and Ch. 7). Drawings: `diagrams/pfd/PFD-001_overall_process_flow.svg` and `diagrams/pid/PID-01 … PID-07`.

![PFD](../diagrams/pfd/PFD-001_overall_process_flow.png)

| Step | Node | Equipment | What happens | Main hazard |
|---|---|---|---|---|
| Receive / dry / mill | N1 | H-101, D-101, M-101, CY-101, BH-101 | 100 kg wet pomace -> 43.5 kg dry (<=8 % moisture, <=55 C) -> 43.0 kg ground, 0.5-1 mm, under N2 | Combustible dust, dryer overheating |
| Buffer + enzymes | N2 | T-101, R-101, P-104 | 301 L buffer pH 4.8 + 43 kg pomace + 0.43 kg enzymes, 3 h @ 48 C, 10 min @ 90 C, cool to 40 C | Steam jacket, enzyme sensitisation |
| Ethanol storage / transfer | N3 | T-102, P-102, T-103 | 844 L of 95 % ethanol metered into T-103 -> 70 % v/v | Flammable liquid, static, overfill |
| Ultrasonic loop | N4 | P-103, US-101A-D, E-101 | 12 m3/h through 4 x 50 L cells, 30 kW, ~143 min total, 40 C | Heat input 30 kW, ignition source, headspace flammable |
| Separation | N5 | DC-101, FP-101, T-104 | Decanter + filter press: ~1,104 L extract, ~77 kg wet marc | Leaks / aerosol, marc holds ethanol |
| Evaporation | N6 | FFE-101, E-102, VP-101 | 15x concentration at 80-100 mbar(a), 45 C | Air ingress under vacuum |
| Ethanol recovery | N7 | C-101, E-103, E-104 | Distil condensate + eluents to 95 % ethanol (~1,600 L pure ethanol/day handled) | Hot flammable liquid, cooling loss |
| Resin purification | N8 | A-101A/B, EB-801 | AB-8 resin, 30/60/80/95 % ethanol step elution, F3 = target stilbenes | Pressurised flammable eluent, wrong eluent |
| Final concentration | N9 | TFE-101 | F3 (318 L) -> ~6 L at 40 C, 50 mbar(a) | Air ingress, rotor ignition source |
| Spray drying | N10 | SD-101, CY-102, BF-102 | 6 L -> 0.2-0.4 kg powder, inlet 150 C / outlet 75 C | Residual ethanol + dust explosion |
| Utilities / ESD | N11 | Steam, CW, N2, IA, vent, drain | Common-cause failures, fire protection | Loss of cooling / N2 |

Daily quantities are produced by `scripts/design_basis.py` (and mirrored with live formulas on the `Design_Basis` sheet of the workbook).
