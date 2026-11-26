<!--block:B0001-->
# Manuscript Draft (Anchored Replay Chain Base v2)

<!--block:B0002-->
**Source**: `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx` (Stage 3 Baseline)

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
[P007] Manual assembly lines expose operators to sustained non-neutral postures, yet classical line balancing assumes homogeneous workers and relies on workload smoothing (M2). We combine 3D skeletal tracking from the public HA4M benchmark (217 trials, 642,268 frames) with exact dynamic programming over precedence order ideals and trace-driven discrete-event simulation. Using a per-operator 60/40 trial-level train/held-out split, we learn the precedence graph (22 Hasse edges, 75 order ideals, 401,307 station mappings) and compare five models (M1, M2, M2v, M3, M4) on 1,000 six-operator crews from 25 eligible operators. Across 10 cross-fit splits (3,000 crews), the composite posture-dose policy M4(ε = 0.10) lowers peak exposure by 0.189 RULA points (95% pigeonhole CI [−0.322, −0.075]), high-risk dose by 4.22 s per job, and time at RULA ≥ 5 by 6.43 percentage points, at an estimated 7.1% throughput loss. Workload smoothing shows no detectable posture benefit (M2: +0.026; M2v: +0.001). Naive rotation reduced throughput by 31.2%, similar to a fixed mismatched assignment, without a detectable exposure benefit. Exact DP solves M1–M3 in 62 ms per crew. Camera and operator group are confounded, and the posture scores are not validated against experts.

<!--block:B0011-->
[P008] Keywords

<!--block:B0012-->
[P009] Assembly line balancing, operator assignment, 3D skeletal tracking, exact dynamic programming, and discrete-event simulation.

<!--block:B0013-->
[P010] 1. Introduction

<!--block:B0014-->
[P011] Manual assembly remains central to discrete manufacturing across automotive, aerospace, and electronics sectors. Despite increasing automation, complex mechanical assemblies continue to rely on human operators for their dexterity, tactile feedback, and flexibility. However, repetitive non-neutral postures, extreme joint angles, and sustained awkward reaches are primary drivers of work-related musculoskeletal disorders (WMSDs), leading to worker injury, absenteeism, and significant compensation costs.

<!--block:B0015-->
[P012] In classical Assembly Line Balancing (ALB), tasks are partitioned across sequential workstations to minimize cycle time Cmax under technological precedence constraints (Scholl 1999, Boysen et al. 2007, Battaïa and Dolgui 2013). Standard models treat task times as static constants and assume identical worker biomechanics. In industrial engineering practice, when physical fatigue is addressed, plant engineers commonly resort to workload smoothing (M2), minimizing the sum of squared workstation durations Σ Ts2. The working premise is that equalizing operational task durations across stations distributes physical fatigue evenly across workers.

<!--block:B0016-->
[P013] Empirical motion analysis suggests that this premise may fail. Postural exposure does not correlate positively with operation duration. In an exploratory linear mixed-effects regression of log-duration (duration_s, in seconds) on within-operation-centered RULA scores with operation fixed effects and operator random intercepts (log(durations) ~ RULAcentered + Operation + (1 | Operator), N = 2,243 task instances across 25 eligible operators from the HA4M benchmark; Cicirelli et al. 2022), we observe a statistically significant negative observational association (β = −0.0577, SE = 0.0126, z = −4.58, p = 4.66 × 10−6, 95% CI [−0.0825, −0.0330]; operator random-intercept ICC = 0.437). Controlling for operation identity (including long tasks such as Operation 9), each 1-unit increase in within-operation RULA is associated with a −5.61% change in task duration. Although strictly associative rather than causal evidence of fatigue, this inverse coupling suggests that rapid operations may coincide with more demanding postures; leveling station times could therefore group fast, kinematically intense tasks together (a mechanism we did not test).

<!--block:B0017-->
[P014] 1.1 Objectives

<!--block:B0018-->
[P015] This research establishes a data-grounded optimization and digital twin methodology to resolve the trade-off between line throughput and worker ergonomics. The specific objectives are:

<!--block:B0019-->
[P016] 1. Construct per-operator, per-task duration and Rapid Upper Limb Assessment (RULA) exposure matrices directly from 3D skeletal motion capture, avoiding static lookup tables.

<!--block:B0020-->
[P017] 2. Formulate an exact combinatorial optimization model over the distributive lattice of precedence order ideals J(P), solving joint task-to-station partitioning and operator assignment to global optimality without heuristic approximations (exact for M1–M4; M2v is near-exact by construction, see Section 3.2).

<!--block:B0021-->
[P018] 3. Introduce a composite posture-dose objective (M4) that penalizes both peak workstation posture intensity and cumulative line-wide exposure dose.

<!--block:B0022-->
[P019] 4. Validate line throughput and buffer dynamics via trace-driven discrete-event digital twin simulation with finite intermediate buffers (B = 2) and Common Random Numbers (CRN).

<!--block:B0023-->
[P020] 5. Implement Owen's (2007) pigeonhole bootstrap, extended to six-member crews (R = 2,000 replicates), to provide confidence intervals that account for operator-sharing covariance across synthetic crews (validated by simulation).

