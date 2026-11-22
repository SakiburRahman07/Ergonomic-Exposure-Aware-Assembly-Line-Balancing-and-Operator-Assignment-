"""Generate Figure 1: End-to-End System Framework Architecture for IEOM Bangladesh 2026.
Strictly implements cs-paper-figure-skill and codex-paper-figure-skill principles:
- 4-stage pipeline: 3D Sensing -> Exact Lattice DP -> Digital Twin -> Clustered Inference
- Domain micro-schematics drawn inside each card (skeleton, poset lattice, tandem queue line, density CIs)
- Bounded 4-hue harmonious palette (Navy Blue, Emerald Green, Warm Amber, Royal Violet)
- Typography in Times New Roman / Serif, zero overlapping text, clear gutters and margins
- Generates 300-DPI PNG and vector PDF
"""
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.path import Path

def draw_skeleton_icon(ax, x0, y0, scale=1.0):
    """Draws a stylized biomechanical human skeleton performing assembly reach."""
    # Head
    head = patches.Circle((x0, y0 + 3.8 * scale), 0.55 * scale, fc='#3b82f6', ec='#1e3a8a', lw=1.2, zorder=5)
    ax.add_patch(head)
    # Neck & Torso (flexed forward 25 deg)
    trunk_x = [x0, x0 - 0.4 * scale, x0 - 0.8 * scale]
    trunk_y = [y0 + 3.2 * scale, y0 + 2.0 * scale, y0 + 0.5 * scale]
    ax.plot(trunk_x, trunk_y, color='#1e3a8a', lw=2.2 * scale, solid_capstyle='round', zorder=4)
    # Arms reaching forward to assembly workpiece
    arm_x = [x0 - 0.3 * scale, x0 + 0.8 * scale, x0 + 1.8 * scale]
    arm_y = [y0 + 2.6 * scale, y0 + 2.1 * scale, y0 + 2.3 * scale]
    ax.plot(arm_x, arm_y, color='#2563eb', lw=1.8 * scale, solid_capstyle='round', zorder=4)
    # Workpiece / table
    table = patches.Rectangle((x0 + 1.6 * scale, y0 + 1.0 * scale), 1.2 * scale, 1.2 * scale,
                              fc='#cbd5e1', ec='#475569', lw=1.0, zorder=3)
    ax.add_patch(table)
    # Legs (standing)
    leg_l_x = [x0 - 0.8 * scale, x0 - 0.7 * scale, x0 - 0.6 * scale]
    leg_l_y = [y0 + 0.5 * scale, y0 - 1.0 * scale, y0 - 2.5 * scale]
    leg_r_x = [x0 - 0.8 * scale, x0 - 0.4 * scale, x0 - 0.2 * scale]
    leg_r_y = [y0 + 0.5 * scale, y0 - 1.0 * scale, y0 - 2.5 * scale]
    ax.plot(leg_l_x, leg_l_y, color='#1e3a8a', lw=2.0 * scale, solid_capstyle='round', zorder=4)
    ax.plot(leg_r_x, leg_r_y, color='#1e3a8a', lw=2.0 * scale, solid_capstyle='round', zorder=4)
    # Azure Kinect camera sensor cone
    cam = patches.Polygon([[x0 - 2.6 * scale, y0 + 4.5 * scale],
                          [x0 - 2.2 * scale, y0 + 4.8 * scale],
                          [x0 - 2.2 * scale, y0 + 4.2 * scale]],
                          closed=True, fc='#0284c7', ec='#0369a1', lw=1.0, zorder=5)
    ax.add_patch(cam)
    # Sight line rays
    ax.plot([x0 - 2.2 * scale, x0 - 0.2 * scale], [y0 + 4.5 * scale, y0 + 2.8 * scale],
            color='#38bdf8', lw=1.0, ls=':', zorder=2)
    ax.plot([x0 - 2.2 * scale, x0 + 1.8 * scale], [y0 + 4.5 * scale, y0 + 1.6 * scale],
            color='#38bdf8', lw=1.0, ls=':', zorder=2)

