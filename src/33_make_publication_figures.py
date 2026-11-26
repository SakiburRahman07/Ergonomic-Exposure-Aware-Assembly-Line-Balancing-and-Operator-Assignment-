"""Regenerate all 5 active publication figures (300-DPI PNG + vector PDF) for IEOM Bangladesh 2026 Paper 1.
Replaces legacy mixed-origin figure scripts with one reproducible, data-driven script matching the
bounded 4-hue academic palette and incorporating all Stage 4 peer-review fixes (R1, R2, R4, R7, R10, R14, S1, S3):
  1. paper/figures/fig0_framework.{png,pdf}                 (Paper Figure 1)
  2. paper/figures/fig1_skeleton_rula_timeseries.{png,pdf}  (Paper Figure 2)
  3. paper/figures/fig5_frontier.{png,pdf}                  (Paper Figure 3)
  4. paper/figures/fig3_paired_differences_ci.{png,pdf}     (Paper Figure 4)
  5. paper/figures/fig6_forest.{png,pdf}                    (Paper Figure 5)
"""
import json
import os
import re
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from scipy.stats import gaussian_kde

sys.path.insert(0, ".")
from src.ergo import v4tools as V

os.makedirs("paper/figures", exist_ok=True)
os.makedirs("results/stage7_figures", exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 9.5,
    "axes.labelsize": 10.0,
    "axes.titlesize": 10.5,
    "xtick.labelsize": 8.8,
    "ytick.labelsize": 8.8,
    "legend.fontsize": 8.5,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})

# Bounded 4-hue academic palette
NAVY = "#1e3a5f"
SLATE_BAR = "#9aa8bc"
SLATE_TEXT = "#475569"
SLATE_LIGHT = "#cfd8e3"
TEAL = "#0f766e"
TEAL_MID = "#14b8a6"
AMBER = "#c2410c"
AMBER_LIGHT = "#d97706"
CRIMSON = "#b91c1c"
GRID_COL = "#cbd5e1"


def _parse_est_ci(s):
    vals = [float(x) for x in re.findall(r"[-+]?\d+\.\d+", str(s))]
    return vals[0], vals[1], vals[2]


