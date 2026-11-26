# Manuscript Snapshot v4 (Post-Stage-4' Revisions)

**Source**: IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx

[P000] Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment: Integrating 3D Skeletal Kinematics, Exact Lattice Dynamic Programming, and Stochastic Digital Twins

[P001] Md Sakibur Rahman, Ahsanul Haque Hasib, and M M A Hashem

[P002] Department of Computer Science and Engineering

[P003] Khulna University of Engineering & Technology

[P004] Khulna 9203, Bangladesh

[P005] sakiburrahman11.msr@gmail.com, ahsanulhasib2@gmail.com, hashem@cse.kuet.ac.bd

[P006] Abstract

[P007] Manual assembly lines expose operators to sustained non-neutral postures, yet classical line balancing assumes homogeneous workers and relies on workload smoothing (M2). We combine 3D skeletal tracking from the public HA4M benchmark (217 trials, 642,268 frames, 41 recorded operators) with exact dynamic programming (DP) over precedence order ideals and trace-driven discrete-event simulation. Using a per-operator 60/40 trial-level train/held-out split (144 train, 73 held-out trials), we evaluate new trials of known operators across 25 Gate G4'-eligible operators on seed 0 (22 Hasse edges, 75 order ideals, 401,307 station mappings; across 10 cross-fit splits, 23–27 eligible operators and 75–110 order ideals) and compare five models: M1, M2, M2v, pre-specified primary M3(ε) on seed 0 (Emax = 4.930, ΔEmax = −0.207 under M3(0.10)), and post-hoc composite M4(ε). In a 30-crew Numba-compiled DP versus pure-Python memetic GA benchmark, exact DP solves M1–M3 in 62 ms median per crew. Across 10 post-hoc cross-fit splits (3,000 crews), M4(ε = 0.10) matches M3(0.10) in peak exposure (Emax = 4.888, −0.189 RULA points, 95% pigeonhole CI [−0.322, −0.075], 65% crews helped vs. 22% harmed), cuts high-risk dose by 4.22 s/job ([−6.39, −2.19]), and reduces time at RULA ≥ 5 by 6.43 percentage points at a −7.1% throughput cost ([−13.4%, −1.0%]); M4(ε = 0.05) cuts time at RULA ≥ 5 by 4.44 pp with throughput change −4.0% (CI [−9.4%, +1.1%], compatible with losses up to 9.4%). Workload smoothing shows no detectable posture benefit (M2: +0.026; M2v: +0.001). Under simulated stationary M3(0.10) partitions without physiological fatigue recovery, naive cyclic rotation reduced throughput by 31.2%, similar to a fixed mismatched control (−34.4%), without a detectable exposure benefit. Camera setup and operator cohort are confounded, and posture scores are markerless kinematics proxies without physical expert panel scoring in this study.

[P008] Keywords

[P009] Assembly line balancing, operator assignment, 3D skeletal tracking, exact dynamic programming, and discrete-event simulation.

[P010] 1. Introduction

[P011] Manual assembly remains central to discrete manufacturing across automotive, aerospace, and electronics sectors. Despite increasing automation, complex mechanical assemblies continue to rely on human operators for their dexterity, tactile feedback, and flexibility. However, repetitive non-neutral postures, extreme joint angles, and sustained awkward reaches are primary drivers of work-related musculoskeletal disorders (WMSDs), leading to worker injury, absenteeism, and significant compensation costs.

[P012] In classical Assembly Line Balancing (ALB), tasks are partitioned across sequential workstations to minimize cycle time Cmax under technological precedence constraints (Scholl 1999, Boysen et al. 2007, Battaïa and Dolgui 2013). Standard models treat task times as static constants and assume identical worker biomechanics. In industrial engineering practice, when physical fatigue is addressed, plant engineers commonly resort to workload smoothing (M2), minimizing the sum of squared workstation durations Σ Tk2. The working premise is that equalizing operational task durations across stations distributes physical fatigue evenly across workers.

[P013] Empirical motion analysis suggests that this premise may fail. Postural exposure does not co-vary positively with execution duration within tasks. Across all 138 trials of the 25 Gate G4'-eligible operators in the HA4M benchmark (Cicirelli et al. 2022), 2,243 of 2,346 operation instances passed the ≥ 50% bilateral frame-coverage threshold (pooled across 1,456 training and 787 held-out instances). Fitting an exploratory linear mixed-effects regression on log-duration with operation fixed effects and operator random intercepts—log(durations) ~ RULAcentered + Operation + (1 | Operator), comparing faster versus slower executions of the same assembly task—yields a negative observational association (β = −0.0577, SE = 0.0126, z = −4.58, two-tailed asymptotic p = 4.66 × 10−6, 95% CI [−0.0825, −0.0330]; −5.61% duration per +1 RULA unit; operator variance σ2op = 0.0796, residual variance σ2resid = 0.1026, ICC = 0.437). This negative slope remains robust under a small-sample t24 reference (df = 24 operators; two-tailed p = 1.21 × 10−4, 95% CI [−0.0838, −0.0317]), with crossed random intercepts (1 | Operator) + (1 | Trial) across all 138 trials (β = −0.0428, SE = 0.0128, z = −3.36, two-tailed p = 7.89 × 10−4; σ2op = 0.0725, σ2trial = 0.0162, σ2resid = 0.0903), and within each partition separately (training-only n = 1,456: β = −0.0394, p = 0.0139; held-out-only n = 787: β = −0.0664, p = 0.0013). Strictly associative rather than causal evidence of fatigue, this within-operation coupling implies that rapid task executions frequently coincide with awkward postures; leveling station times could therefore cluster fast, kinematically intense tasks together (a mechanism we did not test causally).

[P014] 1.1 Objectives

[P015] This research establishes a data-grounded optimization and digital twin methodology to resolve the trade-off between line throughput and worker ergonomics. The specific objectives are:

[P016] 1. Construct per-operator, per-task duration and Rapid Upper Limb Assessment (RULA) exposure matrices directly from 3D skeletal motion capture, avoiding static lookup tables.

[P017] 2. Formulate an exact combinatorial optimization model over the distributive lattice of precedence order ideals J(P), solving joint task-to-station partitioning and operator assignment to global optimality without heuristic approximations (exact for M1–M4; M2v is near-exact by construction, see Section 3.2).

[P018] 3. Introduce a post-hoc composite posture-dose objective (M4) that jointly penalizes peak workstation posture intensity and cumulative line-wide exposure dose.

[P019] 4. Validate line throughput and buffer dynamics via trace-driven discrete-event digital twin simulation with finite intermediate buffers (B = 2) and Common Random Numbers (CRN).

[P020] 5. Implement Owen's (2007) pigeonhole bootstrap, extended to six-member crews (R = 2,000 replicates), to provide confidence intervals that account for operator-sharing covariance across synthetic crews (validated by simulation).

[P021] 6. Quantify the systemic impacts of dynamic operator rotation to test whether job rotation mitigates physical strain or degrades manufacturing flow.

[P022] 2. Literature Review

[P023] Assembly line balancing research has expanded from deterministic single-model formulations to stochastic, worker-heterogeneous, and human-centric multi-objective problems. The fundamental Simple Assembly Line Balancing Problem (SALBP) was classified by Boysen et al. (2007) and surveyed extensively by Becker and Scholl (2006) and Battaïa and Dolgui (2013). Miralles et al. (2008) introduced the Assembly Line Worker Assignment and Balancing Problem (ALWABP), capturing heterogeneous worker execution speeds in sheltered work centers, but without incorporating physical ergonomic measurements.

