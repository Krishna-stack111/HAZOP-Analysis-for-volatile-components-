"""Design basis for the 100 kg/day grape-pomace resveratrol pilot plant.

Every number here is either (a) taken from the project handbook (Chapter 3 / Chapter 7),
(b) a stated engineering assumption (tagged A-xx, listed in docs/02_design_basis_and_assumptions.md),
or (c) computed from (a) and (b). The Excel workbook re-implements the same calculations with live formulas.
"""
import math

# ------------------------------------------------------------------ inputs
IN = dict(
    fresh_kg=100.0,          # handbook 7.1
    moist_fresh=0.60,        # handbook 7.3 (~60 %)
    moist_dry=0.08,          # handbook U-02 (<8 %)
    mill_loss=0.01,          # handbook 7.3 (~1 % dust loss)
    buffer_L_per_kg=7.0,     # handbook SOP step 65: 350 mL buffer / 50 g pomace
    enzyme_frac=0.010,       # handbook 3.4.2: 0.5 + 0.3 + 0.2 % w/w
    etoh_feed_vv=0.95,       # handbook U-09 recovered 95 % EtOH
    etoh_target_vv=0.70,     # handbook SOP step 71: adjust to 70 % EtOH
    etoh_rho_95=0.81,        # kg/L (95 % v/v at 20 C)
    etoh_rho_100=0.789,
    us_cell_L=200.0,         # A-04 flow-cell liquid volume (our sizing)
    us_wpl=150.0,            # handbook 3.4.2: 150 W/L
    us_t_eff_min=25.0,       # handbook 3.4.2: 20-25 min
    us_loop_m3h=12.0,        # A-04
    slurry_cp=3.3,           # kJ/kg.K, 70 % EtOH-water (A-05)
    slurry_rho=0.88,         # kg/L (A-05)
    t_start=40.0, t_trip=55.0, t_boil=78.0,
    marc_ret_L_per_kg=1.0,   # A-06 liquid retained per kg dry marc after decanter
    conc_factor=15.0,        # handbook SOP-03: 15-20 fold
    etoh_recovery=0.95,      # handbook 7.4: ~95 % recycled
    bed_dia_m=0.30, bed_h_m=1.5,   # A-08 resin column (handbook 1 m x 3 m is ~20x oversized)
    bv_per_fraction=3.0,     # handbook 4.3.1
    pomace_solids_density=1.2,
)


def compute(i=IN):
    d = dict(i)
    d["dry_kg"] = i["fresh_kg"] * (1 - i["moist_fresh"]) / (1 - i["moist_dry"])
    d["water_evap_kg"] = i["fresh_kg"] - d["dry_kg"]
    d["ground_kg"] = d["dry_kg"] * (1 - i["mill_loss"])
    d["fines_kg"] = d["dry_kg"] * i["mill_loss"]
    d["buffer_L"] = i["buffer_L_per_kg"] * d["ground_kg"]
    d["enzyme_kg"] = i["enzyme_frac"] * d["ground_kg"]
    d["hydrolysate_kg"] = d["buffer_L"] * 1.0 + d["ground_kg"] + d["enzyme_kg"]
    # ethanol (95 %) needed so that final = target v/v:  x*V/(B+V) = target  ->  V = target*B/(x - target)
    d["etoh95_L"] = i["etoh_target_vv"] * d["buffer_L"] / (i["etoh_feed_vv"] - i["etoh_target_vv"])
    d["etoh_pure_L"] = i["etoh_feed_vv"] * d["etoh95_L"]
    d["etoh_pure_kg"] = d["etoh_pure_L"] * i["etoh_rho_100"]
    d["etoh95_kg"] = d["etoh95_L"] * i["etoh_rho_95"]
    d["slurry_L"] = d["buffer_L"] + d["etoh95_L"]
    d["slurry_kg"] = d["slurry_L"] * i["slurry_rho"] + d["ground_kg"]
    d["t103_vessel_m3"] = 2.0
    d["headspace_m3"] = d["t103_vessel_m3"] - d["slurry_L"] / 1000.0 - 0.04
    # ultrasonic
    d["us_kW"] = i["us_cell_L"] * i["us_wpl"] / 1000.0
    d["us_exposure_frac"] = i["us_cell_L"] / d["slurry_L"]
    d["us_total_min"] = i["us_t_eff_min"] / d["us_exposure_frac"]
    d["us_pass_min"] = i["us_cell_L"] / (i["us_loop_m3h"] * 1000.0) * 60.0
    d["us_turnovers_h"] = i["us_loop_m3h"] * 1000.0 / d["slurry_L"]
    d["heat_K_per_min"] = d["us_kW"] * 60.0 / (d["slurry_kg"] * i["slurry_cp"])
    d["min_to_trip"] = (i["t_trip"] - i["t_start"]) / d["heat_K_per_min"]
    d["min_to_boil"] = (i["t_boil"] - i["t_start"]) / d["heat_K_per_min"]
    # separation
    d["marc_dry_kg"] = d["ground_kg"] * 0.95
    d["marc_liq_L"] = d["marc_dry_kg"] * i["marc_ret_L_per_kg"]
    d["marc_wet_kg"] = d["marc_dry_kg"] + d["marc_liq_L"] * i["slurry_rho"]
    d["extract_L"] = d["slurry_L"] - d["marc_liq_L"]
    d["etoh_in_marc_L"] = d["marc_liq_L"] * i["etoh_target_vv"]
    # concentration / recovery
    d["conc_L"] = d["extract_L"] / i["conc_factor"]
    d["evap_L"] = d["extract_L"] - d["conc_L"]
    d["etoh_in_extract_L"] = d["etoh_pure_L"] - d["etoh_in_marc_L"]
    d["etoh_recovered95_L"] = d["etoh_pure_L"] * i["etoh_recovery"] / i["etoh_feed_vv"]
    d["etoh_makeup_L"] = d["etoh95_L"] - d["etoh_recovered95_L"]
    # resin
    d["bv_L"] = math.pi / 4 * i["bed_dia_m"] ** 2 * i["bed_h_m"] * 1000.0
    d["frac_L"] = d["bv_L"] * i["bv_per_fraction"]
    d["eluent_etoh_pure_L"] = d["frac_L"] * (0.30 + 0.60 + 0.80 + 0.95)
    d["column_etoh_throughput_L"] = d["etoh_in_extract_L"] + d["eluent_etoh_pure_L"]
    d["load_L"] = 2 * d["conc_L"]  # A-11 dilution to ~30 % EtOH
    d["tfe_conc_L"] = 6.0          # A-12
    return d