<!--block:B0024-->
[P021] 6. Quantify the systemic impacts of dynamic operator rotation to test whether job rotation mitigates physical strain or degrades manufacturing flow.

<!--block:B0025-->
[P022] 2. Literature Review

<!--block:B0026-->
[P023] Assembly line balancing research has expanded from deterministic single-model formulations to stochastic, worker-heterogeneous, and human-centric multi-objective problems. The fundamental Simple Assembly Line Balancing Problem (SALBP) was classified by Boysen et al. (2007) and surveyed extensively by Becker and Scholl (2006) and Battaïa and Dolgui (2013). Miralles et al. (2008) introduced the Assembly Line Worker Assignment and Balancing Problem (ALWABP), capturing heterogeneous worker execution speeds in sheltered work centers, but without incorporating physical ergonomic measurements.

<!--block:B0027-->
[P024] Ergonomic considerations were incorporated into line balancing by Otto and Scholl (2011), who enforced limits on predetermined energy expenditure scores, and by Battini et al. (2016), who introduced a multi-objective model incorporating energy expenditure and rest allowances based on the Ergonomic Assessment Worksheet (EAWS). Otto and Battaïa (2017) surveyed ergonomic line balancing and job rotation, while Mossa et al. (2016) and Asensio-Cuesta et al. (2012) developed rotation scheduling models to equalize accumulated ergonomic risk. Recent work has advanced exact ergonomic formulations further: Abdous et al. (2023) developed an exact integer linear programming and dichotomic-search method embedding a quantitative muscular fatigue-and-recovery model into SALBP, Alfaro-Pozo and Bautista-Valhondo (2024) quantified the economic and productive efficiency trade-offs of imposing ergonomic risk ceilings, and Abdous et al. (2025) combined scenario-based optimization with simulation for human-centered line balancing under variable task times. Nevertheless, these models treat task ergonomic penalties as worker-invariant lookup constants, overlooking that two operators performing the identical assembly task exhibit distinct joint kinematics and spinal curvature.

<!--block:B0028-->
[P025] Concurrently, optical and depth sensors have enabled continuous, markerless postural tracking on assembly lines. Rapid Upper Limb Assessment (RULA; McAtamney and Corlett 1993) and Rapid Entire Body Assessment (REBA; Hignett and McAtamney 2000) are foundational observational posture scales; subsequent depth-camera automation studies computerized observational methods such as OWAS (Diego-Mas and Alcaide-Marzal 2014) and real-time RULA (Manghisi et al. 2017), and Plantard et al. (2015) evaluated Kinect pose estimation fidelity for workplace ergonomics. Cicirelli et al. (2022) published the HA4M benchmark dataset, recording synchronized multi-modal RGB-D video and 3D skeletal trajectories across 41 subjects performing multi-stage mechanical assembly. A recent systematic review by Scataglini et al. (2025) concluded that markerless 3D camera-based motion capture offers substantial accuracy and reliability for industrial ergonomic risk analysis. Yet published vision-ergonomics studies remain descriptive and have not embedded empirical per-operator kinematic distributions directly into exact combinatorial line balancing.

<!--block:B0029-->
[P026] Finally, discrete-event simulation remains essential for evaluating stochastic buffer blocking, starvation, and queueing behavior in serial lines (Scholl 1999), which static analytical models ignore. Moreover, when synthetic multi-operator crews are drawn from a finite worker pool, shared operators induce multi-way cluster correlation (Cameron et al. 2011). Naive bootstrap resampling (Efron 1979) severely understates standard errors under such cross-classified dependence, a flaw resolved by Owen's (2007) pigeonhole bootstrap, which resamples the underlying units. Collectively, existing literature lacks an integrated pipeline, evaluated on held-out trials, uniting markerless 3D operator kinematics, exact global lattice balancing, stochastic digital twin validation, and cluster-robust inference.

<!--block:B0030-->
[P027] 3. Methods

<!--block:B0031-->
[P028] Figure 1 illustrates the end-to-end architecture of the proposed methodology, encompassing markerless joint capture, lattice optimization, discrete-event digital twin simulation, and clustered statistical inference.

<!--block:B0032-->
[P030] Figure 1. System framework: (1) 3D skeletal tracking and posture-only RULA scoring from the HA4M benchmark; (2) Precedence poset and exact lattice DP optimization over distributive lattice J(P); (3) Stochastic discrete-event digital twin simulation with finite intermediate buffers (B = 2); (4) Clustered statistical inference via Owen's (2007) pigeonhole bootstrap, extended to six-member crews (R = 2,000 replicates).

<!--block:B0033-->
[P031] 3.1 Mathematical Formulations on Distributive Lattices

<!--block:B0034-->
[P032] Let P = (V, ≺) represent a finite partially ordered set (poset) of N = 17 assembly operations governed by precedence relations inferred from the observed task order in the training partition (observed-order precedence, not a technological specification): a directed precedence edge u ≺ v is included whenever operation u precedes v across 100% of training trials (yielding 22 Hasse edges; robustness is additionally tested at 99% and 97% agreement thresholds, yielding 27 and 21 order ideals, respectively). A subset I ⊆ V is an order ideal (down-closed set) if v ∈ I and u ≺ v implies u ∈ I. By Birkhoff's Representation Theorem, all order ideals form a finite distributive lattice J(P) ordered by inclusion, with |J(P)| = 75 for the primary DAG.