[P024] Ergonomic considerations were incorporated into line balancing by Otto and Scholl (2011), who constrained workstation risk ceilings using OCRA, EAWS, and NIOSH lifting limits, and by Battini et al. (2016), who introduced a multi-objective formulation integrating metabolic energy expenditure rates and rest allowances alongside EAWS. Otto and Battaïa (2017) surveyed ergonomic line balancing and job rotation, while Mossa et al. (2016) and Asensio-Cuesta et al. (2012) developed rotation scheduling models to equalize accumulated ergonomic risk. Recent work has advanced exact ergonomic formulations further: Abdous et al. (2023) developed an exact integer linear programming and dichotomic-search method embedding a quantitative muscular fatigue-and-recovery model into SALBP, Alfaro-Pozo and Bautista-Valhondo (2024) quantified the economic and productive efficiency trade-offs of imposing ergonomic risk ceilings, and Abdous et al. (2025) combined scenario-based optimization with simulation for human-centered line balancing under variable task times. While worker-heterogeneous speed extensions (ALWABP; Miralles et al. 2008) can in principle accommodate worker-indexed ergonomic matrices, published ergonomic ALB evaluations have modeled task ergonomic coefficients as worker-invariant lookup constants rather than empirical per-operator 3D skeletal measurements.

[P025] Concurrently, optical and depth sensors have enabled continuous, markerless postural tracking on assembly lines. Rapid Upper Limb Assessment (RULA; McAtamney and Corlett 1993) and Rapid Entire Body Assessment (REBA; Hignett and McAtamney 2000) are foundational observational posture scales; subsequent depth-camera automation studies computerized OWAS (Diego-Mas and Alcaide-Marzal 2014) and real-time RULA (Manghisi et al. 2017). Notably, Plantard et al. (2015) and a recent systematic review by Scataglini et al. (2025) demonstrated that while markerless depth motion capture achieves useful overall validity for ergonomic risk analysis, single-viewpoint Kinect tracking suffers elevated estimation error and self-occlusion at distal extremities (wrists, handtips, and forearm pronation/supination) relative to optical marker systems. Cicirelli et al. (2022) published the HA4M benchmark dataset, recording synchronized multi-modal RGB-D video and 3D skeletal trajectories across 41 subjects performing standing mechanical assembly. Yet published vision-ergonomics studies remain descriptive and have not embedded empirical per-operator kinematic distributions directly into exact combinatorial line balancing.

[P026] Finally, discrete-event simulation remains essential for evaluating stochastic buffer blocking, starvation, and queueing behavior in serial lines (Scholl 1999), which static analytical models ignore. Moreover, when synthetic multi-operator crews are drawn from a finite worker pool, shared operators induce multi-way cluster correlation (Cameron et al. 2011). Naive bootstrap resampling (Efron 1979) severely understates standard errors under such cross-classified dependence, a flaw resolved by Owen's (2007) pigeonhole bootstrap, which resamples the underlying units. Collectively, existing literature lacks an integrated pipeline, evaluated on held-out trials, uniting markerless 3D operator kinematics, exact global lattice balancing, stochastic digital twin validation, and cluster-robust inference.

[P027] 3. Methods

[P028] Figure 1 illustrates the end-to-end architecture of the proposed methodology, encompassing markerless joint capture, lattice optimization, discrete-event digital twin simulation, and clustered statistical inference.

[P030] Figure 1. System framework: (1) 3D skeletal tracking (25 eligible of 41 operators) and posture-only RULA scoring from HA4M producing worker-by-task matrices t[w, j] and E[w, j]; (2) Observed-order precedence poset and exact lattice DP optimization over distributive lattice J(P) (62 ms median for pre-specified primary M1–M3 in 30-crew Table 3 benchmark; M4 and cross-fit added post-hoc); (3) Event-equivalent stochastic digital twin simulation with finite buffers (B = 2) and CRN; (4) Clustered inference via Owen's (2007) pigeonhole bootstrap (R = 2,000 replicates) showing post-hoc M4(0.10) peak exposure (−0.189), dose (−4.22 s/job), and high-posture share (−6.43 pp) separately.

[P031] 3.1 Mathematical Formulations on Distributive Lattices

[P032] Let P = (V, ≺) represent a finite partially ordered set (poset) of N = 17 assembly operations governed by observed-order precedence inferred from the training partition (not a claim of hard mechanical necessity): a directed edge u ≺ v is included whenever operation u precedes v across 100% of training trials (22 Hasse edges and 75 order ideals on primary split seed 0; 10-fold cross-fit splits yield |J(P)| ∈ [75, 110] and 95–109 closure edges, whereas lowering the agreement threshold to 99% and 97% on seed 0 adds ordering edges and contracts the lattice to 27 order ideals [22,425 station maps] and 21 order ideals [8,827 maps], respectively). A subset I ⊆ V is an order ideal (down-closed set) if v ∈ I and u ≺ v implies u ∈ I. By Birkhoff's Representation Theorem, all order ideals form a finite distributive lattice J(P) ordered by inclusion.

[P033] A valid line balance across m = 6 sequential workstations corresponds to a maximal chain ∅ = I0 ⊂ I1 ⊂ … ⊂ I6 = V, where station k performs task subset Sk = Ik \ Ik−1. The total number of valid surjective task-to-station partitions on seed 0 is 401,307; combined with 6! = 720 operator permutations per six-worker crew C, the full configuration space contains 288,941,040 states. Indexing tasks by j ∈ V and crew workers by w = π(k) ∈ C, let t[w, j] and E[w, j] denote the training duration and mean RULA exposure for task j performed by worker w, and hae[w, j] denote the fraction of task execution at RULA ≥ 5. Station duration, exposure, and high-risk dose are defined as:

[P034] Tk = Σj ∈ Sₖ t[π(k), j],   Ek = (Σj ∈ Sₖ t[π(k), j] · E[π(k), j]) / Tk,   dosek = Σj ∈ Sₖ t[π(k), j] · hae[π(k), j]	(1)

[P035] We formulate five balancing models over (π, S):

[P036] M1 (Min Cycle Time):  minπ, S maxk Tk   (tie-break: min Σk=1m Tk2)	(2)

[P037] M2 (Workload Smoothing):  minπ, S Σk=1m Tk2   |   M2v (Variance):  minπ, S Σk=1m (Tk − Tmean)2	(3)

[P038] M3(ε) (Pre-specified Primary Peak Ergonomic Min):  minπ, S maxk Ek   s.t.  Tk ≤ (1 + ε) Cmax*(M1)	(4)

[P039] M4(ε) (Post-hoc Composite Posture-Dose):  minπ, S Σk=1m [(Ek / 5)8 + dosek / 5]   s.t.  Tk ≤ (1 + ε) Cmax*(M1)	(5)

[P040] In Equation (5), developed post-hoc after the initial single-split M1–M3 evaluation, the scaling constant 5 anchors the objective to RULA Action Level 3 (RULA ≥ 5, investigate and change soon). The high-order power term (Ek / 5)8 acts as a smooth, additive soft-max barrier that sharply penalizes stations crossing RULA 5 while remaining separable across stations for exact DP, and dosek / 5 adds a commensurate linear penalty on cumulative high-posture seconds per job. Sensitivity to the barrier exponent (p ∈ {2, 4, 8, 16, 32}) and scale normalization is reported in Section 5.4.

[P041] 3.2 Exact Distributive Dynamic Programming

[P042] M1–M4 are solved by dynamic programming over J(P). After k stations, the state is (I, U), where I ∈ J(P) is the completed task ideal and U ⊆ C is the set of workers already assigned (|U| = k); V(0, ∅, ∅) = 0 and the terminal state is V(6, V, C). Reading backward from state (I, U), station k is staffed by worker w ∈ U performing non-empty task increment I \ I′ for an ideal I′ ⊊ I, transitioning from (I′, U \ {w}). Station duration T(I \ I′, w), exposure E(I \ I′, w), and dose d(I \ I′, w) depend solely on this transition pair. For min-max formulations (M1, M3), the constrained recurrence is:

[P043] V(k, I, U) = min over I′ ⊊ I, w ∈ U of max{ V(k−1, I′, U∖{w}), cost(I∖I′, w) }; admissible only if T(I∖I′, w) ≤ (1+ε)Cmax*(M1) (M3 and M4)	(6)