# ==============================================================================
# FIGURE 1: Framework Architecture (fig0_framework)
# ==============================================================================
def make_fig0_framework():
    elig = json.load(open("results/stage2_scoring/eligibility_summary.json", encoding="utf8"))
    ga = json.load(open("results/experiments/ga_benchmark_v2_results.json", encoding="utf8"))
    g7 = json.load(open("results/stage6_bootstrap/g7_validation.json", encoding="utf8"))
    rot = json.load(open("results/experiments/rotation_v2_summary.json", encoding="utf8"))
    ft = pd.read_csv("results/stage8_v4/final_method_table.csv").set_index("method")

    n_elig = len(elig["eligible_operator_ids"])
    n_tot_ops = len(elig["operator_coverage"])
    dp_ms = ga["dp_median_ms"]
    ga_opt_lo = min(ga["memetic_std_80x60"]["optimum_rate_pct"], ga["memetic_scaled_160x120"]["optimum_rate_pct"])
    ga_opt_hi = max(ga["memetic_std_80x60"]["optimum_rate_pct"], ga["memetic_scaled_160x120"]["optimum_rate_pct"])
    cov_pig = 100.0 * g7["primary_cell_actual_n25"]["pigeonhole_coverage"]
    cov_naive = 100.0 * g7["primary_cell_actual_n25"]["naive_coverage"]

    dE_m4 = _parse_est_ci(ft.loc["M4_0.10", "d_E_max"])[0]
    dDose_m4 = _parse_est_ci(ft.loc["M4_0.10", "d_dose"])[0]
    dHAE_m4 = _parse_est_ci(ft.loc["M4_0.10", "d_HAE_pooled"])[0]
    dE_m2 = _parse_est_ci(ft.loc["M2", "d_E_max"])[0]
    rot_thr = rot["contrasts"]["naive_rotation_vs_M3_static"]["throughput_ratio_change_pct"][0]

    fig, ax = plt.subplots(figsize=(13.2, 4.35), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 38)
    ax.axis("off")

    cards = [
        {"x": 0.8, "w": 22.0, "title": "(1) 3D Skeletal Kinematics & RULA", "hero": False, "edge": "#94a3b8", "hdr": "#e8eef5", "fg": NAVY},
        {"x": 26.2, "w": 23.0, "title": "(2) Exact Lattice DP Optimization", "hero": True, "edge": TEAL, "hdr": TEAL, "fg": "#ffffff"},
        {"x": 52.6, "w": 22.0, "title": "(3) Stochastic Digital Twin (SimPy)", "hero": False, "edge": "#94a3b8", "hdr": "#e8eef5", "fg": NAVY},
        {"x": 77.8, "w": 21.4, "title": "(4) Clustered Inference", "hero": False, "edge": "#94a3b8", "hdr": "#e8eef5", "fg": NAVY},
    ]

    for c in cards:
        fc = "#f4fbfa" if c["hero"] else "#f8fafc"
        lw = 1.9 if c["hero"] else 1.2
        outer = patches.FancyBboxPatch((c["x"], 5.2), c["w"], 31.8, boxstyle="round,pad=0.35,rounding_size=0.9", fc=fc, ec=c["edge"], lw=lw, zorder=1)
        ax.add_patch(outer)
        hdr = patches.FancyBboxPatch((c["x"] + 0.1, 33.4), c["w"] - 0.2, 3.4, boxstyle="round,pad=0.2,rounding_size=0.6", fc=c["hdr"], ec="none", zorder=2)
        ax.add_patch(hdr)
        ax.text(c["x"] + c["w"] / 2, 35.1, c["title"], color=c["fg"], fontsize=8.8, fontweight="bold", ha="center", va="center", zorder=3)

    # ---- Card 1: Kinematics ----
    x1 = cards[0]["x"]
    box1a = patches.FancyBboxPatch((x1 + 0.8, 20.6), 20.4, 11.8, boxstyle="round,pad=0.2,rounding_size=0.5", fc="#ffffff", ec="#cbd5e1", lw=0.8, zorder=2)
    ax.add_patch(box1a)
    ax.text(x1 + 2.0, 30.8, "Azure Kinect", fontsize=7.6, fontweight="bold", color=NAVY)
    ax.add_patch(patches.FancyBboxPatch((x1 + 1.8, 29.0), 2.8, 1.1, boxstyle="round,pad=0.1,rounding_size=0.2", fc="#0f172a", ec="#334155", zorder=4))
    ax.plot([x1 + 4.6, x1 + 9.4], [29.55, 29.55], color="#94a3b8", ls="--", lw=0.8, zorder=3)
    ax.plot([x1 + 4.6, x1 + 9.2], [29.55, 25.0], color="#94a3b8", ls="--", lw=0.8, zorder=3)
    ax.text(x1 + 6.9, 28.0, r"$\alpha = 9.65^\circ$" + "\n" + r"or $24.35^\circ$", fontsize=6.4, color=SLATE_TEXT, ha="center", va="center", fontstyle="italic", zorder=4)
    # Stylized skeleton
    sx, sy = x1 + 10.6, 26.8
    ax.add_patch(patches.Circle((sx, sy + 3.4), 0.55, fc="#ffffff", ec=NAVY, lw=1.3, zorder=4))
    ax.plot([sx, sx - 0.5, sx - 0.7], [sy + 2.85, sy + 1.4, sy - 0.1], color=NAVY, lw=2.0, solid_capstyle="round", zorder=4)
    ax.plot([sx - 0.7, sx - 1.2], [sy - 0.1, sy - 2.3], color=NAVY, lw=1.6, solid_capstyle="round", zorder=4)
    ax.plot([sx - 0.7, sx - 0.1], [sy - 0.1, sy - 2.3], color=NAVY, lw=1.6, solid_capstyle="round", zorder=4)
    ax.plot([sx - 0.3, sx + 1.6, sx + 3.4], [sy + 2.2, sy + 1.5, sy + 1.8], color=AMBER, lw=1.6, solid_capstyle="round", zorder=4)
    ax.add_patch(patches.Circle((sx + 3.5, sy + 1.8), 0.28, fc=TEAL, ec=NAVY, lw=0.8, zorder=5))
    ax.add_patch(patches.Rectangle((x1 + 15.0, sy + 0.5), 4.6, 1.3, fc="#e2e8f0", ec=NAVY, lw=0.9, zorder=3))
    ax.plot([x1 + 15.5, x1 + 15.5], [sy + 0.5, sy - 1.8], color="#64748b", lw=1.1, zorder=3)
    ax.plot([x1 + 19.1, x1 + 19.1], [sy + 0.5, sy - 1.8], color="#64748b", lw=1.1, zorder=3)
    ax.text(x1 + 11.0, 21.8, f"HA4M: 217 trials · 642,268 frames · {n_elig}/{n_tot_ops} elig. ops (c ≥ 0.67)", fontsize=6.15, color=NAVY, ha="center", va="center", zorder=4)

    box1b = patches.FancyBboxPatch((x1 + 0.8, 11.4), 20.4, 8.2, boxstyle="round,pad=0.2,rounding_size=0.5", fc="#ffffff", ec="#cbd5e1", lw=0.8, zorder=2)
    ax.add_patch(box1b)
    ax.text(x1 + 11.0, 18.2, f"Empirical Operator–Task Matrices ({n_elig} × 17)", fontsize=7.3, fontweight="bold", color=NAVY, ha="center", zorder=4)
    # Small colored tiles
    cols_blue = ["#dbeafe", "#93c5fd", "#60a5fa", "#3b82f6"]
    cols_orng = ["#ffedd5", "#fdba74", "#fb923c", "#ea580c"]
    for r in range(3):
        for col_i in range(4):
            ax.add_patch(patches.Rectangle((x1 + 2.2 + col_i * 1.8, 13.7 + r * 1.15), 1.65, 1.0, fc=cols_blue[(r + col_i) % 4], ec="#ffffff", lw=0.5, zorder=3))
            ax.add_patch(patches.Rectangle((x1 + 12.2 + col_i * 1.8, 13.7 + r * 1.15), 1.65, 1.0, fc=cols_orng[(r * 2 + col_i) % 4], ec="#ffffff", lw=0.5, zorder=3))
    ax.text(x1 + 5.8, 12.35, "t[w, j] Duration [s]", fontsize=6.6, fontweight="bold", color=NAVY, ha="center", zorder=4)
    ax.text(x1 + 15.8, 12.35, "E[w, j] RULA & HAE", fontsize=6.6, fontweight="bold", color=AMBER, ha="center", zorder=4)

    # Split pills
    ax.add_patch(patches.FancyBboxPatch((x1 + 0.9, 6.2), 9.6, 3.8, boxstyle="round,pad=0.15,rounding_size=0.4", fc="#eff6ff", ec=NAVY, lw=0.9, zorder=2))
    ax.text(x1 + 5.7, 8.8, "60% Train Split", fontsize=6.9, fontweight="bold", color=NAVY, ha="center", zorder=4)
    ax.text(x1 + 5.7, 7.2, "144 trials → DP Opt.", fontsize=6.3, color=NAVY, ha="center", zorder=4)

    ax.add_patch(patches.FancyBboxPatch((x1 + 11.4, 6.2), 9.8, 3.8, boxstyle="round,pad=0.15,rounding_size=0.4", fc="#f8fafc", ec="#475569", lw=0.9, ls="--", zorder=2))
    ax.text(x1 + 16.3, 8.8, "40% Held-Out", fontsize=6.9, fontweight="bold", color="#334155", ha="center", zorder=4)
    ax.text(x1 + 16.3, 7.2, "73 trials (strict)", fontsize=6.3, color="#475569", ha="center", zorder=4)

    # ---- Card 2: Exact DP (Hero) ----
    x2 = cards[1]["x"]
    ax.text(x2 + 11.5, 31.8, "Core Contribution: Exact Optimality over Distributive Lattice J(P)", fontsize=6.9, fontstyle="italic", fontweight="bold", color=TEAL, ha="center", zorder=4)
    box2a = patches.FancyBboxPatch((x2 + 0.8, 18.2), 21.4, 12.4, boxstyle="round,pad=0.2,rounding_size=0.5", fc="#ffffff", ec="#99f6e4", lw=1.0, zorder=2)
    ax.add_patch(box2a)
    # Lattice nodes & paths
    l_pts = [(x2 + 2.4, 26.2), (x2 + 6.4, 28.4), (x2 + 6.4, 26.2), (x2 + 6.4, 24.0),
             (x2 + 10.6, 28.4), (x2 + 10.6, 26.2), (x2 + 10.6, 24.0),
             (x2 + 14.8, 28.4), (x2 + 14.8, 26.2), (x2 + 14.8, 24.0), (x2 + 19.8, 26.2)]
    light_edges = [(0, 1), (0, 3), (1, 4), (1, 5), (2, 4), (2, 6), (3, 5), (3, 6), (4, 7), (4, 8), (5, 8), (6, 8), (6, 9), (7, 10), (9, 10)]
    for u, v in light_edges:
        ax.plot([l_pts[u][0], l_pts[v][0]], [l_pts[u][1], l_pts[v][1]], color="#99f6e4", lw=1.1, zorder=3)
    hero_path = [(0, 2), (2, 5), (5, 7), (7, 10)]
    for u, v in hero_path:
        ax.plot([l_pts[u][0], l_pts[v][0]], [l_pts[u][1], l_pts[v][1]], color=TEAL, lw=2.3, zorder=4)
    hero_nodes = {0: r"$\emptyset$", 2: r"$I_1$", 5: r"$I_3$", 7: r"$I_5$", 10: r"$V$"}
    for idx, (nx, ny) in enumerate(l_pts):
        if idx in hero_nodes:
            ax.add_patch(patches.Circle((nx, ny), 0.95, fc=TEAL, ec="#042f2e", lw=0.8, zorder=5))
            ax.text(nx, ny, hero_nodes[idx], color="#ffffff", fontsize=6.9, fontweight="bold", ha="center", va="center", zorder=6)
        else:
            ax.add_patch(patches.Circle((nx, ny), 0.6, fc="#f0fdfa", ec=TEAL_MID, lw=0.9, zorder=4))
    ax.text(x2 + 11.5, 21.4, r"$\emptyset \subset I_1 \subset \dots \subset I_6 = V$ (75 ideals, 22 edges on seed 0)", fontsize=6.6, fontweight="bold", color=NAVY, ha="center", zorder=4)
    ax.text(x2 + 11.5, 19.6, "401,307 station maps × 720 perms = 288.9M states (75–110 cross-fit)", fontsize=5.95, color=SLATE_TEXT, ha="center", zorder=4)

    box2b = patches.FancyBboxPatch((x2 + 0.8, 6.2), 21.4, 10.8, boxstyle="round,pad=0.2,rounding_size=0.5", fc="#ffffff", ec="#99f6e4", lw=1.0, zorder=2)
    ax.add_patch(box2b)
    ax.text(x2 + 11.5, 15.7, "Five Balancing Formulations", fontsize=7.4, fontweight="bold", color=NAVY, ha="center", zorder=4)
    # Formula pills (zorder=3)
    ax.add_patch(patches.FancyBboxPatch((x2 + 1.5, 12.6), 5.8, 2.1, boxstyle="round,pad=0.1,rounding_size=0.3", fc="#f1f5f9", ec="#94a3b8", lw=0.8, zorder=3))
    ax.text(x2 + 4.4, 13.65, "M1: min Cmax", fontsize=6.3, fontweight="bold", color=NAVY, ha="center", va="center", zorder=4)
    ax.add_patch(patches.FancyBboxPatch((x2 + 8.1, 12.6), 5.6, 2.1, boxstyle="round,pad=0.1,rounding_size=0.3", fc="#f1f5f9", ec="#94a3b8", lw=0.8, zorder=3))
    ax.text(x2 + 10.9, 13.65, "M2 / M2v", fontsize=6.3, fontweight="bold", color=NAVY, ha="center", va="center", zorder=4)
    ax.add_patch(patches.FancyBboxPatch((x2 + 14.4, 12.6), 7.1, 2.1, boxstyle="round,pad=0.1,rounding_size=0.3", fc="#fef3c7", ec=AMBER, lw=0.9, zorder=3))
    ax.text(x2 + 17.95, 13.65, r"M3($\varepsilon$): Peak E", fontsize=6.3, fontweight="bold", color=AMBER, ha="center", va="center", zorder=4)

    ax.add_patch(patches.FancyBboxPatch((x2 + 1.5, 9.6), 20.0, 2.2, boxstyle="round,pad=0.1,rounding_size=0.35", fc=TEAL, ec="#042f2e", lw=0.8, zorder=3))
    ax.text(x2 + 11.5, 10.7, r"Post-hoc M4($\varepsilon$): $\Sigma [(E_k/5)^8 + \mathrm{dose}_k/5]$", fontsize=6.7, fontweight="bold", color="#ffffff", ha="center", va="center", zorder=4)

    ax.text(x2 + 11.5, 8.2, f"Exact DP (M1–M3, Table 3): {dp_ms:.0f} ms median/crew", fontsize=6.6, fontweight="bold", color=TEAL, ha="center", zorder=4)
    ax.text(x2 + 11.5, 6.85, f"100% global optimum (vs. {ga_opt_lo:.0f}%–{ga_opt_hi:.0f}% for memetic GA)", fontsize=6.05, color=SLATE_TEXT, ha="center", zorder=4)

    # ---- Card 3: Digital Twin ----
    x3 = cards[2]["x"]
    box3a = patches.FancyBboxPatch((x3 + 0.8, 19.6), 20.4, 12.8, boxstyle="round,pad=0.2,rounding_size=0.5", fc="#ffffff", ec="#cbd5e1", lw=0.8, zorder=2)
    ax.add_patch(box3a)
    ax.text(x3 + 11.0, 31.0, "6-Station Serial Line · Finite Buffers (B = 2)", fontsize=7.1, fontweight="bold", color=NAVY, ha="center", zorder=4)
    for s_idx in range(6):
        sx_b = x3 + 1.65 + s_idx * 3.18
        fc_s = TEAL if s_idx == 5 else NAVY
        ax.add_patch(patches.FancyBboxPatch((sx_b, 27.1), 2.1, 2.3, boxstyle="round,pad=0.1,rounding_size=0.25", fc=fc_s, ec="none", zorder=3))
        ax.text(sx_b + 1.05, 28.25, f"S{s_idx+1}", color="#ffffff", fontsize=6.8, fontweight="bold", ha="center", va="center", zorder=4)
        if s_idx < 5:
            ax.add_patch(patches.Rectangle((sx_b + 2.35, 27.75), 0.62, 1.0, fc="#f1f5f9", ec="#64748b", lw=0.7, zorder=3))
            ax.text(sx_b + 2.66, 28.25, "=", color="#64748b", fontsize=6.0, ha="center", va="center", zorder=4)
    ax.add_patch(patches.FancyBboxPatch((x3 + 1.5, 20.8), 19.0, 4.7, boxstyle="round,pad=0.15,rounding_size=0.35", fc="#f8fafc", ec="#cbd5e1", lw=0.8, zorder=3))
    ax.text(x3 + 11.0, 24.0, "Event-Equiv. Recursion (Exact SimPy)", fontsize=6.8, fontweight="bold", color=NAVY, ha="center", zorder=4)
    ax.text(x3 + 11.0, 22.0, "Blocking, starvation & CRN · 2,000 + 200 jobs", fontsize=6.0, color=SLATE_TEXT, ha="center", zorder=4)

    box3b = patches.FancyBboxPatch((x3 + 0.8, 6.2), 20.4, 12.2, boxstyle="round,pad=0.2,rounding_size=0.5", fc="#ffffff", ec="#cbd5e1", lw=0.8, zorder=2)
    ax.add_patch(box3b)
    ax.text(x3 + 11.0, 16.9, "Out-of-Sample Evaluation Protocol", fontsize=7.2, fontweight="bold", color=NAVY, ha="center", zorder=4)
    ax.text(x3 + 1.4, 14.3, "Cross-fit (post-hoc):", fontsize=6.0, fontweight="bold", color="#1e293b", zorder=4)
    ax.text(x3 + 8.7, 14.3, "10 splits × 300 crews × 5 reps", fontsize=5.85, color="#1e293b", zorder=4)
    ax.text(x3 + 1.4, 12.0, "Trace-driven:", fontsize=6.0, fontweight="bold", color="#1e293b", zorder=4)
    ax.text(x3 + 6.4, 12.0, "Held-out durations & RULA only", fontsize=5.85, color="#1e293b", zorder=4)
    ax.text(x3 + 1.4, 9.7, "Rotation (M3):", fontsize=6.0, fontweight="bold", color="#1e293b", zorder=4)
    ax.text(x3 + 6.8, 9.7, "4 periods × 500 jobs (300 crews)", fontsize=5.85, color="#1e293b", zorder=4)
    ax.text(x3 + 11.0, 7.3, "Receives held-out traces directly from Stage (1)", fontsize=6.05, fontstyle="italic", color=TEAL, ha="center", zorder=4)

    # ---- Card 4: Inference ----
    x4 = cards[3]["x"]
    box4a = patches.FancyBboxPatch((x4 + 0.8, 19.6), 19.8, 12.8, boxstyle="round,pad=0.2,rounding_size=0.5", fc="#ffffff", ec="#cbd5e1", lw=0.8, zorder=2)
    ax.add_patch(box4a)
    ax.text(x4 + 10.7, 31.0, "Owen (2007) Pigeonhole (R = 2,000)", fontsize=7.0, fontweight="bold", color=NAVY, ha="center")
    xs = np.linspace(x4 + 2.2, x4 + 17.5, 80)
    mu_p = x4 + 9.2
    y_pig = 23.6 + 4.4 * np.exp(-0.5 * ((xs - mu_p) / 2.2) ** 2)
    y_nai = 23.6 + 6.0 * np.exp(-0.5 * ((xs - mu_p) / 0.52) ** 2)
    ax.fill_between(xs, 23.6, y_pig, color="#ccfbf1", alpha=0.85, zorder=2)
    ax.plot(xs, y_pig, color=TEAL, lw=1.2, zorder=3)
    ax.fill_between(xs, 23.6, y_nai, color="#fed7aa", alpha=0.75, zorder=3)
    ax.plot(xs, y_nai, color=AMBER, lw=1.0, zorder=4)
    ax.plot([x4 + 1.8, x4 + 19.2], [23.6, 23.6], color="#64748b", lw=0.8)
    ax.plot([x4 + 15.8, x4 + 15.8], [23.6, 30.2], color=AMBER, ls="--", lw=1.2)
    ax.text(x4 + 16.4, 29.8, r"$\Delta = 0$", fontsize=6.5, fontweight="bold", color=AMBER)
    ax.text(x4 + 2.2, 28.4, "Naive (invalid)", fontsize=6.2, fontweight="bold", color=AMBER)
    ax.text(x4 + 2.2, 26.8, "Pigeonhole", fontsize=6.2, fontweight="bold", color=TEAL)
    ax.errorbar([mu_p], [22.2], xerr=[[3.6], [3.6]], fmt="o", ms=4.2, color=TEAL, lw=1.5, capsize=3.0)
    ax.text(x4 + 10.7, 20.5, f"{cov_pig:.1f}% Coverage (vs. {cov_naive:.1f}% Naive)", fontsize=6.4, fontweight="bold", color=TEAL, ha="center")

    box4b = patches.FancyBboxPatch((x4 + 0.8, 6.2), 19.8, 12.2, boxstyle="round,pad=0.2,rounding_size=0.5", fc="#ffffff", ec="#cbd5e1", lw=0.8, zorder=2)
    ax.add_patch(box4b)
    ax.text(x4 + 10.7, 17.0, "Post-hoc Cross-fit Outcomes (M4, ε = 0.10)", fontsize=6.55, fontweight="bold", color=NAVY, ha="center")
    ax.text(x4 + 10.7, 14.9, f"ΔEmax = {dE_m4:+.3f} RULA (equal to M3)", fontsize=6.6, fontweight="bold", color=TEAL, ha="center")
    ax.text(x4 + 10.7, 13.0, f"ΔDose = {dDose_m4:+.2f} s/job", fontsize=6.6, fontweight="bold", color=TEAL, ha="center")
    ax.text(x4 + 10.7, 11.1, f"ΔTime RULA ≥ 5 = {dHAE_m4:+.2f} pp (−7.1% thr.)", fontsize=6.55, fontweight="bold", color=TEAL, ha="center")
    ax.text(x4 + 10.7, 9.2, f"M2 smoothing: {dE_m2:+.3f} RULA (zero gain)", fontsize=6.15, color=SLATE_TEXT, ha="center")
    ax.text(x4 + 10.7, 7.35, f"Naive rotation vs. M3: {rot_thr:+.1f}% throughput", fontsize=6.2, fontweight="bold", color=AMBER, ha="center")

    # ---- Inter-stage Arrows ----
    arrow_specs = [
        (23.15, 25.85, "t, E", "Train only", NAVY),
        (49.55, 52.25, r"$(\pi^*, S^*)$", "Per crew", TEAL),
        (74.95, 77.45, "Held-out", "Δ metrics", SLATE_TEXT),
    ]
    for xs_a, xe_a, top_lbl, bot_lbl, col_a in arrow_specs:
        xm = (xs_a + xe_a) / 2
        ax.annotate("", xy=(xe_a, 23.0), xytext=(xs_a, 23.0),
                    arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.3", color=col_a, lw=1.9))
        ax.text(xm, 24.4, top_lbl, fontsize=6.8, fontweight="bold", color=col_a, ha="center")
        ax.text(xm, 21.1, bot_lbl, fontsize=6.0, fontstyle="italic", color=col_a, ha="center")

    # ---- Bottom Bypass Dashed Path (73 held-out trials -> SimPy) ----
    x_by_start = x1 + 16.3
    x_by_end = x3 + 11.0
    ax.plot([x_by_start, x_by_start, x_by_end], [6.0, 2.2, 2.2], color="#475569", ls="--", lw=1.25, zorder=1)
    ax.annotate("", xy=(x_by_end, 6.0), xytext=(x_by_end, 2.2),
                arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.32", color="#475569", ls="--", lw=1.25))
    ax.add_patch(patches.FancyBboxPatch((33.5, 0.8), 32.0, 2.6, boxstyle="round,pad=0.2,rounding_size=0.45", fc="#ffffff", ec="#94a3b8", lw=0.9, zorder=3))
    ax.text(49.5, 2.1, "Held-Out Trials (73): used exclusively for evaluation in SimPy (zero leakage)", fontsize=6.8, fontweight="bold", color="#334155", ha="center", va="center", zorder=4)

    plt.tight_layout(pad=0.15)
    for ext in ("png", "pdf"):
        fig.savefig(f"paper/figures/fig0_framework.{ext}", bbox_inches="tight", pad_inches=0.05)
        fig.savefig(f"results/stage7_figures/fig0_framework.{ext}", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)
    print("Generated fig0_framework.{png,pdf}")


# ==============================================================================
# FIGURE 2: Task Durations & Canonical Action Levels (fig1_skeleton_rula_timeseries)
# ==============================================================================
def make_fig1_tasks():
    df = pd.read_csv("results/stage3_segments/per_operation_summary.csv")
    dp = pd.read_parquet("results/stage4_dp/dp_allocations_1000crews.parquet")
    op9_bind_pct = 100.0 * float(dp[dp.method == "M1"]["is_op9_binding"].mean())
    op9_row = df[df["operation_name"] == "9"].iloc[0]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 4.55), dpi=300, gridspec_kw={"width_ratios": [1.12, 1.0], "wspace": 0.34})
    x = np.arange(len(df))
    ops = df["operation_name"].tolist()

    # Panel (a)
    bar_cols = [NAVY if o == "9" else SLATE_BAR for o in ops]
    bars = ax1.bar(x, df["train_mean_dur_s"], width=0.58, yerr=df["train_std_dur_s"],
                   color=bar_cols, edgecolor=NAVY, linewidth=0.55,
                   error_kw=dict(ecolor="#334155", elinewidth=0.95, capsize=2.3, capthick=0.8), zorder=3)
    ax1_r = ax1.twinx()
    y_rula = df["train_mean_rula"].to_numpy()
    sd_rula = df["train_std_rula"].to_numpy()
    ax1_r.fill_between(x, y_rula - sd_rula, y_rula + sd_rula, color="#fed7aa", alpha=0.30, zorder=2)
    ax1_r.plot(x, y_rula, "-o", color=AMBER, lw=1.8, ms=4.5, mfc=AMBER, mec="#ffffff", mew=0.6, label="Mean RULA score (± SD)", zorder=4)

    ax1.set_ylim(0, 50)
    ax1_r.set_ylim(2.2, 6.5)
    ax1.set_xticks(x)
    ax1.set_xticklabels(ops, rotation=42, ha="right")
    ax1.set_xlabel("Assembly operation (17 tasks)", labelpad=6)
    ax1.set_ylabel("Mean duration [s] (train, n = 144 trials)", color=NAVY)
    ax1_r.set_ylabel("Mean RULA exposure (train, n = 144 trials)", color=AMBER)
    ax1.tick_params(axis="y", colors=NAVY)
    ax1_r.tick_params(axis="y", colors=AMBER)
    ax1.grid(axis="y", color=GRID_COL, ls="--", lw=0.65, alpha=0.75, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1_r.spines["top"].set_visible(False)

    op9_x = ops.index("9")
    ax1.annotate(
        f"Op 9 bottleneck: {op9_row.train_mean_dur_s:.2f} ± {op9_row.train_std_dur_s:.2f} s\n(binding in {op9_bind_pct:.0f}% of lower bounds)",
        xy=(op9_x - 0.12, 23.8), xytext=(4.8, 39.5),
        ha="center", fontsize=8.3, fontweight="bold", color=NAVY,
        arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.25, connectionstyle="arc3,rad=-0.18"),
        zorder=5,
    )
    # Combined legend above panel (a)
    h1 = patches.Patch(facecolor=SLATE_BAR, edgecolor=NAVY, lw=0.6, label="Mean duration [s] (± SD)")
    h2 = plt.Line2D([0], [0], color=AMBER, lw=1.8, marker="o", ms=4.5, label="Mean RULA score (± SD)")
    ax1.legend(handles=[h1, h2], loc="upper center", bbox_to_anchor=(0.5, 1.13), ncol=2, frameon=False, fontsize=8.6)
    ax1.text(-0.10, 1.07, "(a)", transform=ax1.transAxes, fontsize=11.0, fontweight="bold", color="#0f172a")

    # Panel (b)
    al2 = df["pct_al2"].to_numpy()
    al3 = df["pct_al3"].to_numpy()
    al4 = df["pct_al4"].to_numpy()
    ax2.bar(x, al2, width=0.58, color=SLATE_LIGHT, label="AL2 (3–4): Investigate", zorder=3)
    ax2.bar(x, al3, width=0.58, bottom=al2, color=AMBER_LIGHT, label="AL3 (5–6): Change soon", zorder=3)
    ax2.bar(x, al4, width=0.58, bottom=al2 + al3, color=NAVY, label="AL4 (7): Change immediately", zorder=3)

    ax2.set_ylim(0, 108)
    ax2.set_xticks(x)
    ax2.set_xticklabels(ops, rotation=42, ha="right")
    ax2.set_xlabel("Assembly operation (17 tasks)", labelpad=6)
    ax2.set_ylabel("Posture action-level share [%]\n(pooled train + held-out scorable frames)")
    ax2.grid(axis="y", color=GRID_COL, ls="--", lw=0.65, alpha=0.75, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.14), ncol=3, frameon=False, fontsize=7.6, columnspacing=0.9, handlelength=1.4)
    ax2.text(0.50, 1.015, "Structural floor AL1 (1–2) = 0% (standing trunk ≥ 2, muscle-use +1)",
             transform=ax2.transAxes, ha="center", va="bottom", fontsize=7.6, fontstyle="italic", color=SLATE_TEXT)
    ax2.text(-0.10, 1.07, "(b)", transform=ax2.transAxes, fontsize=11.0, fontweight="bold", color="#0f172a")

    for ext in ("png", "pdf"):
        fig.savefig(f"paper/figures/fig1_skeleton_rula_timeseries.{ext}", bbox_inches="tight", pad_inches=0.06)
        fig.savefig(f"results/stage7_figures/fig1_skeleton_rula_timeseries.{ext}", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print("Generated fig1_skeleton_rula_timeseries.{png,pdf}")


# ==============================================================================
# FIGURE 3: Throughput vs. High Posture Trade-off (fig5_frontier)
# ==============================================================================
def make_fig5_frontier():
    ft = pd.read_csv("results/stage8_v4/final_method_table.csv").set_index("method")
    eff = json.load(open("results/stage8_v4/v5_eff_contrasts.json", encoding="utf8"))["M4_0.00"]

    m2_t, m2_h = _parse_est_ci(ft.loc["M2", "d_thr"]), _parse_est_ci(ft.loc["M2", "d_HAE_pooled"])
    m3_t, m3_h = _parse_est_ci(ft.loc["M3_0.10", "d_thr"]), _parse_est_ci(ft.loc["M3_0.10", "d_HAE_pooled"])
    m40_t = (100 * eff["thr"]["est"], 100 * eff["thr"]["lo"], 100 * eff["thr"]["hi"])
    m40_h = (100 * eff["HAE_pooled"]["est"], 100 * eff["HAE_pooled"]["lo"], 100 * eff["HAE_pooled"]["hi"])
    m45_t, m45_h = _parse_est_ci(ft.loc["M4_0.05", "d_thr"]), _parse_est_ci(ft.loc["M4_0.05", "d_HAE_pooled"])
    m41_t, m41_h = _parse_est_ci(ft.loc["M4_0.10", "d_thr"]), _parse_est_ci(ft.loc["M4_0.10", "d_HAE_pooled"])
    m41_d = _parse_est_ci(ft.loc["M4_0.10", "d_dose"])[0]

    fig, ax = plt.subplots(figsize=(7.4, 4.85), dpi=300)
    ax.axhline(0, color="#64748b", ls=":", lw=1.0, zorder=1)
    ax.axvline(0, color="#64748b", ls=":", lw=1.0, zorder=1)
    ax.grid(True, color=GRID_COL, ls="--", lw=0.65, alpha=0.65, zorder=0)

    # Frontier connector
    px = [0.0, m40_t[0], m45_t[0], m41_t[0]]
    py = [0.0, m40_h[0], m45_h[0], m41_h[0]]
    ax.plot(px, py, "--", color=TEAL, lw=2.0, label="Joins point estimates", zorder=2)

    pts = [
        (m2_t, m2_h, "#475569", "o", 6.8, "M2 (smoothing)", (-2.3, 1.0)),
        (m3_t, m3_h, AMBER, "D", 7.2, "M3(0.10)", (-1.45, 0.38)),
        (m40_t, m40_h, TEAL, "o", 6.8, "M4(0.00) (post-hoc)", (1.6, -0.58)),
        (m45_t, m45_h, TEAL, "o", 6.8, "M4(0.05) (post-hoc)", (1.85, -0.52)),
        (m41_t, m41_h, NAVY, "o", 7.8, "M4(0.10) (post-hoc)", (2.15, -0.52)),
    ]
    for tx, hy, col, mk, ms, lbl, offs in pts:
        ax.errorbar(tx[0], hy[0], xerr=[[tx[0] - tx[1]], [tx[2] - tx[0]]], yerr=[[hy[0] - hy[1]], [hy[2] - hy[0]]],
                    fmt=mk, color=col, mfc=col, mec="#ffffff", mew=0.9, ms=ms, lw=1.4, capsize=3.2, zorder=4)
        ax.text(tx[0] + offs[0], hy[0] + offs[1], lbl, fontsize=8.4, fontweight="bold", color=col, ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.12", fc="#ffffff", ec="none", alpha=0.82), zorder=5)

    ax.scatter([0], [0], marker="s", s=58, fc="#0f172a", ec="#ffffff", lw=0.9, zorder=5)
    ax.text(0.28, 0.42, "M1 (baseline)", fontsize=8.8, fontweight="bold", color="#0f172a", ha="left", va="bottom", zorder=5)

    ax.text(-14.4, 2.25, "↑ Higher postural strain (harmful)", fontsize=8.4, fontstyle="italic", color=AMBER, ha="left")
    ax.text(-14.4, -9.55, "↓ Lower postural strain (desirable)", fontsize=8.4, fontstyle="italic", color=TEAL, ha="left")
    ax.text(-14.4, -7.85, f"M4(0.10) gain:\n{m41_h[0]:+.2f} pp time ≥ 5\n{m41_d:+.2f} s/job dose", fontsize=8.1, fontweight="bold", color=NAVY, ha="left", va="center",
            bbox=dict(boxstyle="round,pad=0.25", fc="#ffffff", ec=GRID_COL, lw=0.8, alpha=0.92), zorder=5)

    ax.set_xlim(-15.0, 3.0)
    ax.set_ylim(-10.1, 3.0)
    ax.set_xlabel("Change in simulated throughput vs. M1 [%]")
    ax.set_ylabel("Change in time at RULA ≥ 5 vs. M1 [pp]")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="lower right", frameon=True, facecolor="#ffffff", edgecolor=GRID_COL, fontsize=8.2)

    for ext in ("png", "pdf"):
        fig.savefig(f"paper/figures/fig5_frontier.{ext}", bbox_inches="tight", pad_inches=0.06)
        fig.savefig(f"results/stage7_figures/fig5_frontier.{ext}", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print("Generated fig5_frontier.{png,pdf}")


# ==============================================================================
# FIGURE 4: Owen Pigeonhole vs. Naive Bootstrap & Diagnostics (fig3_paired_differences_ci)
# ==============================================================================
def make_fig3_bootstrap():
    ci_data = json.load(open("results/stage6_bootstrap/primary_results_ci.json", encoding="utf8"))["comparisons"]["M3_0.10_minus_M1_PRIMARY"]["metrics"]["Delta_E_max"]
    g7 = json.load(open("results/stage6_bootstrap/g7_validation.json", encoding="utf8"))["primary_cell_actual_n25"]
    paired = pd.read_parquet("results/stage6_bootstrap/paired_differences.parquet")
    cdefs = json.load(open("results/stage4_dp/crew_definitions.json", encoding="utf8"))
    crews = np.array([c["crew_indices"] for c in cdefs], dtype=int)
    delta = paired["M3_0.10_minus_M1_PRIMARY_Delta_E_max"].to_numpy()

    # Run actual empirical pigeonhole & naive bootstrap replicate distributions (R=2,000)
    pig_res = V.pigeonhole(crews, 25, delta, B=2000, seed=2026)
    boot_pig = pig_res["rep"]
    rng_n = np.random.default_rng(2026)
    boot_naive = np.array([delta[rng_n.integers(0, len(delta), size=len(delta))].mean() for _ in range(2000)])

    pt_est = ci_data["point_estimate"]
    ci_pig = ci_data["ci_95"]
    ci_nai = ci_data["naive_contrast"]["naive_ci_95"]
    width_ratio = ci_data["naive_contrast"]["width_ratio_pigeonhole_to_naive"]
    diag = ci_data["pigeonhole_diagnostics"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.55), dpi=300, gridspec_kw={"wspace": 0.22})

    # Panel (a)
    ax1.hist(boot_pig, bins=32, density=True, color=TEAL, alpha=0.22, edgecolor=TEAL, linewidth=0.35, label=f"Owen pigeonhole (95% CI: [{ci_pig[0]:.3f}, {ci_pig[1]:.3f}])", zorder=2)
    ax1.hist(boot_naive, bins=18, density=True, color=AMBER, alpha=0.28, edgecolor=AMBER, linewidth=0.35, label=f"Naive crew bootstrap (95% CI: [{ci_nai[0]:.3f}, {ci_nai[1]:.3f}])", zorder=3)

    x_g1 = np.linspace(min(boot_pig) - 0.04, max(boot_pig) + 0.04, 300)
    ax1.plot(x_g1, gaussian_kde(boot_pig)(x_g1), color=TEAL, lw=1.7, zorder=4)
    x_g2 = np.linspace(min(boot_naive) - 0.02, max(boot_naive) + 0.02, 200)
    ax1.plot(x_g2, gaussian_kde(boot_naive)(x_g2), color=AMBER, lw=1.5, zorder=4)

    ax1.axvline(pt_est, color="#0f172a", ls="--", lw=1.35, label=f"Point estimate ({pt_est:.3f})", zorder=5)
    ax1.axvline(0.0, color=AMBER, ls=":", lw=1.6, label="Null effect (ΔEmax = 0)", zorder=5)

    # CI bars
    ax1.errorbar([pt_est], [1.9], xerr=[[pt_est - ci_pig[0]], [ci_pig[1] - pt_est]], fmt="o", ms=5.5, color=TEAL, mec="#ffffff", mew=0.9, lw=2.0, capsize=4.0, zorder=6)
    ax1.errorbar([pt_est], [4.5], xerr=[[pt_est - ci_nai[0]], [ci_nai[1] - pt_est]], fmt="s", ms=5.0, color=AMBER, mec="#ffffff", mew=0.8, lw=1.8, capsize=3.5, zorder=6)
    ax1.text(ci_pig[0] + 0.04, 3.0, f"{width_ratio:.1f}× wider CI", fontsize=8.4, fontweight="bold", color=TEAL)

    ax1.set_xlim(-0.62, 0.10)
    ax1.set_ylim(0, 44)
    ax1.set_xlabel(r"$\Delta E_{\max} = E_{\max}(M3(0.10)) - E_{\max}(M1)$ [RULA points]")
    ax1.set_ylabel("Bootstrap replicate density (R = 2,000)")
    ax1.grid(True, color=GRID_COL, ls="--", lw=0.65, alpha=0.65, zorder=0)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper left", frameon=False, fontsize=7.9)
    ax1.text(-0.08, 1.04, "(a)", transform=ax1.transAxes, fontsize=11.0, fontweight="bold", color="#0f172a")

    # Panel (b) - REV-S1: threshold line restricted to Positively weighted crews bar ONLY!
    cats = ["Positively weighted\ncrews", "Kish effective\nsample size (ESS)"]
    meds = [diag["pos_crews_median"], diag["ess_median"]]
    p5s = [diag["pos_crews_p5"], diag["ess_p5"]]
    xb = np.arange(2)
    bar_c = [NAVY, TEAL]
    bars = ax2.bar(xb, meds, width=0.38, color=bar_c, alpha=0.92, edgecolor="#0f172a", lw=0.6, zorder=3)
    ax2.errorbar(xb, meds, yerr=[np.array(meds) - np.array(p5s), [0.0, 0.0]], fmt="none", ecolor="#0f172a", elinewidth=1.4, capsize=4.5, capthick=1.3, label="5th percentile lower bound", zorder=4)

    # Restricted threshold bar ONLY across x = 0!
    thresh_line = ax2.plot([-0.30, 0.30], [30.0, 30.0], color=AMBER, ls="--", lw=1.7, label="Gate G7' threshold (pos. crews ≥ 30)", zorder=5)[0]

    for idx_b, (m_v, p_v, col_t) in enumerate(zip(meds, p5s, [NAVY, TEAL])):
        ax2.text(xb[idx_b], m_v + 1.5, f"Median: {m_v:.1f}\n(5th %tile: {p_v:.1f})",
                 ha="center", va="bottom", fontsize=8.4, fontweight="bold", color=col_t, zorder=5)

    # Inset box for Monte Carlo G7' validation
    cov_p = 100.0 * g7["pigeonhole_coverage"]
    cov_n = 100.0 * g7["naive_coverage"]
    deg_p = 100.0 * g7["degenerate_rate"]
    box_txt = f"Monte Carlo 95% CI coverage (G7'):\n• Pigeonhole: {cov_p:.1f}%\n• Naive: {cov_n:.1f}%\n• Degenerate: {deg_p:.3f}% (≤ 1%)"
    ax2.text(0.96, 0.72, box_txt, transform=ax2.transAxes, ha="right", va="top", fontsize=7.9, color="#1e293b",
             bbox=dict(boxstyle="round,pad=0.45", fc="#f8fafc", ec="#94a3b8", lw=0.9), zorder=5)

    ax2.set_xticks(xb)
    ax2.set_xticklabels(cats)
    ax2.set_xlim(-0.55, 1.55)
    ax2.set_ylim(0, 62)
    ax2.set_ylabel("Empirical bootstrap diagnostic (R = 2,000)")
    ax2.grid(axis="y", color=GRID_COL, ls="--", lw=0.65, alpha=0.65, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="upper right", frameon=False, fontsize=8.0)
    ax2.text(-0.08, 1.04, "(b)", transform=ax2.transAxes, fontsize=11.0, fontweight="bold", color="#0f172a")

    for ext in ("png", "pdf"):
        fig.savefig(f"paper/figures/fig3_paired_differences_ci.{ext}", bbox_inches="tight", pad_inches=0.06)
        fig.savefig(f"results/stage7_figures/fig3_paired_differences_ci.{ext}", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print("Generated fig3_paired_differences_ci.{png,pdf}")


# ==============================================================================
# FIGURE 5: 24-Configuration Robustness Forest Plot (fig6_forest)
# ==============================================================================
def make_fig6_forest():
    inf = json.load(open("results/stage8_v4/v4_inference.json", encoding="utf8"))
    ft = pd.read_csv("results/stage8_v4/final_method_table.csv").set_index("method")
    v6 = pd.read_csv("results/stage9_measurement/v6_summary.csv")

    B = {(c["group"], c["contrast"]): c for c in inf["B_heldout_by_split_or_dag"]}
    b = {c["contrast"]: c for c in inf["A_ablations"]}
    C = {c["group"]: c for c in inf["C_within_camera"]}

    rows = []
    # Group 1: Pre-specified primary (seed-0 single split analytic; sim noted in caption)
    c0 = B[("seed0_100", "M3_0.10 - M1")]
    rows.append(("Pre-specified primary (single split)", "M3(0.10), seed-0 split, 1,000 crews (analytic)", c0["mean"], c0["ci"][0], c0["ci"][1], "hero"))

    # Group 2: Cross-fit (post-hoc pooled)
    e_cf, lo_cf, hi_cf = _parse_est_ci(ft.loc["M3_0.10", "d_E_max"])
    rows.append(("Cross-fit (post-hoc pooled)", "M3(0.10), 10 splits, 3,000 crews", e_cf, lo_cf, hi_cf, "sig"))

    # Group 3: Other splits & DAG thresholds
    for i in range(1, 6):
        c = B[(f"seed{i}_100", "M3_0.10 - M1")]
        rows.append(("Other splits & DAG thresholds", f"Split seed {i}", c["mean"], c["ci"][0], c["ci"][1], "auto"))
    for g, lbl in (("seed0_99", "Train DAG at 99% agreement"), ("seed0_97", "Train DAG at 97% agreement")):
        c = B[(g, "M3_0.10 - M1")]
        rows.append(("Other splits & DAG thresholds", lbl, c["mean"], c["ci"][0], c["ci"][1], "auto"))

    # Group 4: Baselines, ablations & placebo
    abl_list = [
        ("M2 (sum of squares) vs. M1", "M2_sumT2 - M1"),
        ("M2v (variance) vs. M1", "M2_variance - M1"),
        ("Task partition only (operator-agnostic exposure)", "ABL_taskonly_poolE - M1"),
        ("Operator matching only (fixed M1 partition)", "ABL_opmatch_only - M1"),
        ("Shuffled-exposure placebo", "PLACEBO_shuffledE - M1"),
        ("Empirical-Bayes shrunk exposure", "M3_0.10_shrunkE - M1"),
    ]
    for lbl, k in abl_list:
        c = b[k]
        rows.append(("Baselines, ablations & placebo", lbl, c["mean"], c["ci"][0], c["ci"][1], "auto"))

    # Group 5: Camera confound controls (use consistent R=2,000 Owen stats from STAGE4P_DIAGNOSTICS)
    c_cam = b["CAM_M3_0.10 - CAM_M1"]
    rows.append(("Camera confound controls", "Camera-neutralized exposure", c_cam["mean"], c_cam["ci"][0], c_cam["ci"][1], "auto"))
    s4p = json.load(open("paper/pipeline_audit/STAGE4P_DIAGNOSTICS.json", encoding="utf8"))
    wc2 = s4p["within_camera_b2000"]
    for g in ("cam_124702712", "cam_99302712"):
        c_new = wc2[g]
        rows.append((
            "Camera confound controls",
            f"Crews within camera {g.split('_')[1]} ({c_new['n_ops']} operators)",
            c_new["delta_e_max"],
            c_new["ci_b2000"][0],
            c_new["ci_b2000"][1],
            "auto",
        ))

    # Group 6: RULA scoring variants
    v6_names = {
        "base": "Original scoring (muscle-use +1, max of sides)",
        "mu0": "Muscle-use term removed",
        "neck": "SDK neck offset (10°) removed",
        "mean": "Mean of left/right instead of max",
        "core": "Central 60% of each segment only",
        "best": "Muscle-use + neck offset removed, mean of sides",
    }
    for var, lbl in v6_names.items():
        r = v6[(v6["variant"] == var) & (v6["method"] == "M3_0.10")].iloc[0]
        e, lo, hi = _parse_est_ci(r["E_max"])
        rows.append(("RULA scoring variants", lbl, e, lo, hi, "auto"))

    fig, ax = plt.subplots(figsize=(9.8, 9.2), dpi=300)
    y = 0.0
    yticks, ylabels = [], []
    grp_order = []
    grouped = {}
    for g, lbl, e, lo, hi, tag in rows:
        if g not in grouped:
            grp_order.append(g)
            grouped[g] = []
        grouped[g].append((lbl, e, lo, hi, tag))

    for g in grp_order:
        ax.text(-0.69, y, g, fontsize=8.8, fontweight="bold", color=NAVY, va="center")
        y -= 0.92
        for lbl, e, lo, hi, tag in grouped[g]:
            is_sig = (hi < 0.0)
            if tag == "hero":
                col, mk, ms = TEAL, "D", 5.5
            elif is_sig:
                col, mk, ms = NAVY, "o", 4.6
            else:
                col, mk, ms = "#94a3b8", "o", 4.4

            ax.errorbar(e, y, xerr=[[e - lo], [hi - e]], fmt=mk, color=col, mfc=col, mec="#ffffff", mew=0.6,
                        ms=ms, lw=1.3, capsize=2.8, zorder=4)
            hi_str = "0.000" if abs(hi) < 0.0005 else f"{hi:+.3f}"
            ci_str = f"{e:+.3f} [{lo:+.3f}, {hi_str}]"
            fw = "bold" if (is_sig or tag == "hero") else "normal"
            tc = "#0f172a" if (is_sig or tag == "hero") else "#64748b"
            ax.text(0.84, y, ci_str, fontsize=8.0, fontweight=fw, color=tc, ha="left", va="center")
            yticks.append(y)
            ylabels.append(lbl)
            y -= 0.92
        y -= 0.55

    ax.axvline(0.0, color=AMBER, ls="--", lw=1.35, zorder=2)
    ax.axvline(0.80, color="#cbd5e1", ls="-", lw=0.8, zorder=1)
    ax.text(0.84, 0.72, r"$\Delta E_{\max}$ [95% CI]", fontsize=8.8, fontweight="bold", color="#0f172a", ha="left")

    ax.set_yticks(yticks)
    ax.set_yticklabels(ylabels, fontsize=8.1)
    ax.set_xlim(-0.72, 1.32)
    ax.set_ylim(y + 0.1, 1.35)
    ax.set_xlabel(r"$\Delta E_{\max}$ vs. M1 [RULA points] (negative = lower posture exposure)")
    ax.grid(axis="x", color=GRID_COL, ls="--", lw=0.6, alpha=0.65, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    leg_h = [
        plt.Line2D([0], [0], color=TEAL, marker="D", ms=5.5, lw=1.3, label="Pre-specified primary (95% CI excl. 0)"),
        plt.Line2D([0], [0], color=NAVY, marker="o", ms=4.8, lw=1.3, label="95% CI excludes 0"),
        plt.Line2D([0], [0], color="#94a3b8", marker="o", ms=4.6, lw=1.3, label="95% CI includes 0"),
    ]
    ax.legend(handles=leg_h, loc="upper center", bbox_to_anchor=(0.45, 1.055), ncol=3, frameon=False, fontsize=8.3)

    for ext in ("png", "pdf"):
        fig.savefig(f"paper/figures/fig6_forest.{ext}", bbox_inches="tight", pad_inches=0.06)
        fig.savefig(f"results/stage7_figures/fig6_forest.{ext}", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print("Generated fig6_forest.{png,pdf}")


if __name__ == "__main__":
    make_fig0_framework()
    make_fig1_tasks()
    make_fig5_frontier()
    make_fig3_bootstrap()
    make_fig6_forest()
    print("ALL 5 PUBLICATION FIGURES REGENERATED SUCCESSFULLY.")