<!--block:B0035-->
[P033] A valid line balance across m = 6 sequential workstations corresponds to a maximal chain ∅ = I0 ⊂ I1 ⊂ … ⊂ I6 = V, where station k performs task subset Sk = Ik \ Ik−1. The total number of valid surjective task-to-station partitions is exactly 401,307; combined with 6! = 720 operator permutations per crew C, the full configuration space contains 288,941,040 states. Let t[w, π(k)] and E[w, π(k)] denote the training duration and mean RULA exposure for task w performed by operator π(k) at station k, and hae[w, π(k)] denote the fraction of task execution at RULA ≥ 5. Station duration, exposure, and high-risk dose are defined as:

<!--block:B0036-->
[P034] Tk = Σw ∈ Sₖ t[w, π(k)],   Ek = (Σw ∈ Sₖ t[w, π(k)] E[w, π(k)]) / Tk,   dosek = Σw ∈ Sₖ t[w, π(k)] · hae[w, π(k)]	(1)

<!--block:B0037-->
[P035] We formulate five balancing models over (π, S):

<!--block:B0038-->
[P036] M1 (Min Cycle Time):  minπ, S maxk Tk   (tie-break: min Σk=1m Tk2)	(2)

<!--block:B0039-->
[P037] M2 (Workload Smoothing):  minπ, S Σk=1m Tk2   |   M2v (Variance):  minπ, S Σk=1m (Tk − Tmean)2	(3)

<!--block:B0040-->
[P038] M3(ε) (Peak Ergonomic Min):  minπ, S maxk Ek   s.t.  Tk ≤ (1 + ε) Cmax*(M1)	(4)

<!--block:B0041-->
[P039] M4(ε) (Composite Posture-Dose):  minπ, S Σk=1m [(Ek / 5)8 + dosek / 5]   s.t.  Tk ≤ (1 + ε) Cmax*(M1)	(5)

<!--block:B0042-->
[P040] In Equation (5), the scaling constant 5 anchors the objective to the RULA Action Level 3 threshold (RULA ≥ 5, where ergonomic intervention is recommended). The high-order power term (Ek / 5)8 acts as a smooth, additive soft-max barrier that sharply penalizes any station crossing RULA 5 while remaining separable across stations for exact DP, and dosek / 5 adds a commensurate linear penalty on cumulative high-posture seconds per job. Sensitivity to the barrier exponent is reported in Section 5.4.

<!--block:B0043-->
[P041] 3.2 Exact Distributive Dynamic Programming

<!--block:B0044-->
[P042] M1–M4 are solved by dynamic programming over J(P). The state after k stations is (I, U): I ∈ J(P) is the set of completed operations (an order ideal) and U ⊆ C the set of operators already used (|U| = k); V(0, ∅, ∅) = 0 and the answer is V(6, V, C). Read backwards, station k is staffed by some operator w ∈ U (U contains the operators used so far, not the remaining ones) and performs I∖I′ for an ideal I′ ⊊ I (so the station is non-empty); the predecessor state after k−1 stations is (I′, U∖{w}). Station time T, exposure E and dose d are computed from I∖I′ and w. Equivalently, in forward order, a transition from (I′, U′) adds an unused operator w ∉ U′ and a non-empty set of operations, giving the state (I, U′ ∪ {w}); the initial state is (∅, ∅) and the terminal state is (V, C), i.e., all operations done and all six operators used. For min-max formulations (M1, M3) the recurrence is:

<!--block:B0045-->
[P043] V(k, I, U) = min over I′ ⊊ I, w ∈ U of max{ V(k−1, I′, U∖{w}), cost(I∖I′, w) }; admissible only if T(I∖I′, w) ≤ (1+ε)C*max(M1) (M3 and M4)	(6)

<!--block:B0046-->
[P044] For additive objectives (M2: T²; M4: (E/5)⁸ + d/5) the max operator is replaced by summation. M1 has no cap: its optimum C*max is found by binary search over the finite set of candidate station times, and M3’s minimum peak exposure is found the same way. Ties are broken lexicographically (M1: ΣT², then a fixed order; M3: Cmax, then ΣT², then a fixed order). For variance smoothing (M2v), Σ(Tk − Tmean)² = ΣTk² − (1/m)(ΣTk)² is not additive over stations because total duration varies with the assignment; however, for a fixed target level τ the objective Σ(Tk − τ)² is additive and is solved exactly by the same recursion, and the minimum over τ equals the minimum variance. We scan τ on a 0.05 s grid and polish with τ ← mean(T); by construction the result is within 1.5·0.05² ≈ 0.004 s² of the optimum, and it matched exhaustive enumeration on all eight crews checked. Because |I′| < |I|, the state space is acyclic, with at most O(m·|J(P)|²·|C|·2^|C|) transitions. In the 30-crew DP-vs-GA benchmark (Table 3), the combined M1, M2, M3(0.10), and M3(∞) solve finishes in 62.1 ms (median) per crew. In a reproducible 35-crew timing log on our evaluation workstation (8-core Intel/Windows, Numba 0.61.2), M1–M3(∞) required 315.7 ms (median; IQR 220.3–420.5 ms), M4(0.10) including its M1 cap solve required 457.0 ms (229.5 ms for the M4 call including table assembly; 8.1 ms inside a single compiled Numba DP kernel pass), and the τ-grid search for M2v required 5.99 s (median). Correctness was verified against exhaustive enumeration of all 401,307 × 720 allocations for M1, M2 and M3(0.10) (3 crews), M4(0.05) and M4(0.10) (3 crews) and M2v (8 crews), and against brute force on 1,000 random toy instances (8 operations, 3 stations, 3 workers) for M1, M2, M3 and M3(∞).