[P044] For additive objectives (M2: T2; M4: (E/5)8 + d/5), the max operator in Eq. (6) is replaced by summation. Because a naive single-pass min-max DP breaks lexicographic optimality when breaking peak ties by Cmax and ΣTk2, our solver enforces exact hierarchical optimality via binary search (dp_solver.py). Specifically, M1 binary-searches sorted candidate station durations T(I\I′, w) while minimizing ΣTk2, guaranteeing exact lexicographic (Cmax*, ΣTk2). M3(ε) executes two nested binary searches: first over candidate station exposures Ecap subject to T ≤ (1+ε)Cmax*(M1) to isolate exact Emax*, and second over candidate station durations Tcap ≤ (1+ε)Cmax*(M1) subject to E ≤ Ecap while minimizing ΣTk2, achieving exact lexicographic (Emax*, Cmax, ΣTk2). For variance smoothing (M2v), Σ(Tk − Tmean)2 is non-additive across stations because ΣTk varies with worker speeds; however, for any fixed scalar τ, Σ|Tk − τ|2 is strictly additive. We scan τ on a 0.05 s grid across [0.5 · (1/6) Σj minw t[w, j], 2.0 · Cmax*(M1)] (v4tools.py), then polish up to six fixed-point steps τ ← Tmean (within 1.5·0.052 ≈ 0.004 s2; matching exhaustive search on all 8 crews checked). Because |I′| < |I|, transitions form a DAG of size O(m·|J(P)|2·|C|·2^|C|). In the 30-crew Table 3 benchmark (Windows 8-core Intel CPU, Python 3.11.9, Numba 0.61.2 JIT), the M1–M3(∞) bundle finishes in 62.1 ms median per crew (excluding initial JIT compilation); in a reproducible 35-crew timing benchmark (dp_model_timings.json), M1–M3(∞) took 315.7 ms (IQR 220.3–420.5 ms), M4(0.10) including its M1 cap solve took 457.0 ms (229.5 ms single M4 call with table assembly; 8.1 ms inside the compiled Numba DP kernel), and M2v took 5.99 s. Exactness matched exhaustive enumeration of all 401,307 × 720 states on checked crews (3 for M1/M2/M3(0.10)/M4, 8 for M2v) and 1,000 random 8-op toy DAGs. Because runtime grows as 2^|C|, exact DP is best suited to cells up to 6–8 stations; larger lines can decompose into 4–6-station zones or seed heuristics from exact sub-zone solves.

[P045] 3.3 Digital Twin Simulation and Clustered Statistical Inference

[P046] Throughput, WIP, and flow time are evaluated in a 6-station serial digital twin with saturated arrivals at Station 0 (raw workpieces always available), five finite inter-station buffers each of capacity B = 2 under Blocking-After-Service (BAS), and unblocked departure at Station 5. Implemented as a vectorized Numba recursion (des_simpy.py): job r starts Station 0 at Sr,0 = Dr−1,0 (S0,0 = 0) and later stations s > 0 at Sr,s = max(Dr−1,s, Dr,s−1); completes at Cr,s = Sr,s + τr,s; and departs at Dr,s = Cr,s for s = 5 or r < B, else max(Cr,s, Sr−B,s+1), where τr,s sums held-out task durations sampled independently with replacement per operator-task cell. An adversarial equivalence check (verify_simpy_recursion.py, 500 jobs × 6 stations, B = 2) verified exact 0.0 maximum difference against an object-oriented SimPy Store model across all start, completion, and departure timestamps. Held-out posture Emax and dose are computed analytically from held-out instances (independent of queueing). Common Random Numbers (CRN) share identical (2,200 × 17) uniform matrices Ur,j ~ U[0,1) per (split, crew, rep) mapping rank ⌊Ur,j · npool(w, j)⌋ identically across policies, seeded as 777000 + 100000·split + 10·crew_id + rep (5 reps × 2,000 measured jobs after 200 warm-up jobs across cross-fit Table 2), 900000 + 100·crew_id + rep (10 reps for buffer and Table 6 pitch checks), and 880000 + 100·crew_id + rep (10 reps for Table 4 rotation), while the pre-specified baseline run (07_run_simpy.py) used uncoupled per-method seeds (42000+...). Across a 100-crew paired-vs-unpaired check at B = 2, CRN reduced within-crew replication variance of ΔThr(M3 − M1) by 47.7% (replication r = 0.770). Resampling independently from small held-out pools (1–2 instances per cell) assumes stationary execution times without fatigue drift and yields zero within-cell variance whenever only one held-out instance exists, understating true within-cell variability.

[P047] Because crews share operators drawn from an eligible pool of Nop = 25 workers (Nop = 29 unique eligible workers across the 10 cross-fit splits), crew outcomes exhibit multi-way cluster dependence. Extending Owen's (2007) pigeonhole bootstrap to six-member crews with R = 2,000 multinomial operator-count draws M* ~ Multinomial(Nop, 1/Nop), each crew c = {wc1, …, wc6} receives product weight:

[P048] Wc* = Πk=16 M*w(ck) = Πk=16 Σi=1Nop I(Oi* = wck)	(7)

