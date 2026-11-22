"""Generate Figure 0: End-to-End System Framework Diagram for IEOM Bangladesh 2026.
Follows cs-paper-figure-skill principles:
- Clear 4-stage pipeline flow (Sensing -> Lattice Optimization -> Digital Twin -> Clustered Inference)
- Color-coded semantic grouping, bounded palette, clear fonts, zero text collisions.
- Vector PDF and 300 DPI PNG outputs.
"""
import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def create_framework_figure():
    fig, ax = plt.subplots(figsize=(10.5, 3.8), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 40)
    ax.axis('off')

    # Color tokens
    c_bg = '#f8f9fa'
    c_border = '#cbd5e1'
    
    stages = [
        {
            "num": "Stage 1",
            "title": "3D Kinematics & Scoring",
            "subtitle": "Markerless Motion Capture",
            "color": "#1e3a8a",  # Blue
            "accent": "#dbeafe",
            "items": [
                r"$\bullet$ HA4M: 217 trials, 41 operators",
                r"$\bullet$ 32-joint 3D Azure Kinect skeletons",
                r"$\bullet$ G8' camera pitch calibration ($9.65^\circ, 24.35^\circ$)",
                r"$\bullet$ Posture-only RULA scoring ($c \geq 0.67$)",
                r"$\bullet$ 25 eligible operators (Gate G4')"
            ],
            "x": 2, "w": 22
        },
        {
            "num": "Stage 2",
            "title": "Exact Lattice Optimization",
            "subtitle": "Distributive Poset DP",
            "color": "#065f46",  # Teal/Green
            "accent": "#d1fae5",
            "items": [
                r"$\bullet$ Precedence poset $P$ (22 Hasse edges)",
                r"$\bullet$ Distributive lattice $|J(P)| = 75$ ideals",
                r"$\bullet$ 401,307 surjective task-station maps",
                r"$\bullet$ Exact DP: 62 ms per crew (6! perms)",
                r"$\bullet$ Models: $M1, M2, M2v, M3(\varepsilon), M4(\varepsilon)$"
            ],
            "x": 26.5, "w": 22
        },
        {
            "num": "Stage 3",
            "title": "Digital Twin Simulation",
            "subtitle": "Tandem Line with Buffers",
            "color": "#9a3412",  # Amber/Rust
            "accent": "#ffedd5",
            "items": [
                r"$\bullet$ 6-station tandem line in SimPy",
                r"$\bullet$ Finite intermediate buffers ($B=2$)",
                r"$\bullet$ Trace-driven held-out durations",
                r"$\bullet$ CRN sync ($\rho=0.892$, 89.2% var. red.)",
                r"$\bullet$ 10 cross-fit splits $\times$ 300 crews"
            ],
            "x": 51, "w": 22
        },
        {
            "num": "Stage 4",
            "title": "Clustered Statistical Inference",
            "subtitle": "Pigeonhole Bootstrap",
            "color": "#581c87",  # Purple
            "accent": "#f3e8ff",
            "items": [
                r"$\bullet$ Owen (2007) two-way bootstrap",
                r"$\bullet$ Corrects shared-operator dependence",
                r"$\bullet$ 94.1% verified nominal coverage (G7')",
                r"$\bullet$ Evaluates Pareto trade-off frontier",
                r"$\bullet$ Tests Dynamic Job Rotation dynamics"
            ],
            "x": 75.5, "w": 22.5
        }
    ]

    for s in stages:
        # Outer card container
        box = patches.FancyBboxPatch(
            (s["x"], 2.5), s["w"], 34.5,
            boxstyle="round,pad=0.5,rounding_size=1.2",
            fc=c_bg, ec=s["color"], lw=1.5
        )
        ax.add_patch(box)

        # Header banner
        header = patches.FancyBboxPatch(
            (s["x"] + 0.3, 31.2), s["w"] - 0.6, 5.2,
            boxstyle="round,pad=0.3,rounding_size=0.8",
            fc=s["accent"], ec=s["color"], lw=1.0
        )
        ax.add_patch(header)

        # Stage number badge
        badge = patches.Circle((s["x"] + 2.2, 33.8), 1.4, fc=s["color"], ec='white', lw=1.2)
        ax.add_patch(badge)
        ax.text(s["x"] + 2.2, 33.8, s["num"][-1], color='white', fontsize=9, fontweight='bold', ha='center', va='center')

        # Header texts
        ax.text(s["x"] + 4.3, 34.6, s["title"], color=s["color"], fontsize=8.5, fontweight='bold', va='center')
        ax.text(s["x"] + 4.3, 32.6, s["subtitle"], color='#475569', fontsize=7.2, fontstyle='italic', va='center')

        # Bullet items
        y_pos = 28.0
        for item in s["items"]:
            ax.text(s["x"] + 1.2, y_pos, item, color='#1e293b', fontsize=7.2, va='center')
            y_pos -= 5.1

    # Connecting workflow arrows between stages
    arrow_props = dict(boxstyle="square,pad=0", fc="#475569", ec="none")
    for i in range(len(stages) - 1):
        x1 = stages[i]["x"] + stages[i]["w"] + 0.4
        x2 = stages[i+1]["x"] - 0.4
        ax.annotate(
            "", xy=(x2, 20), xytext=(x1, 20),
            arrowprops=dict(
                arrowstyle="-|>", color="#0284c7", lw=2.2,
                mutation_scale=14, shrinkA=0, shrinkB=0
            )
        )

    plt.tight_layout()
    os.makedirs("paper/figures", exist_ok=True)
    os.makedirs("results/stage7_figures", exist_ok=True)
    
    plt.savefig("paper/figures/fig0_framework.pdf", bbox_inches='tight')
    plt.savefig("paper/figures/fig0_framework.png", dpi=300, bbox_inches='tight')
    plt.savefig("results/stage7_figures/fig0_framework.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("Successfully generated fig0_framework.pdf and .png")

if __name__ == "__main__":
    create_framework_figure()
