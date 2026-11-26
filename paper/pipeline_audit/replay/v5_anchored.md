<!--block:B0001-->
# Manuscript Snapshot v5 (Post-Stage-6 Writing-Guide & IEOM Template Polish)

<!--block:B0002-->
**Source**: IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx

<!--block:B0003-->
[P000] Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment: Integrating 3D Skeletal Kinematics, Exact Lattice Dynamic Programming, and Stochastic Digital Twins

<!--block:B0004-->
[P001] Md Sakibur Rahman, Ahsanul Haque Hasib, and M M A Hashem

<!--block:B0005-->
[P002] Department of Computer Science and Engineering

<!--block:B0006-->
[P003] Khulna University of Engineering & Technology

<!--block:B0007-->
[P004] Khulna 9203, Bangladesh

<!--block:B0008-->
[P005] sakiburrahman11.msr@gmail.com, ahsanulhasib2@gmail.com, hashem@cse.kuet.ac.bd

<!--block:B0009-->
[P006] Abstract

<!--block:B0010-->
[P007] Manual assembly exposes operators to sustained awkward postures, yet classical line balancing treats workers as uniform and relies on duration smoothing (M2) with unproven postural benefit. We combine 3D skeletal tracking from the HA4M benchmark (217 trials, 642,268 frames, 41 operators) with exact lattice dynamic programming (DP) and discrete-event simulation. Across a 60/40 known-operator split (144 train, 73 held-out trials; 25 Gate G4'-eligible operators, 22 Hasse edges, 75 order ideals, and 401,307 station maps on seed 0), we evaluate M1, M2, M2v, pre-specified primary M3(ε) (Emax = 4.930, ΔEmax = −0.207 at ε = 0.10), and post-hoc composite M4(ε). On 30 crews, Numba exact DP solved M1–M3 in 62 ms median per crew versus 40%–60% optima for pure-Python genetic algorithms. Across 10 post-hoc cross-fit splits (3,000 crews; 23–27 eligible operators, 75–110 ideals), M4(0.10) matched M3(0.10) in peak Rapid Upper Limb Assessment (RULA) exposure (Emax = 4.888, −0.189, 95% CI [−0.322, −0.075], 65% helped vs. 22% harmed), cut dose by 4.22 s/job ([−6.39, −2.19]), and reduced RULA ≥ 5 time by 6.43 percentage points (−7.1% throughput, [−13.4%, −1.0%]). M4(0.05) lowered RULA ≥ 5 time by 4.44 pp at −4.0% throughput (CI [−9.4%, +1.1%], compatible with losses up to 9.4%), while M2 (+0.026) and M2v (+0.001) gave no posture benefit. Under stationary M3(0.10) partitions without fatigue recovery, naive cyclic rotation reduced throughput by 31.2% (control −34.4%) without exposure gain; camera confounding and pending physical panel scoring scope these findings to kinematics proxies on known laboratory operators.

<!--block:B0011-->
[P008] Keywords

<!--block:B0012-->
[P009] Assembly line balancing, operator assignment, 3D skeletal tracking, exact dynamic programming, and discrete-event simulation.

<!--block:B0013-->
[P010] 1. Introduction

<!--block:B0014-->
[P011] Manual assembly remains essential to discrete manufacturing across automotive, aerospace, and electronics sectors because complex mechanical builds rely on human dexterity, tactile feedback, and adaptability. However, repetitive non-neutral postures, extreme joint angles, and sustained awkward reaches drive work-related musculoskeletal disorders (WMSDs), causing worker discomfort, absenteeism, and heavy compensation costs.

<!--block:B0015-->
[P012] Classical Assembly Line Balancing (ALB) partitions tasks across sequential workstations to minimize cycle time Cmax under precedence constraints (Scholl 1999, Boysen et al. 2007, Battaïa and Dolgui 2013). Standard formulations treat task durations as static constants and assume identical worker biomechanics. When physical strain is considered in practice, engineers commonly apply workload smoothing (M2) by minimizing Σ Tk2, assuming that equalizing workstation times distributes fatigue evenly across operators.

<!--block:B0016-->
[P013] Empirical motion analysis challenges this assumption because postural exposure does not co-vary positively with execution duration within tasks. Across all 138 trials of the 25 Gate G4'-eligible operators in the HA4M benchmark (Cicirelli et al. 2022), 2,243 of 2,346 operation instances satisfied the ≥ 50% bilateral frame-coverage criterion (1,456 training and 787 held-out instances). We fitted an exploratory linear mixed-effects regression on log-duration with operation fixed effects and operator random intercepts: log(durations) ~ RULAcentered + Operation + (1 | Operator). Comparing faster and slower executions of the same assembly operation revealed an inverse observational association (β = −0.0577, SE = 0.0126, z = −4.58, two-tailed asymptotic p = 4.66 × 10−6, 95% CI [−0.0825, −0.0330]; −5.61% duration per +1 RULA unit; operator variance σop2 = 0.0796, residual variance σresid2 = 0.1026, intraclass correlation coefficient [ICC] = 0.437).

<!--block:B0017-->
[P014] This negative within-operation slope persisted under a small-sample t24 reference (df = 24 operators; two-tailed p = 1.21 × 10−4, 95% CI [−0.0838, −0.0317]) and with crossed random intercepts (1 | Operator) + (1 | Trial) across all 138 trials (β = −0.0428, SE = 0.0128, z = −3.36, two-tailed p = 7.89 × 10−4; σop2 = 0.0725, σtrial2 = 0.0162, σresid2 = 0.0903). It also held within each partition independently (training n = 1,456: β = −0.0394, p = 0.0139; held-out n = 787: β = −0.0664, p = 0.0013). Strictly associative rather than causal evidence of fatigue, this inverse coupling shows that rapid executions frequently coincide with awkward postures. Equalizing workstation times alone can therefore concentrate fast, kinematically demanding tasks on the same worker (a mechanism not tested causally), motivating operator-specific, posture-aware line balancing.

<!--block:B0018-->
[P015] 1.1 Objectives

<!--block:B0019-->
[P016] This research establishes a data-grounded optimization and digital twin methodology to resolve the trade-off between line throughput and worker ergonomics. The specific objectives are:

<!--block:B0020-->
[P017] 1. Construct per-operator, per-task duration and Rapid Upper Limb Assessment (RULA) exposure matrices directly from 3D skeletal motion capture rather than static lookup tables.

<!--block:B0021-->
[P018] 2. Formulate an exact combinatorial optimization model over the distributive lattice of precedence order ideals J(P), solving joint task-to-station partitioning and operator assignment to global optimality (exact for M1–M4; M2v near-exact by construction, Section 3.2).

<!--block:B0022-->
[P019] 3. Introduce a post-hoc composite posture-dose objective (M4) that jointly penalizes peak workstation posture intensity and cumulative line-wide high-posture dose.

<!--block:B0023-->
[P020] 4. Validate line throughput and buffer blocking dynamics via a trace-driven discrete-event digital twin with finite intermediate buffers (B = 2) and Common Random Numbers (CRN).

<!--block:B0024-->
[P021] 5. Implement Owen's (2007) pigeonhole bootstrap for six-member crews (R = 2,000 replicates) to quantify confidence intervals under shared-operator covariance.

<!--block:B0025-->
[P022] 6. Quantify the throughput and exposure impacts of dynamic operator rotation under stationary task partitions to test whether cyclic switching mitigates postural strain or disrupts manufacturing flow.

<!--block:B0026-->
[P023] 2. Literature Review

<!--block:B0027-->
[P024] Assembly line balancing research has progressed from deterministic single-model problems toward stochastic, worker-heterogeneous, and human-centered formulations. Boysen et al. (2007) classified the Simple Assembly Line Balancing Problem (SALBP), and Becker and Scholl (2006) and Battaïa and Dolgui (2013) surveyed exact and heuristic solution families. To represent workforce diversity, Miralles et al. (2008) introduced the Assembly Line Worker Assignment and Balancing Problem (ALWABP) for heterogeneous execution speeds in sheltered work centers; however, these speed-only models omit empirical postural exposure.

<!--block:B0028-->
[P025] Subsequent studies embedded ergonomic metrics directly into balancing and rotation schedules. Otto and Scholl (2011) constrained workstation risk ceilings using Occupational Repetitive Action (OCRA), the Ergonomic Assessment Worksheet (EAWS), and National Institute for Occupational Safety and Health (NIOSH) lifting limits, while Battini et al. (2016) combined EAWS with metabolic energy expenditure and rest allowances. For multi-period workforce management, Asensio-Cuesta et al. (2012), Mossa et al. (2016), and Otto and Battaïa (2017) developed job-rotation models to balance cumulative load across shifts. More recently, Abdous et al. (2023) solved exact ergonomic SALBP models incorporating muscular fatigue and recovery, Alfaro-Pozo and Bautista-Valhondo (2024) examined the cost of strict ergonomic ceilings, and Abdous et al. (2025) paired scenario optimization with simulation under variable task durations. Yet across these ergonomic ALB and ALWABP studies, task exposure coefficients remain worker-invariant lookup constants rather than empirical per-operator 3D kinematic measurements.

<!--block:B0029-->
[P026] In parallel, depth sensors have enabled automated observational posture scoring outside laboratory marker cages. Rapid Upper Limb Assessment (RULA; McAtamney and Corlett 1993) and Rapid Entire Body Assessment (REBA; Hignett and McAtamney 2000) remain standard upper-limb and whole-body screening tools, with depth-camera systems automating the Ovako Working Posture Analysing System (OWAS; Diego-Mas and Alcaide-Marzal 2014) and real-time RULA (Manghisi et al. 2017). Still, Plantard et al. (2015) and Scataglini et al. (2025) showed that single-view Kinect capture suffers higher joint error and distal self-occlusion (at wrists, handtips, and forearm pronation) than optical marker systems. Cicirelli et al. (2022) released the HA4M dataset with synchronized 3D skeletal trajectories from 41 subjects performing standing gear-train assembly, yet prior vision-ergonomics work stays descriptive and does not embed per-operator posture distributions into exact optimization.

<!--block:B0030-->
[P027] Finally, stochastic discrete-event simulation captures inter-station blocking and starvation omitted by deterministic cycle-time formulas (Scholl 1999). When multi-worker crews share individuals from a finite operator pool, naive crew bootstrap resampling (Efron 1979) ignores multi-way cluster dependence (Cameron et al. 2011) and severely understates standard errors; Owen's (2007) pigeonhole bootstrap resolves this bias by resampling the underlying workers. Consequently, existing literature lacks an integrated, held-out-evaluated framework that unites empirical 3D operator kinematics, exact distributive-lattice optimization, stochastic digital twin validation, and cluster-robust inference.

<!--block:B0031-->
[P028] 3. Methods

<!--block:B0032-->
[P029] Figure 1 summarizes the four-stage methodological pipeline: skeletal posture extraction, exact distributive-lattice optimization, finite-buffer digital twin simulation, and pigeonhole bootstrap inference.

<!--block:B0033-->
[P030] 

<!--block:B0034-->
[P031] Figure 1. System framework: (1) 3D skeletal tracking (25 eligible of 41 operators) and posture-only RULA scoring from HA4M producing worker-by-task matrices t[w, j] and E[w, j]; (2) Observed-order precedence poset and exact lattice DP optimization over J(P) (62 ms median for pre-specified primary M1–M3 in the 30-crew Table 3 benchmark; M4 and cross-fit added post-hoc); (3) Event-equivalent stochastic digital twin simulation with finite buffers (B = 2) and CRN; (4) Clustered inference via Owen's (2007) pigeonhole bootstrap (R = 2,000 replicates) reporting post-hoc M4(0.10) peak exposure (−0.189), dose (−4.22 s/job), and high-posture share (−6.43 pp) separately.

<!--block:B0035-->
[P032] 3.1 Mathematical Formulations on Distributive Lattices

<!--block:B0036-->
[P033] Let P = (V, ≺) denote a finite partially ordered set (poset) of N = 17 assembly operations governed by observed-order precedence inferred from training trials rather than assumed mechanical necessity. A directed edge u ≺ v is added whenever operation u precedes v across 100% of training trials, yielding 22 Hasse edges and 75 order ideals on primary split seed 0. Across the 10 cross-fit splits, the distributive lattice spans |J(P)| ∈ [75, 110] (95–109 closure edges); lowering the agreement threshold to 99% and 97% on seed 0 adds ordering edges and contracts the lattice to 27 order ideals (22,425 station maps) and 21 order ideals (8,827 maps), respectively. A subset I ⊆ V is an order ideal (down-closed set) if v ∈ I and u ≺ v imply u ∈ I, and by Birkhoff's Representation Theorem all order ideals form a finite distributive lattice J(P) under set inclusion.

<!--block:B0037-->
[P034] A valid line balance across m = 6 sequential workstations corresponds to a maximal chain ∅ = I0 ⊂ I1 ⊂ … ⊂ I6 = V, where station k performs task subset Sk = Ik \ Ik−1. The total number of valid surjective task-to-station partitions on seed 0 is 401,307; combined with 6! = 720 operator permutations per six-worker crew C, the full configuration space contains 288,941,040 states. Indexing tasks by j ∈ V and crew workers by w = π(k) ∈ C, let t[w, j] and E[w, j] denote the training duration and mean RULA exposure for task j performed by worker w, and hae[w, j] denote the fraction of task execution at RULA ≥ 5. Station duration, exposure, and high-risk dose are defined as:

<!--block:B0038-->
[P035] 	Tk = Σj ∈ Sₖ t[π(k), j],   Ek = (Σj ∈ Sₖ t[π(k), j] · E[π(k), j]) / Tk,   dosek = Σj ∈ Sₖ t[π(k), j] · hae[π(k), j]	(1)

<!--block:B0039-->
[P036] We formulate five balancing models over (π, S):

<!--block:B0040-->
[P037] 	M1 (Min Cycle Time):  minπ, S maxk Tk   (tie-break: min Σk=1m Tk2)	(2)

<!--block:B0041-->
[P038] 	M2 (Workload Smoothing):  minπ, S Σk=1m Tk2   |   M2v (Variance):  minπ, S Σk=1m (Tk − Tmean)2	(3)

<!--block:B0042-->
[P039] M3(ε) (Pre-specified Primary Peak Ergonomic Min):   minπ, S maxk Ek   s.t.   Tk ≤ (1 + ε) Cmax*(M1)	(4)

<!--block:B0043-->
[P040] 	M4(ε) (Post-hoc Composite Posture-Dose):  minπ, S Σk=1m [(Ek / 5)8 + dosek / 5]   s.t.  Tk ≤ (1 + ε) Cmax*(M1)	(5)

<!--block:B0044-->
[P041] Equation (5) was formulated post-hoc after the initial single-split M1–M3 evaluation. The denominator 5 anchors both penalties to RULA Action Level 3 (RULA ≥ 5, investigate and change soon): the barrier (Ek / 5)8 acts as a separable smooth soft-max penalty on stations exceeding RULA 5, while dosek / 5 penalizes cumulative high-posture seconds per job. Section 5.4 evaluates sensitivity to both the barrier exponent (p ∈ {2, 4, 8, 16, 32}) and scale normalization.

<!--block:B0045-->
[P042] 3.2 Exact Distributive Dynamic Programming

<!--block:B0046-->
[P043] M1–M4 are solved by dynamic programming over J(P). After k stations, the state is (I, U), where I ∈ J(P) is the completed task ideal and U ⊆ C is the set of workers already assigned (|U| = k); V(0, ∅, ∅) = 0 and the terminal state is V(6, V, C). Reading backward from state (I, U), station k is staffed by worker w ∈ U performing non-empty task increment I \ I′ for an ideal I′ ⊊ I, transitioning from (I′, U \ {w}). Station duration T(I \ I′, w), exposure E(I \ I′, w), and dose d(I \ I′, w) depend solely on this transition pair. For min-max formulations (M1, M3), the constrained recurrence is:

<!--block:B0047-->
[P044] 	V(k, I, U) = min over I′ ⊊ I, w ∈ U of max{ V(k−1, I′, U∖{w}), cost(I∖I′, w) }; admissible only if T(I∖I′, w) ≤ (1+ε)Cmax*(M1) (M3 and M4)	(6)

<!--block:B0048-->
[P045] For additive objectives (M2: Σ Tk2; M4: Σ [(Ek/5)8 + dosek/5]), summation replaces the max operator in Eq. (6). Because a single-pass min-max recurrence breaks lexicographic tie-breaking on Cmax and Σ Tk2, the solver enforces exact hierarchical optimality via binary search (dp_solver.py). Specifically, M1 binary-searches sorted candidate station durations while minimizing Σ Tk2 to guarantee exact lexicographic (Cmax*, Σ Tk2), whereas M3(ε) nests binary searches over Ecap and Tcap ≤ (1 + ε)Cmax*(M1) while minimizing Σ Tk2 to attain exact (Emax*, Cmax, Σ Tk2). For variance smoothing (M2v), we scan scalar targets τ on a 0.05 s grid across [0.5 · (1/6) Σj minw t[w, j], 2.0 · Cmax*(M1)] (v4tools.py), making Σ |Tk − τ|2 additive, and polish with up to six fixed-point steps τ ← Tmean (within 1.5 · 0.052 ≈ 0.004 s2).

<!--block:B0049-->
[P046] Because |I′| < |I|, DP transitions form a directed acyclic graph (DAG) of size O(m · |J(P)|2 · |C| · 2|C|). On a Windows 8-core Intel workstation (Python 3.11.9, Numba 0.61.2 JIT), the 30-crew M1–M3(∞) Table 3 benchmark completed in 62.1 ms median per crew (excluding initial JIT compilation). A reproducible 35-crew timing log (dp_model_timings.json) recorded 315.7 ms for M1–M3(∞) (IQR 220.3–420.5 ms), 457.0 ms for M4(0.10) including its M1 cap solve (229.5 ms single call; 8.1 ms inside the Numba DP kernel), and 5.99 s for M2v.

<!--block:B0050-->
[P047] Solver solutions matched brute-force enumeration of all 401,307 × 720 states on every checked crew (3 crews for M1/M2/M3(0.10)/M4; 8 crews for M2v) and across 1,000 random 8-operation toy DAGs. Because state space grows as 2|C|, exact DP is suited to cells of 4–8 workstations, while longer lines can apply zone decomposition or DP-seeded heuristics.

<!--block:B0051-->
[P048] 3.3 Digital Twin Simulation and Clustered Statistical Inference

<!--block:B0052-->
[P049] Throughput, work-in-process (WIP), and flow time were evaluated in a 6-station serial digital twin featuring saturated arrivals at Station 0 (raw workpieces always available), five finite inter-station buffers of capacity B = 2 under Blocking-After-Service (BAS), and unblocked departure at Station 5. Implemented as a vectorized Numba recursion (des_simpy.py), job r starts Station 0 at Sr,0 = Dr−1,0 (S0,0 = 0) and later stations s > 0 at Sr,s = max(Dr−1,s, Dr,s−1), completes at Cr,s = Sr,s + τr,s, and departs at Dr,s = Cr,s when s = 5 or r < B, else max(Cr,s, Sr−B,s+1), where τr,s sums held-out task durations resampled with replacement. An adversarial verification (verify_simpy_recursion.py; 500 jobs × 6 stations, B = 2) confirmed 0.0 maximum timestamp discrepancy against an object-oriented SimPy Store model, while held-out Emax and dose were computed analytically independent of queueing.

<!--block:B0053-->
[P050] To isolate policy contrasts from Monte Carlo noise, Common Random Numbers (CRN) shared identical (2,200 × 17) uniform matrices Ur,j ~ Uniform[0, 1) per (split, crew, rep), mapping rank ⌊Ur,j · npool(w, j)⌋ identically across policies. Seeds followed 777000 + 100000·split + 10·crew_id + rep (5 reps × 2,000 measured jobs after 200 warm-up jobs in Table 2), 900000 + 100·crew_id + rep (10 reps for buffer and Table 6 pitch checks), and 880000 + 100·crew_id + rep (10 reps for Table 4 rotation), whereas the baseline run (07_run_simpy.py) used uncoupled per-method seeds (42000+...). Across a 100-crew check at B = 2, CRN reduced within-crew replication variance of ΔThr(M3 − M1) by 47.7% (r = 0.770). Independent resampling from small held-out pools (1–2 instances per cell) assumes stationary durations without fatigue drift and produces zero within-cell variance whenever nheld = 1.

<!--block:B0054-->
[P051] Because crews share operators drawn from an eligible pool of Nop = 25 workers (Nop = 29 unique eligible workers across the 10 cross-fit splits), crew outcomes exhibit multi-way cluster dependence. Extending Owen's (2007) pigeonhole bootstrap to six-member crews with R = 2,000 multinomial operator-count draws M* ~ Multinomial(Nop, 1/Nop), each crew c = {wc1, …, wc6} receives product weight:

<!--block:B0055-->
[P052] 	Wc* = Πk=16 M*w(ck) = Πk=16 Σi=1Nop I(Oi* = wck)	(7)

<!--block:B0056-->
[P053] Under six-way product weights (Eq. 7), any crew containing an omitted operator receives zero weight (Wc* = 0). Because (1 − 1/25)25 ≈ 0.36 per worker, only ~4–5% of crews survive per replicate while repeated-worker crews receive large multipliers. Across 1,000 seed-0 crews (Nop = 25), median positively weighted crews reached 45.0 (5th percentile 11.0; passing Gate G7' threshold ≥ 30), whereas Kish effective sample size ESS = (Σ Wc*)2 / Σ (Wc*)2 fell to median 23.5 (5th pct 6.0), widening confidence intervals by a factor of 9.8 relative to naive crew resampling.

<!--block:B0057-->
[P054] Monte Carlo validation on linear additive crew truth (ao ~ N(0, 0.302), εc ~ N(0, 0.502); 1,000 datasets × R = 2,000) established 94.4% pigeonhole coverage (0.024% degenerate replicates) versus 10.7% naive coverage, and 99.0%–99.2% (96.4% at doubled sa) under empirical-variance pairwise interactions. Coverage under non-linear discrete DP switching or cross-split overlap across the 217-trial HA4M corpus across 29 unique operators was not directly tested by these additive simulations and remains an inferential approximation.

<!--block:B0058-->
[P055] 4. Data Collection

<!--block:B0059-->
[P056] We obtained kinematic trajectories from the HA4M industrial benchmark (Cicirelli et al. 2022), which contains 217 physical assembly trials performed by 41 human operators on a 17-operation gear-train apparatus (tasks 1 through 12, including multi-part column assemblies 2a–2c, fastener insertions 3a–3c, and fixations 11a–11b). Synchronized Azure Kinect sensors captured 642,268 frames of 3D joint coordinates at 30 frames per second. Table 1 summarizes the empirical duration, mean RULA exposure, and high-posture share for all 17 operations.

<!--block:B0060-->
[P057] Table 1. The 17 assembly operations (primary original scoring; instance counts per operation range Ntr = 82–90 [sum 1,456] in train and Nhe = 44–47 [sum 787] in held-out, total N = 126–137 [sum 2,243] across 25 eligible operators). Duration and mean RULA are instance means ± SD per partition; the rightmost column reports the instance-averaged share at RULA ≥ 5 pooled across both train and held-out scorable frames (baseline-dependent due to unobservable fixed defaults, e.g., muscle-use +1; see Section 4 and Limitation 1).

<!--block:B0061-->
[P058] 

<!--block:B0062-->
[P059] Signal Filtering and Frame Quality Control: Raw trajectories (30 fps) were filtered at Azure Kinect joint confidence c ≥ 0.67. Gaps of ≤ 5 consecutive low-confidence frames were linearly interpolated without crossing absent frames (present = False, retained as NaN and never replaced by neutral postures), followed by Savitzky–Golay smoothing (9-frame window ≈ 0.3 s, polynomial order 2; Savitzky and Golay 1964).

<!--block:B0063-->
[P060] Gravity Alignment and 3D-to-RULA Geometry: Camera coordinates were rotated to world gravity coordinates via Rx(180° − α) (gravity.py), yielding trunk flexion atan2(vz, vy) and lateral bend atan2(vx, vy) for v = Pneck − Ppelvis. Using 17 of 32 Kinect joints, an orthonormal body frame (angles.py) defined trunk axis u = unit(Pneck − Ppelvis), orthogonalized shoulder line l = unit(l0 − (l0·u)u) (l0 = Psh,L − Psh,R), and forward f = l × u, with yaw(q) = atan2((q − (q·u)u)·f, (q − (q·u)u)·l) giving trunk twist (hip line) and neck twist (ear line). Neck flexion and lateral bend used n = Phead − Pneck (atan2(n·f, n·u) and atan2(n·l, n·u)); per side (o = +1 L, −1 R) with a = Pelbow − Psh and w = Pwrist − Psh, upper-arm, lower-arm, and wrist angles followed ua_flex = atan2(a·f, −a·u), ua_abd = atan2(o·a·l, hypot(a·f, a·u)), la_flex = 180° − arccos(unit(Psh−Pelbow)·unit(Pwrist−Pelbow)), forearm flag (o(Pwrist−Pmid)·l < 0) ∨ (atan2(o·w·l, hypot(w·f, w·u)) ≥ 30°), and wrist_bend = arccos(unit(Pwrist−Pelbow)·unit(Phandtip−Pwrist)).

<!--block:B0064-->
[P061] Component Rules, Fixed Defaults, and Action-Level Bounds: Component scores in rula.py assigned upper arm (<−20°: 2; [−20°, 20°]: 1; (20°, 45°]: 2; (45°, 90°]: 3; >90°: 4; +1 abduction ≥ 30°), lower arm ([60°, 100°]: 1; else 2; +1 midline cross or ≥ 30° abduction), wrist (≤ 5°: 1; (5°, 15°]: 2; >15°: 3), neck (<0°: 4; [0°, 10°]: 1; (10°, 20°]: 2; >20°: 3; separate additive +1 twist ≥ 15° and +1 lateral bend ≥ 15°, up to +2), and calibrated standing trunk (<−20°: 3; [−20°, 20°]: 2; (20°, 60°]: 3; >60°: 4; separate additive +1 twist ≥ 15° and +1 lateral bend ≥ 15°, up to +2). Scores mapped through McAtamney and Corlett's (1993) Lookup Tables A, B, and C (Appendix A) under fixed defaults MUSCLE_USE = +1, FORCE_LOAD = 0, WRIST_TWIST = 1, LEGS = 1 (standing), and SHOULDER_RAISED = ARM_SUPPORTED = WRIST_DEVIATION = 0. Because standing trunk ≥ 2 and MUSCLE_USE = +1 enforce Table A ≥ 2 and Table B ≥ 3, Table C[2, 3] = 3 makes Action Level 1 (scores 1–2) structurally unreachable (AL1 = 0% in Table 1 and Figure 2b). We excluded REBA because it targets whole-body load lifting rather than standing bench assembly; seated postures were not evaluated.

<!--block:B0065-->
[P062] Operator Eligibility and Attrition Audit (Gate G4'): Gate G4' required ≥ 1 bilaterally scorable instance (≥ 50% valid frames) across all 17 operations in both partitions. This threshold retained 25 of 41 operators (61.0%; 138 trials, 2,346 instances; 64.0% on camera 000124702712; 90.0% coverage; 5.76 s mean duration; 4.390 mean RULA; 44.3% at RULA ≥ 5). The 16 excluded operators (39.0%; 79 trials, 1,343 instances) came predominantly from camera 000099302712 (62.5% vs. 37.5% on 000124702712) with lower coverage (65.8%) and slightly faster durations (5.39 s [−6.4%]), similar posture (4.378 RULA; 43.5% at RULA ≥ 5), and 1–5 occluded task cells.

<!--block:B0066-->
[P063] Camera Pitch Calibration (Gate G8') and Partitioning: Pre-operation standing baselines yielded pitch angles αc = 9.65° (camera 000099302712) and 24.35° (camera 000124702712; anchor θ0 = −0.17°), corroborated by lower-limb verticality (+10.65°). Because the two sensors differed by 14.7° (exceeding a pre-specified 6° check around 17°), camera-specific calibration remains conditional (Table 6 and Limitation 2). Per-operator integer rounding of the 60/40 split gave 144 training (66.4%) and 73 held-out (33.6%) trials on seed 0. Across 10 cross-fit splits, Gate G4' eligibility (23–27 operators; 29 unique overall) checked both fold partitions whereas precedence DAG induction (75–110 order ideals) used training trials only (v4tools.py).

<!--block:B0067-->
[P064] 5. Results and Discussion

<!--block:B0068-->
[P065] 5.1 Numerical Results

<!--block:B0069-->
[P066] Table 2 reports held-out performance across 10 post-hoc trial-level cross-fit splits (3,000 six-operator crews from 29 unique eligible workers), evaluated analytically for posture and in the event-equivalent digital twin under CRN for throughput. To separate confirmatory tests from exploratory contrasts, the pre-specified confirmatory family comprised the four seed-0 single-split M3(ε) − M1 contrasts (ε ∈ {0.00, 0.05, 0.10, 0.20}; raw p = 0.070, 0.029, 0.020, 0.021; step-down Holm pHolm,4 = 0.080 in v4_inference.json, indicating borderline family-wise significance at Nop = 25). By contrast, Table 2 (20 policy-by-metric contrasts) and Table 4 (15 rotation contrasts) are exploratory post-hoc families, so we report both within-metric (pHolm,5) and full-table (pHolm,20 / pHolm,15) two-sided bootstrap p-values alongside 95% Owen pigeonhole intervals.

<!--block:B0070-->
[P067] Table 2. M1–M4 on held-out data (10 post-hoc trial-level cross-fit splits with per-fold eligibility and training-only DAG learning, 3,000 crews, CRN). Entries are differences from M1 with 95% operator-level pigeonhole CIs (R = 2,000; 0/2,000 degenerate, median pos. crews = 138.5 [5th pct 40.0], median Kish ESS = 66.0 [5th pct 18.0]); M4(0.00) is zero slack. Complete (praw / pHolm,5 / pHolm,20) for (ΔEmax, Δdose, ΔHAE, Δthr): M2 (.488/.488/.976; .184/.184/.770; .715/.715/.976; .124/.440/.770); M3(0.10) (.003/.015/.051; .061/.122/.549; .006/.015/.084; .123/.440/.770); M4(0.00) (.071/.142/.568; .032/.096/.330; .005/.015/.080; .181/.440/.770); M4(0.05) (.010/.030/.120; .008/.032/.104; .0005/.0025/.010; .110/.440/.770); M4(0.10) (.005/.020/.080; .001/.005/.018; .0005/.0025/.010; .030/.150/.330). Helped/harmed: share of crews whose peak exposure decreases/increases.

<!--block:B0071-->
[P068] 

<!--block:B0072-->
[P069] Table 2 shows that classical workload smoothing (M2 and M2v) provided no detectable postural protection. Sum-of-squares leveling (M2) slightly increased peak exposure (ΔEmax = +0.026) and changed throughput by −5.6% (95% CI [−12.5, +2.1]), while exact duration-variance minimization (M2v) left peak exposure unchanged (ΔEmax = +0.001 on the seed-0 single-split 1,000 crews; throughput was not simulated for M2v).

<!--block:B0073-->
[P070] In contrast, post-hoc composite policy M4(ε = 0.10) matched M3(0.10) in peak posture (both achieved mean Emax = 4.888 and ΔEmax = −0.189; 95% CIs [−0.322, −0.075] and [−0.324, −0.079]), while more than doubling cumulative dose savings (−4.22 vs. −2.00 s/job; CI [−6.39, −2.19] s, pHolm,20 = 0.018) and reducing pooled RULA ≥ 5 time by 6.43 percentage points (CI [−9.02, −4.05] pp, pHolm,20 = 0.010). Unilateral max-side RULA scoring captures asymmetric load concentrated on the dominant working limb (McAtamney and Corlett 1993), whereas averaging both arms dilutes dominant-hand strain (Table 5). On the ordinal 1–7 scale, a −0.189 mean reduction is modest clinically and operates mainly by shifting borderline workstations below RULA ≥ 5.

<!--block:B0074-->
[P071] Crew-level outcomes varied around this mean improvement. Across 3,000 crews under M4(0.10), the 5th/50th/95th percentiles were [−0.812, −0.116, +0.263] for ΔEmax and [−13.39, −3.64, +2.91] s/job for Δdose. While 65.1% of crews improved Emax, 21.9% experienced an out-of-sample increase (harmed tail: median +0.113, 90th pct +0.412, 95th pct +0.519, max +1.235 points), consistent with finite-sample optimism (training −0.404 attenuated to −0.207 held-out in single-split M3, 51% retention). Station-by-station audit on 1,000 seed-0 crews confirmed that M4(0.10) did not simply shift strain onto lower-exposed workers: within-crew spread (Emax − Emin) narrowed from 1.619 (M1) to 1.483 (M4) and 1.388 (M3), minimum-exposed stations improved on average (mean ΔEmin = −0.071 vs. +0.024 under M3), and non-peak stations rose in only 29.9% of helped crews (666/1,000).

<!--block:B0075-->
[P072] Managerially, under known-operator deployment, ε selects between throughput preservation and cumulative posture reduction. Policy M4(0.05) cut RULA ≥ 5 time by −4.44 pp (pHolm,20 = 0.010) at a −4.0% throughput point estimate (95% CI [−9.4%, +1.1%], so capacity losses up to ~9% remain plausible), whereas M4(0.10) achieved the largest cumulative dose protection at a 7.1% throughput cost.

<!--block:B0076-->
[P073] 5.2 Graphical Results

<!--block:B0077-->
[P074] Figure 2 displays empirical operation durations and RULA action-level fractions across all 17 operations, showing Operation 9 as the structural assembly bottleneck (mean 23.21 ± 22.15 s, binding in 22% of lower bounds).

<!--block:B0078-->
[P075] 

<!--block:B0079-->
[P076] Figure 2. Task duration and RULA exposure across the 17 assembly operations (original scoring). (a) Instance mean ± SD durations and RULA scores on the training partition (n = 144 trials). (b) Canonical RULA action-level time fractions (AL2 (3–4): Investigate further, AL3 (5–6): Change soon, AL4 (7): Change immediately) pooled across train and held-out scorable frames; structural AL1 (1–2) = 0% under standing trunk ≥ 2 and muscle-use +1.

<!--block:B0080-->
[P077] Figure 3 maps the simulated trade-off between throughput change and high-posture share (RULA ≥ 5) relative to M1 across 10 cross-fit splits (3,000 crews). Policy M4(0.10) achieved the largest exposure drop alongside the largest throughput penalty, though error bars overlap heavily so the dashed line serves only as a visual guide.

<!--block:B0081-->
[P078] 

<!--block:B0082-->
[P079] Figure 3. Exposure–throughput trade-off relative to M1 across post-hoc 10-split cross-fit (3,000 crews; error bars show 95% Owen pigeonhole CIs; dashed line joins point estimates only—confidence intervals overlap substantially).

<!--block:B0083-->
[P080] Figure 4 demonstrates why clustered inference is essential when crews share operators, comparing Owen's (2007) pigeonhole bootstrap against naive resampling. Naive crew resampling understates standard errors, shrinking confidence widths by a factor of 9.8.

<!--block:B0084-->
[P081] 

<!--block:B0085-->
[P082] Figure 4. Owen pigeonhole bootstrap distribution versus naive crew bootstrap (R = 2,000 replicates, seed-0 primary simulated contrast). Panel (b) bars show empirical primary replicate diagnostics (median 45.0 positively weighted crews, passing the ≥ 30 threshold line; median Kish ESS = 23.5, with no ≥ 30 threshold applied), while the inset summarizes additive-model Monte Carlo validation (94.4% pigeonhole coverage vs. 10.7% naive, 0.024% degenerate rate).

<!--block:B0086-->
[P083] Figure 5 summarizes M3(0.10) peak exposure reduction ΔEmax across all 24 CI-bearing configurations spanning six diagnostic groups. Pointwise 95% confidence intervals excluded zero across the single split, cross-fit, 7 of 8 alternative splits and DAG thresholds, empirical-Bayes shrinkage, camera neutralization, and 5 of 6 scoring variants, while spanning zero for baselines, ablations, placebo, both within-camera subsets, and mean-of-sides scoring.

<!--block:B0087-->
[P084] 

<!--block:B0088-->
[P085] Figure 5. Peak posture reduction ΔEmax for M3(0.10) across 24 CI-bearing configurations spanning six diagnostic groups (unadjusted pointwise 95% Owen CIs; teal: pre-specified single-split primary; dark navy: 95% CI excludes zero; grey: includes zero). Row 1 reports the seed-0 analytic held-out CI ([−0.435, −0.043]), within 0.003 of the simulated CI in Fig. 4 ([−0.434, −0.041]) and Table 5 ([−0.432, −0.039]). Tables 3–4 and this pre-specified sweep center on M3(0.10); Gate G8' pitch sensitivities appear in Table 6 and M4 cross-fit contrasts in Table 2.

<!--block:B0089-->
[P086] 5.3 Proposed Improvements

<!--block:B0090-->
[P087] Algorithmic Benchmark (Exact DP vs. Memetic Genetic Algorithms): To compare exact lattice DP against metaheuristics on pre-specified M3(0.10), we benchmarked the Numba-compiled DP solver against a pure-Python/NumPy memetic Genetic Algorithm (no Numba JIT) on the identical order-ideal and permutation search space. Both ran on the same Windows 8-core Intel workstation across 30 random seed-0 crews at two GA budgets (80 × 60 and 160 × 120; Table 3).

<!--block:B0091-->
[P088] Table 3. Exact DP (Numba @njit) versus pure-Python memetic GA on the identical M3(0.10) search space (30 seed-0 crews, training matrices). Speedup reflects both exact lattice structure and Numba-vs-Python implementation.

<!--block:B0092-->
[P089] 

<!--block:B0093-->
[P090] Table 3 shows that pure-Python GAs failed to reach the global optimum in 40% to 60% of runs and produced infeasible balances in up to 17% of runs. Exact DP solved 100% globally in 62.1 ms median (16–59× faster wall-clock time); although part of this speedup reflects Numba JIT compilation versus interpreted Python loops, only exact DP guarantees zero optimality gap without metaheuristic tuning.

<!--block:B0094-->
[P091] Operator Rotation (Under Stationary M3 Partitions): We evaluated periodic operator rotation in the event-equivalent digital twin across 300 seed-0 crews (10 CRN replications, seed = 880000 + 100·crew_id + rep, 200-job warm-up plus 4 continuous 500-job periods spanning 12.1–20.6 simulated hours with no buffer reset or line drain between periods). Table 4 compares static M3(0.10) against naive cyclic rotation, a fixed mismatched-assignment control, and throughput-capped rotation limiting permutations per period to +10%, +25%, or +50% of Cmax*(M1). For each crew and worker w ∈ C, shift-level exposure is Ēw = (Σp=14 Σs: πp(s)=w dp,s rp,s) / (Σp=14 Σs: πp(s)=w dp,s), and peak worker exposure is maxw ∈ C Ēw.

<!--block:B0095-->
[P092] Table 4. Operator rotation versus static M3(0.10) (300 seed-0 crews, 4 continuous 500-job periods × 10 CRN reps; R = 2,000 pigeonhole CIs: 0.60% degenerate replicates [12/2,000], median pos. crews = 14.0 [5th pct 3.0], median Kish ESS = 7.8 [5th pct 2.0]). Across all 15 contrasts (praw / pHolm,5 / pHolm,15): Δthr naive .020/.091/.282, control .018/.091/.272, capped +10%/+25%/+50% 1.000/.735/.457 (H5 = H15 = 1.000); ΔE naive .405, control .069 (H5 = .347, H15 = .902), capped 1.000/.573/.250 (H15 = 1.000); ΔHAE naive .216, control .216, capped .905/1.000/.921 (all H5 = H15 = 1.000).

<!--block:B0096-->
[P093] 

<!--block:B0097-->
[P094] Table 4 shows that under stationary M3(0.10) partitions without fatigue-recovery kinetics, naive round-robin rotation lost 31.2% throughput (95% CI [−48.1, −7.4]%, praw = 0.020, pHolm,15 = 0.282), closely matching the fixed mismatched control (−34.4%, CI [−52.0, −7.3]%, praw = 0.018), with no exposure gain (+0.17, CI [−0.17, +0.67]). Cycle-time mismatch across stations, rather than switching itself, therefore drove throughput loss. Under throughput-capped rotation, feasible permutations collapsed (median 2.0 of 720 at +10% cap, leaving 27.7% of crews static-only; median 40 at +50% cap, ΔE = −0.08, CI [−0.30, +0.04]).

<!--block:B0098-->
[P095] Operational constraints further limit arbitrary task or worker rotation: moving workers across stations assumes duplicate tooling and negligible handoff delays, while the 23.21 s non-divisible Operation 9 bottleneck restricts balance slack. Post-hoc M4 was omitted from Tables 3–4 because those experiments preceded M4 design, though M4 obeys identical station constraints and solved in 229.5 ms per single DP call (dp_model_timings.json). These results govern stationary simulated partitions and do not refute fatigue-recovery benefits in dynamic shop floors.

<!--block:B0099-->
[P096] 5.4 Validation and Limitations

<!--block:B0100-->
[P097] Validation — Scoring Variants (Table 5): Multi-layer sensitivity checks confirmed robustness across re-scoring assumptions on all 217 trials (Table 5). Every variant yielded negative M3(0.10) ΔEmax point estimates (−0.139 to −0.305), with five of six 95% intervals excluding zero. Bilateral left/right averaging (mean) crossed zero (−0.139, CI [−0.365, +0.048]) because it dilutes dominant-hand load during asymmetric assembly, yet M4(0.10) still retained a −7.22 pp drop in RULA ≥ 5 time (CI [−11.91, −3.43] pp, −17.6% relative). Removing the unobservable +1 muscle-use term (mu0) lowered baseline M1 high-posture share from 41.1% (base; M4 delta −7.03 pp, CI [−11.54, −3.32] pp, −17.1% rel.) to 7.60% (mu0; M4 = 6.08%, −1.52 pp, CI [−3.12, −0.003] pp, −20.0% rel.).

<!--block:B0101-->
[P098] Validation — Scale Normalization and Barrier Exponents: Scale-free M4 normalization shifted ΔEmax by < 0.02 points (−17.3% vs. −17.1% relative RULA ≥ 5 drop), and barrier exponents p ∈ {2, 4, 8, 16, 32} preserved −16.8% to −17.7% relative HAE reductions. However, ΔEmax intervals spanned zero at p = 2 (−0.165, 95% CI [−0.372, +0.016]) and p = 4 (−0.181, [−0.401, +0.011]), whereas higher barriers p = 8 (−0.207, [−0.436, −0.024]), p = 16 (−0.221, [−0.447, −0.039]), and p = 32 (−0.220, [−0.445, −0.039]) excluded zero because lower exponents emphasize station averages rather than peak breaches.

<!--block:B0102-->
[P099] Validation — Camera-Pitch Calibration Sensitivity (Gate G8'): Table 6 reports all five pitch-calibration baselines recomputed identically across 1,000 seed-0 crews using exact Numba DP, 10-rep CRN simulation, and R = 2,000 Owen CIs. Under θ0 ± 5° shifts, instance Mean RULA (4.221–4.641) and crew M1 Emax (4.946–5.309) moved monotonically together. Four baselines excluded zero—primary (−0.207, [−0.432, −0.039]), global 17° (−0.219, [−0.488, −0.013]), θ0 + 5° (−0.269, [−0.537, −0.065]), and per-trial (−0.215, [−0.455, −0.033])—whereas θ0 − 5° attenuated and spanned zero (−0.114, CI [−0.319, +0.047], p = 0.153; ΔThr = −3.50% to −5.16%).

<!--block:B0103-->
[P100] Table 5. Robustness to scoring assumptions (217 trials re-scored from skeletons; seed-0 split, 1,000 crews). Relative M4(0.10) RULA ≥ 5 reductions correspond to absolute shifts of −7.03 pp (base), −1.52 pp (mu0, CI [−3.12, −0.003]), −6.41 pp (neck), −7.22 pp (mean), −7.81 pp (core), and −2.33 pp (best).

<!--block:B0104-->
[P101] 

<!--block:B0105-->
[P102] Table 6. Gate G8' camera pitch-calibration sensitivity recomputed across all 1,000 seed-0 crews using exact Numba DP (M3(0.10) vs. M1), 10-rep CRN simulation, and 95% Owen pigeonhole CIs (R = 2,000; N = 3,545 non-null RULA instances, falling back to camera baseline when leading frames < 15). Instance Mean RULA and crew M1 Emax shift monotonically together under θ0 ± 5°; four baselines exclude zero (p ≤ 0.038), while θ0 − 5° spans zero (p = 0.153).

<!--block:B0106-->
[P103] 

<!--block:B0107-->
[P104] Limitations: Several methodological limitations must be acknowledged:

<!--block:B0108-->
[P105] 1. Sensor, Posture, and Scoring Assumptions: Trajectories used single-view Azure Kinect capture without optical markers or physical ergonomist validation in this study (a 100-frame rating packet is archived for future work). Single-view tracking exhibits elevated error and distal self-occlusion at wrists and handtips (Plantard et al. 2015, Scataglini et al. 2025), requiring fixed defaults (MUSCLE_USE = +1, load = 0, wrist twist = 1, standing legs = 1) that inflate baseline percentages (41.1% vs. 7.60% RULA ≥ 5; AL1 = 0%). All HA4M trials were performed standing (seated posture was untested), and REBA was excluded as tailored to whole-body load lifting. Because RULA is an ordinal scale (1–7), model contrasts—not raw percentages—govern interpretation.

<!--block:B0109-->
[P106] 2. Laboratory and Camera Confounding: Each operator was recorded on one of two Kinect sensors (000099302712 vs. 000124702712) across two HA4M laboratories whose sensor-to-lab mapping is unverified, confounding camera pitch with worker cohort. Camera neutralization across all 25 workers retained 82% of the seed-0 effect (−0.169, CI [−0.375, −0.019], p = 0.029). However, both within-camera subgroups spanned zero under consistent R = 2,000 Owen bootstrapping: 000124702712 (n = 16 ops, 400 crews) gave ΔEmax = −0.280 (CI [−0.645, 0.000], p = 0.052, 2.95% degenerate [59/2,000], median pos. crews = 13.0, ESS = 9.22), and 000099302712 (n = 9 ops, 84 crews) gave +0.089 (CI [−0.171, +0.743], p = 0.916, 35.45% degenerate [709/2,000], median pos. crews = 1.0, ESS = 1.0), motivating multi-camera factory trials.

<!--block:B0110-->
[P107] 3. Synthetic Line, Tooling, and Scalability: Isolated assembly trials were assembled computationally into a 6-station serial twin without physical conveyor pacing, inter-station transfer times, or fixture-duplication constraints. The 23.21 s Operation 9 limits balance slack unless physically subdivided, and exact O(2|C|) DP suits 4–6-station zones, requiring zone decomposition or DP-seeded heuristics for longer lines plus 3–6 onboarding trials per operator.

<!--block:B0111-->
[P108] 4. Exploratory Formulations: Composite M4 and the 10-split cross-fitting protocol were designed post-hoc after single-split findings and require prospective external validation.

<!--block:B0112-->
[P109] 5. Known Operators: Because workers appear in both training and held-out partitions, evaluation reflects new trials of known operators rather than generalization to unseen hires.

<!--block:B0113-->
[P110] 6. Small Cell Sizes and Attrition: Training cells hold median 3 instances and held-out cells 1–2 instances per worker–task pair, omitting temporal fatigue drift and yielding zero within-cell variance whenever nheld = 1. Gate G4' eligibility excluded 16 of 41 workers (39%), concentrated on camera 000099302712 (62.5%) and distal-occlusion tasks.

<!--block:B0114-->
[P111] 7. OSH Hierarchy of Controls, Unmeasured Loads, and Worker Privacy: Algorithmic balancing and rotation are administrative controls and must not replace engineering controls such as adjustable workbenches, ergonomic fixtures, and assist tooling. Skeleton-only RULA omits external hand forces, vibration, recovery kinetics, and job monotony; operational kinematic tracking also requires informed consent, edge-only anonymization, non-punitive use guarantees, and participatory worker governance.

<!--block:B0115-->
[P112] 6. Conclusion

<!--block:B0116-->
[P113] This paper presented an integrated framework uniting 3D skeletal kinematics, exact distributive-lattice dynamic programming, and finite-buffer discrete-event simulation for ergonomic assembly line balancing. On 30 crews, exact DP solved pre-specified M1–M3 to 100% global optimality in 62.1 ms median versus 40%–60% optima for pure-Python memetic GAs, and solved post-hoc M4(0.10) in 457.0 ms total (8.1 ms DP kernel) across 35 crews. In the pre-specified seed-0 comparison, M3(0.10) achieved ΔEmax = −0.207 (p = 0.020, pHolm,4 = 0.080 across the confirmatory ε sweep). Across 10 post-hoc cross-fit splits on known operators (3,000 crews), M4(0.10) matched M3(0.10) in peak exposure (Emax = 4.888; ΔEmax = −0.189, 95% CI [−0.322, −0.075]; 65% helped vs. 22% harmed) while doubling cumulative dose savings (−4.22 s/job; −6.43 pp at RULA ≥ 5, −7.1% throughput); M4(0.05) achieved −4.44 pp high-posture time at −4.0% throughput (CI [−9.4%, +1.1%], compatible with losses up to ~9%).

<!--block:B0117-->
[P114] By contrast, classical workload smoothing (M2/M2v) delivered no posture benefit, consistent with the observed inverse within-task duration–RULA coupling (tested strictly as non-causal association), and naive cyclic rotation over stationary M3(0.10) partitions without fatigue recovery reduced throughput by 31.2% without postural gain. These findings demonstrate that worker-specific kinematic optimization outperforms duration smoothing while avoiding naive rotation penalties. Future work will pair exact balancing with physical ergonomist validation, engineering fixture redesign, and privacy-preserving multi-camera shop-floor trials.

<!--block:B0118-->
[P115] Acknowledgements

<!--block:B0119-->
[P116] The authors express sincere gratitude to the creators of the HA4M industrial benchmark dataset and the developers of the open-source SimPy discrete-event simulation framework.

<!--block:B0120-->
[P117] AI-use statement

<!--block:B0121-->
[P118] Anthropic’s Claude Code and Google Antigravity LLM assistants were used during this project to write and run analysis code, verify statistical results, and assist in drafting and editing text. All reported numbers were regenerated directly from source datasets and verified in clean-room execution; the authors retain sole responsibility for all content.

<!--block:B0122-->
[P119] Data and code availability

<!--block:B0123-->
[P120] The data are the public HA4M benchmark (Cicirelli et al. 2022). Code and result files will be made available upon acceptance.

<!--block:B0124-->
[P121] References

<!--block:B0125-->
[P122] Abdous, M.-A., Delorme, X., Battini, D. and Sgarbossa, F., Scenario-based optimization and simulation framework for human-centered Assembly Line Balancing, International Journal of Production Economics, vol. 282, article 109513, 2025.

<!--block:B0126-->
[P123] Abdous, M.-A., Delorme, X., Battini, D., Sgarbossa, F. and Berger-Douce, S., Assembly line balancing problem with ergonomics: a new fatigue and recovery model, International Journal of Production Research, vol. 61, no. 3, pp. 693–706, 2023.

<!--block:B0127-->
[P124] Alfaro-Pozo, R. and Bautista-Valhondo, J., Impact of limiting the ergonomic risk on the economic and productive efficiency of an assembly line, International Journal of Production Research, vol. 62, no. 1–2, pp. 122–140, 2024.

<!--block:B0128-->
[P125] Asensio-Cuesta, S., Diego-Mas, J. A., Cremades-Oliver, L. V. and González-Cruz, M. C., A method to design job rotation schedules to prevent work-related musculoskeletal disorders in repetitive work, International Journal of Production Research, vol. 50, no. 24, pp. 7467–7478, 2012.

<!--block:B0129-->
[P126] Battaïa, O. and Dolgui, A., A taxonomy of line balancing problems and their solution approaches, International Journal of Production Economics, vol. 142, no. 2, pp. 259–277, 2013.

<!--block:B0130-->
[P127] Battini, D., Delorme, X., Dolgui, A., Persona, A. and Sgarbossa, F., Ergonomics in assembly line balancing based on energy expenditure: A multi-objective model, International Journal of Production Research, vol. 54, no. 3, pp. 824–845, 2016.

<!--block:B0131-->
[P128] Becker, C. and Scholl, A., A survey on problems and methods in generalized assembly line balancing, European Journal of Operational Research, vol. 168, no. 3, pp. 694–715, 2006.

<!--block:B0132-->
[P129] Boysen, N., Fliedner, M. and Scholl, A., A classification of assembly line balancing problems, European Journal of Operational Research, vol. 183, no. 2, pp. 674–693, 2007.

<!--block:B0133-->
[P130] Cameron, A. C., Gelbach, J. B. and Miller, D. L., Robust inference with multiway clustering, Journal of Business & Economic Statistics, vol. 29, no. 2, pp. 238–249, 2011.

<!--block:B0134-->
[P131] Cicirelli, G., Marani, R., Romeo, L., Domínguez, M. G., Heras, J., Perri, A. G. and D'Orazio, T., The HA4M dataset: Multi-modal monitoring of an assembly task for human action recognition in manufacturing, Scientific Data, vol. 9, no. 1, p. 745, 2022.

<!--block:B0135-->
[P132] Diego-Mas, J. A. and Alcaide-Marzal, J., Using Kinect sensor in observational methods for assessing postures at work, Applied Ergonomics, vol. 45, no. 4, pp. 976–985, 2014.

<!--block:B0136-->
[P133] Efron, B., Bootstrap methods: Another look at the jackknife, The Annals of Statistics, vol. 7, no. 1, pp. 1–26, 1979.

<!--block:B0137-->
[P134] Hignett, S. and McAtamney, L., Rapid entire body assessment (REBA), Applied Ergonomics, vol. 31, no. 2, pp. 201–205, 2000.

<!--block:B0138-->
[P135] Manghisi, V. M., Uva, A. E., Fiorentino, M., Bevilacqua, V., Trotta, G. F. and Monno, G., Real time RULA assessment using Kinect v2 sensor, Applied Ergonomics, vol. 65, pp. 481–491, 2017.

<!--block:B0139-->
[P136] McAtamney, L. and Corlett, E. N., RULA: A survey method for the investigation of work-related upper limb disorders, Applied Ergonomics, vol. 24, no. 2, pp. 91–99, 1993.

<!--block:B0140-->
[P137] Miralles, C., García-Sabater, J. P., Andrés, C. and Cardós, M., Branch and bound procedures for solving the assembly line worker assignment and balancing problem: Application to sheltered work centres for disabled, Discrete Applied Mathematics, vol. 156, no. 3, pp. 352–367, 2008.

<!--block:B0141-->
[P138] Mossa, G., Boenzi, F., Digiesi, S., Mummolo, G. and Romano, V. A., Productivity and ergonomic risk in human based production systems: A job-rotation scheduling model, International Journal of Production Economics, vol. 171, pp. 471–477, 2016.

<!--block:B0142-->
[P139] Otto, A. and Battaïa, O., Reducing physical ergonomic risks at assembly lines by line balancing and job rotation: A survey, Computers & Industrial Engineering, vol. 111, pp. 467–480, 2017.

<!--block:B0143-->
[P140] Otto, A. and Scholl, A., Incorporating ergonomic risks into assembly line balancing, European Journal of Operational Research, vol. 212, no. 2, pp. 277–286, 2011.

<!--block:B0144-->
[P141] Owen, A. B., The pigeonhole bootstrap, The Annals of Applied Statistics, vol. 1, no. 2, pp. 386–411, 2007.

<!--block:B0145-->
[P142] Plantard, P., Auvinet, E., Le Pierres, A.-S. and Multon, F., Pose estimation with a Kinect for ergonomic studies: Evaluation of the accuracy using a virtual mannequin, Sensors, vol. 15, no. 1, pp. 1785–1803, 2015.

<!--block:B0146-->
[P143] Savitzky, A. and Golay, M. J. E., Smoothing and differentiation of data by simplified least squares procedures, Analytical Chemistry, vol. 36, no. 8, pp. 1627–1639, 1964.

<!--block:B0147-->
[P144] Scataglini, S., Fontinovo, E., Khafaga, N., Khan, M. U., Khan, M. F. and Truijen, S., A systematic review of the accuracy, validity, and reliability of markerless versus marker camera-based 3D motion capture for industrial ergonomic risk analysis, Sensors, vol. 25, no. 17, p. 5513, 2025.

<!--block:B0148-->
[P145] Scholl, A., Balancing and Sequencing of Assembly Lines, 2nd Edition, Physica-Verlag, Heidelberg, 1999.

<!--block:B0149-->
[P146] Biographies

<!--block:B0150-->
[P147] Md Sakibur Rahman is a researcher in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. His research interests include combinatorial optimization, dynamic programming over partially ordered sets, 3D computer vision, and human factors in manufacturing engineering.

<!--block:B0151-->
[P148] Ahsanul Haque Hasib is a computer science researcher affiliated with the Department of Computer Science and Engineering, Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. His research interests include machine learning, reinforcement learning, computer systems, energy-efficient computing, simulation-based analysis, and system performance optimization, with a particular interest in applying intelligent computational techniques to practical computing challenges.

<!--block:B0152-->
[P149] M M A Hashem is a Professor in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. He earned his Ph.D. in Computer Science and Engineering. His research areas include intelligent systems, soft computing, machine learning, optimization, and human-centric computational modeling. He has authored numerous publications in leading peer-reviewed journals and international conference proceedings and has supervised extensive graduate and undergraduate research.

<!--block:B0153-->
[P150] Appendix A: Implemented RULA Lookup Matrices (Tables A, B, and C)

<!--block:B0154-->
[P151] For full reproducibility, Tables A1–A3 encode the exact integer lookup matrices implemented in src/ergo/rula.py (McAtamney and Corlett 1993), evaluated under fixed defaults WRIST_TWIST = 1, MUSCLE_USE = +1, FORCE_LOAD = 0, and LEGS = 1.

<!--block:B0155-->
[P152] Table A1. RULA Table A [(UA, LA) -> (Wrist 1–4 × Twist 1–2)]. Score A adds +1 (MUSCLE_USE + FORCE_LOAD).

<!--block:B0156-->
[P153] Table A2. RULA Table B [Neck 1–6 -> (Trunk 1–6 × Legs 1–2)]. Score B adds +1 (MUSCLE_USE).

<!--block:B0157-->
[P154] Table A3. RULA Table C [Score A 1–8 × Score B 1–7 -> Grand Score 1–7]. Standing (T ≥ 2) + MUSCLE_USE = +1 enforce A ≥ 2, B ≥ 3, so Table C[2, 3] = 3 precludes AL1 (1–2).

<!--block:B0158-->
---

<!--block:B0159-->
## Tables Extracted verbatim from DOCX

<!--block:B0160-->
### Table 1 (18x6)

<!--block:B0161-->
| Op. | Train duration [s] | Held-out duration [s] | Train RULA | Held-out RULA | Time at RULA ≥ 5 [%] |
| 1 | 3.65 ± 1.47 | 3.47 ± 1.37 | 3.89 ± 0.67 | 3.92 ± 0.65 | 24.9 |
| 2a | 2.30 ± 0.74 | 2.44 ± 0.86 | 4.41 ± 0.76 | 4.50 ± 0.73 | 44.9 |
| 2b | 2.18 ± 0.77 | 2.17 ± 0.76 | 4.64 ± 0.70 | 4.46 ± 0.70 | 52.8 |
| 2c | 2.50 ± 0.96 | 2.45 ± 1.01 | 4.48 ± 0.74 | 4.47 ± 0.72 | 50.5 |
| 3a | 2.40 ± 0.69 | 2.35 ± 0.78 | 4.86 ± 0.70 | 4.90 ± 0.60 | 60.8 |
| 3b | 2.26 ± 0.69 | 2.19 ± 0.72 | 4.98 ± 0.64 | 4.94 ± 0.69 | 64.6 |
| 3c | 2.59 ± 0.83 | 2.36 ± 0.78 | 4.79 ± 0.66 | 4.73 ± 0.65 | 58.9 |
| 4 | 5.33 ± 2.51 | 4.61 ± 1.55 | 4.62 ± 0.69 | 4.61 ± 0.63 | 51.5 |
| 5 | 3.98 ± 1.27 | 3.87 ± 1.53 | 4.58 ± 0.49 | 4.59 ± 0.56 | 49.9 |
| 6 | 3.45 ± 1.28 | 3.21 ± 1.42 | 4.76 ± 0.57 | 4.74 ± 0.65 | 58.5 |
| 7 | 3.19 ± 1.12 | 3.34 ± 1.40 | 4.75 ± 0.62 | 4.70 ± 0.59 | 58.9 |
| 8 | 5.48 ± 2.05 | 5.34 ± 2.15 | 4.18 ± 0.59 | 4.25 ± 0.66 | 40.4 |
| 9 | 23.21 ± 22.15 | 23.28 ± 19.02 | 4.60 ± 0.65 | 4.63 ± 0.72 | 54.5 |
| 10 | 7.78 ± 3.83 | 7.20 ± 3.36 | 3.72 ± 0.46 | 3.78 ± 0.49 | 18.5 |
| 11a | 7.54 ± 5.47 | 6.53 ± 4.12 | 3.92 ± 0.63 | 3.89 ± 0.72 | 25.9 |
| 11b | 6.54 ± 3.09 | 5.81 ± 3.30 | 3.86 ± 0.51 | 3.84 ± 0.58 | 23.2 |
| 12 | 15.72 ± 7.18 | 13.24 ± 5.39 | 3.72 ± 0.52 | 3.78 ± 0.67 | 18.6 |

<!--block:B0162-->
### Table 2 (7x8)

<!--block:B0163-->
| Model | Emax | ΔEmax | Δ dose [s/job] | Δ time RULA ≥ 5 [pp] | Throughput [jobs/s] | Δ throughput | Helped / harmed |
| M1 (min cycle time) | 5.077 | — | — | — | 0.05682 | — | — |
| M2 (smoothing) | 5.103 | +0.026 [−0.067, +0.131] | −1.15 [−2.89, +0.87] | +0.33 [−1.63, +2.39] | 0.05365 | −5.6% [−12.5, +2.1] | 35% / 43% |
| M3(0.10) | 4.888 | −0.189 [−0.324, −0.079] | −2.00 [−4.30, +0.11] | −3.34 [−5.90, −0.96] | 0.05420 | −4.6% [−11.0, +1.5] | 64% / 20% |
| M4(0.00) | 5.022 | −0.054 [−0.127, +0.006] | −0.96 [−2.10, −0.08] | −1.82 [−3.34, −0.63] | 0.05582 | −1.8% [−5.3, +1.1] | 30% / 13% |
| M4(0.05) | 4.946 | −0.131 [−0.242, −0.034] | −2.84 [−4.71, −1.07] | −4.44 [−6.51, −2.44] | 0.05453 | −4.0% [−9.4, +1.1] | 57% / 23% |
| M4(0.10) | 4.888 | −0.189 [−0.322, −0.075] | −4.22 [−6.39, −2.19] | −6.43 [−9.02, −4.05] | 0.05279 | −7.1% [−13.4, −1.0] | 65% / 22% |

<!--block:B0164-->
### Table 3 (6x4)

<!--block:B0165-->
| Metric | Exact DP | GA 80 × 60 | GA 160 × 120 |
| Cap-feasible allocation found | 100% | 83% | 97% |
| Reaches the exact optimum | 100% | 40% | 60% |
| Median gap among feasible runs [RULA] | 0 | 0.046 | 0.000 |
| Mean gap among feasible runs [RULA] | 0 | 0.149 | 0.067 |
| Median run time per crew | 62 ms | 1.0 s | 3.6 s |

<!--block:B0166-->
### Table 4 (6x4)

<!--block:B0167-->
| Policy | Δ throughput [%] | Δ peak worker E | Δ time RULA ≥ 5 [pp] |
| Naive cyclic rotation (4 periods) | −31.2 [−48.1, −7.4] | +0.17 [−0.17, +0.67] | +4.5 [−3.4, +12.8] |
| Fixed mismatched assignment (control) | −34.4 [−52.0, −7.3] | +0.28 [−0.03, +0.63] | +4.8 [−3.3, +13.4] |
| Capped ergonomic rotation, cap +10% | −0.2 [−3.7, +2.0] | −0.01 [−0.05, +0.03] | +0.1 [−0.4, +1.0] |
| Capped ergonomic rotation, cap +25% | −1.3 [−10.2, +3.6] | −0.02 [−0.12, +0.05] | −0.1 [−1.5, +1.3] |
| Capped ergonomic rotation, cap +50% | −4.3 [−19.2, +5.9] | −0.08 [−0.30, +0.04] | −0.2 [−3.4, +2.8] |

<!--block:B0168-->
### Table 5 (7x5)

<!--block:B0169-->
| Scoring variant | M1 time at RULA ≥ 5 | ΔEmax, M3(0.10) | 95% CI | M4(0.10) relative |
| Original scoring (muscle-use +1, max of sides) | 41.1% | −0.207 | [−0.432, −0.039] | −17.1% |
| Muscle-use term removed | 7.6% | −0.153 | [−0.304, −0.038] | −20.0% |
| SDK neck offset (10°) removed | 35.2% | −0.305 | [−0.629, −0.075] | −18.2% |
| Mean of left/right instead of max | 41.1% | −0.139 | [−0.365, +0.048] | −17.6% |
| Central 60% of each segment only | 40.5% | −0.228 | [−0.448, −0.049] | −19.3% |
| Muscle-use + neck offset removed, mean of sides | 10.3% | −0.209 | [−0.391, −0.054] | −22.6% |

<!--block:B0170-->
### Table 6 (6x7)

<!--block:B0171-->
| Calibration baseline (Seed 0, 1,000 crews) | Mean RULA (N=3,545) | M1 Emax | M3(0.10) Emax | ΔEmax [95% CI] | praw | ΔThr [%] [95% CI] |
| Primary camera-specific (αc = 9.65°, 24.35°; θ0 = −0.17°) | 4.397 | 5.136 | 4.930 | -0.207 [-0.432, -0.039] | 0.020 | -3.50 [-13.62, +7.09] |
| Global documented pitch (α = 17°) | 4.421 | 5.309 | 5.090 | -0.219 [-0.488, -0.013] | 0.038 | -5.16 [-15.83, +5.45] |
| Anchor offset shifted +5° (θ0 + 5°) | 4.221 | 4.946 | 4.677 | -0.269 [-0.537, -0.065] | 0.010 | -4.22 [-14.41, +5.95] |
| Anchor offset shifted −5° (θ0 − 5°) | 4.641 | 5.297 | 5.183 | -0.114 [-0.319, +0.047] | 0.153 | -4.68 [-13.91, +5.43] |
| Per-trial standing baseline | 4.390 | 5.053 | 4.838 | -0.215 [-0.455, -0.033] | 0.017 | -3.89 [-13.88, +6.73] |

<!--block:B0172-->
### Table 7 (19x9)

<!--block:B0173-->
| UA,LA | W1T1 | W1T2 | W2T1 | W2T2 | W3T1 | W3T2 | W4T1 | W4T2 |
| 1,1 | 1 | 2 | 2 | 2 | 2 | 3 | 3 | 3 |
| 1,2 | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 3 |
| 1,3 | 2 | 3 | 3 | 3 | 3 | 3 | 4 | 4 |
| 2,1 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 4 |
| 2,2 | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 4 |
| 2,3 | 3 | 4 | 4 | 4 | 4 | 4 | 5 | 5 |
| 3,1 | 3 | 3 | 4 | 4 | 4 | 4 | 5 | 5 |
| 3,2 | 3 | 4 | 4 | 4 | 4 | 4 | 5 | 5 |
| 3,3 | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 5 |
| 4,1 | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 5 |
| 4,2 | 4 | 4 | 4 | 4 | 4 | 5 | 5 | 5 |
| 4,3 | 4 | 4 | 4 | 5 | 5 | 5 | 6 | 6 |
| 5,1 | 5 | 5 | 5 | 5 | 5 | 6 | 6 | 7 |
| 5,2 | 5 | 6 | 6 | 6 | 6 | 7 | 7 | 7 |
| 5,3 | 6 | 6 | 6 | 7 | 7 | 7 | 7 | 8 |
| 6,1 | 7 | 7 | 7 | 7 | 7 | 8 | 8 | 9 |
| 6,2 | 8 | 8 | 8 | 8 | 8 | 9 | 9 | 9 |
| 6,3 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |

<!--block:B0174-->
### Table 8 (7x13)

<!--block:B0175-->
| Nk | T1L1 | T1L2 | T2L1 | T2L2 | T3L1 | T3L2 | T4L1 | T4L2 | T5L1 | T5L2 | T6L1 | T6L2 |
| 1 | 1 | 3 | 2 | 3 | 3 | 4 | 5 | 5 | 6 | 6 | 7 | 7 |
| 2 | 2 | 3 | 2 | 3 | 4 | 5 | 5 | 5 | 6 | 7 | 7 | 7 |
| 3 | 3 | 3 | 3 | 4 | 4 | 5 | 5 | 6 | 6 | 7 | 7 | 7 |
| 4 | 5 | 5 | 5 | 6 | 6 | 7 | 7 | 7 | 7 | 7 | 8 | 8 |
| 5 | 7 | 7 | 7 | 7 | 7 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| 6 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 9 | 9 | 9 | 9 | 9 |

<!--block:B0176-->
### Table 9 (9x8)

<!--block:B0177-->
| A\B | B1 | B2 | B3 | B4 | B5 | B6 | B7+ |
| 1 | 1 | 2 | 3 | 3 | 4 | 5 | 5 |
| 2 | 2 | 2 | 3 | 4 | 4 | 5 | 5 |
| 3 | 3 | 3 | 3 | 4 | 4 | 5 | 6 |
| 4 | 3 | 3 | 3 | 4 | 5 | 6 | 6 |
| 5 | 4 | 4 | 4 | 5 | 6 | 7 | 7 |
| 6 | 4 | 4 | 5 | 6 | 6 | 7 | 7 |
| 7 | 5 | 5 | 6 | 6 | 7 | 7 | 7 |
| 8+ | 5 | 5 | 6 | 7 | 7 | 7 | 7 |