[P049] Under six-way product weights (Eq. 7), any crew containing at least one omitted operator receives Wc* = 0; since (1 − 1/25)25 ≈ 0.36 per operator, only ~4–5% of crews retain positive weight per replicate, while crews with repeated workers receive large product multipliers (M* ≥ 2). Consequently, across 1,000 seed-0 crews (Nop = 25), the median number of positively weighted crews is 45.0 (5th percentile 11.0; Gate G7' requires ≥ 30) whereas Kish's effective sample size ESS = (ΣWc*)2 / Σ(Wc*)2 drops to median 23.5 (5th percentile 6.0), widening confidence intervals by 9.8× relative to naive crew resampling. Monte Carlo validation was performed on linear additive crew truth (ao ~ N(0, 0.302), εc ~ N(0, 0.502), 1,000 datasets × R = 2,000), yielding 94.4% pigeonhole coverage (0.024% degenerate replicates) versus 10.7% naive coverage, and 99.0%–99.2% (96.4% at doubled σa) under empirical-variance pairwise interaction settings; coverage under non-linear discrete DP switching or cross-fit overlap across repeated splits drawing from the 217-trial HA4M corpus across 29 unique eligible operators is not directly established by these additive MC checks and remains an inferential approximation.

[P050] 4. Data Collection

[P051] Kinematic trajectories were obtained from the HA4M industrial benchmark (Cicirelli et al. 2022). The dataset records 217 physical assembly trials performed by 41 human operators assembling an industrial gear-train apparatus comprising 17 distinct assembly operations (tasks 1 through 12, including multi-part column assemblies 2a–2c, fastener insertions 3a–3c, and terminal fixations 11a–11b). Synchronized Azure Kinect depth sensors captured 642,268 frames of 3D joint coordinates at 30 frames per second. Table 1 provides the empirical operational characteristics.

[P052] Table 1. The 17 assembly operations (primary original scoring; instance counts per operation range Ntr = 82–90 [sum 1,456] in train and Nhe = 44–47 [sum 787] in held-out, total N = 126–137 [sum 2,243] across 25 eligible operators). Duration and mean RULA are instance means ± SD per partition; the rightmost column reports the instance-averaged share at RULA ≥ 5 pooled across both train and held-out scorable frames (baseline-dependent due to unobservable fixed defaults, e.g., muscle-use +1; see Section 4 and Limitation 1).

[P054] Joint Preprocessing and 3D-to-RULA Geometry: Raw trajectories (30 fps) were filtered at Azure Kinect confidence c ≥ 0.67. Gaps of ≤ 5 consecutive low-confidence frames were linearly interpolated without crossing absent frames (present = False, retained as missing—never substituted with neutral scores), followed by Savitzky–Golay smoothing (window 9 frames ≈ 0.3 s, polynomial order 2; Savitzky and Golay 1964). Gravity pitch rotation maps camera coordinates via Rx(180° − α) to world coordinates (gravity.py), giving world trunk flexion atan2(v_z, v_y) and lateral bend atan2(v_x, v_y) for v = P_neck − P_pelvis. Using 17 of 32 Kinect joints, an orthonormal body frame (angles.py) defines trunk axis u = unit(P_neck − P_pelvis), orthogonalized shoulder line l = unit(l0 − (l0·u)u) (l0 = P_sh,L − P_sh,R), and forward f = l × u, with yaw(q) = atan2((q−(q·u)u)·f, (q−(q·u)u)·l) giving trunk twist (hip line) and neck twist (ear line); neck angles use n = P_head − P_neck (atan2(n·f, n·u) and atan2(n·l, n·u)); per side (o = +1 L, −1 R) with a = P_elbow − P_sh and w = P_wrist − P_sh: ua_flex = atan2(a·f, −a·u), ua_abd = atan2(o·a·l, hypot(a·f, a·u)), la_flex = 180° − arccos(unit(P_sh−P_elbow)·unit(P_wrist−P_elbow)), forearm flag (o(P_wrist−P_mid)·l < 0) ∨ (atan2(o·w·l, hypot(w·f, w·u)) ≥ 30°), and wrist_bend = arccos(unit(P_wrist−P_elbow)·unit(P_handtip−P_wrist)). RULA component rules (rula.py) score upper arm flexion (< −20°: 2; [−20°, 20°]: 1; (20°, 45°]: 2; (45°, 90°]: 3; > 90°: 4; +1 abduction ≥ 30°), lower arm ([60°, 100°]: 1; else 2; +1 midline cross or ≥ 30° abduction), wrist bend (≤ 5°: 1; (5°, 15°]: 2; > 15°: 3), neck (< 0°: 4; [0°, 10°]: 1; (10°, 20°]: 2; > 20°: 3; separate additive +1 twist ≥ 15° and +1 lateral bend ≥ 15°, up to +2), and gravity-calibrated standing trunk (< −20°: 3; [−20°, 20°]: 2; (20°, 60°]: 3; > 60°: 4; separate additive +1 twist ≥ 15° and +1 lateral bend ≥ 15°, up to +2), combined via McAtamney and Corlett's (1993) Lookup Tables A (6×3×4×2 -> 1–9), B (6×6×2 -> 1–9), and C (8×7 -> 1–7; complete matrices in Appendix A). Unobservable posture terms were held at documented defaults (MUSCLE_USE = +1 repetitive work, FORCE_LOAD = 0, WRIST_TWIST = 1, LEGS = 1 standing, SHOULDER_RAISED = ARM_SUPPORTED = WRIST_DEVIATION = 0). Because standing trunk ≥ 2 and MUSCLE_USE = +1 enforce Table A ≥ 2 and Table B ≥ 3, Table C[2, 3] = 3 sets a structural floor making Action Level 1 (scores 1–2) unreachable (AL1 = 0% in Table 1 and Fig. 2b). REBA was omitted from optimization because it targets unpredictable whole-body load-handling rather than bench upper-limb assembly, and all trials involved standing work (generalization to seated posture was not evaluated). Operator Attrition (Gate G4'): Requiring ≥ 1 bilaterally scorable instance (≥ 50% valid frames) across all 17 tasks in both splits retained 25 of 41 operators (61.0%; 138 trials, 2,346 instances; 64.0% on camera '000124702712'; 90.0% mean bilateral coverage; 5.76 s mean duration; 4.390 mean scorable RULA; 44.3% RULA ≥ 5) and excluded 16 operators (39.0%; 79 trials, 1,343 instances; only 37.5% on '000124702712', 62.5% on '000099302712'; 65.8% bilateral coverage; 5.39 s mean duration [−6.4%]; 4.378 RULA; 43.5% RULA ≥ 5), mostly due to occlusion missing 1–5 cells in one partition. Camera Calibration and Split Rounding: Pre-operation standing baselines yielded αc = 9.65° ('000099302712') and 24.35° ('000124702712', anchor θ0 = −0.17°), corroborated by lower-limb anatomical verticality (+10.65°); because the cameras differed by 14.7° (exceeding a pre-specified 6° check at 17°), camera-specific calibration is conditional (see Table 6 and Limitation 2). Per-operator integer rounding of the 60/40 trial split yielded 144 train (66.4%) and 73 held-out trials (33.6%) on seed 0; across 10 cross-fit splits, Gate G4' operator eligibility (23–27 operators [29 unique overall]) was evaluated across both fold partitions while precedence DAG induction (75–110 order ideals) used training trials only (v4tools.py).

[P055] 5. Results and Discussion

[P056] 5.1 Numerical Results

[P057] Table 2 presents out-of-sample performance across 10 post-hoc repeated trial-level cross-fit splits (3,000 six-operator crews across 29 unique eligible workers) evaluated analytically for posture and via the SimPy-equivalent digital twin for throughput under CRN. To control multiplicity transparently, the pre-specified confirmatory family comprised the four seed-0 single-split M3(ε) − M1 contrasts (ε ∈ {0.00, 0.05, 0.10, 0.20}; raw p = 0.070, 0.029, 0.020, 0.021; step-down Holm–Bonferroni adjusted pHolm,4 = 0.080 for all four in v4_inference.json, indicating borderline family-wise significance at Nop = 25), whereas Table 2 (20 policy-by-metric contrasts across 5 models × 4 outcomes) and Table 4 (15 rotation contrasts) represent exploratory post-hoc families. Accordingly, alongside 95% Owen pigeonhole CIs, we report both within-metric (5-model) and full-table (20-test / 15-test) Holm–Bonferroni adjusted two-sided bootstrap p-values (pHolm,5, pHolm,20, and pHolm,15).

[P058] Table 2. M1–M4 on held-out data (10 post-hoc trial-level cross-fit splits with per-fold eligibility and training-only DAG learning, 3,000 crews, CRN). Entries are differences from M1 with 95% operator-level pigeonhole CIs (R = 2,000; 0/2,000 degenerate replicates, median positively weighted crews = 138.5 [5th pct 40.0], median Kish ESS = 66.0 [5th pct 18.0]); time at RULA ≥ 5 is the pooled share over stations; M4(0.00) is the zero-slack case. Complete (praw / pHolm,5 / pHolm,20) for (ΔEmax, Δdose, ΔHAE, Δthr): M2 (.488/.488/.976; .184/.184/.770; .715/.715/.976; .124/.440/.770); M3(0.10) (.003/.015/.051; .061/.122/.549; .006/.015/.084; .123/.440/.770); M4(0.00) (.071/.142/.568; .032/.096/.330; .005/.015/.080; .181/.440/.770); M4(0.05) (.010/.030/.120; .008/.032/.104; .0005/.0025/.010; .110/.440/.770); M4(0.10) (.005/.020/.080; .001/.005/.018; .0005/.0025/.010; .030/.150/.330). Helped/harmed: share of crews whose peak exposure falls/rises.

[P060] The numerical results indicate that classical workload smoothing (M2 and M2v) provides no detectable postural protection. Sum-of-squares leveling (M2) slightly increases peak posture (ΔEmax = +0.026), while exact duration-variance minimization (M2v) leaves peak exposure unchanged (ΔEmax = +0.001, evaluated on the seed-0 single-split 1,000 crews). M2 changes throughput by −5.6% (95% CI [−12.5, +2.1]); throughput was not simulated for M2v.

[P061] In contrast, post-hoc composite policy M4(ε = 0.10) matches M3(0.10) in peak posture (both achieve mean Emax = 4.888 and ΔEmax = −0.189; 95% CIs [−0.322, −0.075] and [−0.324, −0.079]), while more than doubling cumulative dose reduction (−4.22 vs. −2.00 s/job; CI [−6.39, −2.19] s, pHolm,20 = 0.018) and lowering pooled time at RULA ≥ 5 by 6.43 percentage points (CI [−9.02, −4.05] pp, pHolm,20 = 0.010). Unilateral max-side RULA scoring is biomechanically grounded because asymmetric manual assembly concentrates high wrist/shoulder angles on the dominant working limb (McAtamney and Corlett 1993), whereas averaging both arms dilutes unilateral strain (Table 5). On the ordinal 1–7 RULA scale (minimum integer step = 1.0), a −0.189 mean reduction is modest and cannot by itself quantify clinical injury incidence reduction; its practical role is shifting borderline stations below RULA ≥ 5 (−6.43 pp overall). Across all 3,000 crews under M4(0.10), 5th/50th/95th percentiles of ΔEmax are [−0.812, −0.116, +0.263] and of Δdose are [−13.39, −3.64, +2.91] s/job: 65.1% of crews improve Emax, whereas 21.9% experience an out-of-sample increase (harmed tail: median +0.113, 90th pct +0.412, 95th pct +0.519, max +1.235 RULA points), consistent with finite-sample estimation optimism (train −0.404 attenuated to −0.207 held-out in single-split M3, 51% retention). Analyzing station-by-station exposure on the 1,000 seed-0 crews reveals that M4(0.10) does not simply shift strain onto lower-exposed workers: mean within-crew station spread (Emax − Emin) narrows from 1.619 (M1) to 1.483 (M4) and 1.388 (M3), minimum-exposed stations also improve on average (mean ΔEmin = −0.071 under M4 vs. +0.024 under M3), and among helped crews (666/1,000) only 29.9% of non-peak stations rise. Managerially, under known-operator deployment, M4(0.05) achieves −4.44 pp RULA ≥ 5 time (pHolm,20 = 0.010) at a −4.0% throughput point estimate (95% CI [−9.4%, +1.1%], so losses up to ~9% remain plausible), whereas M4(0.10) maximizes cumulative dose protection at a 7.1% throughput cost.

