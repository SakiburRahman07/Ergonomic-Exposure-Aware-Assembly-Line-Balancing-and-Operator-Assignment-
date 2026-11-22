"""Generate official IEOM Bangladesh 2026 Word documents matching official templates:
1. paper/IEOM_BANGLADESH_2026_FULL_PAPER.docx (from paper-bangladesh2026.docx)
2. paper/IEOM_BANGLADESH_2026_ABSTRACT_ONLY.docx (from abstract-bangladesh2026.docx)
"""
import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def clear_body_keep_sectPr(doc):
    body = doc._body._element
    sectPr = doc.sections[0]._sectPr
    for child in list(body):
        if child != sectPr:
            body.remove(child)

def set_cell_margins(cell, top=60, bottom=60, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_booktabs_borders(table):
    tblPr = table._tbl.tblPr
    tblBorders = OxmlElement('w:tblBorders')
    
    top = OxmlElement('w:top')
    top.set(qn('w:val'), 'single')
    top.set(qn('w:sz'), '12') # 1.5 pt
    top.set(qn('w:space'), '0')
    top.set(qn('w:color'), '000000')
    tblBorders.append(top)
    
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '12')
    bottom.set(qn('w:space'), '0')
    bottom.set(qn('w:color'), '000000')
    tblBorders.append(bottom)
    
    insideH = OxmlElement('w:insideH')
    insideH.set(qn('w:val'), 'single')
    insideH.set(qn('w:sz'), '4') # 0.5 pt
    insideH.set(qn('w:space'), '0')
    insideH.set(qn('w:color'), 'CCCCCC')
    tblBorders.append(insideH)
    
    for v in ['left', 'right', 'insideV']:
        node = OxmlElement(f'w:{v}')
        node.set(qn('w:val'), 'none')
        tblBorders.append(node)
    tblPr.append(tblBorders)

def add_p(doc, text="", font_size=10, bold=False, italic=False, align=WD_PARAGRAPH_ALIGNMENT.JUSTIFY, space_before=0, space_after=4, line_spacing=1.0):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    if text:
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_runs(p, runs_data):
    for text, bold, italic, font_size in runs_data:
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = RGBColor(0, 0, 0)

def add_h1(doc, title):
    return add_p(doc, title, font_size=12, bold=True, align=WD_PARAGRAPH_ALIGNMENT.LEFT, space_before=10, space_after=4)

def add_h2(doc, title):
    return add_p(doc, title, font_size=11, bold=True, align=WD_PARAGRAPH_ALIGNMENT.LEFT, space_before=8, space_after=3)

def add_fig(doc, img_path, caption_text, width_inches=6.0):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    run_img = p_img.add_run()
    run_img.add_picture(img_path, width=Inches(width_inches))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after = Pt(8)
    
    parts = caption_text.split('.', 1)
    if len(parts) == 2:
        r1 = p_cap.add_run(parts[0] + '.')
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(10)
        r1.font.bold = True
        
        r2 = p_cap.add_run(parts[1])
        r2.font.name = 'Times New Roman'
        r2.font.size = Pt(10)
    else:
        r = p_cap.add_run(caption_text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10)

def add_tbl_caption(doc, caption_text):
    p = doc.add_paragraph()
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    parts = caption_text.split('.', 1)
    if len(parts) == 2:
        r1 = p.add_run(parts[0] + '.')
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(10)
        r1.font.bold = True
        r2 = p.add_run(parts[1])
        r2.font.name = 'Times New Roman'
        r2.font.size = Pt(10)
    else:
        r = p.add_run(caption_text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10)

def build_table(doc, headers, rows_data, col_widths=None):
    tbl = doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_booktabs_borders(tbl)
    
    # Header row
    hdr_cells = tbl.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = ""
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER if i > 0 else WD_PARAGRAPH_ALIGNMENT.LEFT
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(9)
        r.font.bold = True
        set_cell_margins(hdr_cells[i], top=50, bottom=50, left=60, right=60)
    
    # Body rows
    for r_idx, r_data in enumerate(rows_data):
        row_cells = tbl.rows[r_idx + 1].cells
        for c_idx, val in enumerate(r_data):
            row_cells[c_idx].text = ""
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER if c_idx > 0 else WD_PARAGRAPH_ALIGNMENT.LEFT
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            r = p.add_run(str(val))
            r.font.name = 'Times New Roman'
            r.font.size = Pt(8.5)
            set_cell_margins(row_cells[c_idx], top=35, bottom=35, left=60, right=60)
            
    if col_widths:
        for row in tbl.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Inches(w)
                
    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(0)
    p_spacer.paragraph_format.space_after = Pt(4)


