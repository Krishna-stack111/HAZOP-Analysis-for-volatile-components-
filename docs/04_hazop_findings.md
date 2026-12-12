# 4. HAZOP findings

92 credible deviations over 11 nodes -> 83 recommendations. Initial risk: **5 Low / 53 Medium / 20 High / 14 Very High**. Residual (after recommendations): **63 Low / 26 Medium / 3 High / 0 Very High**.

![matrix](../figures/risk_matrix_before_after.png)
![by node](../figures/risk_by_node.png)
![top](../figures/top_risks.png)

## Seven findings that matter most
1. **Loss of cooling on the ultrasonic loop** (N4): 30 kW into ~1.05 t slurry raises temperature 0.52 K/min — trip temperature (55 C) is reached in ~29 min and boiling in ~73 min. Needs an independent TSHH + CW low-flow trip of the generators (SIF-05), backed by a 30-minute emergency cooling-water tank.
![heat](../figures/ultrasonic_loop_heat_up.png)
2. **Ignition sources inside a flammable zone**: ultrasonic transducers, pump motors, decanter. Ex-rated or remote generators are mandatory.
3. **T-103 headspace is flammable at operating temperature**: 70 % ethanol flash point ~21 C < 40 C. Continuous N2 padding, O2 analyser and flame arrestors (SIF-02).
4. **Hot slurry meeting ethanol** (N2/N3): 90 C inactivation then ethanol addition would flash-boil. A hard temperature permissive (T < 45 C, PERM-01) is required.
5. **Air ingress into vacuum systems** (N6, N9): use N2 bleed for vacuum control and an O2 analyser (SIF-07, SIF-11).
6. **Combustible dust and residual solvent** (N1, N10): mill under N2 with explosion vents, magnet/stone trap; spray-dryer feed limited to <=5 % ethanol, LEL on exhaust (SIF-12).
7. **Common-cause utility failures** (N11): CW and N2 loss affect several nodes at once -> ESD-2 philosophy.

## Remaining High residual risks (all ethanol leaks, S5 x L2)
Hose/flange leak at unloading (H-3.5), seal leak at P-103 (H-4.6) and hot-ethanol leak at the recovery column (H-7.8): reduced to L2 only by detection + deluge + double seals; consider welded construction, remote pump location and a smaller ethanol inventory (day tank) as further measures.

## LOPA
![lopa](../figures/lopa_gap.png)
Eight scenarios; six need SIL 1-class risk reduction (RRF 25-100), two are within RRF<=10. See `LOPA` and `SIF_List` sheets.