[P062] 5.2 Graphical Results

[P063] Figure 2 presents the empirical operation kinematics, showing mean processing time and RULA action-level fractions across all 17 assembly operations. Operation 9 represents the structural assembly bottleneck (mean duration 23.21 ± 22.15 s, binding in 22% of single-operation lower bounds).

[P065] Figure 2. Task duration and RULA exposure across the 17 assembly operations (original scoring). (a) Instance mean ± SD durations and RULA scores on the training partition (n = 144 trials). (b) Canonical RULA action-level time fractions (AL2 (3–4): Investigate further, AL3 (5–6): Change soon, AL4 (7): Change immediately) pooled across train and held-out scorable frames; structural AL1 (1–2) = 0% under standing trunk ≥ 2 and muscle-use +1.

[P066] Figure 3 illustrates the trade-off between simulated line throughput change and time at high posture (RULA ≥ 5) relative to M1 across 10 cross-fit splits (3,000 crews); the dashed line joins point estimates and the confidence intervals overlap heavily, so it is not a statistically established frontier. M4(0.00) is the zero-slack case of the same objective (Table 2). Proposed policy M4(ε = 0.10) achieves the strongest exposure reduction, trading throughput approximately one-for-one with high-posture time reduction.

[P068] Figure 3. Exposure–throughput trade-off relative to M1 across post-hoc 10-split cross-fit (3,000 crews; error bars show 95% Owen pigeonhole CIs; dashed line joins point estimates only—confidence intervals overlap substantially).

[P069] Figure 4 illustrates why clustered inference matters, comparing Owen's (2007) pigeonhole bootstrap against naive resampling. The naive bootstrap severely understates standard errors, underestimating confidence width by a factor of 9.8.

[P071] Figure 4. Owen pigeonhole bootstrap distribution versus naive crew bootstrap (R = 2,000 replicates, seed-0 primary simulated contrast). Panel (b) bars show empirical primary replicate diagnostics (median 45.0 positively weighted crews, passing the ≥ 30 threshold line; median Kish ESS = 23.5, with no ≥ 30 threshold applied), while the inset summarizes additive-model Monte Carlo validation (94.4% pigeonhole coverage vs. 10.7% naive, 0.024% degenerate rate).

[P072] Figure 5 shows the sensitivity forest plot of peak posture change ΔEmax across all 24 experimental configurations spanning six diagnostic groups: single split, cross-fit, alternative splits and DAG agreement thresholds, baselines and ablations, camera controls, and scoring variants. The interval excludes zero for the single split, the cross-fit, 7 of 8 alternative splits and DAG thresholds, empirical-Bayes shrinkage, camera neutralization and 5 of 6 scoring variants; it includes zero for the baselines, ablations and placebo, the two within-camera groups, and mean-of-sides scoring.

[P074] Figure 5. Peak posture reduction ΔEmax for M3(0.10) across 24 CI-bearing configurations spanning six diagnostic groups (unadjusted pointwise 95% Owen CIs; teal: pre-specified single-split primary; dark navy: 95% CI excludes zero; grey: includes zero). Row 1 reports the seed-0 analytic held-out CI ([−0.435, −0.043]), within 0.003 of the simulated CI in Fig. 4 ([−0.434, −0.041]) and Table 5 ([−0.432, −0.039]). Tables 3–4 and this pre-specified sweep center on M3(0.10); Gate G8' pitch sensitivities appear in Table 6 and M4 cross-fit contrasts in Table 2.

[P075] 5.3 Proposed Improvements

[P076] Algorithmic Benchmark (Exact DP vs. Memetic Genetic Algorithms): To assess exact lattice DP against metaheuristics on the pre-specified M3(0.10) problem, we benchmarked our Numba-compiled DP solver against a pure-Python/NumPy memetic Genetic Algorithm (no Numba JIT) operating on the identical order-ideal + permutation space (feasibility-first selection, balanced-cut seeding, precedence-safe mutation, and local search) on the same Windows 8-core Intel workstation across 30 randomly sampled seed-0 crews at two budgets (80×60 and 160×120; Table 3).

[P077] Table 3. Exact DP (Numba @njit) versus pure-Python memetic GA on the identical M3(0.10) search space (30 seed-0 crews, training matrices). Speedup reflects both exact lattice structure and Numba-vs-Python implementation.

[P079] As shown in Table 3, pure-Python GAs fail to reach the global optimum in 40% to 60% of runs and produce infeasible balances in up to 17% of attempts. While exact DP solves 100% globally in 62.1 ms (16–59× faster in wall-clock terms), the timing ratio partly reflects Numba JIT compilation versus interpreted Python loops; both results establish that exact DP guarantees zero optimality gap on this search space without metaheuristic tuning.

[P080] Operator Rotation (Under Stationary M3 Partitions): In manufacturing practice, periodic operator rotation is often used to distribute strain. We evaluated dynamic rotation in the event-equivalent digital twin across 300 seed-0 crews (10 CRN replications, seed = 880000 + 100·crew_id + rep, 200-job warm-up followed by 4 continuous 500-job periods spanning 12.1–20.6 simulated hours with no buffer reset or line drain between periods), comparing static M3(0.10) against naive cyclic rotation, a fixed mismatched-assignment control, and throughput-capped rotation limiting worker permutations per period to within +10%, +25%, or +50% of Cmax*(M1) (Table 4). For each crew and worker w ∈ C, shift-level time-weighted exposure is Ēw = (Σp=14 Σs: πₚ(s)=w dp,s rp,s) / (Σp=14 Σs: πₚ(s)=w dp,s), and peak worker exposure is maxw ∈ C Ēw.

[P081] Table 4. Operator rotation versus static M3(0.10) (300 seed-0 crews, 4 continuous 500-job periods × 10 CRN reps; R = 2,000 pigeonhole CIs: 0.60% degenerate replicates [12/2,000], median positively weighted crews = 14.0 [5th pct 3.0], median Kish ESS = 7.8 [5th pct 2.0]). Across all 15 contrasts (praw / pHolm,5 / pHolm,15): Δthr naive .020/.091/.282, control .018/.091/.272, capped +10%/+25%/+50% 1.000/.735/.457 (H5 = H15 = 1.000); ΔE naive .405, control .069 (H5 = .347, H15 = .902), capped 1.000/.573/.250 (H15 = 1.000); ΔHAE naive .216, control .216, capped .905/1.000/.921 (all H5 = H15 = 1.000).