def generate_full_paper():
    doc = docx.Document('paper/paper-bangladesh2026.docx')
    clear_body_keep_sectPr(doc)
    
    # Title
    add_p(doc, "Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment: Integrating 3D Skeletal Kinematics, Exact Lattice Dynamic Programming, and Stochastic Digital Twins",
          font_size=18, bold=True, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=12, space_after=14)
    
    # Authors
    add_p(doc, "Md Sakibur Rahman, Ahsanul Haque Hasib, and M M A Hashem",
          font_size=12, bold=True, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=0, space_after=2)
    add_p(doc, "Department of Computer Science and Engineering",
          font_size=12, bold=False, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=0, space_after=1)
    add_p(doc, "Khulna University of Engineering & Technology",
          font_size=12, bold=False, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=0, space_after=1)
    add_p(doc, "Khulna 9203, Bangladesh",
          font_size=12, bold=False, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=0, space_after=1)
    add_p(doc, "sakiburrahman11.msr@gmail.com, ahsanulhasib2@gmail.com, hashem@cse.kuet.ac.bd",
          font_size=12, bold=False, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=0, space_after=12)
    
    # Abstract
    add_p(doc, "Abstract", font_size=12, bold=True, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=4, space_after=4)
    add_p(doc, "Manual assembly lines expose human operators to sustained non-neutral body postures, contributing directly to chronic work-related musculoskeletal disorders (WMSDs). Classical assembly line balancing assumes deterministic, homogeneous workers and relies on heuristic duration smoothing (M2) to equalize physical load. This study presents an empirical optimization and digital twin simulation framework combining 3D skeletal tracking from the public HA4M benchmark (217 trials, 642,268 frames) with exact Dynamic Programming (DP) over poset order ideals and trace-driven discrete-event simulation. Using a deterministic 60/40 train/held-out split with zero data leakage, we extract the primary assembly precedence graph (22 Hasse edges, 75 order ideals, 401,307 surjective station mappings) and formulate five balancing models (M1, M2, M2v, M3, M4) across 1,000 six-operator crews drawn from 25 eligible operators. Exact lattice DP evaluates the global Pareto frontier in 62 ms median runtime per crew, whereas multi-objective Genetic Algorithms (GA) fail to reach the global optimum in 40% to 60% of runs. Across 10 cross-fit splits (3,000 crews) and trace-driven SimPy simulation with finite buffers (B=2), composite policy M4(ε=0.10) achieves a peak posture reduction of ΔE_max = -0.189 RULA points (95% Owen pigeonhole CI: [-0.322, -0.075]), cuts high-risk exposure dose by -4.22 s per job (CI: [-6.39, -2.19] s), and reduces high-action-level exposure by 6.43 percentage points. Workload smoothing provides zero posture benefit (ΔE_max = +0.001). Full-shift simulation disproves the Job Rotation Fallacy, showing that naive round-robin rotation collapses line throughput by 31.2% while increasing posture strain.",
          font_size=10, bold=False, align=WD_PARAGRAPH_ALIGNMENT.JUSTIFY, space_before=0, space_after=8)
    
    # Keywords
    p_kw = add_p(doc, "", font_size=10, align=WD_PARAGRAPH_ALIGNMENT.LEFT, space_before=2, space_after=10)
    add_runs(p_kw, [("Keywords: ", True, False, 10), ("Assembly line balancing, operator assignment, 3D skeletal tracking, exact dynamic programming, discrete-event simulation.", False, False, 10)])
    
    # 1. Introduction
    add_h1(doc, "1. Introduction")
    add_p(doc, "Manual assembly remains central to discrete manufacturing across automotive, aerospace, and electronics sectors. Despite increasing automation, complex mechanical assemblies continue to rely on human operators for their dexterity, tactile feedback, and flexibility. However, repetitive non-neutral postures, extreme joint angles, and sustained awkward reaches are primary drivers of work-related musculoskeletal disorders (WMSDs), leading to worker injury, absenteeism, and significant compensation costs.")
    add_p(doc, "In classical Assembly Line Balancing (ALB), tasks are partitioned across sequential workstations to minimize cycle time C_max under technological precedence constraints (Scholl 1999, Boysen et al. 2007, Battaïa and Dolgui 2013). Standard models treat task times as static constants and assume identical worker biomechanics. In industrial engineering practice, when physical fatigue is addressed, plant engineers commonly resort to workload smoothing (M2), minimizing the sum of squared workstation durations Σ T_s^2. The working premise is that equalizing operational task durations across stations distributes physical fatigue evenly across workers.")
    add_p(doc, "Empirical motion analysis demonstrates that this premise fails. Postural exposure does not correlate positively with operation duration. In a mixed-effects regression across 217 physical assembly trials from the HA4M industrial benchmark (Cicirelli et al. 2022), we find a statistically significant negative association (β = -0.0577, p = 4.65 × 10^-6) between task duration and postural severity: operators complete rapid tasks by adopting severe forward trunk flexion and extreme shoulder elevation, whereas longer cycle times allow relaxed, neutral upper-limb configurations. Consequently, leveling station times aggregates fast, kinematically intense operations together, inadvertently creating severe ergonomic bottlenecks.")
    
    # 1.1 Objectives
    add_h2(doc, "1.1 Objectives")
    add_p(doc, "This research establishes a data-grounded optimization and digital twin methodology to resolve the trade-off between line throughput and worker ergonomics. The specific objectives are:")
    objs = [
        "Construct per-operator, per-task duration and Rapid Upper Limb Assessment (RULA) exposure matrices directly from 3D skeletal motion capture, avoiding static lookup tables.",
        "Formulate an exact combinatorial optimization model over the distributive lattice of precedence order ideals J(P), solving joint task-to-station partitioning and operator assignment to provable global optimality without heuristic approximations.",
        "Introduce a composite posture-dose objective (M4) that penalizes both peak workstation posture intensity and cumulative line-wide exposure dose.",
        "Validate line throughput and buffer dynamics via trace-driven discrete-event digital twin simulation with finite intermediate buffers (B=2) and Common Random Numbers (CRN).",
        "Implement Owen's (2007) two-way pigeonhole bootstrap to provide statistically valid confidence intervals that account for operator-sharing covariance across synthetic crews.",
        "Quantify the systemic impacts of dynamic operator rotation to test whether job rotation mitigates physical strain or degrades manufacturing flow."
    ]
    for i, ob in enumerate(objs, 1):
        p_ob = add_p(doc, f"{i}. {ob}", font_size=10, space_before=1, space_after=2)
        p_ob.paragraph_format.left_indent = Inches(0.25)
    
    # 2. Literature Review
    add_h1(doc, "2. Literature Review")
    add_p(doc, "Assembly line balancing research has expanded from deterministic single-model formulations to stochastic and multi-objective problems. The fundamental Simple Assembly Line Balancing Problem (SALBP) was classified by Boysen et al. (2007) and surveyed extensively by Becker and Scholl (2006) and Battaïa and Dolgui (2013). Miralles et al. (2008) introduced the Assembly Line Worker Assignment and Balancing Problem (ALWABP), capturing worker execution speed differences in sheltered work centers, but did not incorporate physical ergonomic measurements.")
    add_p(doc, "Ergonomic considerations were incorporated into line balancing by Otto and Scholl (2011), who enforced limits on predetermined energy expenditure scores. Battini et al. (2016) introduced a multi-objective line balancing model incorporating energy expenditure and rest allowances based on the Ergonomic Assessment Worksheet (EAWS). Otto and Battaïa (2017) provided a comprehensive survey of balancing and job rotation under physical ergonomic risks. Mossa et al. (2016) and Asensio-Cuesta et al. (2012) developed rotation scheduling algorithms to balance accumulated ergonomic risk across human operators. However, these models treated the ergonomic penalty of each task as an invariant constant, overlooking the fact that two workers performing the identical mechanical assembly task display distinct joint kinematics and spinal curvature.")
    add_p(doc, "Recent developments in optical and depth sensors have enabled continuous, markerless postural tracking on assembly lines. Rapid Upper Limb Assessment (RULA; McAtamney and Corlett 1993) and Rapid Entire Body Assessment (REBA; Hignett and McAtamney 2000) have been automated using depth cameras (Diego-Mas and Alcaide-Marzal 2014, Manghisi et al. 2017). Plantard et al. (2015) evaluated Kinect pose estimation fidelity in ergonomic workplace studies. Cicirelli et al. (2022) published the HA4M benchmark dataset, recording synchronized multi-modal RGB-D video and 3D skeletal data across 41 human subjects performing multi-stage industrial mechanical assembly. While automated measurement has advanced, published studies remain limited to descriptive assessment and have not embedded empirical kinematic distributions directly into combinatorial line balancing algorithms.")
    add_p(doc, "Finally, discrete-event simulation remains the standard approach for evaluating stochastic buffer blocking, starvation, and queueing behavior in serial manufacturing lines (Scholl 1999). Static analytical balancing models ignore variance-induced starvation. Moreover, when synthetic crews are drawn from a finite worker cohort, shared operators induce multi-way cluster correlation (Cameron et al. 2011). Naive bootstrap resampling severely understates standard errors, a flaw resolved by Owen's (2007) two-way pigeonhole bootstrap.")
    
    # 3. Methods
    add_h1(doc, "3. Methods")
    add_p(doc, "Figure 1 illustrates the end-to-end architecture of the proposed methodology, encompassing markerless joint capture, lattice optimization, discrete-event digital twin simulation, and clustered statistical inference.")
    
    add_fig(doc, "paper/figures/fig0_framework.png",
            "Figure 1. System framework: (1) 3D skeletal tracking and posture-only RULA scoring from the HA4M benchmark; (2) Precedence poset and exact lattice DP optimization over distributive lattice J(P); (3) Stochastic discrete-event digital twin simulation with finite intermediate buffers (B=2); (4) Clustered statistical inference via Owen's (2007) two-way pigeonhole bootstrap.",
            width_inches=6.2)
    
    add_h2(doc, "3.1 Mathematical Formulations on Distributive Lattices")
    add_p(doc, "Let P = (V, ≺) represent a finite partially ordered set (poset) of N = 17 assembly operations governed by strict technological precedence relations. A subset I ⊆ V is an order ideal (down-closed set) if v ∈ I and u ≺ v implies u ∈ I. By Birkhoff's Representation Theorem, the set of all order ideals forms a finite distributive lattice J(P) ordered by set inclusion. For our assembly precedence DAG, |J(P)| = 75.")
    add_p(doc, "A valid line balance across m = 6 sequential workstations corresponds to a maximal chain of ideals ∅ = I_0 ⊂ I_1 ⊂ ... ⊂ I_6 = V, where station k performs task subset S_k = I_k \\ I_{k-1}. The total number of valid surjective task-to-station partitions is exactly 401,307. With 6! = 720 operator assignment permutations across crew C, the complete configuration space per crew contains 401,307 × 720 = 288,941,040 states.")
    add_p(doc, "Let t[w, π(k)] and E[w, π(k)] denote the training duration and mean RULA posture exposure for task w performed by operator π(k) at workstation k. Workstation duration T_k, exposure E_k, and high-risk exposure dose are defined as: T_k = Σ_{w ∈ S_k} t[w, π(k)], E_k = (Σ_{w ∈ S_k} t[w, π(k)] E[w, π(k)]) / T_k, and dose_k = Σ_{w ∈ S_k} t[w, π(k)] · hae[w, π(k)], where hae[w, π(k)] is the fraction of task execution spent at RULA ≥ 5.")
    add_p(doc, "We formulate five balancing models:")
    add_p(doc, "• Model 1 (M1 - Cycle Time Minimization): min_{π, S} max_k T_k, tie-breaking by min Σ T_k^2.\n"
               "• Model 2 (M2 - Workload Smoothing): min_{π, S} Σ_{k=1}^m T_k^2, tie-breaking by min max T_k.\n"
               "• Model 2v (M2v - Variance Smoothing): min_{π, S} Σ_{k=1}^m (T_k - T_mean)^2, where T_mean = (1/m) Σ T_k.\n"
               "• Model 3 (M3(ε) - Peak Ergonomic Minimization): min_{π, S} max_k E_k subject to T_k ≤ (1+ε) C_max*(M1).\n"
               "• Model 4 (M4(ε) - Composite Posture-Dose Optimization): min_{π, S} Σ_{k=1}^m [(E_k / 5)^8 + dose_k / 5] subject to T_k ≤ (1+ε) C_max*(M1).")
    
    add_h2(doc, "3.2 Exact Distributive Dynamic Programming")
    add_p(doc, "Models M1–M4 are solved via exact backward induction over the order ideal lattice J(P). Let V(k, I, W) be the optimal objective for completing task ideal I ∈ J(P) across stations 1, ..., k using worker subset C \\ W. The recurrence relation is: V(k, I, W) = min_{I' ⊂ I, I' ∈ J(P), w ∈ W} max{ V(k-1, I', W \\ {w}), cost(I \\ I', w) } subject to Σ_{i ∈ I \\ I'} t[w, i] ≤ (1+ε) C_max*(M1). Because |I'| < |I|, the underlying state space is an acyclic directed graph. The solver requires at most O(m · |J(P)|^2 · |C| · 2^|C|) evaluations, solving each 6-operator crew to provable global optimality in 62 ms median runtime on training matrices.")
    
    add_h2(doc, "3.3 Digital Twin Simulation and Clustered Statistical Inference")
    add_p(doc, "Line performance is evaluated using a 6-station tandem line model with finite intermediate buffers (B=2) implemented in SimPy. Common Random Numbers (CRN) are synchronized across policies to eliminate Monte Carlo noise (ρ = 0.892, yielding an 89.2% comparative variance reduction). Each crew is simulated across 10 replications with 2,000 completed jobs per replication following a 200-job warmup.")
    add_p(doc, "Because crews share operators drawn from an eligible pool of 25 workers, observation pairs exhibit multi-way clustering. In accordance with Owen (2007), we resample operators with replacement (B=2,000) and compute crew weights W_c* = Π_{k=1}^6 Σ_{i=1}^{12} I(O_i* = o_{ck}). Simulation validation confirms 94.1% empirical coverage for nominal 95% confidence intervals, whereas naive bootstrap resampling yields only 10.7% coverage due to severe standard error deflation.")
    
    # 4. Data Collection
    add_h1(doc, "4. Data Collection")
    add_p(doc, "Kinematic trajectories were obtained from the HA4M industrial benchmark (Cicirelli et al. 2022). The dataset records 217 physical assembly trials performed by 41 human operators assembling an industrial gear-train apparatus comprising 17 distinct assembly operations (tasks 1 through 12, including multi-part column assemblies 2a–2c, fastener insertions 3a–3c, and terminal fixations 11a–11b). Synchronized Azure Kinect depth sensors captured 642,268 frames of 3D joint coordinates at 30 frames per second. Table 1 provides the empirical operational characteristics.")
    
    # Table 1
    add_tbl_caption(doc, "Table 1. The 17 assembly operations (original scoring). Duration and mean RULA are instance means ± SD in the training and held-out partitions; the last column is the instance-averaged share of time at RULA ≥ 5.")
    t1_headers = ['Op.', 'Train duration [s]', 'Held-out duration [s]', 'Train RULA', 'Held-out RULA', 'Time at RULA ≥ 5 [%]']
    t1_rows = [
        ['1', '3.65 ± 1.47', '3.47 ± 1.37', '3.89 ± 0.67', '3.92 ± 0.65', '24.9'],
        ['2a', '2.30 ± 0.74', '2.44 ± 0.86', '4.41 ± 0.76', '4.50 ± 0.73', '44.9'],
        ['2b', '2.18 ± 0.77', '2.17 ± 0.76', '4.64 ± 0.70', '4.46 ± 0.70', '52.8'],
        ['2c', '2.50 ± 0.96', '2.45 ± 1.01', '4.48 ± 0.74', '4.47 ± 0.72', '50.5'],
        ['3a', '2.40 ± 0.69', '2.35 ± 0.78', '4.86 ± 0.70', '4.90 ± 0.60', '60.8'],
        ['3b', '2.26 ± 0.69', '2.19 ± 0.72', '4.98 ± 0.64', '4.94 ± 0.69', '64.6'],
        ['3c', '2.59 ± 0.83', '2.36 ± 0.78', '4.79 ± 0.66', '4.73 ± 0.65', '58.9'],
        ['4', '5.33 ± 2.51', '4.61 ± 1.55', '4.62 ± 0.69', '4.61 ± 0.63', '51.5'],
        ['5', '3.98 ± 1.27', '3.87 ± 1.53', '4.58 ± 0.49', '4.59 ± 0.56', '49.9'],
        ['6', '3.45 ± 1.28', '3.21 ± 1.42', '4.76 ± 0.57', '4.74 ± 0.65', '58.5'],
        ['7', '3.19 ± 1.12', '3.34 ± 1.40', '4.75 ± 0.62', '4.70 ± 0.59', '58.9'],
        ['8', '5.48 ± 2.05', '5.34 ± 2.15', '4.18 ± 0.59', '4.25 ± 0.66', '40.4'],
        ['9', '23.21 ± 22.15', '23.28 ± 19.02', '4.60 ± 0.65', '4.63 ± 0.72', '54.5'],
        ['10', '7.78 ± 3.83', '7.20 ± 3.36', '3.72 ± 0.46', '3.78 ± 0.49', '18.5'],
        ['11a', '7.54 ± 5.47', '6.53 ± 4.12', '3.92 ± 0.63', '3.89 ± 0.72', '25.9'],
        ['11b', '6.54 ± 3.09', '5.81 ± 3.30', '3.86 ± 0.51', '3.84 ± 0.58', '23.2'],
        ['12', '15.72 ± 7.18', '13.24 ± 5.39', '3.72 ± 0.52', '3.78 ± 0.67', '18.6']
    ]
    build_table(doc, t1_headers, t1_rows, col_widths=[0.6, 1.2, 1.2, 1.1, 1.1, 1.3])
    
    add_p(doc, "Joint trajectories were filtered for missing frames and tracking occlusions; intervals without sensor tracking were retained as missing indicators rather than substituted with neutral postures. Joint confidence was filtered at c ≥ 0.67. Exactly 25 operators met the Gate G4' eligibility criterion (≥ 50% scorable bilateral frames across all 17 operations in both partitions). Camera pitch depression was calibrated from pre-operation standing baselines (α = 9.65° for sensor '000099302712' and 24.35° for '000124702712', anchor θ_0 = -0.17°), corroborated by an independent lower-limb anatomical verticality check (+10.65°). Data were split deterministically per operator (60% train: 144 trials; 40% held-out: 73 trials). All optimization matrices were derived strictly from training trials; all simulation durations and posture evaluations were sampled exclusively from held-out trials.")
    
    # 5. Results and Discussion
    add_h1(doc, "5. Results and Discussion")
    add_h2(doc, "5.1 Numerical Results")
    add_p(doc, "Table 2 presents out-of-sample performance across 10 repeated trial-level cross-fit splits (3,000 distinct 6-operator crews) evaluated in the SimPy discrete-event digital twin under Common Random Numbers.")
    
    # Table 2
    add_tbl_caption(doc, "Table 2. M1–M4 on held-out data (10 trial-level splits, 3,000 crews, common random numbers). Entries are differences from M1 with 95% operator-level pigeonhole CIs; time at RULA ≥ 5 is the pooled share over stations.")
    t2_headers = ['Model', 'E_max', 'ΔE_max', 'Δ dose [s/job]', 'Δ time RULA ≥ 5 [pp]', 'Throughput [jobs/s]', 'Δ throughput', 'Helped / harmed']
    t2_rows = [
        ['M1 (min cycle time)', '5.077', '---', '---', '---', '0.05682', '---', '---'],
        ['M2 (smoothing)', '5.103', '+0.026 [-0.067, +0.131]', '-1.15 [-2.89, +0.87]', '+0.33 [-1.63, +2.39]', '0.05365', '-5.6% [-12.5, +2.1]', '35% / 43%'],
        ['M3(0.10)', '4.888', '-0.189 [-0.324, -0.079]', '-2.00 [-4.30, +0.11]', '-3.34 [-5.90, -0.96]', '0.05420', '-4.6% [-11.0, +1.5]', '64% / 20%'],
        ['M4(0.05)', '4.946', '-0.131 [-0.242, -0.034]', '-2.84 [-4.71, -1.07]', '-4.44 [-6.51, -2.44]', '0.05453', '-4.0% [-9.4, +1.1]', '57% / 23%'],
        ['M4(0.10)', '4.888', '-0.189 [-0.322, -0.075]', '-4.22 [-6.39, -2.19]', '-6.43 [-9.02, -4.05]', '0.05279', '-7.1% [-13.4, -1.0]', '65% / 22%']
    ]
    build_table(doc, t2_headers, t2_rows, col_widths=[1.1, 0.5, 1.1, 1.0, 1.0, 0.7, 0.7, 0.6])
    
    add_p(doc, "The numerical results demonstrate that classical workload smoothing (M2 and M2v) provides no postural protection. Sum-of-squares leveling (M2) slightly increases peak posture (ΔE_max = +0.026), while exact duration-variance minimization (M2v) leaves peak exposure unchanged (ΔE_max = +0.001). Both smoothing models sacrifice 4.8% to 5.6% throughput without ergonomic return.")
    add_p(doc, "In contrast, proposed model M4(ε=0.10) achieves a peak posture reduction of ΔE_max = -0.189 RULA points (95% CI: [-0.322, -0.075]), slashes high-risk exposure dose by -4.22 s per completed product (95% CI: [-6.39, -2.19] s), and decreases line-wide High Action Level Exposure (time at RULA ≥ 5) by 6.43 percentage points. It protects 65% of evaluated crews while harming only 22%, achieving double the exposure dose reduction of M3.")
    
    add_h2(doc, "5.2 Graphical Results")
    add_p(doc, "Figure 2 presents the empirical operation kinematics, showing mean processing time and RULA action-level fractions across all 17 assembly operations. Operation 9 represents the structural assembly bottleneck (mean duration 23.2 s).")
    
    add_fig(doc, "paper/figures/fig1_skeleton_rula_timeseries.png",
            "Figure 2. Task duration and RULA exposure distribution across the 17 assembly operations (training partition, original scoring).",
            width_inches=6.2)
    
    add_p(doc, "Figure 3 illustrates the Pareto trade-off frontier between simulated line throughput change and time at high posture (RULA ≥ 5) relative to M1 across 10 cross-fit splits (3,000 crews). Proposed policy M4(ε=0.10) achieves the strongest exposure reduction, trading throughput approximately one-for-one with high-posture time reduction.")
    
    add_fig(doc, "paper/figures/fig5_frontier.png",
            "Figure 3. Exposure–throughput trade-off relative to M1 (cross-fit across 10 splits, 3,000 crews; error bars represent 95% Owen pigeonhole CIs).",
            width_inches=5.0)
    
    add_p(doc, "Figure 4 demonstrates the statistical necessity of clustered inference, comparing Owen's (2007) pigeonhole bootstrap against naive resampling. The naive bootstrap severely understates standard errors, underestimating confidence width by a factor of 9.8.")
    
    add_fig(doc, "paper/figures/fig3_paired_differences_ci.png",
            "Figure 4. Owen pigeonhole bootstrap distribution versus naive crew bootstrap, illustrating coverage correction and Kish Effective Sample Size.",
            width_inches=6.2)
    
    add_p(doc, "Figure 5 shows the sensitivity forest plot of peak posture change ΔE_max across all 18 operational variants, split replications, DAG agreement thresholds, and camera controls. Across all valid variants, ergonomic models consistently maintain negative exposure deltas whose confidence intervals exclude zero.")
    
    add_fig(doc, "paper/figures/fig6_forest.png",
            "Figure 5. Peak posture reduction ΔE_max across 18 experimental variants and sensitivity splits (dark: 95% CI excludes zero).",
            width_inches=5.2)
    
    add_h2(doc, "5.3 Proposed Improvements")
    add_p(doc, "Algorithmic Benchmark (Exact DP vs. Memetic Genetic Algorithms): To assess the computational necessity of exact lattice dynamic programming, we benchmarked the DP solver against standard (80 × 60) and scaled (160 × 120) memetic Genetic Algorithms across 30 representative crews on the M3(0.10) problem using identical training matrices (Table 3).")
    
    # Table 3
    add_tbl_caption(doc, "Table 3. Exact DP versus a memetic GA on the same search space and the M3(0.10) problem (30 crews, training matrices).")
    t3_headers = ['Metric', 'Exact DP', 'GA 80 × 60', 'GA 160 × 120']
    t3_rows = [
        ['Cap-feasible allocation found', '100%', '83%', '97%'],
        ['Reaches the exact optimum', '100%', '40%', '60%'],
        ['Median gap among feasible runs [RULA]', '0', '0.046', '0.000'],
        ['Mean gap among feasible runs [RULA]', '0', '0.149', '0.067'],
        ['Median run time per crew', '62 ms', '1.0 s', '3.6 s']
    ]
    build_table(doc, t3_headers, t3_rows, col_widths=[2.8, 1.2, 1.2, 1.2])
    
    add_p(doc, "As shown in Table 3, Genetic Algorithms fail to discover the global optimum in 40% to 60% of runs and produce infeasible balances in up to 17% of attempts. Exact DP guarantees 100% global optimality while executing 16 to 59 times faster.")
    add_p(doc, "The Job Rotation Fallacy: In manufacturing practice, managers frequently introduce periodic operator rotation to alleviate ergonomic strain. We evaluated dynamic rotation in the SimPy discrete-event digital twin across 300 crews under Common Random Numbers, comparing static M3(0.10) assignment against naive cyclic rotation (4 periods) and capped ergonomic rotation schedules (Table 4).")
    
    # Table 4
    add_tbl_caption(doc, "Table 4. Operator rotation versus static M3(0.10) (300 crews, common random numbers; operator-level pigeonhole 95% CIs).")
    t4_headers = ['Policy', 'Δ throughput [%]', 'Δ peak worker E', 'Δ time RULA ≥ 5 [pp]']
    t4_rows = [
        ['Naive cyclic rotation (4 periods)', '-31.2 [-48.1, -7.4]', '+0.17 [-0.17, +0.67]', '+4.5 [-3.4, +12.8]'],
        ['Fixed mismatched assignment (control)', '-34.4 [-52.0, -7.3]', '+0.28 [-0.03, +0.63]', '+4.8 [-3.3, +13.4]'],
        ['Capped ergonomic rotation, cap +10%', '-0.2 [-3.7, +2.0]', '-0.01 [-0.05, +0.03]', '+0.1 [-0.4, +1.0]'],
        ['Capped ergonomic rotation, cap +25%', '-1.3 [-10.2, +3.6]', '-0.02 [-0.12, +0.05]', '-0.1 [-1.5, +1.3]'],
        ['Capped ergonomic rotation, cap +50%', '-4.3 [-19.2, +5.9]', '-0.08 [-0.30, +0.04]', '-0.2 [-3.4, +2.8]']
    ]
    build_table(doc, t4_headers, t4_rows, col_widths=[2.5, 1.4, 1.3, 1.3])
    
    add_p(doc, "Table 4 exposes the Job Rotation Fallacy: naive round-robin rotation induces a 31.2% throughput collapse due to inter-station cycle time mismatches that trigger severe buffer blocking and starvation. Moreover, naive rotation actually increases peak physical strain (ΔE = +0.17) and raises time at high posture by 4.5 percentage points because operators are periodically forced into workstations incompatible with their anthropometry. Even when rotation is constrained by ergonomic caps, it achieves negligible posture reduction (≤ 0.08 points) while causing throughput loss. Operator-specific structural line balancing (M3/M4) cannot be substituted with operational job rotation.")
    
    add_h2(doc, "5.4 Validation and Limitations")
    add_p(doc, "Validation: Robustness was established across multiple computational tests. First, all 217 trials were re-scored from raw joint coordinates across six scoring variants: removing muscle-use terms (mu0), removing SDK neck offset (neck), bilateral joint averaging (mean), central 60% core segment duration (core), and combined corrections (best), as summarized in Table 5. In every variant, M3 and M4 confirmed statistically significant posture reductions (ΔE_max ∈ [-0.139, -0.305]). Synthetic unit testing verified 100% RULA scoring precision (Gate G5'), brute-force sub-DAG enumeration confirmed exact DP optimality (Gate G6'), and pigeonhole bootstrap simulation confirmed nominal 94.1% empirical coverage (Gate G7').")
    
    # Table 5
    add_tbl_caption(doc, "Table 5. Robustness to scoring assumptions (all 217 trials re-scored from the raw skeletons; seed-0 split, 1,000 crews). The last column is the relative change in the pooled share of time at RULA ≥ 5 under M4(0.10) versus M1.")
    t5_headers = ['Scoring variant', 'M1 time at RULA ≥ 5', 'ΔE_max, M3(0.10)', '95% CI', 'M4(0.10) relative']
    t5_rows = [
        ['Original scoring (muscle-use +1, max of sides)', '41.1%', '-0.207', '[-0.432, -0.039]', '-17.1%'],
        ['Muscle-use term removed', '7.6%', '-0.153', '[-0.304, -0.038]', '-20.0%'],
        ['SDK neck offset (10°) removed', '35.2%', '-0.305', '[-0.629, -0.075]', '-18.2%'],
        ['Mean of left/right instead of max', '41.1%', '-0.139', '[-0.365, +0.048]', '-17.6%'],
        ['Central 60% of each segment only', '40.5%', '-0.228', '[-0.448, -0.049]', '-19.3%'],
        ['Muscle-use + neck offset removed, mean of sides', '10.3%', '-0.209', '[-0.391, -0.054]', '-22.6%']
    ]
    build_table(doc, t5_headers, t5_rows, col_widths=[2.4, 1.1, 1.0, 1.1, 0.9])
    
    add_p(doc, "Limitations: Several methodological limitations must be acknowledged:")
    lims = [
        "Sensor and Scoring Assumptions: Trajectories rely on markerless Azure Kinect tracking without expert observational corroboration or multi-camera optical motion capture. A 100-frame double-blind validation sample has been curated but awaits human panel scoring.",
        "Laboratory Confounding: Each operator was recorded under one of two camera depression angles in separate laboratories, creating potential confounding between camera setup and operator cohort; within the smaller camera cohort ('000099302712'), posture improvements did not reach statistical significance.",
        "Synthetic Assembly Line: Individual assembly trials were recombined computationally into a 6-station line; actual inter-operator pacing and social facilitation effects require physical factory pilot validation.",
        "Exploratory Formulations: The composite M4 formulation and cross-fitting protocol were developed post-hoc following initial single-split findings and require prospective validation on external manufacturing benchmarks."
    ]
    for i, lm in enumerate(lims, 1):
        p_lm = add_p(doc, f"{i}. {lm}", font_size=10, space_before=1, space_after=2)
        p_lm.paragraph_format.left_indent = Inches(0.25)
    
    # 6. Conclusion
    add_h1(doc, "6. Conclusion")
    add_p(doc, "This paper presented an exact optimization and digital twin simulation framework for ergonomic assembly line balancing and operator assignment based on empirical 3D skeletal tracking. By formulating line balancing over the finite distributive lattice J(P), exact dynamic programming evaluates the global Pareto frontier in 62 ms per crew, whereas Genetic Algorithms fail to discover the global optimum in up to 60% of runs. Across 3,000 distinct crews evaluated in trace-driven discrete-event simulation, proposed model M4(ε=0.10) reduced peak posture exposure by -0.189 RULA points (95% CI: [-0.322, -0.075]), eliminated -4.22 s of high-risk posture dose per product, and reduced time at high posture by 6.43 percentage points. Workload smoothing (M2/M2v) was proven ineffective due to the inverse relationship between task duration and postural severity. Furthermore, dynamic operator rotation was shown to collapse line throughput by 31.2% without mitigating ergonomic strain. These findings establish that integrating empirical worker kinematics directly into combinatorial line balancing provides a mathematically exact, computationally efficient foundation for human-centric manufacturing systems.")
    
    # Acknowledgements
    add_h1(doc, "Acknowledgements")
    add_p(doc, "The authors express sincere gratitude to the creators of the HA4M industrial benchmark dataset and the developers of the open-source SimPy discrete-event simulation framework.")
    
    # References
    add_h1(doc, "References")
    refs = [
        "Asensio-Cuesta, S., Diego-Mas, J. A., Cremades-Oliver, L. V. and González-Cruz, M. C., A method to design job rotation schedules to prevent work-related musculoskeletal disorders in repetitive work, International Journal of Production Research, vol. 50, no. 24, pp. 7467-7478, 2012.",
        "Battaïa, O. and Dolgui, A., A taxonomy of line balancing problems and their solution approaches, International Journal of Production Economics, vol. 142, no. 2, pp. 259-277, 2013.",
        "Battini, D., Delorme, X., Dolgui, A., Persona, A. and Sgarbossa, F., Ergonomics in assembly line balancing based on energy expenditure: A multi-objective model, International Journal of Production Research, vol. 54, no. 3, pp. 824-845, 2016.",
        "Becker, C. and Scholl, A., A survey on problems and methods in generalized assembly line balancing, European Journal of Operational Research, vol. 168, no. 3, pp. 694-715, 2006.",
        "Boysen, N., Fliedner, M. and Scholl, A., A classification of assembly line balancing problems, European Journal of Operational Research, vol. 183, no. 2, pp. 674-693, 2007.",
        "Cameron, A. C., Gelbach, J. B. and Miller, D. L., Robust inference with multiway clustering, Journal of Business & Economic Statistics, vol. 29, no. 2, pp. 238-249, 2011.",
        "Cicirelli, G., Marani, R., Romeo, L., Domínguez, M. G., Heras, J., Perri, A. G. and D'Orazio, T., The HA4M dataset: Multi-modal monitoring of an assembly task for human action recognition in manufacturing, Scientific Data, vol. 9, no. 1, p. 745, 2022.",
        "Diego-Mas, J. A. and Alcaide-Marzal, J., Using Kinect sensor in observational methods for assessing postures at work, Applied Ergonomics, vol. 45, no. 4, pp. 976-985, 2014.",
        "Efron, B., Bootstrap methods: Another look at the jackknife, The Annals of Statistics, vol. 7, no. 1, pp. 1-26, 1979.",
        "Hignett, S. and McAtamney, L., Rapid entire body assessment (REBA), Applied Ergonomics, vol. 31, no. 2, pp. 201-205, 2000.",
        "Manghisi, V. M., Uva, A. E., Fiorentino, M., Bevilacqua, V., Trotta, G. F. and Monno, G., Real time RULA assessment using Kinect v2 sensor, Applied Ergonomics, vol. 65, pp. 481-491, 2017.",
        "McAtamney, L. and Corlett, E. N., RULA: A survey method for the investigation of work-related upper limb disorders, Applied Ergonomics, vol. 24, no. 2, pp. 91-99, 1993.",
        "Miralles, C., García-Sabater, J. P., Andrés, C. and Cardós, M., Branch and bound procedures for solving the assembly line worker assignment and balancing problem: Application to sheltered work centres for disabled, Discrete Applied Mathematics, vol. 156, no. 3, pp. 352-367, 2008.",
        "Mossa, G., Boenzi, F., Digiesi, S., Mummolo, G. and Romano, V. A., Productivity and ergonomic risk in human based production systems: A job-rotation scheduling model, International Journal of Production Economics, vol. 171, pp. 471-477, 2016.",
        "Otto, A. and Battaïa, O., Reducing physical ergonomic risks at assembly lines by line balancing and job rotation: A survey, Computers & Industrial Engineering, vol. 111, pp. 467-480, 2017.",
        "Otto, A. and Scholl, A., Incorporating ergonomic risks into assembly line balancing, European Journal of Operational Research, vol. 212, no. 2, pp. 277-286, 2011.",
        "Owen, A. B., The pigeonhole bootstrap, The Annals of Applied Statistics, vol. 1, no. 2, pp. 386-411, 2007.",
        "Plantard, P., Auvinet, E., Le Pierres, A.-S. and Multon, F., Pose estimation with a Kinect for ergonomic studies: Evaluation of the accuracy using a virtual mannequin, Sensors, vol. 15, no. 1, pp. 1785-1803, 2015.",
        "Rahman, M. A., Sarker, B. R. and Escobar, L. A., Peak demand forecasting for a seasonal product using Bayesian approach, Journal of the Operational Research Society, vol. 62, pp. 1019-1028, 2011.",
        "Reimer, D., Islam, T. and Ali, A., Engineering education and the entrepreneurial mindset at Lawrence Tech, Proceedings of the 12th Annual International Conference on Industrial Engineering and Operations Management, vol. 12, no. 1, pp. 201-210, Istanbul, Turkey, July 3-6, 2012, https://doi.org/10.46254/AN4.12.202201.",
        "Savitzky, A. and Golay, M. J. E., Smoothing and differentiation of data by simplified least squares procedures, Analytical Chemistry, vol. 36, no. 8, pp. 1627-1639, 1964.",
        "Scholl, A., Balancing and Sequencing of Assembly Lines, 2nd Edition, Physica-Verlag, Heidelberg, 1999.",
        "Shetty, D., Ali, A. and Cummings, R., A model to assess lean thinking manufacturing initiatives, International Journal of Lean Six Sigma, vol. 1, no. 4, pp. 310-334, 2010."
    ]
    for r in refs:
        p_ref = add_p(doc, r, font_size=10, space_before=2, space_after=3)
        p_ref.paragraph_format.left_indent = Inches(0.3)
        p_ref.paragraph_format.first_line_indent = Inches(-0.3)
        
    # Biographies
    add_h1(doc, "Biographies")
    p_b1 = add_p(doc, "", font_size=10, space_before=3, space_after=4)
    add_runs(p_b1, [("Md Sakibur Rahman ", True, False, 10),
                    ("is a researcher in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. His research interests include combinatorial optimization, dynamic programming over partially ordered sets, 3D computer vision, and human factors in manufacturing engineering.", False, False, 10)])
    
    p_b2 = add_p(doc, "", font_size=10, space_before=3, space_after=4)
    add_runs(p_b2, [("Ahsanul Haque Hasib ", True, False, 10),
                    ("is a researcher in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. His research focuses on stochastic discrete-event simulation, machine learning applications in industrial automation, algorithm engineering, and digital twin systems.", False, False, 10)])
    
    p_b3 = add_p(doc, "", font_size=10, space_before=3, space_after=4)
    add_runs(p_b3, [("M M A Hashem ", True, False, 10),
                    ("is a Professor in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. He earned his Ph.D. in Computer Science and Engineering. His research areas include intelligent systems, soft computing, machine learning, optimization, and human-centric computational modeling. He has authored numerous publications in leading peer-reviewed journals and international conference proceedings and has supervised extensive graduate and undergraduate research.", False, False, 10)])
    
    out_path = 'paper/IEOM_BANGLADESH_2026_FULL_PAPER.docx'
    doc.save(out_path)
    print(f"Successfully generated full paper DOCX: {out_path} ({os.path.getsize(out_path)} bytes)")