<!--block:B0047-->
[P045] 3.3 Digital Twin Simulation and Clustered Statistical Inference

<!--block:B0048-->
[P046] Line performance is evaluated using a 6-station tandem line model with finite intermediate buffers (B = 2) implemented as an event-equivalent recursion that reproduces SimPy exactly (maximum difference 0.0 on the verification runs). Peak exposure and high-posture dose are computed analytically from the held-out instances (they do not depend on queueing), whereas throughput, work-in-process and flow time are simulated. Common Random Numbers (CRN) are shared across policies, so that policies are compared on identical simulated demand streams. Each crew is simulated for 5 replications of 2,000 completed jobs following a 200-job warm-up in the cross-fit (10 replications in the earlier single-split design with 1,000 crews).

<!--block:B0049-->
[P047] Because crews share operators drawn from a finite pool of 25 eligible workers, crew-level outcomes exhibit multi-way cluster dependence. Extending Owen’s (2007) pigeonhole scheme (designed for two-way crossed data) to six-member crews, we resample the 25 operators with replacement across R = 2,000 bootstrap replicates and assign each crew c the product weight (validated by simulation, below):

<!--block:B0050-->
[P048] Wc* = Πk=16 Σi=125 I(Oi* = ock)	(7)

<!--block:B0051-->
[P049] Coverage was validated on synthetic data with known truth: 25 operators with effects aₒ ~ N(0, 0.30²); 1,000 crews of six distinct operators; crew effect Δc = μ + Σ aₒ + εc with εc ~ N(0, 0.50²) and μ = −1 as the target. For each of 1,000 synthetic datasets we computed 95% percentile intervals from 2,000 pigeonhole replicates and from a naive crew bootstrap (Efron 1979); coverage is the share of datasets whose interval contains μ: 94.4% for the pigeonhole (with 0.024% degenerate replicates) versus 10.7% for the naive bootstrap. A second validation calibrated to the observed per-crew effects (operator SD 0.058, residual SD 0.294) with pairwise operator-interaction terms gave pigeonhole coverage of 99.0–99.2% (96.4% with the operator SD doubled), i.e., conservative in these settings; coverage for other dependence structures was not tested.

<!--block:B0052-->
[P050] 4. Data Collection

<!--block:B0053-->
[P051] Kinematic trajectories were obtained from the HA4M industrial benchmark (Cicirelli et al. 2022). The dataset records 217 physical assembly trials performed by 41 human operators assembling an industrial gear-train apparatus comprising 17 distinct assembly operations (tasks 1 through 12, including multi-part column assemblies 2a–2c, fastener insertions 3a–3c, and terminal fixations 11a–11b). Synchronized Azure Kinect depth sensors captured 642,268 frames of 3D joint coordinates at 30 frames per second. Table 1 provides the empirical operational characteristics.

<!--block:B0054-->
[P052] Table 1. The 17 assembly operations (original scoring). Duration and mean RULA are instance means ± SD in the training and held-out partitions; the last column is the instance-averaged share of time at RULA ≥ 5.

<!--block:B0055-->
[P054] Joint trajectories were filtered for missing frames and tracking occlusions; intervals without sensor tracking were retained as missing indicators rather than substituted with neutral postures. Joint confidence was filtered at c ≥ 0.67. Exactly 25 operators met the pre-specified eligibility criterion (≥ 50% scorable bilateral frames across all 17 operations in both partitions). Camera pitch depression was calibrated from pre-operation standing baselines (α = 9.65° for sensor '000099302712' and 24.35° for '000124702712', anchor θ0 = −0.17°), corroborated by an independent lower-limb anatomical verticality check (+10.65°). The a-priori check that the two cameras agree within 6° at the documented 17° pitch failed (14.7° apart); the camera-specific calibration therefore assumes comparable standing posture in the two operator groups and is a documented, conditional choice (see Limitation 2). Data were split deterministically per operator at trial level (60% train: 144 trials; 40% held-out: 73 trials): each of the 25 eligible operators contributes trials to both partitions. No held-out trial enters the optimization matrices or the precedence graph, and all simulation durations and posture evaluations are sampled exclusively from held-out trials; however, because operators are shared across partitions, the experiment evaluates new trials of known operators, not unseen operators.

<!--block:B0056-->
[P055] 5. Results and Discussion

<!--block:B0057-->
[P056] 5.1 Numerical Results

<!--block:B0058-->
[P057] Table 2 presents out-of-sample performance across 10 repeated trial-level cross-fit splits (3,000 distinct 6-operator crews) evaluated with analytic held-out posture metrics and a discrete-event digital twin for throughput, under Common Random Numbers.