[P083] Table 4 shows that under stationary M3(0.10) task partitions without fatigue-recovery modeling, naive round-robin rotation throughput loss (−31.2%, 95% CI [−48.1, −7.4]%, praw = 0.020, pHolm,15 = 0.282) matches a fixed mismatched assignment (−34.4%, CI [−52.0, −7.3]%, praw = 0.018), indicating that operator–station cycle-time mismatch (not switching itself) drives throughput degradation, with negligible peak exposure gain (+0.17, CI [−0.17, +0.67]). Under throughput-capped rotation, feasible permutations collapse (median 2.0 of 720 at +10% cap; 27.7% crews admit only static assignment; median 40 at +50% cap, ΔE = −0.08, CI [−0.30, +0.04]). Physically, transferring workers or tasks across stations assumes duplicate tooling/fixtures and negligible inter-station transfer delays; furthermore, the non-divisible 23.21 s Operation 9 bottleneck constrains balance slack. Post-hoc M4 was omitted from Tables 3–4 (computed prior to M4 design), though M4 exhibits similar station constraints and solved in 229.5 ms per single DP call (dp_model_timings.json). These results evaluate tested rotation rules on simulated stationary M3 partitions and do not refute fatigue-driven rotation benefits in dynamic industrial environments.

[P084] 5.4 Validation and Limitations

[P085] Validation: Multi-layer verification confirmed robustness. Re-scoring all 217 trials across six RULA variants (Table 5) yielded negative M3(0.10) ΔEmax point estimates in all six (−0.139 to −0.305) with five CIs excluding zero; under bilateral left/right averaging (mean), ΔEmax spans zero (−0.139, CI [−0.365, +0.048]) because averaging dilutes dominant-hand load during asymmetric assembly, yet M4(0.10) still preserves a −7.22 pp reduction in high-posture time (CI [−11.91, −3.43] pp, −17.6% relative). Removing the unobservable +1 muscle-use constant (mu0) lowers baseline M1 time at RULA ≥ 5 from 41.1% (base, M4(0.10) delta −7.03 pp, CI [−11.54, −3.32] pp, −17.1% rel.) to 7.60% (mu0, M4(0.10) = 6.08%, absolute change −1.52 pp, CI [−3.12, −0.003] pp, −20.0% rel.). Scale-free M4 normalization shifted ΔEmax by < 0.02 points (−17.3% vs. −17.1% relative RULA ≥ 5 reduction), and barrier exponents p ∈ {2, 4, 8, 16, 32} maintained −16.8% to −17.7% relative HAE reductions, though ΔEmax CIs crossed zero at p = 2 (−0.165, 95% CI [−0.372, +0.016]) and p = 4 (−0.181, CI [−0.401, +0.011]) versus p = 8 (−0.207, CI [−0.436, −0.024]), p = 16 (−0.221, CI [−0.447, −0.039]), and p = 32 (−0.220, CI [−0.445, −0.039]) because weaker exponents weight average station exposure rather than peak threshold breaches. Table 6 summarizes Gate G8' camera-pitch sensitivities recomputed identically across all 1,000 seed-0 crews using exact Numba DP, 10-rep CRN simulation, and R = 2,000 Owen CIs: instance Mean RULA (4.221–4.641) and crew M1 Emax (4.946–5.309) shift monotonically together under θ0 ± 5°, with ΔEmax excluding zero for primary (−0.207, [−0.432, −0.039]), global 17° (−0.219, [−0.488, −0.013]), θ0 + 5° (−0.269, [−0.537, −0.065]), and per-trial baselines (−0.215, [−0.455, −0.033]), while attenuating and crossing zero under θ0 − 5° (−0.114, CI [−0.319, +0.047], p = 0.153; ΔThr = −3.50% to −5.16%).

[P086] Table 5. Robustness to scoring assumptions (217 trials re-scored from skeletons; seed-0 split, 1,000 crews). Relative M4(0.10) RULA ≥ 5 reductions correspond to absolute shifts of −7.03 pp (base), −1.52 pp (mu0, CI [−3.12, −0.003]), −6.41 pp (neck), −7.22 pp (mean), −7.81 pp (core), and −2.33 pp (best).

[P088] Table 6. Gate G8' camera pitch-calibration sensitivity recomputed across all 1,000 seed-0 crews using exact Numba DP (M3(0.10) vs. M1), 10-rep CRN simulation, and 95% Owen pigeonhole CIs (R = 2,000; N = 3,545 non-null RULA instances, falling back to camera baseline when leading frames < 15). Instance Mean RULA and crew M1 Emax shift monotonically in lockstep under θ0 ± 5°; four baselines exclude zero (p ≤ 0.038), while θ0 − 5° spans zero (p = 0.153).

[P090] Limitations: Several methodological limitations must be acknowledged:

[P091] 1. Sensor, Posture, and Scoring Assumptions: Trajectories rely on single-view Azure Kinect depth capture without optical marker capture or physical ergonomist validation in the present study (an exploratory 100-frame rating packet is archived in the repository as future work). Single-camera tracking suffers elevated error and self-occlusion at distal joints (wrist, handtip, and forearm pronation; Plantard et al. 2015, Scataglini et al. 2025), requiring fixed defaults (MUSCLE_USE = +1, load = 0, wrist twist = 1, standing legs = 1) that inflate baseline percentages (41.1% vs. 7.60% RULA ≥ 5; AL1 = 0%). All HA4M trials were performed standing, so generalization to seated work was not tested; REBA was excluded as tailored to whole-body load lifting rather than bench assembly. RULA is an ordinal score (1–7), so model contrasts—not absolute percentages—govern interpretation.

[P092] 2. Laboratory and Camera Confounding: Each operator was recorded with one of two camera sensors (000099302712 vs. 000124702712) across two HA4M laboratories (sensor-to-lab mapping unverified), confounding camera pitch with operator cohort. Camera neutralization across all 25 operators retains 82% of the seed-0 effect (−0.169, CI [−0.375, −0.019], p = 0.029); however, both within-camera subgroups cross zero under consistent R = 2,000 Owen bootstrapping: 000124702712 (n = 16 ops, 400 crews) gives ΔEmax = −0.280 (CI [−0.645, 0.000], p = 0.052, 2.95% degen [59/2,000], median pos. crews = 13.0, ESS = 9.22) and 000099302712 (n = 9 ops, 84 crews) gives +0.089 (CI [−0.171, +0.743], p = 0.916), where six-way pigeonhole bootstrap suffers 35.45% degenerate replicates (709/2,000, median pos. crews = 1.0, median ESS = 1.0), motivating multi-camera factory trials.

[P093] 3. Synthetic Line, Tooling, and Scalability: Assembly trials were combined computationally into a 6-station serial twin without physical pacing, inter-station transfer times, or fixture-duplication constraints. Operation 9 (23.21 s) limits slack redistribution unless physically subdivided, and exact O(2^|C|) DP scales best to 4–6-station zones, requiring zone decomposition or DP-seeded heuristics for longer lines alongside initial 3–6-repetition depth-camera onboarding per operator.

[P094] 4. Exploratory Formulations: The composite M4 formulation and cross-fitting protocol were developed post-hoc following initial single-split findings and require prospective validation on external manufacturing benchmarks.

[P095] 5. Known operators: Operators are shared across the training and held-out partitions, so the evaluation concerns new trials of known operators; generalization to operators absent from training was not tested.

[P096] 6. Small Cell Sizes and Attrition: Training cells hold median 3 instances and held-out cells 1–2 instances per operator–operation pair (omitting temporal fatigue drift and yielding zero within-cell duration variance wherever nheld = 1, understating variance). Gate G4' eligibility uses only the existence of scorable coverage across both partitions, excluding 16/41 operators (39%) whose missingness was concentrated in camera '000099302712' (62.5%) and distal-occlusion tasks.

[P097] 7. OSH Hierarchy of Controls, Unmeasured Loads, and Worker Privacy: Algorithmic task allocation and rotation represent administrative scheduling controls and must not replace engineering controls (adjustable workbenches, ergonomic fixtures, assist tooling). Skeleton-only RULA omits external hand-force/torque magnitudes, vibration, physiological recovery kinetics, and job-monotony effects. Finally, operational deployment of worker-specific kinematic tracking requires explicit informed consent, edge-only anonymization, strict separation from punitive productivity monitoring, and participatory worker governance.

[P098] 6. Conclusion