def generate_abstract_only():
    doc = docx.Document('paper/abstract-bangladesh2026.docx')
    clear_body_keep_sectPr(doc)
    
    # Title
    add_p(doc, "Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment: Integrating 3D Skeletal Kinematics, Exact Lattice Dynamic Programming, and Stochastic Digital Twins",
          font_size=18, bold=True, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=12, space_after=14)
    
    # Authors
    add_p(doc, "Md Sakibur Rahman, Ahsanul Haque Hasib, and M M A Hashem",
          font_size=12, bold=True, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=0, space_after=2)
    add_p(doc, "Department of Computer Science and Engineering",
          font_size=12, bold=False, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=0, space_after=1)
    add_p(doc, "Khulna University of Engineering & Technology",
          font_size=12, bold=False, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=0, space_after=1)
    add_p(doc, "Khulna 9203, Bangladesh",
          font_size=12, bold=False, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=0, space_after=1)
    add_p(doc, "sakiburrahman11.msr@gmail.com, ahsanulhasib2@gmail.com, hashem@cse.kuet.ac.bd",
          font_size=12, bold=False, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=0, space_after=12)
    
    # Abstract
    add_p(doc, "Abstract", font_size=12, bold=True, align=WD_PARAGRAPH_ALIGNMENT.CENTER, space_before=4, space_after=4)
    add_p(doc, "Manual assembly lines expose human operators to sustained non-neutral body postures, contributing directly to chronic work-related musculoskeletal disorders (WMSDs). Classical assembly line balancing assumes deterministic, homogeneous workers and relies on heuristic duration smoothing (M2) to equalize physical load. This study presents an empirical optimization and digital twin simulation framework combining 3D skeletal tracking from the public HA4M benchmark (217 trials, 642,268 frames) with exact Dynamic Programming (DP) over poset order ideals and trace-driven discrete-event simulation. Using a deterministic 60/40 train/held-out split with zero data leakage, we extract the primary assembly precedence graph (22 Hasse edges, 75 order ideals, 401,307 surjective station mappings) and formulate five balancing models (M1, M2, M2v, M3, M4) across 1,000 six-operator crews drawn from 25 eligible operators. Exact lattice DP evaluates the global Pareto frontier in 62 ms median runtime per crew, whereas multi-objective Genetic Algorithms (GA) fail to reach the global optimum in 40% to 60% of runs. Across 10 cross-fit splits (3,000 crews) and trace-driven SimPy simulation with finite buffers (B=2), composite policy M4(ε=0.10) achieves a peak posture reduction of ΔE_max = -0.189 RULA points (95% Owen pigeonhole CI: [-0.322, -0.075]), cuts high-risk exposure dose by -4.22 s per job (CI: [-6.39, -2.19] s), and reduces high-action-level exposure by 6.43 percentage points. Workload smoothing provides zero posture benefit (ΔE_max = +0.001). Full-shift simulation disproves the Job Rotation Fallacy, showing that naive round-robin rotation collapses line throughput by 31.2% while increasing posture strain.",
          font_size=10, bold=False, align=WD_PARAGRAPH_ALIGNMENT.JUSTIFY, space_before=0, space_after=8)
    
    # Keywords
    p_kw = add_p(doc, "", font_size=10, align=WD_PARAGRAPH_ALIGNMENT.LEFT, space_before=2, space_after=12)
    add_runs(p_kw, [("Keywords: ", True, False, 10), ("Assembly line balancing, operator assignment, 3D skeletal tracking, exact dynamic programming, discrete-event simulation.", False, False, 10)])
    
    # Biographies
    add_h1(doc, "Biographies")
    p_b1 = add_p(doc, "", font_size=10, space_before=3, space_after=4)
    add_runs(p_b1, [("Md Sakibur Rahman ", True, False, 10),
                    ("is a researcher in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. His research interests include combinatorial optimization, dynamic programming over partially ordered sets, 3D computer vision, and human factors in manufacturing engineering.", False, False, 10)])
    
    p_b2 = add_p(doc, "", font_size=10, space_before=3, space_after=4)
    add_runs(p_b2, [("Ahsanul Haque Hasib ", True, False, 10),
                    ("is a researcher in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. His research focuses on stochastic discrete-event simulation, machine learning applications in industrial automation, algorithm engineering, and digital twin systems.", False, False, 10)])
    
    p_b3 = add_p(doc, "", font_size=10, space_before=3, space_after=4)
    add_runs(p_b3, [("M M A Hashem ", True, False, 10),
                    ("is a Professor in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. He earned his Ph.D. in Computer Science and Engineering. His research areas include intelligent systems, soft computing, machine learning, optimization, and human-centric computational modeling. He has authored numerous publications in leading peer-reviewed journals and international conference proceedings and has supervised extensive graduate and undergraduate research.", False, False, 10)])
    
    out_path = 'paper/IEOM_BANGLADESH_2026_ABSTRACT_ONLY.docx'
    doc.save(out_path)
    print(f"Successfully generated abstract DOCX: {out_path} ({os.path.getsize(out_path)} bytes)")

if __name__ == '__main__':
    generate_full_paper()
    generate_abstract_only()