<!--block:B0059-->
[P058] Table 2. M1–M4 on held-out data (10 trial-level splits, 3,000 crews, common random numbers). Entries are differences from M1 with 95% operator-level pigeonhole CIs; time at RULA ≥ 5 is the pooled share over stations; M4(0.00) is the zero-slack case. M4 and the cross-fit were designed after the single-split results (post-hoc). Helped/harmed: share of crews whose peak exposure falls/rises.

<!--block:B0060-->
[P060] The numerical results indicate that classical workload smoothing (M2 and M2v) provides no detectable postural protection. Sum-of-squares leveling (M2) slightly increases peak posture (ΔEmax = +0.026), while exact duration-variance minimization (M2v) leaves peak exposure unchanged (ΔEmax = +0.001, evaluated on the seed-0 single-split 1,000 crews). M2 changes throughput by −5.6% (95% CI [−12.5, +2.1]); throughput was not simulated for M2v.

<!--block:B0061-->
[P061] In contrast, proposed model M4(ε = 0.10) lowers peak posture exposure by 0.189 RULA points (ΔEmax = −0.189; 95% CI: [−0.322, −0.075]), reduces high-risk exposure dose by 4.22 s per completed job (95% CI of the change: [−6.39, −2.19] s), and decreases line-wide High Action Level Exposure (time at RULA ≥ 5) by 6.43 percentage points—more than double the dose reduction of M3. Out-of-sample, M4(0.10) protects 65% of crews while slightly degrading peak posture in 22%; this 22% harmed rate is consistent with finite-sample selection optimism: in the single-split design, the training-set reduction under M3(0.10) (−0.404 RULA points) attenuated to −0.207 on held-out trials (51% retention), plausibly because of per-operator estimation noise. From a managerial perspective, plants prioritizing zero statistically detectable throughput loss should deploy M4(0.05) (throughput −4.0%, 95% CI [−9.4%, +1.1%], which still allows a loss of about 9%; high posture −4.44 pp), whereas facilities willing to trade 7.1% throughput for maximum worker protection should select M4(0.10).

<!--block:B0062-->
[P062] 5.2 Graphical Results

<!--block:B0063-->
[P063] Figure 2 presents the empirical operation kinematics, showing mean processing time and RULA action-level fractions across all 17 assembly operations. Operation 9 represents the structural assembly bottleneck (mean duration 23.2 s, binding in 22% of single-operation lower bounds).

<!--block:B0064-->
[P065] Figure 2. Task duration and RULA exposure distribution across the 17 assembly operations (training partition, original scoring).

<!--block:B0065-->
[P066] Figure 3 illustrates the trade-off between simulated line throughput change and time at high posture (RULA ≥ 5) relative to M1 across 10 cross-fit splits (3,000 crews); the dashed line joins point estimates and the confidence intervals overlap heavily, so it is not a statistically established frontier. M4(0.00) is the zero-slack case of the same objective (Table 2). Proposed policy M4(ε = 0.10) achieves the strongest exposure reduction, trading throughput approximately one-for-one with high-posture time reduction.

<!--block:B0066-->
[P068] Figure 3. Exposure–throughput trade-off relative to M1 (cross-fit across 10 splits, 3,000 crews; error bars represent 95% Owen pigeonhole CIs; the dashed line joins point estimates).

<!--block:B0067-->
[P069] Figure 4 illustrates why clustered inference matters, comparing Owen's (2007) pigeonhole bootstrap against naive resampling. The naive bootstrap severely understates standard errors, underestimating confidence width by a factor of 9.8.

<!--block:B0068-->
[P071] Figure 4. Owen pigeonhole bootstrap distribution versus naive crew bootstrap (B = 2,000, seed-0 primary simulated contrast). Panel (b) bars show empirical primary bootstrap diagnostics (median 45.0 positively weighted crews; median Kish Effective Sample Size 23.5), while the inset summarizes the Monte Carlo validation simulation (94.4% pigeonhole coverage vs. 10.7% naive, 0.024% degenerate rate; MC median ESS 23.9).

<!--block:B0069-->
[P072] Figure 5 shows the sensitivity forest plot of peak posture change ΔEmax across all 24 experimental configurations spanning six diagnostic groups: single split, cross-fit, alternative splits and DAG agreement thresholds, baselines and ablations, camera controls, and scoring variants. The interval excludes zero for the single split, the cross-fit, 7 of 8 alternative splits and DAG thresholds, empirical-Bayes shrinkage, camera neutralization and 5 of 6 scoring variants; it includes zero for the baselines, ablations and placebo, the two within-camera groups, and mean-of-sides scoring.

<!--block:B0070-->
[P074] Figure 5. Peak posture reduction ΔEmax across 24 experimental configurations and sensitivity diagnostics spanning six groups (dark/teal: 95% CI excludes zero). Row 1 reports the Stage 8 split-comparison analytic bootstrap for seed 0 (B = 1,000 replicates, [−0.435, −0.043]), within 0.003 Monte Carlo sampling variation of the B = 2,000 primary simulated CI in Figure 4 ([−0.434, −0.041]) and Table 5 ([−0.432, −0.039]).

<!--block:B0071-->
[P075] 5.3 Proposed Improvements

