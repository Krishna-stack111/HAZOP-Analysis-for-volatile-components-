"""Screening consequence model for the ethanol-handling scenarios of the pilot plant.

IMPORTANT: this is an independent Python screening model written to (a) size the study before ALOHA is run and
(b) cross-check ALOHA. It is NOT ALOHA output. Use aloha_input_sheet.md to run the same scenarios in ALOHA and
paste the results into the 'ALOHA_results' column of consequence_results.csv / the Excel workbook.

Models: pool fire (Babrauskas burning rate, Thomas flame height, point-source radiation), evaporating-pool flash
fire (Mackay-Matsugu evaporation + Gaussian ground-level plume, Pasquill D), confined headspace deflagration
(TNT-equivalent, Sadovsky overpressure). All assumptions are in ASSUMPTIONS below.
"""
import math, os, csv, sys
import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "..", "figures")
os.makedirs(FIG, exist_ok=True)

ASSUMPTIONS = dict(
    dHc_MJkg=26.8, m_inf=0.015, k_beta=100.0, chi_r=0.20, tau=1.0,
    wind_ms=3.0, T_amb_C=30.0, stability="D", LFL_vv=0.033, UFL_vv=0.19,
    gamma_95=1.1, gamma_70=1.5, gamma_80=1.3, cd=0.61,
    tnt_yield=0.20, tnt_MJkg=4.68, spill_depth_m=0.005,
)
A = ASSUMPTIONS
M_ET, M_W = 46.07, 18.015
R = 8.314


def antoine_Pa(Tc):  # ethanol, Pa
    return 133.322 * 10 ** (8.20417 - 1642.89 / (230.300 + Tc))


def mole_frac(vv):
    n_e = vv * 789 / M_ET
    n_w = (1 - vv) * 998 / M_W
    return n_e / (n_e + n_w)


def eth_mass_frac(vv):
    return vv * 789 / (vv * 789 + (1 - vv) * 998)


def pool_burn(area, ef, dHc=A["dHc_MJkg"]):
    d = math.sqrt(4 * area / math.pi)
    mflux = A["m_inf"] * ef * (1 - math.exp(-A["k_beta"] * d))      # kg ethanol/m2/s
    H = 42 * d * (mflux / (1.2 * math.sqrt(9.81 * d))) ** 0.61
    Q = mflux * area * dHc * 1000.0                                   # kW
    return d, mflux, H, Q


_TH = None
def view_factor(x, d, H, zt=1.5, n_th=360, n_z=60):
    """Numerical view factor from a vertical cylindrical flame (radius d/2, height H, no tilt) to a vertical
    receiver at ground distance x from the pool axis, facing the flame (worst orientation)."""
    r0 = d / 2.0
    th = np.linspace(-math.pi, math.pi, n_th, endpoint=False) + math.pi / n_th
    z = (np.arange(n_z) + 0.5) * H / n_z
    TH, Z = np.meshgrid(th, z)
    px, py = r0 * np.cos(TH), r0 * np.sin(TH)
    dx, dy, dz = px - x, py, Z - zt
    r2 = dx ** 2 + dy ** 2 + dz ** 2
    r = np.sqrt(r2)
    # patch outward normal (cos TH, sin TH, 0); receiver normal (1,0,0) pointing at the flame
    c1 = -(dx * np.cos(TH) + dy * np.sin(TH)) / r
    c2 = -dx / r
    dA = (r0 * 2 * math.pi / n_th) * (H / n_z)
    ok = (c1 > 0) & (c2 > 0)
    return float(np.sum(np.where(ok, c1 * c2 * dA / (math.pi * r2), 0.0)))


def q_at(x, Q, H, d=None):
    surf = math.pi * d * H + math.pi * d * d / 4.0
    sep = A["chi_r"] * Q / surf
    return A["tau"] * sep * min(view_factor(x, d, H), 1.0)