D = compute()

STREAMS = [
    # id, description, phase, quantity (per daily batch), T degC, P barg, key composition / note
    ("S01", "Fresh grape pomace", "Solid (wet)", f"{D['fresh_kg']:.0f} kg", 25, 0.0, "60 % moisture"),
    ("S02", "Moist exhaust air", "Gas", f"{D['water_evap_kg']:.1f} kg water removed", 45, 0.0, "Humid air; flow per dryer vendor"),
    ("S03", "Dried pomace", "Solid", f"{D['dry_kg']:.1f} kg", 55, 0.0, "<= 8 % moisture; T never > 70 C"),
    ("S04", "Ground pomace (0.5-1 mm)", "Solid", f"{D['ground_kg']:.1f} kg", 30, 0.0, f"{D['fines_kg']:.1f} kg fines to baghouse; N2 blanket"),
    ("S05", "Citrate-phosphate buffer pH 4.8", "Liquid", f"{D['buffer_L']:.0f} L", 25, 0.0, "0.1 M"),
    ("S06", "Enzyme cocktail (pectinase/cellulase/hemicellulase)", "Powder", f"{D['enzyme_kg']:.2f} kg", 25, 0.0, "1.0 % w/w of pomace"),
    ("S07", "Hydrolysate slurry (cooled)", "Slurry", f"{D['hydrolysate_kg']:.0f} kg", 40, 0.0, "3 h @ 48 C, 10 min @ 90 C, cooled to 40 C"),
    ("S08", "Ethanol 95 % v/v (from T-102)", "Liquid", f"{D['etoh95_L']:.0f} L", 25, 1.5, "FLAMMABLE; flash point ~13-17 C"),
    ("S09", "Extraction slurry (70 % v/v EtOH)", "Slurry", f"{D['slurry_L']:.0f} L + {D['ground_kg']:.0f} kg solids", 40, 2.5, "Sonication loop 12 m3/h; FP ~ 21 C"),
    ("S10", "Marc (wet)", "Solid", f"{D['marc_wet_kg']:.0f} kg", 40, 0.0, f"holds ~{D['etoh_in_marc_L']:.0f} L EtOH"),
    ("S11", "Clarified extract", "Liquid", f"{D['extract_L']:.0f} L", 40, 0.5, "70 % v/v EtOH"),
    ("S12", "Evaporator concentrate", "Liquid", f"{D['conc_L']:.0f} L", 45, -0.9, "15x concentrated"),
    ("S13", "Evaporator condensate (EtOH-water)", "Liquid", f"{D['evap_L']:.0f} L", 30, -0.9, "to recovery column C-101"),
    ("S14", "Recovered ethanol 95 %", "Liquid", f"{D['etoh_recovered95_L']:.0f} L", 30, 0.2, f"recycle; make-up ~{D['etoh_makeup_L']:.0f} L/day"),
    ("S15", "Column bottoms (aqueous)", "Liquid", "balance", 99, 0.1, "to waste after pH/COD check"),
    ("S16", "Resin load solution", "Liquid", f"{D['load_L']:.0f} L", 25, 1.0, "~30 % EtOH, pH 4.0 (A-11)"),
    ("S17", "Eluent F1/F2/F4 + wash (to recovery)", "Liquid", f"{D['frac_L']*4:.0f} L", 25, 0.5, "30 / 60 / 95 % EtOH + water"),
    ("S18", "Eluent F3 (80 % EtOH, target stilbenes)", "Liquid", f"{D['frac_L']:.0f} L", 25, 0.5, "FLAMMABLE; pale yellow"),
    ("S19", "Thin-film concentrate", "Liquid", f"~{D['tfe_conc_L']:.0f} L", 40, -0.95, "residual EtOH limit before drying (SIF-12)"),
    ("S20", "Dry extract powder", "Solid", "0.2-0.4 kg", 75, 0.0, "handbook 7.3; combustible dust"),
]

if __name__ == "__main__":
    for k, v in D.items():
        print(f"{k:26s} {v:12.3f}" if isinstance(v, float) else f"{k:26s} {v}")