<!--block:B0072-->
[P076] Algorithmic Benchmark (Exact DP vs. Memetic Genetic Algorithms): To assess the computational necessity of exact lattice dynamic programming, we benchmarked the DP solver against a memetic Genetic Algorithm operating on the identical feasible search space (order-ideal task partitions paired with 6-operator permutations, using feasibility-first selection, balanced-cut seeding, precedence-safe mutation and hill-climbing local search) on the M3(0.10) problem across 30 randomly sampled crews (the first 30 of a seeded sample) at two budgets: standard (population 80 × 60 generations) and scaled (population 160 × 120 generations), as summarized in Table 3.

<!--block:B0073-->
[P077] Table 3. Exact DP versus a memetic GA on the same search space and the M3(0.10) problem (30 crews, training matrices).

<!--block:B0074-->
[P079] As shown in Table 3, Genetic Algorithms fail to discover the global optimum in 40% to 60% of runs and produce infeasible balances in up to 17% of attempts (never outperforming exact DP). Exact DP guarantees 100% global optimality while executing 16 to 59 times faster.

<!--block:B0075-->
[P080] Operator rotation: In manufacturing practice, managers frequently introduce periodic operator rotation to alleviate ergonomic strain. We evaluated dynamic rotation in the SimPy digital twin across 300 crews (10 CRN replications, 4 rotation periods of 500 jobs each; 2,000 jobs spanning 12.1–20.6 simulated hours), comparing static M3(0.10) assignment against naive cyclic rotation, a fixed mismatched-assignment control, and capped ergonomic rotation schedules restricting period-to-period worker permutations to those within +10%, +25%, or +50% of Cmax*(M1) (Table 4).

<!--block:B0076-->
[P081] Table 4. Operator rotation versus static M3(0.10) (300 crews, 4 periods × 500 jobs, common random numbers; operator-level pigeonhole 95% CIs).

<!--block:B0077-->
[P083] Table 4 indicates that the throughput loss under naive round-robin rotation (−31.2%) is nearly identical to that of a fixed mismatched assignment without rotation (−34.4%), which points to operator–station cycle-time mismatch, not rotation itself, as the main cause; the underlying mechanism (e.g., blocking and starvation) was not measured separately. Peak exposure and high-posture time did not change detectably under naive rotation (ΔE = +0.17, CI [−0.17, +0.67]; +4.5 pp, CI [−3.4, +12.8]). Under throughput-capped rotation, feasible freedom collapses sharply: at a +10% cap a median of only 2.0 of 720 permutations are feasible and 27.7% of crews admit only the static identity permutation. Even at a +50% cap (median 40 feasible permutations), peak exposure changes by only −0.08 points (CI [−0.30, +0.04]). In these simulations, operator-specific balancing (M3/M4) achieved exposure reductions that rotation did not; the results concern the tested rotation strategies on a simulated line and do not show that rotation is ineffective in general.

<!--block:B0078-->
[P084] 5.4 Validation and Limitations

<!--block:B0079-->
[P085] Validation: Robustness was established across multiple verification checks. First, all 217 trials were re-scored from raw joint coordinates across six scoring variants (Table 5). Across all six variants, M3(0.10) produced negative peak-posture point estimates (ΔEmax ∈ [−0.305, −0.139]), with five of six 95% CIs excluding zero (only bilateral averaging spanned zero, [−0.365, +0.048]), while M4(0.10) consistently reduced high-posture time by 17.1% to 22.6% relative to M1. A scale-free normalization of M4 changed the results by less than 0.02 RULA points (−17.3% vs. −17.1% relative reduction in high-posture time on original scoring). Varying the barrier exponent from 2 to 32 changed that relative reduction only between −16.8% and −17.7%, but the peak-exposure effect depended on the exponent: −0.165 and −0.181 (CIs including zero) for exponents 2 and 4, and −0.207 to −0.221 (CIs excluding zero) for exponents 8 to 32. Additionally, unit tests cover the RULA tables and joint-angle geometry; the DP matched brute force on 1,000 random toy instances (M1, M2, M3, M3(∞)) and exhaustive full-scale enumeration for M1, M2, M3(0.10), M4(0.05/0.10) and M2v on the crews checked (Section 3.2); and Monte Carlo simulation gave 94.4% pigeonhole coverage (Section 3.3).

<!--block:B0080-->
[P086] Table 5. Robustness to scoring assumptions (all 217 trials re-scored from raw skeletons; seed-0 split, 1,000 crews). The last column is the relative change in pooled share of time at RULA ≥ 5 under M4(0.10) versus M1.

<!--block:B0081-->
[P088] Limitations: Several methodological limitations must be acknowledged:

<!--block:B0082-->
[P089] 1. Sensor and Scoring Assumptions: Trajectories rely on markerless Azure Kinect tracking without expert observational corroboration or multi-camera optical motion capture. A 100-frame double-blind validation sample has been curated but awaits human panel scoring. The fixed muscle-use +1 term and other fixed unobservable terms inflate absolute exposure levels (e.g., the share of time at RULA ≥ 5 under M1 is 41% with the muscle-use term and 8% without it, Table 5), so absolute percentages (including Table 1) should not be interpreted, only differences between models; RULA is an ordinal score, and its mean is a time-averaged intensity, not a dose.

