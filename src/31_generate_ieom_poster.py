"""Generate official IEOM Bangladesh 2026 Poster presentation matching poster-bangladesh2026.pptx
with 100% of legacy template placeholder text, tables, off-canvas shapes, and unreferenced
OPC media/relationships cleanly removed and zero bounding-box overlaps:
paper/IEOM_BANGLADESH_2026_POSTER.pptx
"""
import io
import os
import posixpath
import zipfile
import xml.etree.ElementTree as ET
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN


def _set_text(shape, text, font_size=12, bold=False, italic=False, color=(30, 30, 30), align=PP_ALIGN.JUSTIFY):
    shape.text_frame.word_wrap = True
    shape.text_frame.clear()
    p = shape.text_frame.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = "Arial"
    r.font.size = Pt(font_size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = RGBColor(*color)


def _place(shape, left_in, top_in, width_in, height_in):
    shape.left = Inches(left_in)
    shape.top = Inches(top_in)
    shape.width = Inches(width_in)
    shape.height = Inches(height_in)


def _prune_unreferenced_poster_media(pptx_path: str):
    """Prune dead slide1 relationships and unreferenced ppt/media/* files from OPC zip."""
    with zipfile.ZipFile(pptx_path, "r") as zin:
        names = zin.namelist()
        slide_xml = zin.read("ppt/slides/slide1.xml")
        rels_xml = zin.read("ppt/slides/_rels/slide1.xml.rels")

        # Collect all r:embed / r:link / Target rIds referenced anywhere in slide1.xml
        used_rids = set()
        sroot = ET.fromstring(slide_xml)
        for el in sroot.iter():
            for attr, val in el.attrib.items():
                if attr.endswith("}embed") or attr.endswith("}link") or attr.endswith("}id"):
                    used_rids.add(val)

        ET.register_namespace("", "http://schemas.openxmlformats.org/package/2006/relationships")
        rroot = ET.fromstring(rels_xml)
        kept_media = set()
        for rel in list(rroot):
            rtype = rel.attrib.get("Type", "")
            rid = rel.attrib.get("Id", "")
            target = rel.attrib.get("Target", "")
            if rtype.endswith("/image") and rid not in used_rids:
                rroot.remove(rel)
            elif rtype.endswith("/image"):
                norm_target = posixpath.normpath(posixpath.join("ppt/slides", target))
                kept_media.add(norm_target)

        new_rels_xml = ET.tostring(rroot, encoding="utf-8", xml_declaration=True)
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                fn = item.filename
                if fn == "ppt/slides/_rels/slide1.xml.rels":
                    zout.writestr(fn, new_rels_xml)
                elif fn.startswith("ppt/media/") and fn not in kept_media:
                    continue
                else:
                    zout.writestr(fn, zin.read(fn))

    with open(pptx_path, "wb") as fh:
        fh.write(buf.getvalue())


def generate_poster():
    prs = pptx.Presentation("paper/poster-bangladesh2026.pptx")
    slide = prs.slides[0]
    shapes_list = list(slide.shapes)

    # Active text/banner shapes kept from template (verified indices from poster-bangladesh2026.pptx)
    s_authors = shapes_list[0]
    s_abs_hdr = shapes_list[2]
    s_conclusion_hdr = shapes_list[3]
    s_abs = shapes_list[5]
    s_ref_hdr = shapes_list[6]
    s_meth_hdr = shapes_list[7]        # Col 2 bottom header
    s_ref = shapes_list[27]
    s_intro_hdr = shapes_list[28]
    s_intro = shapes_list[30]
    s_title = shapes_list[32]
    s_obj_hdr = shapes_list[33]
    s_res = shapes_list[39]
    s_meth_body = shapes_list[41]      # Col 2 bottom text
    s_obj = shapes_list[42]
    s_c45 = shapes_list[45]            # Fig 1 caption
    s_c47 = shapes_list[47]            # Fig 2 caption
    s_prob_hdr = shapes_list[48]
    s_prob = shapes_list[49]
    s_mhdr = shapes_list[50]           # Col 2 top header
    s_fig4_cap = shapes_list[52]       # Col 1 bottom Fig 4 caption
    s_c54 = shapes_list[54]            # Fig 3 caption
    s_c59 = shapes_list[59]            # Fig 5 caption
    s_rot = shapes_list[64]            # Conclusion & Rotation body
    s_logo = shapes_list[68]           # KUET CSE badge top-right
    s_res_hdr = shapes_list[71]        # Col 4 top header
    s_col3_hdr = shapes_list[73]       # Col 3 top header

    # Remove off-canvas AutoShape 172 (29) + ALL unused DMAIC text boxes, Table 43 (60), and template pictures
    remove_indices = [
        29, 31, 34, 35, 36, 37, 38, 40, 43,
        44, 46, 51, 53, 55, 56, 57, 58,
        60, 61, 62, 63, 65, 66, 72,
    ]
    for idx in remove_indices:
        sp = shapes_list[idx]._element
        sp.getparent().remove(sp)

    # 1. Title (shape 32)
    _set_text(
        s_title,
        "Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment: Integrating 3D Skeletal Kinematics, Exact Lattice Dynamic Programming, and Stochastic Digital Twins",
        font_size=33,
        bold=True,
        color=(255, 255, 255),
        align=PP_ALIGN.CENTER,
    )

    # 2. Authors & Affiliation (shape 0)
    s_authors.text_frame.word_wrap = True
    s_authors.text_frame.clear()
    for txt, sz, bld, ita, col in [
        ("Md Sakibur Rahman, Ahsanul Haque Hasib, and M M A Hashem", 24, True, False, (0, 51, 102)),
        ("Department of Computer Science and Engineering, Khulna University of Engineering & Technology (KUET), Khulna 9203, Bangladesh", 18, False, False, (50, 50, 50)),
        ("sakiburrahman11.msr@gmail.com, ahsanulhasib2@gmail.com, hashem@cse.kuet.ac.bd", 16, False, True, (80, 80, 80)),
    ]:
        p = s_authors.text_frame.paragraphs[0] if len(s_authors.text_frame.paragraphs[0].runs) == 0 else s_authors.text_frame.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = txt
        r.font.name = "Arial"
        r.font.size = Pt(sz)
        r.font.bold = bld
        r.font.italic = ita
        r.font.color.rgb = RGBColor(*col)

    # 3. Top-right Department Badge (shape 68)
    _set_text(s_logo, "Department of CSE\nKUET, Bangladesh", font_size=20, bold=True, color=(0, 51, 102), align=PP_ALIGN.CENTER)

    # 4. Col 1 (x=1.20..12.00): Abstract, Intro, Objectives, Problem Statement, Fig 4
    _place(s_abs_hdr, 1.20, 9.75, 10.80, 0.95)
    _place(s_abs, 1.20, 10.75, 10.80, 4.95)
    _set_text(
        s_abs,
        "Manual assembly lines expose workers to sustained non-neutral postures, yet classical balancing equalizes durations (M2). We integrate 3D Azure Kinect tracking from HA4M (217 trials, 642,268 frames, 25/41 G4'-eligible ops; 60/40 known-operator split) with exact Dynamic Programming (DP) over order ideals J(P) (75 seed-0 ideals; 75–110 cross-fit) and event-equivalent digital twin simulation (B = 2). Pre-specified M3(0.10) cuts E_max by −0.207 on seed 0 (4.930 vs. 5.136). Across 10 post-hoc cross-fit splits (3,000 crews), M4(0.10) matches M3(0.10) in peak RULA (−0.189, 95% CI [−0.322, −0.075], 65% helped vs. 22% harmed) while cutting dose by 4.22 s/job and time at RULA ≥ 5 by 6.43 pp (−7.1% throughput); M4(0.05) cuts RULA ≥ 5 by 4.44 pp (−4.0% thr., CI [−9.4%, +1.1%]). M2/M2v give no gain (+0.026 / +0.001). Under stationary M3 partitions without fatigue recovery, naive rotation cuts throughput by 31.2%.",
        font_size=11.0,
    )

    _place(s_intro_hdr, 1.20, 15.80, 10.80, 0.95)
    _place(s_intro, 1.20, 16.80, 10.80, 5.25)
    _set_text(
        s_intro,
        "• Manual assembly relies on dexterity, but sustained non-neutral postures cause chronic WMSDs.\n"
        "• Workload smoothing (M2, min Σ T_k^2) assumes equalizing station times distributes physical fatigue evenly.\n"
        "• Within-Task Association: Across N = 2,243 scorable instances (138 trials, 25 ops; 1,456 train + 787 held-out), faster executions of the same task coincide with worse posture (β = −0.0577, z = −4.58, p = 4.66×10^-6, CI [−0.0825, −0.0330]; crossed trial intercept β = −0.0428, p = 7.89×10^-4). Associative—not causal—evidence; leveling times risks clustering rapid high-strain tasks.",
        font_size=11.0,
    )

    _place(s_obj_hdr, 1.20, 22.15, 10.80, 0.95)
    _place(s_obj, 1.20, 23.15, 10.80, 2.95)
    _set_text(
        s_obj,
        "1. Extract per-operator duration t[w, j] & RULA E[w, j] matrices from 3D skeletons.\n"
        "2. Solve exact DP over J(P) (401,307 maps × 720 perms) for M1–M4 without heuristics.\n"
        "3. Evaluate blocking/starvation in event-equivalent SimPy twin (B = 2, CRN).\n"
        "4. Quantify clustered inference via Owen (2007) 6-way pigeonhole bootstrap (R = 2,000).",
        font_size=11.0,
        align=PP_ALIGN.LEFT,
    )

    _place(s_prob_hdr, 1.20, 26.20, 10.80, 0.95)
    _place(s_prob, 1.20, 27.20, 10.80, 2.75)
    _set_text(
        s_prob,
        "Standard balancing ignores biomechanical diversity, while unguided rotation ignores operator–station fit and queueing. Caveats: camera setup and operator cohort are confounded, evaluation covers known operators across trials, and physical ergonomist validation remains future work.",
        font_size=10.8,
    )

    _place(s_fig4_cap, 1.20, 30.05, 10.80, 0.75)
    _set_text(s_fig4_cap, "Figure 4: Owen 6-way pigeonhole vs. naive bootstrap (R = 2,000; G7' 94.4% coverage; ESS = 23.5).", font_size=10.3, bold=True, align=PP_ALIGN.CENTER)
    slide.shapes.add_picture("paper/figures/fig3_paired_differences_ci.png", Inches(1.30), Inches(30.88), Inches(10.60), Inches(3.80))

    # 5. Col 2 (x=12.80..23.60): System Framework, Kinematics, & Exact Methodology
    _place(s_mhdr, 12.80, 9.75, 10.80, 0.95)
    _set_text(s_mhdr, "System Framework & Kinematics", font_size=20, bold=True, color=(255, 255, 255), align=PP_ALIGN.LEFT)
    slide.shapes.add_picture("paper/figures/fig0_framework.png", Inches(12.80), Inches(10.85), Inches(10.80), Inches(4.30))
    _place(s_c45, 12.80, 15.23, 10.80, 0.85)
    _set_text(s_c45, "Figure 1: Pipeline from HA4M 3D skeletons (25/41 elig.) to lattice DP, digital twin (B=2), and pigeonhole CIs.", font_size=10.3, bold=True, align=PP_ALIGN.CENTER)

    slide.shapes.add_picture("paper/figures/fig1_skeleton_rula_timeseries.png", Inches(12.80), Inches(16.20), Inches(10.80), Inches(4.40))
    _place(s_c47, 12.80, 20.68, 10.80, 0.85)
    _set_text(s_c47, "Figure 2: Task durations & canonical RULA Action Levels AL2–AL4 (AL1 = 0% structural floor; Op 9 = 23.21 s).", font_size=10.3, bold=True, align=PP_ALIGN.CENTER)

    _place(s_meth_hdr, 12.80, 21.75, 10.80, 0.95)
    _set_text(s_meth_hdr, "Exact Formulations, RULA Rules & Gate G8'", font_size=19, bold=True, color=(255, 255, 255), align=PP_ALIGN.LEFT)
    _place(s_meth_body, 12.80, 22.80, 10.75, 11.80)
    _set_text(
        s_meth_body,
        "• Formulations on J(P): M1 min C_max (Σ T_k^2 tie-break); M2 min Σ T_k^2; M2v min Σ (T_k − T_mean)^2 (0.05 s τ-grid); Pre-specified M3(ε) min max E_k s.t. T_k ≤ (1+ε)C_max*(M1) (nested binary search); Post-hoc M4(ε) min Σ [(E_k/5)^8 + dose_k/5] within ε slack.\n"
        "• 3D-to-RULA Geometry: Kinect joints (c ≥ 0.67, ≤ 5-frame linear interp., Savitzky–Golay 9/2) mapped via R_x(180° − α) into a 17-joint body frame with Table A/B/C matrices (Appendix A). Standing trunk ≥ 2 + MUSCLE_USE = +1 enforce Table C[2,3] = 3 (AL1 = 0%; removing +1 gives mu0 baseline 7.60% -> 6.08%, −1.52 pp [−3.12, −0.003]).\n"
        "• Gate G8' Camera Pitch Sensitivity (Table 6, 1,000 crews × CRN): Instance Mean RULA (4.221–4.641) and M1 E_max (4.946–5.309) shift monotonically together under θ0 ± 5°; ΔE_max excludes zero for primary (−0.207, p=0.020), global 17° (−0.219, p=0.038), θ0+5° (−0.269, p=0.010), and per-trial (−0.215, p=0.017), spanning zero under θ0−5° (−0.114 [−0.319, +0.047], p=0.153). Within-camera nulls (R=2,000): 124702712 (−0.280 [−0.645, 0.000], ESS=9.22) and 99302712 (+0.089 [−0.171, +0.743], ESS=1.0).",
        font_size=10.8,
    )

    # 6. Col 3 (x=24.40..35.20): Pareto Trade-off & 24-Config Robustness Forest Plot
    _place(s_col3_hdr, 24.40, 9.75, 10.80, 0.95)
    _set_text(s_col3_hdr, "Exposure Trade-Off & Sensitivity", font_size=20, bold=True, color=(255, 255, 255), align=PP_ALIGN.LEFT)
    slide.shapes.add_picture("paper/figures/fig5_frontier.png", Inches(24.40), Inches(10.85), Inches(10.80), Inches(7.20))
    _place(s_c54, 24.40, 18.15, 10.80, 0.85)
    _set_text(s_c54, "Figure 3: Exposure vs. throughput across 10 cross-fit splits (3,000 crews; CRN variance reduction 47.7%, r = 0.770).", font_size=10.3, bold=True, align=PP_ALIGN.CENTER)

    slide.shapes.add_picture("paper/figures/fig6_forest.png", Inches(24.40), Inches(19.15), Inches(10.80), Inches(13.20))
    _place(s_c59, 24.40, 32.45, 10.80, 1.15)
    _set_text(s_c59, "Figure 5: Robustness of ΔE_max for M3(0.10) across 24 CI-bearing configurations (6 groups, incl. R=2,000 camera controls).", font_size=10.3, bold=True, align=PP_ALIGN.CENTER)

    # 7. Col 4 (x=36.00..46.80): Results, Conclusion, & References (strictly <= 34.70 above footer 34.86)
    _place(s_res_hdr, 36.00, 9.75, 10.80, 0.95)
    _set_text(s_res_hdr, "Key Empirical Results", font_size=20, bold=True, color=(255, 255, 255), align=PP_ALIGN.LEFT)
    _place(s_res, 36.00, 10.80, 10.65, 15.60)
    _set_text(
        s_res,
        "Cross-Fit Held-Out Results (10 Splits, 3,000 Crews, R=2,000, ESS=66.0):\n"
        "• M1 (Min Cycle Time): E_max = 5.077, Thr = 0.05682 jobs/s.\n"
        "• M2 / M2v (Smoothing): ΔE_max = +0.026 / +0.001 (no posture gain).\n"
        "• M3(0.10): ΔE_max = −0.189 [−0.324, −0.079], ΔDose = −2.00 s/job, ΔHAE = −3.34 pp (64% helped; seed-0 p_Holm,4 = 0.080).\n"
        "• M4(0.05) (post-hoc): ΔE_max = −0.131 [−0.242, −0.034], ΔHAE = −4.44 pp (p_Holm,20 = 0.010), ΔThr = −4.0% [−9.4%, +1.1%].\n"
        "• M4(0.10) (post-hoc): E_max = 4.888 (Δ = −0.189 [−0.322, −0.075]), ΔDose = −4.22 s [−6.39, −2.19] (p_Holm,20 = 0.018), ΔHAE = −6.43 pp (p_Holm,20 = 0.010), ΔThr = −7.1% [−13.4%, −1.0%]; 65.1% helped vs. 21.9% harmed; station spread E_max−E_min narrows 1.619 -> 1.483.\n\n"
        "Algorithmic & Twin Validation (Table 3 & SimPy Check):\n"
        "• Exact DP (Numba @njit, Windows 8-core) solves 100% globally in 62.1 ms/crew vs. pure-Python memetic GA (83%–97% feasible, 40%–60% exact optima, 1.0–3.6 s).\n"
        "• SimPy Store equivalence: 0.000 s max diff over 500 jobs × 6 stations.\n"
        "• RULA Variants (Table 5): All 6 variants retain negative M3 ΔE_max; bilateral mean attenuates M3 (−0.139 [−0.365, +0.048]) while M4 cuts HAE −7.22 pp.",
        font_size=11.0,
    )
    _place(s_conclusion_hdr, 36.00, 26.50, 10.80, 0.95)
    _place(s_rot, 36.00, 27.52, 10.65, 3.85)
    _set_text(
        s_rot,
        "• Stationary Rotation (300 Crews × 4 Periods, ESS = 7.8): Naive cyclic rotation drops throughput −31.2% [−48.1, −7.4]% (matching fixed mismatch −34.4%, p_Holm,15 = 0.282), with ΔE = +0.17 [−0.17, +0.67]. Capped rotation collapses feasible permutations (median 2/720 at +10% cap).\n"
        "• Practical Scope: Administrative scheduling complements—never replaces—OSH engineering controls (adjustable fixtures/tooling) and requires privacy-preserving optical governance.",
        font_size=10.8,
    )
    _place(s_ref_hdr, 36.00, 31.48, 10.80, 0.95)
    _place(s_ref, 36.00, 32.50, 10.65, 2.20)
    _set_text(
        s_ref,
        "1. Cicirelli et al. (2022). Scientific Data 9:745 (HA4M Benchmark).\n"
        "2. McAtamney & Corlett (1993). Applied Ergonomics 24(2):91–99 (RULA).\n"
        "3. Owen, A. B. (2007). The Annals of Applied Statistics 1(2):386–411.\n"
        "4. Abdous et al. (2025) IJPE 282:109513; (2023) IJPR 61(3):693–706.\n"
        "5. Scataglini et al. (2025). Sensors 25(17):5513; Savitzky & Golay (1964).",
        font_size=10.0,
        align=PP_ALIGN.LEFT,
    )

    out_path = "paper/IEOM_BANGLADESH_2026_POSTER.pptx"
    prs.save(out_path)
    _prune_unreferenced_poster_media(out_path)
    print(f"Successfully generated clean pruned poster PPTX: {out_path} ({os.path.getsize(out_path)} bytes)")


if __name__ == "__main__":
    generate_poster()