[P099] This paper presented an exact lattice DP and digital twin framework for ergonomic line balancing using 3D skeletal motion capture. Exact DP guarantees 100% global optimality across M1–M3 in 62.1 ms median per crew in our 30-crew Numba benchmark versus pure-Python memetic GAs (40%–60% optima) and solves post-hoc M4(0.10) in 457.0 ms total (8.1 ms DP kernel) on 35 crews. On the pre-specified primary seed-0 comparison, M3(0.10) achieved ΔEmax = −0.207 (p = 0.020, pHolm,4 = 0.080 across the confirmatory ε sweep); across 10 post-hoc cross-fit splits of known operators (3,000 crews), M4(0.10) matched M3(0.10) in peak exposure (Emax = 4.888; ΔEmax = −0.189, 95% CI [−0.322, −0.075]; 65% crews helped vs. 22% harmed) while more than doubling dose savings (−4.22 s/job; −6.43 pp time at RULA ≥ 5, −7.1% throughput); M4(0.05) achieved −4.44 pp high-posture time at −4.0% throughput (CI [−9.4%, +1.1%], compatible with losses up to ~9%). Workload smoothing (M2/M2v) gave no posture benefit (likely linked to within-task inverse duration–RULA coupling, not tested causally), and on stationary M3(0.10) partitions without fatigue recovery, naive cyclic rotation lowered throughput by 31.2% without exposure benefit. Future work will pair exact balancing with physical ergonomics validation, engineering fixture redesign, and privacy-preserving multi-camera shop-floor deployment.

[P100] Acknowledgements

[P101] The authors express sincere gratitude to the creators of the HA4M industrial benchmark dataset and the developers of the open-source SimPy discrete-event simulation framework.

[P102] AI-use statement

[P103] Anthropic’s Claude Code and Google Antigravity LLM assistants were used during this project to write and run analysis code, verify statistical results, and assist in drafting and editing text. All reported numbers were regenerated directly from source datasets and verified in clean-room execution; the authors retain sole responsibility for all content.

[P104] Data and code availability

[P105] The data are the public HA4M benchmark (Cicirelli et al. 2022). Code and result files will be made available upon acceptance.

[P106] References

[P107] Abdous, M.-A., Delorme, X., Battini, D. and Sgarbossa, F., Scenario-based optimization and simulation framework for human-centered Assembly Line Balancing, International Journal of Production Economics, vol. 282, article 109513, 2025.

[P108] Abdous, M.-A., Delorme, X., Battini, D., Sgarbossa, F. and Berger-Douce, S., Assembly line balancing problem with ergonomics: a new fatigue and recovery model, International Journal of Production Research, vol. 61, no. 3, pp. 693–706, 2023.

[P109] Alfaro-Pozo, R. and Bautista-Valhondo, J., Impact of limiting the ergonomic risk on the economic and productive efficiency of an assembly line, International Journal of Production Research, vol. 62, no. 1–2, pp. 122–140, 2024.

[P110] Asensio-Cuesta, S., Diego-Mas, J. A., Cremades-Oliver, L. V. and González-Cruz, M. C., A method to design job rotation schedules to prevent work-related musculoskeletal disorders in repetitive work, International Journal of Production Research, vol. 50, no. 24, pp. 7467–7478, 2012.

[P111] Battaïa, O. and Dolgui, A., A taxonomy of line balancing problems and their solution approaches, International Journal of Production Economics, vol. 142, no. 2, pp. 259–277, 2013.

[P112] Battini, D., Delorme, X., Dolgui, A., Persona, A. and Sgarbossa, F., Ergonomics in assembly line balancing based on energy expenditure: A multi-objective model, International Journal of Production Research, vol. 54, no. 3, pp. 824–845, 2016.

[P113] Becker, C. and Scholl, A., A survey on problems and methods in generalized assembly line balancing, European Journal of Operational Research, vol. 168, no. 3, pp. 694–715, 2006.

[P114] Boysen, N., Fliedner, M. and Scholl, A., A classification of assembly line balancing problems, European Journal of Operational Research, vol. 183, no. 2, pp. 674–693, 2007.

[P115] Cameron, A. C., Gelbach, J. B. and Miller, D. L., Robust inference with multiway clustering, Journal of Business & Economic Statistics, vol. 29, no. 2, pp. 238–249, 2011.

[P116] Cicirelli, G., Marani, R., Romeo, L., Domínguez, M. G., Heras, J., Perri, A. G. and D'Orazio, T., The HA4M dataset: Multi-modal monitoring of an assembly task for human action recognition in manufacturing, Scientific Data, vol. 9, no. 1, p. 745, 2022.

[P117] Diego-Mas, J. A. and Alcaide-Marzal, J., Using Kinect sensor in observational methods for assessing postures at work, Applied Ergonomics, vol. 45, no. 4, pp. 976–985, 2014.

[P118] Efron, B., Bootstrap methods: Another look at the jackknife, The Annals of Statistics, vol. 7, no. 1, pp. 1–26, 1979.

[P119] Hignett, S. and McAtamney, L., Rapid entire body assessment (REBA), Applied Ergonomics, vol. 31, no. 2, pp. 201–205, 2000.

[P120] Manghisi, V. M., Uva, A. E., Fiorentino, M., Bevilacqua, V., Trotta, G. F. and Monno, G., Real time RULA assessment using Kinect v2 sensor, Applied Ergonomics, vol. 65, pp. 481–491, 2017.

[P121] McAtamney, L. and Corlett, E. N., RULA: A survey method for the investigation of work-related upper limb disorders, Applied Ergonomics, vol. 24, no. 2, pp. 91–99, 1993.

[P122] Miralles, C., García-Sabater, J. P., Andrés, C. and Cardós, M., Branch and bound procedures for solving the assembly line worker assignment and balancing problem: Application to sheltered work centres for disabled, Discrete Applied Mathematics, vol. 156, no. 3, pp. 352–367, 2008.

[P123] Mossa, G., Boenzi, F., Digiesi, S., Mummolo, G. and Romano, V. A., Productivity and ergonomic risk in human based production systems: A job-rotation scheduling model, International Journal of Production Economics, vol. 171, pp. 471–477, 2016.

[P124] Otto, A. and Battaïa, O., Reducing physical ergonomic risks at assembly lines by line balancing and job rotation: A survey, Computers & Industrial Engineering, vol. 111, pp. 467–480, 2017.

[P125] Otto, A. and Scholl, A., Incorporating ergonomic risks into assembly line balancing, European Journal of Operational Research, vol. 212, no. 2, pp. 277–286, 2011.

[P126] Owen, A. B., The pigeonhole bootstrap, The Annals of Applied Statistics, vol. 1, no. 2, pp. 386–411, 2007.

[P127] Plantard, P., Auvinet, E., Le Pierres, A.-S. and Multon, F., Pose estimation with a Kinect for ergonomic studies: Evaluation of the accuracy using a virtual mannequin, Sensors, vol. 15, no. 1, pp. 1785–1803, 2015.

[P128] Savitzky, A. and Golay, M. J. E., Smoothing and differentiation of data by simplified least squares procedures, Analytical Chemistry, vol. 36, no. 8, pp. 1627–1639, 1964.

[P129] Scataglini, S., Fontinovo, E., Khafaga, N., Khan, M. U., Khan, M. F. and Truijen, S., A systematic review of the accuracy, validity, and reliability of markerless versus marker camera-based 3D motion capture for industrial ergonomic risk analysis, Sensors, vol. 25, no. 17, p. 5513, 2025.

[P130] Scholl, A., Balancing and Sequencing of Assembly Lines, 2nd Edition, Physica-Verlag, Heidelberg, 1999.

[P131] Biographies

[P132] Md Sakibur Rahman is a researcher in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. His research interests include combinatorial optimization, dynamic programming over partially ordered sets, 3D computer vision, and human factors in manufacturing engineering.

[P133] Ahsanul Haque Hasib is a computer science researcher affiliated with the Department of Computer Science and Engineering, Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. His research interests include machine learning, reinforcement learning, computer systems, energy-efficient computing, simulation-based analysis and system performance optimization, with a particular interest in applying intelligent computational techniques to practical computing challenges.

[P134] M M A Hashem is a Professor in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. He earned his Ph.D. in Computer Science and Engineering. His research areas include intelligent systems, soft computing, machine learning, optimization, and human-centric computational modeling. He has authored numerous publications in leading peer-reviewed journals and international conference proceedings and has supervised extensive graduate and undergraduate research.