<!--block:B0083-->
[P090] 2. Laboratory Confounding: Each operator was recorded with one of two camera setups (HA4M was recorded in two laboratories; we did not verify the camera-to-laboratory mapping), so camera, laboratory and operator group are confounded. Removing camera-level mean posture offsets prior to optimization (camera-neutralized exposure, Figure 5) preserves statistically significant reductions (−0.169, CI [−0.375, −0.019]); however, within the smaller 9-operator cohort ('000099302712', only 84 possible 6-operator crews), small-sample uncertainty is wide and the point estimate spans zero (+0.089, CI [−0.171, +0.743]), motivating multi-camera factory validation.

<!--block:B0084-->
[P091] 3. Synthetic Assembly Line: Individual assembly trials were recombined computationally into a 6-station line; actual inter-operator pacing and social facilitation effects require physical factory pilot validation.

<!--block:B0085-->
[P092] 4. Exploratory Formulations: The composite M4 formulation and cross-fitting protocol were developed post-hoc following initial single-split findings and require prospective validation on external manufacturing benchmarks.

<!--block:B0086-->
[P093] 5. Known operators: Operators are shared across the training and held-out partitions, so the evaluation concerns new trials of known operators; generalization to operators absent from training was not tested.

<!--block:B0087-->
[P094] 6. Small samples and eligibility: training cells have a median of three instances and held-out pools one to two per operator and operation, which limits the held-out simulation. Eligibility requires scorable data for all 17 operations in both partitions, which uses the availability (not the values) of held-out data.

<!--block:B0088-->
[P095] 6. Conclusion

<!--block:B0089-->
[P096] This paper presented an exact optimization and digital twin simulation framework for ergonomic assembly line balancing and operator assignment based on empirical 3D skeletal tracking. By formulating line balancing over the finite distributive lattice J(P), exact dynamic programming solves M1–M3 for a crew in 62 ms (median), whereas memetic Genetic Algorithms fail to discover the global optimum in up to 60% of runs. Across 3,000 distinct crews evaluated in trace-driven discrete-event simulation, proposed model M4(ε = 0.10) reduced peak posture exposure by 0.189 RULA points (95% CI: [−0.322, −0.075]), reduced high-risk posture dose by 4.22 s per job, and reduced time at high posture by 6.43 percentage points, while M4(ε = 0.05) delivered substantial posture protection with no statistically detectable throughput loss. Workload smoothing (M2/M2v) showed no detectable benefit (the inverse association between task duration and postural severity is a possible explanation but was not tested causally), and naive operator rotation reduced throughput by 31.2%, similar to a fixed mismatched assignment, without a detectable exposure benefit. These findings indicate that embedding empirical worker kinematics directly into exact combinatorial line balancing provides a computationally efficient foundation for human-centric manufacturing systems.

<!--block:B0090-->
[P097] Acknowledgements

<!--block:B0091-->
[P098] The authors express sincere gratitude to the creators of the HA4M industrial benchmark dataset and the developers of the open-source SimPy discrete-event simulation framework.

<!--block:B0092-->
[P099] AI-use statement

<!--block:B0093-->
[P100] Anthropic’s Claude Code, a large-language-model coding assistant, was used during this project to write and run analysis code, verify results, and draft and edit text. All reported numbers were regenerated from the data by scripts and reproduced in a clean-room re-run. The authors are responsible for the content.

<!--block:B0094-->
[P101] Data and code availability

<!--block:B0095-->
[P102] The data are the public HA4M benchmark (Cicirelli et al. 2022). Code and result files will be made available upon acceptance.

<!--block:B0096-->
[P103] References

<!--block:B0097-->
[P104] Abdous, M.-A., Delorme, X., Battini, D. and Sgarbossa, F., Scenario-based optimization and simulation framework for human-centered Assembly Line Balancing, International Journal of Production Economics, vol. 282, article 109513, 2025.

<!--block:B0098-->
[P105] Abdous, M.-A., Delorme, X., Battini, D., Sgarbossa, F. and Berger-Douce, S., Assembly line balancing problem with ergonomics: a new fatigue and recovery model, International Journal of Production Research, vol. 61, no. 3, pp. 693–706, 2023.

<!--block:B0099-->
[P106] Alfaro-Pozo, R. and Bautista-Valhondo, J., Impact of limiting the ergonomic risk on the economic and productive efficiency of an assembly line, International Journal of Production Research, vol. 62, no. 1–2, pp. 122–140, 2024.

<!--block:B0100-->
[P107] Asensio-Cuesta, S., Diego-Mas, J. A., Cremades-Oliver, L. V. and González-Cruz, M. C., A method to design job rotation schedules to prevent work-related musculoskeletal disorders in repetitive work, International Journal of Production Research, vol. 50, no. 24, pp. 7467–7478, 2012.

<!--block:B0101-->
[P108] Battaïa, O. and Dolgui, A., A taxonomy of line balancing problems and their solution approaches, International Journal of Production Economics, vol. 142, no. 2, pp. 259–277, 2013.

<!--block:B0102-->
[P109] Battini, D., Delorme, X., Dolgui, A., Persona, A. and Sgarbossa, F., Ergonomics in assembly line balancing based on energy expenditure: A multi-objective model, International Journal of Production Research, vol. 54, no. 3, pp. 824–845, 2016.

