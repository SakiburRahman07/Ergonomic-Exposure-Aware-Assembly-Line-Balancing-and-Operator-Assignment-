"""Generate official IEOM Bangladesh 2026 Poster presentation matching poster-bangladesh2026.pptx:
paper/IEOM_BANGLADESH_2026_POSTER.pptx
"""
import os
import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def generate_poster():
    prs = pptx.Presentation('paper/poster-bangladesh2026.pptx')
    slide = prs.slides[0]
    
    # Grab references to shapes before modifying
    shapes_list = list(slide.shapes)
    s_title = shapes_list[32]
    s_authors = shapes_list[0]
    s_logo = shapes_list[68]
    s_abs = shapes_list[5]
    s_intro = shapes_list[30]
    s_obj = shapes_list[42]
    s_prob = shapes_list[49]
    s_mhdr = shapes_list[50]
    s_c45 = shapes_list[45]
    s_c47 = shapes_list[47]
    s_c54 = shapes_list[54]
    s_c59 = shapes_list[59]
    s_res = shapes_list[39]
    s_rot = shapes_list[64]
    s_ref = shapes_list[27]

    pic44 = shapes_list[44]
    pic46 = shapes_list[46]
    pic53 = shapes_list[53]
    pic55 = shapes_list[55]
    pic56 = shapes_list[56]
    pic58 = shapes_list[58]
    pic62 = shapes_list[62]
    
    # 1. Update Title (shape 32)
    s_title.text_frame.word_wrap = True
    s_title.text_frame.clear()
    p = s_title.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = "Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment: Integrating 3D Skeletal Kinematics, Exact Lattice Dynamic Programming, and Stochastic Digital Twins"
    r.font.name = 'Arial'
    r.font.size = Pt(34)
    r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255)
    
    # 2. Update Authors & Affiliation (shape 0)
    s_authors.text_frame.word_wrap = True
    s_authors.text_frame.clear()
    
    p0 = s_authors.text_frame.paragraphs[0]
    p0.alignment = PP_ALIGN.CENTER
    r0 = p0.add_run()
    r0.text = "Md Sakibur Rahman, Ahsanul Haque Hasib, and M M A Hashem"
    r0.font.name = 'Arial'
    r0.font.size = Pt(24)
    r0.font.bold = True
    r0.font.color.rgb = RGBColor(0, 51, 102)
    
    p1 = s_authors.text_frame.add_paragraph()
    p1.alignment = PP_ALIGN.CENTER
    r1 = p1.add_run()
    r1.text = "Department of Computer Science and Engineering, Khulna University of Engineering & Technology (KUET), Khulna 9203, Bangladesh"
    r1.font.name = 'Arial'
    r1.font.size = Pt(18)
    r1.font.color.rgb = RGBColor(50, 50, 50)
    
    p2 = s_authors.text_frame.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    r2 = p2.add_run()
    r2.text = "sakiburrahman11.msr@gmail.com, ahsanulhasib2@gmail.com, hashem@cse.kuet.ac.bd"
    r2.font.name = 'Arial'
    r2.font.size = Pt(16)
    r2.font.italic = True
    r2.font.color.rgb = RGBColor(80, 80, 80)
    
    # 3. Update University Logo / Info Box (shape 68)
    s_logo.text_frame.clear()
    p_logo = s_logo.text_frame.paragraphs[0]
    p_logo.alignment = PP_ALIGN.CENTER
    r_l = p_logo.add_run()
    r_l.text = "Department of CSE\nKUET, Bangladesh"
    r_l.font.name = 'Arial'
    r_l.font.size = Pt(20)
    r_l.font.bold = True
    r_l.font.color.rgb = RGBColor(0, 51, 102)
    
    # 4. Update Abstract (shape 5)
    s_abs.text_frame.word_wrap = True
    s_abs.text_frame.clear()
    p_abs = s_abs.text_frame.paragraphs[0]
    p_abs.alignment = PP_ALIGN.JUSTIFY
    r_abs = p_abs.add_run()
    r_abs.text = ("Manual assembly lines expose workers to severe non-neutral body postures, contributing directly to work-related musculoskeletal disorders (WMSDs). Classical line balancing equalizes task duration (M2) under the premise that duration smoothing distributes physical fatigue evenly across workers. This study integrates 3D skeletal tracking from the public HA4M benchmark (217 trials, 642,268 frames) with exact Dynamic Programming (DP) over poset order ideals and trace-driven SimPy digital twin simulation. Across 10 cross-fit splits (3,000 crews), our composite policy M4(ε=0.10) cuts high-risk exposure dose by -4.22 s/job (p < 0.001) and time at high posture by 6.43 pp, while heuristic duration smoothing provides zero posture benefit (+0.001). Full-shift simulation disproves the Job Rotation Fallacy, showing that naive round-robin rotation collapses line throughput by 31.2% while increasing posture strain.")
    r_abs.font.name = 'Arial'
    r_abs.font.size = Pt(13)
    r_abs.font.color.rgb = RGBColor(30, 30, 30)
    
    # 5. Update Introduction (shape 30)
    s_intro.text_frame.word_wrap = True
    s_intro.text_frame.clear()
    p_in = s_intro.text_frame.paragraphs[0]
    p_in.alignment = PP_ALIGN.JUSTIFY
    r_in = p_in.add_run()
    r_in.text = ("• Manual assembly remains essential in discrete manufacturing, but repetitive awkward postures and trunk flexion cause chronic occupational disorders (WMSDs).\n\n"
                 "• Industrial engineering practice relies on workload smoothing (M2, min Σ T_s^2) to distribute physical strain across workstations.\n\n"
                 "• Empirical Discovery: Mixed-effects regression across 217 trials reveals a significant negative duration-exposure correlation (β = -0.0577, p = 4.65 × 10^-6). Operators rush fast tasks with extreme spinal flexion, while long cycle times allow relaxed postures. Leveling duration aggregates fast high-strain tasks together, worsening ergonomic bottlenecks.")
    r_in.font.name = 'Arial'
    r_in.font.size = Pt(13)
    r_in.font.color.rgb = RGBColor(30, 30, 30)
    
    # 6. Update Project Objectives (shape 42)
    s_obj.text_frame.word_wrap = True
    s_obj.text_frame.clear()
    p_ob = s_obj.text_frame.paragraphs[0]
    p_ob.alignment = PP_ALIGN.LEFT
    r_ob = p_ob.add_run()
    r_ob.text = ("1. Construct per-operator duration and RULA matrices from 3D skeletal data (HA4M).\n"
                 "2. Formulate exact DP over distributive lattice J(P) (401,307 surjective station mappings).\n"
                 "3. Introduce composite posture-dose model M4(ε=0.10).\n"
                 "4. Evaluate buffer dynamics in trace-driven SimPy digital twins (B=2, CRN).\n"
                 "5. Apply Owen's (2007) two-way pigeonhole bootstrap for clustered inference.")
    r_ob.font.name = 'Arial'
    r_ob.font.size = Pt(12)
    r_ob.font.color.rgb = RGBColor(30, 30, 30)
    
    # 7. Update Problem Statement (shape 49)
    s_prob.text_frame.word_wrap = True
    s_prob.text_frame.clear()
    p_pr = s_prob.text_frame.paragraphs[0]
    p_pr.alignment = PP_ALIGN.JUSTIFY
    r_pr = p_pr.add_run()
    r_pr.text = ("Traditional ALB treats workers as homogeneous constants. Furthermore, job rotation is widely prescribed without considering individual biomechanics or line queueing. We provide the first rigorous, code-audited evaluation of exact combinatorial balancing and digital twin simulation on empirical skeletal motion data.")
    r_pr.font.name = 'Arial'
    r_pr.font.size = Pt(12)
    r_pr.font.color.rgb = RGBColor(30, 30, 30)
    
    # 8. Update Methodology Header (shape 50) and content
    s_mhdr.text_frame.clear()
    p_mh = s_mhdr.text_frame.paragraphs[0]
    r_mh = p_mh.add_run()
    r_mh.text = "System Framework & Exact DP"
    r_mh.font.name = 'Arial'
    r_mh.font.size = Pt(20)
    r_mh.font.bold = True
    r_mh.font.color.rgb = RGBColor(255, 255, 255)
    
    s_c45.text_frame.clear()
    p_c45 = s_c45.text_frame.paragraphs[0]
    p_c45.alignment = PP_ALIGN.CENTER
    r_c45 = p_c45.add_run()
    r_c45.text = "Figure 1: End-to-end framework: 3D sensing, lattice DP, digital twin, and pigeonhole inference."
    r_c45.font.name = 'Arial'
    r_c45.font.size = Pt(11)
    r_c45.font.bold = True
    
    s_c47.text_frame.clear()
    p_c47 = s_c47.text_frame.paragraphs[0]
    p_c47.alignment = PP_ALIGN.CENTER
    r_c47 = p_c47.add_run()
    r_c47.text = "Figure 2: Empirical operation duration and RULA action-level distribution across 17 tasks."
    r_c47.font.name = 'Arial'
    r_c47.font.size = Pt(11)
    r_c47.font.bold = True

    s_c54.text_frame.clear()
    p_c54 = s_c54.text_frame.paragraphs[0]
    p_c54.alignment = PP_ALIGN.CENTER
    r_c54 = p_c54.add_run()
    r_c54.text = "Figure 3: Exposure vs. throughput Pareto trade-off across 10 cross-fit splits (3,000 crews)."
    r_c54.font.name = 'Arial'
    r_c54.font.size = Pt(11)
    r_c54.font.bold = True
    
    s_c59.text_frame.clear()
    p_c59 = s_c59.text_frame.paragraphs[0]
    p_c59.alignment = PP_ALIGN.CENTER
    r_c59 = p_c59.add_run()
    r_c59.text = "Figure 4: Sensitivity forest plot of peak posture reduction ΔE_max across 18 experimental variants."
    r_c59.font.name = 'Arial'
    r_c59.font.size = Pt(11)
    r_c59.font.bold = True
    
    # 9. Update Results Text (shape 39)
    s_res.text_frame.word_wrap = True
    s_res.text_frame.clear()
    p_res = s_res.text_frame.paragraphs[0]
    p_res.alignment = PP_ALIGN.JUSTIFY
    r_res = p_res.add_run()
    r_res.text = ("Key Empirical Results (10 Cross-Fit Splits, 3,000 Crews):\n"
                  "• M1 (Min Cycle Time): E_max = 5.077, Throughput = 0.0568 jobs/s, Dose = 30.4 s/job.\n"
                  "• M2 (Duration Smoothing): ΔE_max = +0.026, Δ Throughput = -5.6% (Zero posture gain).\n"
                  "• M2v (Variance Minimization): ΔE_max = +0.001 (Zero posture gain).\n"
                  "• M3(ε=0.10): ΔE_max = -0.189 (CI: [-0.324, -0.079]), Δ Dose = -2.00 s, 64% crews helped.\n"
                  "• M4(ε=0.10) (Composite Posture-Dose): ΔE_max = -0.189, Δ Dose = -4.22 s (CI: [-6.39, -2.19]), Δ High Posture = -6.43 pp, 65% crews helped.\n\n"
                  "Algorithmic Benchmark: Exact DP solves in 62 ms (100% optimal). Memetic GAs fail to reach optimum in 40-60% of runs and run 16-59× slower.")
    r_res.font.name = 'Arial'
    r_res.font.size = Pt(12)
    r_res.font.color.rgb = RGBColor(30, 30, 30)
    
    # 10. Update Job Rotation Fallacy & Conclusion (shape 64)
    s_rot.text_frame.word_wrap = True
    s_rot.text_frame.clear()
    p_rot = s_rot.text_frame.paragraphs[0]
    p_rot.alignment = PP_ALIGN.JUSTIFY
    r_rot = p_rot.add_run()
    r_rot.text = ("The Job Rotation Fallacy:\n"
                  "• Naive cyclic rotation collapses throughput by -31.2% (CI: [-48.1, -7.4]%) due to inter-station cycle time mismatches that trigger buffer starvation and blocking.\n"
                  "• Naive rotation increases peak posture strain (ΔE = +0.17) and increases high-risk posture time by +4.5 pp because workers are assigned to ergonomically mismatched stations.\n"
                  "• Capped rotation provides negligible gain (≤ 0.08 points) while sacrificing output.\n\n"
                  "Conclusions:\n"
                  "• Duration smoothing fails due to inverse duration-posture relationship.\n"
                  "• Proposed M4(0.10) achieves Pareto-efficient posture-dose reductions.\n"
                  "• Exact DP over order ideals provides a scalable, mathematically rigorous foundation.")
    r_rot.font.name = 'Arial'
    r_rot.font.size = Pt(12)
    r_rot.font.color.rgb = RGBColor(30, 30, 30)
    
    # 11. Update References (shape 27)
    s_ref.text_frame.word_wrap = True
    s_ref.text_frame.clear()
    p_rf = s_ref.text_frame.paragraphs[0]
    p_rf.alignment = PP_ALIGN.LEFT
    r_rf = p_rf.add_run()
    r_rf.text = ("1. Cicirelli et al. (2022). Scientific Data 9:745 (HA4M Benchmark).\n"
                 "2. Owen, A. B. (2007). The Annals of Applied Statistics 1(2):386-411.\n"
                 "3. Scholl, A. (1999). Balancing and Sequencing of Assembly Lines.\n"
                 "4. McAtamney & Corlett (1993). Applied Ergonomics 24(2):91-99.\n"
                 "5. Boysen, Fliedner, & Scholl (2007). EJOR 183(2):674-693.")
    r_rf.font.name = 'Arial'
    r_rf.font.size = Pt(11)
    r_rf.font.color.rgb = RGBColor(50, 50, 50)
    
    # 12. Replace Pictures
    for p_elem in [pic44, pic46, pic53, pic55, pic56, pic58, pic62]:
        sp = p_elem._element
        sp.getparent().remove(sp)
        
    slide.shapes.add_picture("paper/figures/fig0_framework.png", Inches(12.8), Inches(10.8), Inches(10.8), Inches(4.5))
    slide.shapes.add_picture("paper/figures/fig1_skeleton_rula_timeseries.png", Inches(12.8), Inches(16.5), Inches(10.8), Inches(4.6))
    slide.shapes.add_picture("paper/figures/fig5_frontier.png", Inches(24.4), Inches(10.8), Inches(10.8), Inches(7.5))
    slide.shapes.add_picture("paper/figures/fig6_forest.png", Inches(24.4), Inches(20.5), Inches(10.8), Inches(11.5))
    
    out_path = 'paper/IEOM_BANGLADESH_2026_POSTER.pptx'
    prs.save(out_path)
    print(f"Successfully generated official poster PPTX: {out_path} ({os.path.getsize(out_path)} bytes)")

if __name__ == '__main__':
    generate_poster()