def dist_for(q_target, Q, H, d):
    """distance from POOL EDGE (m) at which incident flux = q_target"""
    f = lambda e: q_at(d / 2 + e, Q, H, d) - q_target
    if f(0.5) < 0:
        return 0.0
    return brentq(f, 0.5, 1500)


def sigma(x):
    sy = 0.08 * x * (1 + 0.0001 * x) ** -0.5
    sz = 0.06 * x * (1 + 0.0015 * x) ** -0.5
    return sy, sz


def evap_rate(area, Tc, vv, gamma):
    d = math.sqrt(4 * area / math.pi)
    p = mole_frac(vv) * gamma * antoine_Pa(Tc)
    p = min(p, 101325)
    rho_sat = p * M_ET / 1000 / (R * (Tc + 273.15))                  # kg/m3
    Sc = 1.25
    k = 0.004786 * A["wind_ms"] ** 0.78 * d ** -0.11 * Sc ** -0.67  # m/s
    return k * rho_sat * area, p


def lfl_distance(Qevap, area, Tamb, frac_of_lfl):
    conc_lfl = A["LFL_vv"] * frac_of_lfl * (101325 / (R * (Tamb + 273.15))) * M_ET / 1000  # kg/m3
    d = math.sqrt(4 * area / math.pi)
    # virtual source so that sigma_y(x0) = d/4.3
    x0 = brentq(lambda x: sigma(x)[0] - d / 4.3, 0.01, 1000)
    f = lambda x: Qevap / (math.pi * A["wind_ms"] * sigma(x + x0)[0] * sigma(x + x0)[1]) - conc_lfl
    if f(0.01) < 0:
        return 0.0
    return brentq(f, 0.01, 20000)


def sadovsky(W, R_m):
    z = W ** (1 / 3) / R_m
    return 95 * z + 390 * z ** 2 + 1300 * z ** 3  # kPa


def overpressure_dist(W, dp):
    if W <= 0:
        return 0.0
    return brentq(lambda r: sadovsky(W, r) - dp, 0.2, 5000)


SCEN = [
    # id, name, material label, vv, gamma, T C, kind, mass_kg (released), area m2 (pool/bund), note
    dict(id="SC-01", name="T-102 bottom-nozzle leak (25 mm, 10 min)", mat="Ethanol 95 %", vv=0.95, g=A["gamma_95"], T=30,
         mdot=A["cd"] * math.pi / 4 * 0.025 ** 2 * math.sqrt(2 * 9.81 * 1.5) * 810, dur=600, bund=18, cap=1620),
    dict(id="SC-02", name="T-103 catastrophic failure (1.145 m3)", mat="Ethanol 70 %", vv=0.70, g=A["gamma_70"], T=40,
         inst=1145 * 0.88, bund=25),
    dict(id="SC-03", name="Unloading hose rupture (P-102 6 m3/h, 120 s)", mat="Ethanol 95 %", vv=0.95, g=A["gamma_95"], T=30,
         mdot=6000 / 3600 * 0.81, dur=120, bund=18, cap=1620),
    dict(id="SC-04", name="P-103 seal/flange leak (6 mm, 4 bar, 5 min)", mat="Ethanol 70 %", vv=0.70, g=A["gamma_70"], T=45,
         mdot=A["cd"] * math.pi / 4 * 0.006 ** 2 * math.sqrt(2 * 4e5 / 880) * 880, dur=300, bund=25, cap=1145 * 0.88),
    dict(id="SC-05", name="C-101 reboiler/receiver release (400 L hot EtOH)", mat="Ethanol 95 %, 78 C", vv=0.95, g=A["gamma_95"], T=78,
         inst=400 * 0.75, bund=10),
    dict(id="SC-06", name="Resin eluent line leak (8 mm, 5 bar, 5 min)", mat="Ethanol 80 %", vv=0.80, g=A["gamma_80"], T=30,
         mdot=A["cd"] * math.pi / 4 * 0.008 ** 2 * math.sqrt(2 * 5e5 / 850) * 850, dur=300, bund=12, cap=800),
]