<!--block:B0103-->
[P110] Becker, C. and Scholl, A., A survey on problems and methods in generalized assembly line balancing, European Journal of Operational Research, vol. 168, no. 3, pp. 694–715, 2006.

<!--block:B0104-->
[P111] Boysen, N., Fliedner, M. and Scholl, A., A classification of assembly line balancing problems, European Journal of Operational Research, vol. 183, no. 2, pp. 674–693, 2007.

<!--block:B0105-->
[P112] Cameron, A. C., Gelbach, J. B. and Miller, D. L., Robust inference with multiway clustering, Journal of Business & Economic Statistics, vol. 29, no. 2, pp. 238–249, 2011.

<!--block:B0106-->
[P113] Cicirelli, G., Marani, R., Romeo, L., Domínguez, M. G., Heras, J., Perri, A. G. and D'Orazio, T., The HA4M dataset: Multi-modal monitoring of an assembly task for human action recognition in manufacturing, Scientific Data, vol. 9, no. 1, p. 745, 2022.

<!--block:B0107-->
[P114] Diego-Mas, J. A. and Alcaide-Marzal, J., Using Kinect sensor in observational methods for assessing postures at work, Applied Ergonomics, vol. 45, no. 4, pp. 976–985, 2014.

<!--block:B0108-->
[P115] Efron, B., Bootstrap methods: Another look at the jackknife, The Annals of Statistics, vol. 7, no. 1, pp. 1–26, 1979.

<!--block:B0109-->
[P116] Hignett, S. and McAtamney, L., Rapid entire body assessment (REBA), Applied Ergonomics, vol. 31, no. 2, pp. 201–205, 2000.

<!--block:B0110-->
[P117] Manghisi, V. M., Uva, A. E., Fiorentino, M., Bevilacqua, V., Trotta, G. F. and Monno, G., Real time RULA assessment using Kinect v2 sensor, Applied Ergonomics, vol. 65, pp. 481–491, 2017.

<!--block:B0111-->
[P118] McAtamney, L. and Corlett, E. N., RULA: A survey method for the investigation of work-related upper limb disorders, Applied Ergonomics, vol. 24, no. 2, pp. 91–99, 1993.

<!--block:B0112-->
[P119] Miralles, C., García-Sabater, J. P., Andrés, C. and Cardós, M., Branch and bound procedures for solving the assembly line worker assignment and balancing problem: Application to sheltered work centres for disabled, Discrete Applied Mathematics, vol. 156, no. 3, pp. 352–367, 2008.

<!--block:B0113-->
[P120] Mossa, G., Boenzi, F., Digiesi, S., Mummolo, G. and Romano, V. A., Productivity and ergonomic risk in human based production systems: A job-rotation scheduling model, International Journal of Production Economics, vol. 171, pp. 471–477, 2016.

<!--block:B0114-->
[P121] Otto, A. and Battaïa, O., Reducing physical ergonomic risks at assembly lines by line balancing and job rotation: A survey, Computers & Industrial Engineering, vol. 111, pp. 467–480, 2017.

<!--block:B0115-->
[P122] Otto, A. and Scholl, A., Incorporating ergonomic risks into assembly line balancing, European Journal of Operational Research, vol. 212, no. 2, pp. 277–286, 2011.

<!--block:B0116-->
[P123] Owen, A. B., The pigeonhole bootstrap, The Annals of Applied Statistics, vol. 1, no. 2, pp. 386–411, 2007.

<!--block:B0117-->
[P124] Plantard, P., Auvinet, E., Le Pierres, A.-S. and Multon, F., Pose estimation with a Kinect for ergonomic studies: Evaluation of the accuracy using a virtual mannequin, Sensors, vol. 15, no. 1, pp. 1785–1803, 2015.

<!--block:B0118-->
[P125] Scataglini, S., Fontinovo, E., Khafaga, N., Khan, M. U., Khan, M. F. and Truijen, S., A systematic review of the accuracy, validity, and reliability of markerless versus marker camera-based 3D motion capture for industrial ergonomic risk analysis, Sensors, vol. 25, no. 17, p. 5513, 2025.

<!--block:B0119-->
[P126] Scholl, A., Balancing and Sequencing of Assembly Lines, 2nd Edition, Physica-Verlag, Heidelberg, 1999.

<!--block:B0120-->
[P127] Biographies

<!--block:B0121-->
[P128] Md Sakibur Rahman is a researcher in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. His research interests include combinatorial optimization, dynamic programming over partially ordered sets, 3D computer vision, and human factors in manufacturing engineering.

<!--block:B0122-->
[P129] Ahsanul Haque Hasib is a computer science researcher affiliated with the Department of Computer Science and Engineering, Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. His research interests include machine learning, reinforcement learning, computer systems, energy-efficient computing, simulation-based analysis and system performance optimization, with a particular interest in applying intelligent computational techniques to practical computing challenges.

<!--block:B0123-->
[P130] M M A Hashem is a Professor in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. He earned his Ph.D. in Computer Science and Engineering. His research areas include intelligent systems, soft computing, machine learning, optimization, and human-centric computational modeling. He has authored numerous publications in leading peer-reviewed journals and international conference proceedings and has supervised extensive graduate and undergraduate research.