def draw_lattice_icon(ax, x0, y0, scale=1.0):
    """Draws a stylized poset DAG and distributive order ideal lattice."""
    # Precedence DAG nodes
    nodes = [(x0 - 1.6 * scale, y0 + 1.5 * scale),
             (x0 - 1.6 * scale, y0 - 0.5 * scale),
             (x0 - 0.2 * scale, y0 + 2.0 * scale),
             (x0 - 0.2 * scale, y0 + 0.5 * scale),
             (x0 - 0.2 * scale, y0 - 1.0 * scale),
             (x0 + 1.3 * scale, y0 + 0.5 * scale)]
    # DAG edges
    edges = [(0, 2), (0, 3), (1, 3), (1, 4), (2, 5), (3, 5), (4, 5)]
    for u, v in edges:
        ax.annotate("", xy=nodes[v], xytext=nodes[u],
                    arrowprops=dict(arrowstyle="-|>", color="#059669", lw=1.2 * scale, mutation_scale=8 * scale))
    for i, (nx, ny) in enumerate(nodes):
        c = patches.Circle((nx, ny), 0.32 * scale, fc='#ecfdf5', ec='#059669', lw=1.2 * scale, zorder=5)
        ax.add_patch(c)
        ax.text(nx, ny, str(i+1), color='#065f46', fontsize=6 * scale, fontweight='bold', ha='center', va='center', zorder=6)
    # Order ideal set bracket notation
    ax.text(x0, y0 - 2.2 * scale, r"$\emptyset \subset I_1 \dots \subset I_6 = V$",
            color='#065f46', fontsize=7.5 * scale, fontweight='bold', ha='center', va='center')

def draw_digital_twin_icon(ax, x0, y0, scale=1.0):
    """Draws a stylized 6-station tandem line with intermediate buffer queues."""
    stations = [(x0 - 1.8 * scale, y0 + 0.8 * scale),
                (x0 - 0.6 * scale, y0 + 0.8 * scale),
                (x0 + 0.6 * scale, y0 + 0.8 * scale),
                (x0 + 1.8 * scale, y0 + 0.8 * scale)]
    # Stations
    for i, (sx, sy) in enumerate(stations):
        box = patches.FancyBboxPatch((sx - 0.35 * scale, sy - 0.45 * scale), 0.7 * scale, 0.9 * scale,
                                     boxstyle="round,pad=0.1,rounding_size=0.15",
                                     fc='#ffedd5', ec='#ea580c', lw=1.2 * scale, zorder=4)
        ax.add_patch(box)
        ax.text(sx, sy, f"S{i+1}", color='#9a3412', fontsize=6.5 * scale, fontweight='bold', ha='center', va='center', zorder=5)
    # Intermediate buffers (B=2)
    for i in range(len(stations) - 1):
        bx = (stations[i][0] + stations[i+1][0]) / 2
        by = y0 + 0.8 * scale
        # Buffer box
        buf = patches.Rectangle((bx - 0.22 * scale, by - 0.25 * scale), 0.44 * scale, 0.5 * scale,
                                fc='#fed7aa', ec='#c2410c', lw=0.9 * scale, ls='--', zorder=3)
        ax.add_patch(buf)
        # Small items inside buffer
        ax.plot([bx], [by], marker='o', markersize=3.5 * scale, color='#ea580c', zorder=4)
        # Arrow
        ax.annotate("", xy=(stations[i+1][0] - 0.4 * scale, by), xytext=(stations[i][0] + 0.4 * scale, by),
                    arrowprops=dict(arrowstyle="-|>", color="#9a3412", lw=1.0 * scale, mutation_scale=7 * scale))
    # Flow speed badge
    ax.text(x0, y0 - 1.8 * scale, r"Buffer $B=2$, CRN $\rho=0.892$",
            color='#9a3412', fontsize=7.2 * scale, fontweight='bold', ha='center', va='center')

def draw_inference_icon(ax, x0, y0, scale=1.0):
    """Draws Owen pigeonhole bootstrap density vs naive bootstrap density."""
    # Generate bell curves
    xs = np.linspace(x0 - 2.2 * scale, x0 + 2.2 * scale, 60)
    # Owen (wide, true coverage 94.1%)
    y_owen = y0 + 0.2 * scale + 2.2 * scale * np.exp(-((xs - (x0 - 0.4 * scale)) ** 2) / (2 * (0.85 * scale) ** 2))
    # Naive (narrow, deflated coverage 10.7%)
    y_naive = y0 + 0.2 * scale + 3.8 * scale * np.exp(-((xs - (x0 - 0.4 * scale)) ** 2) / (2 * (0.28 * scale) ** 2))
    
    ax.fill_between(xs, y0 + 0.2 * scale, y_owen, color='#c084fc', alpha=0.35, zorder=2)
    ax.plot(xs, y_owen, color='#7e22ce', lw=1.6 * scale, label='Owen (2007)', zorder=3)
    
    ax.plot(xs, y_naive, color='#f43f5e', lw=1.4 * scale, ls='--', label='Naive (Deflated)', zorder=4)
    # Base axis line
    ax.plot([x0 - 2.3 * scale, x0 + 2.3 * scale], [y0 + 0.2 * scale, y0 + 0.2 * scale], color='#64748b', lw=1.0 * scale)
    # Vertical zero line (null hypothesis)
    ax.axvline(x0 + 0.8 * scale, ymin=0.18, ymax=0.36, color='#dc2626', ls=':', lw=1.2 * scale)
    ax.text(x0 + 0.8 * scale, y0 + 2.8 * scale, "Null", color='#dc2626', fontsize=6 * scale, ha='center', va='bottom')
    # CI span bar
    ax.errorbar([x0 - 0.4 * scale], [y0 - 0.8 * scale], xerr=[1.4 * scale], fmt='o',
                color='#7e22ce', lw=1.8 * scale, capsize=3.5 * scale, zorder=5)
    ax.text(x0 - 0.4 * scale, y0 - 1.8 * scale, "95% Clustered CI", color='#581c87',
            fontsize=7.2 * scale, fontweight='bold', ha='center', va='center')