def run_scenario(sc):
    ef = eth_mass_frac(sc["vv"])
    if "inst" in sc:
        mass = sc["inst"]
        area = min(sc["bund"], mass / 800 / A["spill_depth_m"])
        d, mf, H, Q = pool_burn(area, ef)
        burn_t = mass * ef / (mf * area)
    else:
        mass = min(sc["mdot"] * sc["dur"], sc["cap"])
        # steady pool area where leak rate = burn consumption (iterate on D)
        area = 5.0
        for _ in range(30):
            d, mf, H, Q = pool_burn(area, ef)
            area = min(sc["bund"], sc["mdot"] * ef / mf)
        d, mf, H, Q = pool_burn(area, ef)
        burn_t = sc["dur"]
    qs = {k: dist_for(k, Q, H, d) for k in (37.5, 10.0, 5.0, 2.0)}
    E, pv = evap_rate(area, sc["T"], sc["vv"], sc["g"])
    lfl60 = lfl_distance(E, area, A["T_amb_C"], 0.6)
    lfl10 = lfl_distance(E, area, A["T_amb_C"], 0.1)
    lfl100 = lfl_distance(E, area, A["T_amb_C"], 1.0)
    return dict(id=sc["id"], scenario=sc["name"], material=sc["mat"], T_C=sc["T"], release_kg=round(mass, 1),
                pool_area_m2=round(area, 1), pool_dia_m=round(d, 2), burn_flux_kg_m2s=round(mf, 4), flame_height_m=round(H, 1),
                heat_release_MW=round(Q / 1000, 2), burn_time_s=round(burn_t),
                r_37_5kWm2_m=round(qs[37.5], 1), r_10kWm2_m=round(qs[10.0], 1), r_5kWm2_m=round(qs[5.0], 1), r_2kWm2_m=round(qs[2.0], 1),
                evap_rate_kg_s=round(E, 4), vapour_pressure_kPa=round(pv / 1000, 2),
                flash_LFL_m=round(lfl100, 1), flash_60pctLFL_m=round(lfl60, 1), flash_10pctLFL_m=round(lfl10, 1)), (Q, H, d)


def headspace_explosion():
    T = A["T_amb_C"] + 10
    vhead = 2.0 - 1.145 - 0.04
    rho_air_mol = 101325 / (R * (T + 273.15))
    m_et = 0.065 * vhead * rho_air_mol * M_ET / 1000       # stoichiometric ~6.5 % v/v
    E = m_et * A["dHc_MJkg"]
    W = A["tnt_yield"] * E / A["tnt_MJkg"]
    return dict(id="SC-07", scenario="T-103 headspace deflagration (stoichiometric, 0.85 m3)", material="Ethanol vapour",
                ethanol_mass_kg=round(m_et, 3), energy_MJ=round(E, 2), tnt_equiv_kg=round(W, 3),
                r_55kPa_m=round(overpressure_dist(W, 55), 1), r_20_7kPa_m=round(overpressure_dist(W, 20.7), 1),
                r_6_9kPa_m=round(overpressure_dist(W, 6.9), 1))


def scale_series():
    rows = []
    ef = eth_mass_frac(0.70)
    for lab, V_L, bund in [("Lab bench (0.5 L)", 0.5, 0.1), ("Pilot (this plant)", 1145, 25), ("10x (1 t/day)", 11450, 120), ("50x (5 t/day)", 57250, 400)]:
        mass = V_L * 0.88
        area = min(bund, mass / 800 / A["spill_depth_m"])
        d, mf, H, Q = pool_burn(area, ef)
        r5 = dist_for(5.0, Q, H, d)
        r2 = dist_for(2.0, Q, H, d)
        rows.append(dict(scale=lab, volume_L=V_L, bund_m2=bund, pool_dia_m=round(d, 2), heat_release_MW=round(Q / 1000, 2),
                         r_5kWm2_m=round(r5, 1), r_2kWm2_m=round(r2, 1)))
    return rows