[P135] Appendix A: Implemented RULA Lookup Matrices (Tables A, B, and C)

[P136] For full reproducibility, Tables A1–A3 encode the exact integer lookup matrices implemented in src/ergo/rula.py (McAtamney and Corlett 1993), evaluated under fixed defaults WRIST_TWIST = 1, MUSCLE_USE = +1, FORCE_LOAD = 0, and LEGS = 1.

[P137] Table A1. RULA Table A [(UA, LA) -> (Wrist 1–4 × Twist 1–2)]. Score A adds +1 (MUSCLE_USE + FORCE_LOAD).

[P138] Table A2. RULA Table B [Neck 1–6 -> (Trunk 1–6 × Legs 1–2)]. Score B adds +1 (MUSCLE_USE).

[P139] Table A3. RULA Table C [Score A 1–8 × Score B 1–7 -> Grand Score 1–7]. Standing (T ≥ 2) + MUSCLE_USE = +1 enforce A ≥ 2, B ≥ 3, so Table C[2,3] = 3 precludes AL1 (1–2).

--- Tables ---

### Table 1 (18x6)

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

### Table 2 (7x8)

| Model | Emax | ΔEmax | Δ dose [s/job] | Δ time RULA ≥ 5 [pp] | Throughput [jobs/s] | Δ throughput | Helped / harmed |
| M1 (min cycle time) | 5.077 | — | — | — | 0.05682 | — | — |
| M2 (smoothing) | 5.103 | +0.026 [−0.067, +0.131] | −1.15 [−2.89, +0.87] | +0.33 [−1.63, +2.39] | 0.05365 | −5.6% [−12.5, +2.1] | 35% / 43% |
| M3(0.10) | 4.888 | −0.189 [−0.324, −0.079] | −2.00 [−4.30, +0.11] | −3.34 [−5.90, −0.96] | 0.05420 | −4.6% [−11.0, +1.5] | 64% / 20% |
| M4(0.00) | 5.022 | −0.054 [−0.127, +0.006] | −0.96 [−2.10, −0.08] | −1.82 [−3.34, −0.63] | 0.05582 | −1.8% [−5.3, +1.1] | 30% / 13% |
| M4(0.05) | 4.946 | −0.131 [−0.242, −0.034] | −2.84 [−4.71, −1.07] | −4.44 [−6.51, −2.44] | 0.05453 | −4.0% [−9.4, +1.1] | 57% / 23% |
| M4(0.10) | 4.888 | −0.189 [−0.322, −0.075] | −4.22 [−6.39, −2.19] | −6.43 [−9.02, −4.05] | 0.05279 | −7.1% [−13.4, −1.0] | 65% / 22% |

### Table 3 (6x4)

| Metric | Exact DP | GA 80 × 60 | GA 160 × 120 |
| Cap-feasible allocation found | 100% | 83% | 97% |
| Reaches the exact optimum | 100% | 40% | 60% |
| Median gap among feasible runs [RULA] | 0 | 0.046 | 0.000 |
| Mean gap among feasible runs [RULA] | 0 | 0.149 | 0.067 |
| Median run time per crew | 62 ms | 1.0 s | 3.6 s |

### Table 4 (6x4)

| Policy | Δ throughput [%] | Δ peak worker E | Δ time RULA ≥ 5 [pp] |
| Naive cyclic rotation (4 periods) | −31.2 [−48.1, −7.4] | +0.17 [−0.17, +0.67] | +4.5 [−3.4, +12.8] |
| Fixed mismatched assignment (control) | −34.4 [−52.0, −7.3] | +0.28 [−0.03, +0.63] | +4.8 [−3.3, +13.4] |
| Capped ergonomic rotation, cap +10% | −0.2 [−3.7, +2.0] | −0.01 [−0.05, +0.03] | +0.1 [−0.4, +1.0] |
| Capped ergonomic rotation, cap +25% | −1.3 [−10.2, +3.6] | −0.02 [−0.12, +0.05] | −0.1 [−1.5, +1.3] |
| Capped ergonomic rotation, cap +50% | −4.3 [−19.2, +5.9] | −0.08 [−0.30, +0.04] | −0.2 [−3.4, +2.8] |

### Table 5 (7x5)

| Scoring variant | M1 time at RULA ≥ 5 | ΔEmax, M3(0.10) | 95% CI | M4(0.10) relative |
| Original scoring (muscle-use +1, max of sides) | 41.1% | −0.207 | [−0.432, −0.039] | −17.1% |
| Muscle-use term removed | 7.6% | −0.153 | [−0.304, −0.038] | −20.0% |
| SDK neck offset (10°) removed | 35.2% | −0.305 | [−0.629, −0.075] | −18.2% |
| Mean of left/right instead of max | 41.1% | −0.139 | [−0.365, +0.048] | −17.6% |
| Central 60% of each segment only | 40.5% | −0.228 | [−0.448, −0.049] | −19.3% |
| Muscle-use + neck offset removed, mean of sides | 10.3% | −0.209 | [−0.391, −0.054] | −22.6% |

### Table 6 (6x7)

| Calibration baseline (Seed 0, 1,000 crews) | Mean RULA (N=3,545) | M1 Emax | M3(0.10) Emax | ΔEmax [95% CI] | praw | ΔThr [%] [95% CI] |
| Primary camera-specific (αc = 9.65°, 24.35°; θ0 = −0.17°) | 4.397 | 5.136 | 4.930 | -0.207 [-0.432, -0.039] | 0.020 | -3.50 [-13.62, +7.09] |
| Global documented pitch (α = 17°) | 4.421 | 5.309 | 5.090 | -0.219 [-0.488, -0.013] | 0.038 | -5.16 [-15.83, +5.45] |
| Anchor offset shifted +5° (θ0 + 5°) | 4.221 | 4.946 | 4.677 | -0.269 [-0.537, -0.065] | 0.010 | -4.22 [-14.41, +5.95] |
| Anchor offset shifted −5° (θ0 − 5°) | 4.641 | 5.297 | 5.183 | -0.114 [-0.319, +0.047] | 0.153 | -4.68 [-13.91, +5.43] |
| Per-trial standing baseline | 4.390 | 5.053 | 4.838 | -0.215 [-0.455, -0.033] | 0.017 | -3.89 [-13.88, +6.73] |

### Table 7 (19x9)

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

### Table 8 (7x13)

| Nk | T1L1 | T1L2 | T2L1 | T2L2 | T3L1 | T3L2 | T4L1 | T4L2 | T5L1 | T5L2 | T6L1 | T6L2 |
| 1 | 1 | 3 | 2 | 3 | 3 | 4 | 5 | 5 | 6 | 6 | 7 | 7 |
| 2 | 2 | 3 | 2 | 3 | 4 | 5 | 5 | 5 | 6 | 7 | 7 | 7 |
| 3 | 3 | 3 | 3 | 4 | 4 | 5 | 5 | 6 | 6 | 7 | 7 | 7 |
| 4 | 5 | 5 | 5 | 6 | 6 | 7 | 7 | 7 | 7 | 7 | 8 | 8 |
| 5 | 7 | 7 | 7 | 7 | 7 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| 6 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 9 | 9 | 9 | 9 | 9 |

### Table 9 (9x8)

| A\B | B1 | B2 | B3 | B4 | B5 | B6 | B7+ |
| 1 | 1 | 2 | 3 | 3 | 4 | 5 | 5 |
| 2 | 2 | 2 | 3 | 4 | 4 | 5 | 5 |
| 3 | 3 | 3 | 3 | 4 | 4 | 5 | 6 |
| 4 | 3 | 3 | 3 | 4 | 5 | 6 | 6 |
| 5 | 4 | 4 | 4 | 5 | 6 | 7 | 7 |
| 6 | 4 | 4 | 5 | 6 | 6 | 7 | 7 |
| 7 | 5 | 5 | 6 | 6 | 7 | 7 | 7 |
| 8+ | 5 | 5 | 6 | 7 | 7 | 7 | 7 |