def create_framework_figure():
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman", "DejaVu Serif"],
        "mathtext.fontset": "stix"
    })

    fig, ax = plt.subplots(figsize=(11.5, 4.4), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 42)
    ax.axis('off')

    # Background canvas
    bg_rect = patches.Rectangle((0, 0), 100, 42, fc='#ffffff', ec='none')
    ax.add_patch(bg_rect)

    stages = [
        {
            "num": "Stage 1",
            "title": "3D Kinematics & Posture",
            "subtitle": "Markerless Motion Capture",
            "color": "#1e3a8a",
            "stroke": "#2563eb",
            "fill": "#f8faff",
            "accent": "#dbeafe",
            "draw_icon": draw_skeleton_icon,
            "icon_pos": (13.0, 19.5, 1.25),
            "items": [
                r"$\bullet$ HA4M: 217 trials, 41 human operators",
                r"$\bullet$ 32-joint 3D Azure Kinect depth capture",
                r"$\bullet$ G8' camera pitch calibration ($9.65^\circ, 24.35^\circ$)",
                r"$\bullet$ Posture-only RULA scoring ($c \geq 0.67$)",
                r"$\bullet$ 25 eligible operators (Gate G4' pass)"
            ],
            "x": 2.0, "w": 22.0
        },
        {
            "num": "Stage 2",
            "title": "Exact Lattice Optimization",
            "subtitle": "Distributive Poset Dynamic Prog.",
            "color": "#065f46",
            "stroke": "#059669",
            "fill": "#f6fdfa",
            "accent": "#d1fae5",
            "draw_icon": draw_lattice_icon,
            "icon_pos": (37.5, 19.5, 1.25),
            "items": [
                r"$\bullet$ Precedence poset $P$ (22 Hasse edges)",
                r"$\bullet$ Distributive lattice $|J(P)| = 75$ ideals",
                r"$\bullet$ 401,307 surjective task-to-station maps",
                r"$\bullet$ Exact DP: 62 ms per crew (global optimum)",
                r"$\bullet$ Evaluates $M1, M2, M2v, M3(\varepsilon), M4(\varepsilon)$"
            ],
            "x": 26.5, "w": 22.0
        },
        {
            "num": "Stage 3",
            "title": "Digital Twin Simulation",
            "subtitle": "Stochastic Tandem Line (SimPy)",
            "color": "#9a3412",
            "stroke": "#ea580c",
            "fill": "#fffaf5",
            "accent": "#ffedd5",
            "draw_icon": draw_digital_twin_icon,
            "icon_pos": (62.0, 19.5, 1.25),
            "items": [
                r"$\bullet$ 6-station tandem line with finite buffers ($B=2$)",
                r"$\bullet$ Trace-driven held-out durations (zero leakage)",
                r"$\bullet$ Common Random Numbers ($\rho=0.892$ variance red.)",
                r"$\bullet$ 10 cross-fit splits $\times$ 300 crews $\times$ 10 reps",
                r"$\bullet$ Captures blocking, starvation, and queueing"
            ],
            "x": 51.0, "w": 22.0
        },
        {
            "num": "Stage 4",
            "title": "Clustered Statistical Inference",
            "subtitle": "Owen (2007) Pigeonhole Bootstrap",
            "color": "#581c87",
            "stroke": "#7e22ce",
            "fill": "#faf7fd",
            "accent": "#f3e8ff",
            "draw_icon": draw_inference_icon,
            "icon_pos": (86.5, 19.5, 1.25),
            "items": [
                r"$\bullet$ 2-way pigeonhole bootstrap ($B=2,000$ resamples)",
                r"$\bullet$ Corrects shared-operator cluster covariance",
                r"$\bullet$ 94.1% empirical coverage (G7' verified)",
                r"$\bullet$ Evaluates exposure--throughput Pareto trade-off",
                r"$\bullet$ Tests Job Rotation Fallacy ($-31.2\%$ throughput)"
            ],
            "x": 75.5, "w": 22.5
        }
    ]

    for s in stages:
        # Main stage outer container
        box = patches.FancyBboxPatch(
            (s["x"], 2.2), s["w"], 37.5,
            boxstyle="round,pad=0.4,rounding_size=1.2",
            fc=s["fill"], ec=s["stroke"], lw=1.4, zorder=1
        )
        ax.add_patch(box)

        # Header card banner
        hdr = patches.FancyBboxPatch(
            (s["x"] + 0.4, 34.0), s["w"] - 0.8, 5.0,
            boxstyle="round,pad=0.25,rounding_size=0.8",
            fc=s["accent"], ec=s["color"], lw=1.0, zorder=2
        )
        ax.add_patch(hdr)

        # Stage number circular badge
        badge = patches.Circle((s["x"] + 2.2, 36.5), 1.5, fc=s["color"], ec='white', lw=1.2, zorder=3)
        ax.add_patch(badge)
        ax.text(s["x"] + 2.2, 36.5, s["num"][-1], color='white', fontsize=10, fontweight='bold', ha='center', va='center', zorder=4)

        # Header titles
        ax.text(s["x"] + 4.4, 37.3, s["title"], color=s["color"], fontsize=9.2, fontweight='bold', va='center', zorder=4)
        ax.text(s["x"] + 4.4, 35.3, s["subtitle"], color='#475569', fontsize=7.6, fontstyle='italic', va='center', zorder=4)

        # Micro-schematic panel container
        micro_box = patches.FancyBboxPatch(
            (s["x"] + 1.0, 15.2), s["w"] - 2.0, 17.5,
            boxstyle="round,pad=0.2,rounding_size=0.6",
            fc='#ffffff', ec='#e2e8f0', lw=0.9, zorder=2
        )
        ax.add_patch(micro_box)

        # Call domain drawing function inside micro-schematic box
        ix, iy, iscale = s["icon_pos"]
        s["draw_icon"](ax, ix, iy, iscale)

        # Bullet items in lower section
        y_text = 13.0
        for item in s["items"]:
            ax.text(s["x"] + 1.2, y_text, item, color='#1e293b', fontsize=7.2, va='center', zorder=3)
            y_text -= 2.4

    # Inter-stage connector pipeline arrows
    connector_labels = [
        r"$\mathbf{t}, \mathbf{E}$ matrices" + "\n" + r"(Train trials)",
        r"Optimal balances" + "\n" + r"$(x^*, y^*)$ per crew",
        r"Held-out traces" + "\n" + r"SimPy metrics"
    ]
    for i in range(len(stages) - 1):
        x_start = stages[i]["x"] + stages[i]["w"] + 0.2
        x_end = stages[i+1]["x"] - 0.2
        y_mid = 24.0
        # Main arrow
        ax.annotate(
            "", xy=(x_end, y_mid), xytext=(x_start, y_mid),
            arrowprops=dict(
                arrowstyle="-|>", color="#0284c7", lw=2.2,
                mutation_scale=14, shrinkA=0, shrinkB=0
            ), zorder=5
        )
        # Flow data label pill
        label_box = patches.FancyBboxPatch(
            ((x_start + x_end)/2 - 1.8, y_mid + 1.0), 3.6, 3.0,
            boxstyle="round,pad=0.1,rounding_size=0.4",
            fc='#f0f9ff', ec='#0284c7', lw=0.8, zorder=6
        )
        ax.add_patch(label_box)
        ax.text((x_start + x_end)/2, y_mid + 2.5, connector_labels[i],
                color='#0369a1', fontsize=6.2, fontweight='bold', ha='center', va='center', zorder=7)

    plt.tight_layout()
    os.makedirs("paper/figures", exist_ok=True)
    os.makedirs("results/stage7_figures", exist_ok=True)

    plt.savefig("paper/figures/fig0_framework.pdf", bbox_inches='tight')
    plt.savefig("paper/figures/fig0_framework.png", dpi=300, bbox_inches='tight')
    plt.savefig("results/stage7_figures/fig0_framework.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("Successfully generated publication-grade fig0_framework.pdf and .png")

if __name__ == "__main__":
    create_framework_figure()