def main():
    res, params = [], {}
    for sc in SCEN:
        r, p = run_scenario(sc)
        res.append(r)
        params[sc["id"]] = p
    keys = list(res[0].keys())
    with open(os.path.join(HERE, "consequence_results.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys + ["ALOHA_results (to be filled by running ALOHA)"])
        w.writeheader()
        for r in res:
            w.writerow({**r, "ALOHA_results (to be filled by running ALOHA)": ""})
    he = headspace_explosion()
    with open(os.path.join(HERE, "headspace_explosion.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(he.keys())); w.writeheader(); w.writerow(he)
    ss = scale_series()
    with open(os.path.join(HERE, "scale_up_pool_fire.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(ss[0].keys())); w.writeheader(); w.writerows(ss)
    with open(os.path.join(HERE, "assumptions.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["assumption", "value"]); [w.writerow([k, v]) for k, v in A.items()]

    # ---------------- figures
    colors = plt.cm.tab10.colors
    fig, ax = plt.subplots(figsize=(9, 5.2))
    xs = np.linspace(2, 60, 300)
    for i, r in enumerate(res):
        Q, H, d = params[r["id"]]
        ax.plot(xs, [q_at(max(x, params[r['id']][2]/2+0.3), Q, H, d) for x in xs], color=colors[i], label=f'{r["id"]}  ({r["pool_dia_m"]} m pool)')
    for lvl, lab in [(10, "10 kW/m² (ALOHA red)"), (5, "5 kW/m² (orange)"), (2, "2 kW/m² (yellow)")]:
        ax.axhline(lvl, color="gray", ls="--", lw=0.9); ax.text(59, lvl + 0.3, lab, ha="right", fontsize=8, color="gray")
    ax.set_ylim(0, 40); ax.set_xlim(2, 60)
    ax.set_xlabel("Distance from pool axis (m)"); ax.set_ylabel("Incident thermal radiation (kW/m²)")
    ax.set_title("Pool-fire thermal radiation vs distance — screening model (not ALOHA)")
    ax.legend(fontsize=8); ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "pool_fire_radiation_vs_distance.png"), dpi=170); plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    ids = [r["id"] for r in res]; xx = np.arange(len(ids)); wdt = 0.26
    for j, (k, lab, c) in enumerate([("r_10kWm2_m", "10 kW/m²", "#c0392b"), ("r_5kWm2_m", "5 kW/m²", "#e67e22"), ("r_2kWm2_m", "2 kW/m²", "#f1c40f")]):
        ax.bar(xx + (j - 1) * wdt, [r[k] for r in res], wdt, label=lab, color=c)
    ax.set_xticks(xx); ax.set_xticklabels(ids); ax.set_ylabel("Hazard distance (m)")
    ax.set_title("Thermal-radiation hazard distances (from pool edge) by scenario"); ax.legend(); ax.grid(axis="y", alpha=0.3)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "thermal_hazard_distances.png"), dpi=170); plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    for j, (k, lab, c) in enumerate([("flash_LFL_m", "100 % LFL", "#8e44ad"), ("flash_60pctLFL_m", "60 % LFL", "#2980b9"), ("flash_10pctLFL_m", "10 % LFL", "#27ae60")]):
        ax.bar(xx + (j - 1) * wdt, [r[k] for r in res], wdt, label=lab, color=c)
    ax.set_xticks(xx); ax.set_xticklabels(ids); ax.set_ylabel("Downwind distance (m)")
    ax.set_title("Flash-fire (flammable vapour) footprint from evaporating pools — D stability, 3 m/s")
    ax.legend(); ax.grid(axis="y", alpha=0.3)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "flash_fire_footprints.png"), dpi=170); plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4.8))
    labs = [r["scale"] for r in ss]
    ax.bar(labs, [r["r_5kWm2_m"] for r in ss], color="#e67e22", label="5 kW/m²")
    ax.bar(labs, [r["r_2kWm2_m"] for r in ss], width=0.4, color="#f1c40f", label="2 kW/m²")
    for i, r in enumerate(ss):
        ax.text(i, r["r_5kWm2_m"] + 0.5, f'{r["r_5kWm2_m"]} m', ha="center", fontsize=9)
    ax.set_ylabel("Hazard distance (m)"); ax.set_title("Scale-up effect: pool fire of 70 % ethanol extract")
    ax.legend(); ax.grid(axis="y", alpha=0.3); plt.xticks(rotation=12)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "scale_up_hazard_distance.png"), dpi=170); plt.close(fig)

    # plot plan
    pr = 2.8
    rmax5 = pr + max(r["r_5kWm2_m"] for r in res if r["id"] in ("SC-01", "SC-02", "SC-03", "SC-04"))
    rmax2 = pr + max(r["r_2kWm2_m"] for r in res if r["id"] in ("SC-01", "SC-02", "SC-03", "SC-04"))
    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    ax.set_xlim(0, 110); ax.set_ylim(0, 60); ax.set_aspect("equal")
    ax.add_patch(plt.Rectangle((0, 0), 110, 60, fill=False, lw=2))
    bx, by = 35, 30
    ax.add_patch(plt.Circle((bx, by), rmax2, color="#f1c40f", alpha=0.18, label=f"2 kW/m² ({rmax2:.0f} m)"))
    ax.add_patch(plt.Circle((bx, by), rmax5, color="#e67e22", alpha=0.25, label=f"5 kW/m² ({rmax5:.0f} m)"))
    ax.add_patch(plt.Rectangle((bx - 6, by - 5), 12, 10, color="#c0392b", alpha=0.6, label="Ethanol bund (T-102/T-103/P-103)"))
    ax.add_patch(plt.Rectangle((bx - 14, by - 12), 28, 24, fill=False, ls="--", ec="#c0392b", label="Zone 1/2 area (concept)"))
    objs = [("Process building\n(N5–N9)", 62, 38, 14, 12, "#7f8c8d"), ("Control room", 98, 10, 10, 8, "#2980b9"),
            ("Utilities\n(boiler, CT, N2)", 85, 48, 14, 8, "#95a5a6"), ("Pomace dry area\n(N1)", 6, 8, 16, 10, "#8e6b2f"),
            ("Spray-dry + pack\n(N10)", 70, 12, 14, 9, "#8e44ad"), ("Tanker bay", 12, 45, 14, 8, "#e67e22")]
    for n, x, y, w, h, c in objs:
        ax.add_patch(plt.Rectangle((x, y), w, h, color=c, alpha=0.75)); ax.text(x + w / 2, y + h / 2, n, ha="center", va="center", fontsize=7.5, color="white", weight="bold")
    cx, cy = 103, 14
    dist_ctrl = math.hypot(cx - bx, cy - by)
    ax.text(bx, by, "BUND", color="white", ha="center", va="center", fontsize=8, weight="bold")
    ax.set_title(f"Plot plan with thermal hazard zones (screening). Control room at {dist_ctrl:.0f} m from bund; outside 2 kW/m²: {dist_ctrl > rmax2}")
    ax.legend(loc="lower left", fontsize=7.5); ax.set_xlabel("m"); ax.set_ylabel("m")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "plot_plan_hazard_zones.png"), dpi=170); plt.close(fig)

    print("Control room distance %.1f m, rmax5 %.1f, rmax2 %.1f" % (dist_ctrl, rmax5, rmax2))
    for r in res:
        print(r["id"], r["pool_area_m2"], "m2 | flame", r["flame_height_m"], "| 10/5/2 kW:", r["r_10kWm2_m"], r["r_5kWm2_m"], r["r_2kWm2_m"],
              "| LFL100/60/10:", r["flash_LFL_m"], r["flash_60pctLFL_m"], r["flash_10pctLFL_m"], "| evap", r["evap_rate_kg_s"])
    print(he)
    for r in ss:
        print(r)


if __name__ == "__main__":
    main()
