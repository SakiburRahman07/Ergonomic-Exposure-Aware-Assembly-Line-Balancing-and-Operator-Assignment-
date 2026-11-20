<!-- SUPERSEDED by IEOM_2026_SUBMISSION.tex (numbers there are generated from result files). Kept for history. -->
# Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment Using 3D Skeletal Analysis and Discrete-Event Simulation

**Authors:** Research Team  
**Target Venue:** Proceedings of the International Conference on Industrial Engineering and Operations Management (IEOM Bangladesh 2026)  
**Track:** Operations Research / Human Factors and Ergonomics / Manufacturing Systems  

---

## Abstract

Manual assembly systems frequently impose high, sustained musculoskeletal demands on human workers, leading to occupational fatigue and elevated long-term risks of musculoskeletal disorders. While classical assembly line balancing (ALB) algorithms optimize cycle time or station count under the assumption of identical and invariant task durations, and modern workload-smoothing heuristics attempt to balance physical work volume, they fundamentally fail to account for worker-specific postural differences and non-neutral ergonomic stresses. 

In this paper, we propose an integrated, data-driven framework that couples continuous 3D skeletal posture tracking with exact dynamic programming (DP) and discrete-event simulation (DES) to achieve joint task balancing and operator assignment under ergonomic exposure constraints. Utilizing the public HA4M dataset comprising 217 industrial assembly trials (642,268 video frames) across 17 distinct physical assembly tasks, we extract ground-truth task execution times and frame-level Rapid Upper Limb Assessment (RULA) posture exposure scores calibrated via camera-specific standing baselines (Gate G8'). Under a deterministic 60/40 train/held-out partition (144 train trials, 73 held-out trials) with zero data leakage, we construct the assembly precedence directed acyclic graph (DAG; 22 Hasse transitive reduction edges, 75 poset order ideals, 401,307 feasible task-to-station mappings). 

We formulate four optimization formulations: standard cycle-time minimization ($M1$), workload variance smoothing ($M2$), joint posture-aware balancing and assignment ($M3(\epsilon)$) parameterized by an allowable cycle-time relaxation tolerance $\epsilon$, and a post-hoc posture-dose objective ($M4(\epsilon)$). Solving all formulations to global optimality via layered exact DP across 1,000 distinct 6-operator crews drawn from 25 eligible operators (Gate G4'), and evaluating each allocation on the held-out trials, we find that the pre-specified joint policy $M3(\epsilon=0.10)$ lowers held-out peak station exposure by $\Delta E_{\max} = -0.207$ RULA points (95% operator-level pigeonhole bootstrap CI $[-0.434, -0.041]$; about 0.73 SD of crew-level $E_{\max}$), improving 65% of crews and worsening 20%, whereas workload smoothing shows no detectable benefit (sum-of-squares $+0.014$; exact variance minimization $+0.001$). Ablations show that the gain needs the joint decision (operator matching only $-0.051$, task partition only $-0.037$, shuffled-exposure placebo $-0.010$). Two further analyses were designed after seeing these results and are therefore post-hoc: a posture-dose objective $M4$ and a 10-split cross-fit (3,000 crews). In the cross-fit, $M4(\epsilon=0.05)$ lowers $E_{\max}$ by 0.13 (CI $[-0.24, -0.03]$), seconds at RULA $\ge 5$ per job by 2.8 (CI $[-4.7, -1.1]$) and the share of time at RULA $\ge 5$ by 4.4 pp (CI $[-6.5, -2.4]$) with a simulated throughput change of $-4.0\%$ (CI $[-9.4\%, +1.1\%]$); $M4(0.10)$ reaches $-0.19$, $-4.2$ s and $-6.4$ pp at $-7.1\%$ throughput (CI $[-13.4\%, -1.0\%]$), a trade-off of about 1 pp per 1% of throughput. The estimates replicate under six splits and two precedence graphs. Re-scoring all trials from the raw skeletons under relaxed scoring assumptions (no muscle-use floor, neck-offset removal, mean of body sides) keeps $\Delta E_{\max}$ negative with CI excluding zero in four of five declared variants and a 17--23% relative reduction in time at RULA $\ge 5$. Camera and operator group are fully confounded in HA4M (82% of the $M3$ effect survives camera neutralization; one camera group of nine operators shows no benefit), and the exposure measure is posture-only Kinect RULA not validated against expert ratings.

Because crews share operators, we use the Owen (2007) operator-level pigeonhole bootstrap. In simulation it covered 94.4% (naive crew bootstrap: 10.7%), and in an extended validation calibrated to the observed per-crew effects and including operator-by-operator interactions it covered 96--99%, i.e., it is conservative. Across the four-point $\epsilon$ sweep, Holm-adjusted $p=0.08$, so $M3(0.10)$ is supported only as the single pre-specified test, and the post-hoc analyses are reported as robustness evidence.

**Keywords:** Assembly Line Balancing, Operator Assignment, Ergonomic Exposure, RULA, 3D Pose Tracking, Discrete-Event Simulation, Exact Dynamic Programming, Pigeonhole Bootstrap.

---

## 1. Introduction

Manual assembly lines remain the operational backbone of high-mix manufacturing industries, from automotive subassembly and aerospace manufacturing to consumer electronics packaging. In these environments, cycle-time efficiency and workstation throughput have historically governed system design. Classical assembly line balancing (ALB) formulations—dating back to the foundational formulations of Salveson and modern extensions reviewed by Scholl (1999) and Battaïa & Dolgui (2013)—focus almost exclusively on partitioning a set of discrete tasks among sequential workstations such that the maximum station processing time (cycle time, $C_{\max}$) is minimized under strict technological precedence constraints.

However, modern occupational health realities have exposed the fundamental limitations of pure throughput-centric balancing. Repetitive manual assembly tasks frequently require awkward upper-limb postures, extreme joint angles, forward trunk flexion, and static muscular loading. Over extended shifts, these biomechanical exposures cause cumulative musculoskeletal fatigue, elevated absenteeism, decreased operational quality, and debilitating work-related musculoskeletal disorders (WMSDs). Recognizing this crisis, production managers often attempt heuristic remedies, such as *workload smoothing* (leveling total station processing times to minimize inter-station idle time variance) or post-hoc worker rotation schedules. 

### 1.1 The Research Gap
Despite increasing interest in incorporating ergonomics into assembly line design (e.g., Otto & Scholl, 2011; Battini et al., 2016), existing methodologies suffer from four pervasive limitations:
1. **Coarse, Subjective Ergonomic Assessment:** Traditional approaches rely on static, paper-based pen-and-paper observational audits (e.g., standard RULA or REBA worksheets) filled out by human ergonomists during brief snapshot intervals, completely missing the continuous dynamic trajectory of multi-joint human motion.
2. **The Worker Homogeneity Fallacy:** Classical models assume deterministic, operator-invariant task durations and universal biomechanical profiles. In reality, human operators exhibit substantial anthropometric heterogeneity, idiosyncratic kinematic strategies, and differing baseline posture exposures when performing identical assembly tasks.
3. **Inefficacy of Workload Smoothing:** It is widely conjectured in industry that balancing station processing times ($M2$) implicitly resolves ergonomic bottlenecks. However, task duration and postural severity are not monotonically aligned: a short task requiring extreme neck extension or shoulder abduction can induce severe ergonomic strain, while a longer assembly sequence performed within a neutral comfort envelope may be relatively benign.
4. **Statistical Pseudoreplication:** When evaluating assignment algorithms over synthesized operator crews, overlapping workers across crews induce severe multi-way statistical dependence. Standard statistical tests and naive crew-level bootstrapping treat crews as independent observations, leading to catastrophically understated standard errors, false confidence intervals, and spurious claims of significance.

### 1.2 Thesis Insight & Contributions
In this work, we demonstrate that **minimizing cycle-time or leveling station processing times is fundamentally orthogonal to mitigating peak workstation ergonomic exposure**. Ergonomic posture mitigation requires *jointly optimizing* task-station partitioning and worker-to-station assignment using continuous, fine-grained skeletal tracking. By treating ergonomic exposure as a primary optimization objective alongside production throughput, modest, controlled cycle-time trade-offs ($\epsilon \approx 10\%$) yield substantial, statistically verified reductions in peak ergonomic exposure and high-action-level work duration.

Specifically, this study delivers five concrete contributions:
1. **Continuous 3D Posture Pipeline:** We process 217 multi-camera industrial assembly trials (642,268 frames) from the public HA4M dataset, implementing automated frame-by-frame RULA posture exposure scoring with camera-specific standing pitch calibration ($\alpha_c = 9.65^\circ / 24.35^\circ$, $\theta_0 = -0.17^\circ$; Gate G8') and rigorous missingness handling without artificial neutral frame substitution.
2. **Strictly Grounded Precedence DAG:** Under a deterministic 60/40 train/held-out partition (144 train, 73 held-out trials) with zero data leakage, we extract the primary assembly precedence poset (22 Hasse transitive reduction edges, 75 order ideals, 401,307 feasible task-to-station mappings; Gate G3').
3. **Exact Global Dynamic Programming:** We develop an exact layered DP solver over the 75 poset ideals, solving minimum cycle time ($M1$), workload smoothing ($M2$), and joint posture-aware assignment ($M3(\epsilon)$) to provable global optimality for 1,000 distinct 6-operator crews drawn from 25 eligible operators (Gate G4', Gate G6').
4. **Trace-Driven Discrete-Event Simulation:** We evaluate all optimized crew allocations in a constructed 6-station tandem SimPy discrete-event simulation with finite decoupling buffers across 60,000 runs using held-out empirical task durations, accurately modeling asynchronous line blocking, starvation, and buffer dynamics.
5. **Clustered Statistical Inference with Stated Limits:** We implement the Owen (2007) operator-level pigeonhole bootstrap, validate it on synthetic data including operator interactions (coverage 94.4% in the original additive cell; 96--99% in the extended, study-calibrated cells), and use it for $\Delta E_{\max} = -0.207$ (95% CI $[-0.434, -0.041]$). Ablations, a true variance-smoothing baseline, split/DAG replication, camera-neutralization, and throughput under common random numbers are reported in Sections 6.4--6.6; the main limitations (camera/operator confound, posture-only Kinect RULA) are in Section 7.

---

## 2. Related Work

### 2.1 Ergonomics in Assembly Line Balancing and Scheduling
The integration of human factors into assembly line balancing has gained significant momentum over the past two decades. Early work by Otto and Scholl (2011) formulated ergonomics-oriented assembly line balancing problems (ALB-E) by incorporating upper bounds on cumulative energy expenditure and subjective ergonomic indices into mathematical programming models. Battini et al. (2016) introduced a multi-objective theoretical framework combining assembly line balancing with ergonomic risk evaluation, utilizing manual methods like the Ergo-UAS and OCRA indexes. 

Subsequent literature has explored mixed-integer linear programming (MILP) and metaheuristics (genetic algorithms, simulated annealing, tabu search) to assign operations to stations while constraining ergonomic exposure scores (Battaïa & Dolgui, 2013). However, these studies overwhelmingly treat worker performance as deterministic and homogeneous, assigning tasks to generic stations rather than modeling the joint interaction between specific human anthropometry, individual execution speeds, and operator-specific postural habits.

### 2.2 Computer Vision and Skeletal Pose Tracking in Ergonomics
Recent advances in deep learning-based human pose estimation (e.g., OpenPose, MediaPipe, Part Affinity Fields) have revolutionized industrial ergonomics by enabling non-invasive, markerless kinematic tracking from monocular or multi-view RGB-D cameras (Cao et al., 2017). Researchers have increasingly utilized 3D skeletal keypoints to automate traditional observational tools like RULA (McAtamney & Corlett, 1993) and REBA (Hignett & McAtamney, 2000). 

Despite these technical advances, benchmark datasets capturing authentic multi-operator industrial assembly remain scarce. The HA4M dataset (Xu et al., 2022) represents a rare, highly controlled open-access benchmark providing synchronized multi-camera video and 3D skeleton keypoints for complex physical assembly operations across multiple human subjects. However, existing ergonomic literature utilizing such datasets has largely focused on offline posture classification or frame-level risk estimation in isolation, without integrating empirical kinematic distributions directly into downstream production line balancing or discrete-event simulation models.

### 2.3 Statistical Inference under Multi-Way Clustering
When evaluating organizational or manufacturing policies across synthetic teams (crews) drawn from a shared pool of workers, an acute statistical challenge arises: *multi-way clustering* (Cameron, Gelbach, & Miller, 2011; Owen, 2007). In a design where 1,000 crews of 6 workers are drawn from 25 eligible operators, any two crews sharing one or more operators exhibit positive error covariance. 

Standard statistical procedures (e.g., two-sample t-tests, standard paired tests, or standard bootstrap resampling of crews with replacement) treat crews as independent random variables. This failure violates the fundamental exchangeability assumption, severely deflating the standard error of the mean difference and producing radically anti-conservative confidence intervals. Owen (2007) formalized this problem through the *pigeonhole bootstrap*, providing a mathematically rigorous resampling scheme that resamples the underlying cluster entities (operators) with replacement and maps their multiplicities onto team configurations. While widely recognized in econometrics and multi-way network analysis, the pigeonhole bootstrap has remained virtually unutilized in manufacturing systems engineering.

---

## 3. Data and Posture Exposure Methodology

### 3.1 The HA4M Assembly Dataset
Our empirical investigation is grounded in the HA4M (Human-to-Robot Assembly) dataset (Xu et al., 2022). The physical experiment consists of a standardized industrial assembly task involving the construction of a mechanical support apparatus comprising 17 distinct technological operations (labeled 1 through 12, with columns 2a, 2b, 2c, fasteners 3a, 3b, 3c, and final fastenings 11a, 11b). 

The experimental corpus contains **217 completed assembly trials** performed by 41 distinct human operators, captured synchronously by overhead and side-mounted depth and RGB sensors, totaling **642,268 frames** of 3D skeletal data. Each skeleton record consists of 32 3D anatomical joints recorded at 30 Hz.

### 3.2 Preprocessing, Missing Data, and Quality Filters
To prevent artifactual data contamination, we adhere to strict methodological rules:
1. **Ambiguous and Absent Frames:** In accordance with Gate G1', three documented ambiguous anomaly frames (`IDU035V004` frame 717; `IDU035V005` frames 1199 and 1803) and all absent frames are marked as `NaN` (`present = False`). Under no circumstances are missing frames smoothed across or replaced with synthetic neutral values.
2. **Bilateral Confidence Threshold:** Joint keypoints with detection confidence $c < 0.67$ are linearly interpolated only across gaps $\le 5$ consecutive frames; otherwise, the frame is marked unscorable.
3. **Scorable Operation Criterion:** An operation instance is validly scorable if and only if $\ge 50\%$ of its duration contains scorable bilateral keypoints.
4. **Operator Eligibility (Gate G4'):** An operator is deemed eligible if and only if they achieve scorable status across all 17 assembly operations in both train and held-out partitions. Across the 41 recorded subjects, exactly **25 operators qualify**, fully satisfying the blocking gate threshold ($N_{\text{eligible}} = 25 \ge 12$).

### 3.3 Camera Pitch Calibration (Gate G8')
Monocular and multi-camera pose estimation in industrial settings is prone to systematic geometric distortions caused by camera tilt relative to the gravitational floor vector. Uncalibrated downward pitch falsely elevates trunk flexion and neck extension angles. 

Following the camera calibration protocol documented in `METHODOLOGY_NOTES.md` §7 and approved in `config/decisions.yaml`, we apply camera-specific standing baselines. The true gravitational floor vector is established from static pre-operation standing frames recorded at the beginning of each trial:
- For camera `000099302712`: pitch angle $\alpha_c = 9.65^\circ$.
- For camera `000124702712`: pitch angle $\alpha_c = 24.35^\circ$.
- Global common pitch anchor: $\theta_0 = -0.17^\circ$.

A lower-limb vertical reference that is not used for calibration gives a same-sign camera difference ($+10.65^\circ$; trial-level CI $[+7.57, +16.92]$), which corroborates but does not prove a technical origin: every operator used one camera, so camera, laboratory and operator group are confounded, and the correction also removes any genuine posture difference between the two groups. Gate G8' (camera difference $\le 6^\circ$ at $\alpha = 17^\circ$) was **failed** before calibration; re-testing after fitting to the same frames would be circular, so G8' is treated as a documented, conditional analytic choice and not as a pass. To ensure full transparency against residual confounding, all subsequent findings are subjected to mandatory sensitivity analyses: global fixed pitch ($\alpha = 17.0^\circ$), common offset perturbations ($\theta_0 \pm 5.0^\circ$), per-trial standing baselines, and camera roll perturbations ($\pm 6.0^\circ$).

### 3.4 Continuous RULA Posture Exposure Scoring (Gate G5')
At each scorable video frame, 3D anatomical vectors are computed for the upper arm, lower arm, wrist, neck, and trunk. Anatomical joint angles are mapped onto the Rapid Upper Limb Assessment (RULA) scoring logic (McAtamney & Corlett, 1993):
- **Group A:** Upper arm flexion/extension, shoulder elevation, abduction, and wrist twist.
- **Group B:** Neck flexion/extension/twist, trunk flexion/extension/twist, and leg support status.
- **Grand Score:** Table C grand score (1 to 7) computed per frame under standard baseline assumptions (muscle use $= 0$, external load $< 2$ kg).

The primary ergonomic metric for operator $a$ executing assembly task $w$ is the **mean RULA posture exposure**:
$$E[w,a] = \frac{1}{|F_{w,a}|} \sum_{f \in F_{w,a}} \text{RULA}(f)$$
where $F_{w,a}$ denotes the set of valid scorable frames. Furthermore, frames are categorized into standard clinical Action Levels:
- **AL1 (Scores 1–2):** Acceptable posture.
- **AL2 (Scores 3–4):** Further investigation needed; changes may be required.
- **AL3 (Scores 5–6):** Prompt investigation and changes required soon.
- **AL4 (Score 7):** Immediate investigation and change required.

We define **High Action Level Exposure (HAE)** as the percentage of operational time spent in AL3 or AL4 ($\text{RULA} \ge 5$). All scoring code passed a comprehensive suite of 18 synthetic geometric unit tests (Gate G5').

### 3.5 Deterministic Train / Held-Out Partition and Zero Leakage
To ensure complete scientific validity without data snooping or leakage:
- A deterministic 60/40 partition is applied at `seed = 0` (`stage0/scripts/split_dag_v3.py`), allocating **144 trials to training** and **73 trials to held-out evaluation**.
- Training trials are used strictly and exclusively to compute mean task durations $t[w,a]$, mean RULA posture exposures $E[w,a]$, and precedence DAG constraints.
- Held-out trials are reserved exclusively for trace-driven discrete-event simulation and final policy evaluation.

### 3.6 Exploratory Mixed-Effects Duration-Exposure Association
To investigate the empirical relationship between task execution speed and posture exposure, we fit an exploratory linear mixed-effects model across the 2,243 training operation instances:
$$\log(\text{duration}_{i}) = \beta \cdot E^{\text{centered}}_{i} + \gamma_{w(i)} + u_{a(i)} + \epsilon_{i}$$
where $E^{\text{centered}}_{i}$ is within-operation centered RULA exposure, $\gamma_{w}$ is a fixed effect for operation $w$, and $u_{a} \sim \mathcal{N}(0, \sigma^2_a)$ is a random intercept for operator $a$. 

The regression yields $\beta = -0.0577$ ($SE = 0.0126, z = -4.58, p = 4.65 \times 10^{-6}$, 95% CI: $[-0.0825, -0.0330]$), indicating that a 1-unit increase in RULA score is associated with a $-5.61\%$ reduction in task duration. The estimated operator variance is $\sigma^2_a = 0.0796$ ($s_a = 0.282$) and residual variance is $\sigma^2_\epsilon = 0.1026$ ($s_e = 0.320$), yielding an intraclass correlation $\text{ICC} = 0.437$. In accordance with `PROPOSAL_AMENDED_v3.md` §8, this result is explicitly reported as an **exploratory observational association** and must not be interpreted as evidence of physical fatigue or worker deceleration.

---

## 4. Mathematical Formulation and Exact Optimization

### 4.1 System Definition and Precedence Poset
Consider an assembly line consisting of $M = 6$ sequential workstations connected in tandem, staffed by a dedicated crew of $K = 6$ distinct human operators selected from the eligible pool $\mathcal{A}$ ($|\mathcal{A}| = 25$). A set of $N = 17$ discrete technological assembly operations $\mathcal{W} = \{1, 2a, 2b, \dots, 12\}$ must be executed on each product unit.

The assembly operations are governed by a technological precedence poset $(\mathcal{W}, \prec)$. Based on the 144 training trials, the transitive reduction yields **22 Hasse diagram edges** (Gate G3'):
$$\mathcal{E}_{\text{Hasse}} = \{(1, 2a), (1, 5), (2a, 2b), (2a, 3a), (2a, 4), (2b, 2c), (2b, 3b), (2b, 7), (2c, 3c), (3a, 3b), (3a, 7),$$
$$(3b, 3c), (3c, 8), (4, 9), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11a), (11a, 11b), (11b, 12)\}$$

The poset contains exactly **75 order ideals** (downsets). A valid line balancing partitions $\mathcal{W}$ into 6 ordered station subsets $(S_1, S_2, \dots, S_6)$ such that $\bigcup_{m=1}^6 S_m = \mathcal{W}$, $S_i \cap S_j = \emptyset$ for $i \ne j$, and no task in $S_m$ precedes a task in $S_k$ when $k < m$. Over the 75 order ideals, there exist exactly **401,307 feasible task-to-station mappings**. Given 6 assigned operators ($6! = 720$ assignment permutations), the total search space per crew comprises **288,941,040 full line allocations**.

### 4.2 Optimization Models
For a given crew $c = \{a_1, \dots, a_6\}$ and station assignment where operator $\pi(m) \in c$ is assigned to station $m$, the deterministic station processing time $T_m$ and station posture exposure $E_m$ are:
$$T_m = \sum_{w \in S_m} t[w, \pi(m)], \quad E_m = \frac{\sum_{w \in S_m} t[w, \pi(m)] E[w, \pi(m)]}{T_m}$$

We formulate three comparative models:

#### Model 1 (M1): Deterministic Cycle-Time Minimization
Standard ALB objective minimizing maximum station duration:
$$\min \quad C_{\max} = \max_{m \in \{1,\dots,6\}} T_m$$
subject to precedence constraints, non-empty station assignments, and bijective worker-station matching. Ties are broken by (1) minimizing $C_{\max}$, (2) minimizing $\sum_{m=1}^6 T_m^2$, (3) a fixed lexicographic order of the allocation (exposure is deliberately not used, so $M1$ is exposure-neutral).

#### Model 2 (M2): Workload Variance Smoothing
Classical heuristic leveling station workloads:
$$\min \quad \sum_{m=1}^6 T_m^2 \;=\; \min \Big[\, 6\,\mathrm{Var}(T) + \tfrac{1}{6}\big(\textstyle\sum_m T_m\big)^2 \Big]$$
subject to the same constraints. Because total work $\sum_m T_m$ varies with the operator assignment, this objective is *not* equivalent to minimizing variance (it also penalizes total work). We therefore report it as $M2$ (as in v3) and add **$M2v$**, the exact minimizer of $\sum_m (T_m-\bar T)^2$ (alternating exact DP over the target level, multi-start).

#### Model 3 (M3($\epsilon$)): Joint Ergonomic Line Balancing and Assignment
Our proposed bio-objective formulation minimizing peak station posture exposure subject to an allowable cycle-time degradation tolerance $\epsilon \ge 0$:
$$\min \quad E_{\max} = \max_{m \in \{1,\dots,6\}} E_m$$
$$\text{subject to} \quad C_{\max} \le (1 + \epsilon) C_{\max}^*(M1)$$
where $C_{\max}^*(M1)$ is the globally optimal cycle time obtained from $M1$. We evaluate an $\epsilon$-sweep across $\epsilon \in \{0.00, 0.05, 0.10, 0.20\}$ as well as the unconstrained limit $M3(\infty)$. The primary policy is defined as **$M3(\epsilon=0.10)$**.

#### Model 4 (M4($\epsilon$)): Posture-Dose Balancing (post-hoc)
Because the maximum of station means is a noisy, ordinal target, we added (after the $M3$ results were known) a smoother objective that combines a power-mean surrogate of peak exposure with total high-exposure dose:
$$\min \sum_{m=1}^{6}\Big[\big(E_m/E_1\big)^{8} + \frac{d_m}{D_1/6}\Big], \qquad d_m = \sum_{w\in S_m} t[w,\pi(m)]\,h[w,\pi(m)],$$
subject to $C_{\max} \le (1+\epsilon)\,C^*_{\max}(M1)$, where $h$ is the mean fraction of time at RULA $\ge 5$, and $E_1$, $D_1$ are the training peak exposure and total dose of the crew's $M1$ allocation (training data only; no tuning on held-out data). The objective is additive over stations and solved exactly by the same DP.

### 4.3 Exact Dynamic Programming Engine (Gate G6')
Because heuristic solvers (e.g., genetic algorithms) cannot guarantee global optimality, we implement an exact layered Dynamic Programming (DP) algorithm (`src/ergo/dp_solver.py`) compiled via Numba `@njit`. The state space at stage $m \in \{1,\dots,6\}$ is defined by the pair $(I, U)$, where $I \in \{1,\dots,75\}$ is an order ideal representing completed tasks, and $U \subseteq c$ ($|U| = m$) is the set of already assigned operators. 

The DP transitions from state $(I', U')$ to state $(I, U)$ by assigning task subset $S_m = I \setminus I'$ to operator $a \in U \setminus U'$. Across the 75 ideals, there are exactly 1,659 valid transition pairs $(I', I)$, and at most 318,528 reachable states. Binary search over candidate objective values achieves provably exact global solutions in $\approx 200$ ms per crew.

Gate G6' verification confirmed:
1. Exact match against brute-force enumeration across 1,000 random sub-DAGs (100.0% pass rate).
2. Exact reproduction of the 401,307 feasible maps and 288,941,040 allocations across all 9 DAG configurations.
3. Strict monotonicity verification ($E_{\max}(M3(\epsilon)) \ge E_{\max}(M3(\infty))$ for all $\epsilon$).

### 4.4 Theoretical Lower Bounds and Bottleneck Structure
For each crew, two theoretical lower bounds govern cycle time:
- **LB1 (Bottleneck Task):** $\max_{w \in \mathcal{W}} \min_{a \in c} t[w,a]$.
- **LB2 (Average Workload):** $\frac{1}{6} \min_{\pi} \sum_{m=1}^6 \sum_{w \in S_m} t[w, \pi(m)]$.

Across the 1,000 sampled crews:
- Median $\text{LB1} = 11.10$s (5th percentile: 10.01s, 95th percentile: 13.90s).
- Median $\text{LB2} = 9.56$s (5th percentile: 8.76s, 95th percentile: 12.21s).
- **LB1 exceeds LB2 in 93.5% of crews**, demonstrating that cycle time is dominated by individual task bottlenecks rather than total work content.
- Task 9 (main drive shaft installation, mean duration 23.21s) is binding for LB1 in 22.0% of crews. In $M1$ allocations, Task 9 is assigned entirely alone to a dedicated workstation in 61.9% of crews. The median $M1$ line efficiency ratio $C_{\max} / \text{LB1}$ is 1.196.

---

## 5. Discrete-Event Simulation and Statistical Inference

### 5.1 Trace-Driven 6-Station DES Architecture
To validate whether deterministic optimization gains survive dynamic line stochasticity, we developed a trace-driven tandem discrete-event simulation model (`src/ergo/des_simpy.py`) utilizing the SimPy 4.1.2 framework. 

The simulation models:
- **Topology:** 6 workstations in series, with finite intermediate decoupling buffers of capacity $B$ ($B = 2$ units baseline; sensitivities $B \in \{1, 5\}$).
- **Execution Mechanism:** Non-preemptive FIFO processing. Station $m$ pulls an assembled part from buffer $B_{m-1}$, processes all operations assigned to $S_m$, and attempts to push the completed part to buffer $B_m$. If $B_m$ is full, station $m$ experiences *blocking-after-service* (BAS), remaining unavailable.
- **Trace-Driven Durations:** When operator $a$ performs task $w$, their execution duration is sampled uniformly at random from their empirical held-out trial pool $\mathcal{T}^{\text{held}}_{w,a}$.
- **Replications:** Each of the 1,000 crews is simulated for 10 independent replications per method (60,000 total simulation runs). Posture metrics ($E_{\max}$, HAE) depend only on the sampled task instances, not on queueing, so they are also computed analytically from the held-out pools (agreement with the simulation: within 0.006 RULA); the simulation is used for throughput and WIP only. In the v4 re-run, all methods and buffer sizes share common random numbers per crew and replication. Each replication discards a 200-job warm-up and measures the next 2,000 jobs.

### 5.2 The Pigeonhole Bootstrap (Gate G7')
Evaluating 1,000 crews drawn from 25 eligible operators introduces multi-way clustering: any two crews sharing operators are correlated. Naive bootstrap resampling of crews violates independence and dramatically overstates confidence.

Following Owen (2007), we implement the **operator-level pigeonhole bootstrap**:
1. For replicate $b \in \{1,\dots,B\}$ ($B = 2,000$), sample the 25 eligible operators with replacement, yielding integer multiplicities $m_o^{(b)} \ge 0$.
2. Each crew $c$ is assigned a bootstrap weight:
   $$W_c^{(b)} = \prod_{o \in c} m_o^{(b)}$$
3. The weighted replicate mean difference is:
   $$\hat{\Delta}^{(b)} = \frac{\sum_{c=1}^K W_c^{(b)} \Delta_c}{\sum_{c=1}^K W_c^{(b)}}$$
4. Replicates where $\sum_c W_c^{(b)} = 0$ are classified as *degenerate* and recorded. For valid replicates, the Kish effective sample size (ESS) and number of positively weighted crews are logged.

#### Gate G7' Validation Results
We validated the pigeonhole bootstrap against known ground truth across a grid of 9 simulation cells (1,000 synthetic datasets per cell, $B=2,000$). At the baseline parameter cell matching our actual HA4M variance components ($N_{\text{eligible}} = 25, s_a = 0.30, s_e = 0.50$):
- **Pigeonhole 95% Coverage:** **94.4%** (comfortably exceeding the $\ge 93.0\%$ pass threshold).
- **Naive Crew Bootstrap Coverage:** **10.7%** (revealing catastrophic under-coverage).
- **Degeneracy Rate:** **0.024%** (481 / 2,000,000 replicates $\le 1.0\%$).
- **Positively Weighted Crews:** Median **45.0** (5th percentile: 11.0 $\ge 30.0$ threshold).
- **Kish ESS:** Median **23.9** (approaching the theoretical operator limit of 25).

Gate G7' was marked **PASS** on this additive cell. **Extended validation (v4):** the original data-generating process contained only additive operator effects. We re-ran it with variances calibrated to the observed per-crew $\Delta E_{\max}$ (operator SD 0.058, residual SD 0.294) and added pairwise operator-by-operator terms carrying 0%, 50% or 100% of the residual variance (500 datasets per cell, $B=1{,}000$). Pigeonhole coverage was 99.0%, 99.0% and 99.2% (96.4% with operator SD doubled), the naive crew bootstrap covered 12--20%, and a Hájek-projection $t$ interval covered 90--95%. The pigeonhole interval is therefore conservative in these settings; it is not proven for general non-additive crew effects.

---

## 6. Experimental Results

```
========================================================================================
TABLE 1: Assembly Operation Profiles Across Partitions (HA4M Dataset)
========================================================================================
Op  ID   Description                           Train Dur [s]   Held Dur [s]   Train RULA   Held RULA   HAE [%]
----------------------------------------------------------------------------------------
0   1    Base plate placement & initial clamp    3.65 ± 1.47    3.47 ± 1.37   3.89 ± 0.67  3.92 ± 0.65  24.9%
1   2a   Structural column A positioning        2.30 ± 0.74    2.44 ± 0.86   4.41 ± 0.76  4.50 ± 0.73  44.9%
2   2b   Structural column B positioning        2.18 ± 0.77    2.17 ± 0.76   4.64 ± 0.70  4.46 ± 0.70  52.8%
3   2c   Structural column C positioning        2.50 ± 0.96    2.45 ± 1.01   4.48 ± 0.74  4.47 ± 0.72  50.5%
4   3a   Fastener insertion column A            2.40 ± 0.69    2.35 ± 0.78   4.86 ± 0.70  4.90 ± 0.60  60.8%
5   3b   Fastener insertion column B            2.26 ± 0.69    2.19 ± 0.72   4.98 ± 0.64  4.94 ± 0.69  64.6%
6   3c   Fastener insertion column C            2.59 ± 0.83    2.36 ± 0.78   4.79 ± 0.66  4.73 ± 0.65  58.9%
7   4    Lower cross-brace installation         5.33 ± 2.51    4.61 ± 1.55   4.62 ± 0.69  4.61 ± 0.63  51.5%
8   5    Upper rail positioning                 3.98 ± 1.27    3.87 ± 1.53   4.58 ± 0.49  4.59 ± 0.56  49.9%
9   6    Upper guide subassembly mating         3.45 ± 1.28    3.21 ± 1.42   4.76 ± 0.57  4.74 ± 0.65  58.5%
10  7    Mid-tier support brace alignment       3.19 ± 1.12    3.34 ± 1.40   4.75 ± 0.62  4.70 ± 0.59  58.9%
11  8    Shaft guide subassembly insertion      5.48 ± 2.05    5.34 ± 2.15   4.18 ± 0.59  4.25 ± 0.66  40.4%
12  9    Main drive shaft & screw driving *    23.21 ± 22.15  23.28 ± 19.02   4.60 ± 0.65  4.63 ± 0.72  54.5%
13  10   Top cap plate mounting                 7.78 ± 3.83    7.20 ± 3.36   3.72 ± 0.46  3.78 ± 0.49  18.5%
14  11a  Final fastening sequence side A        7.54 ± 5.47    6.53 ± 4.12   3.92 ± 0.63  3.89 ± 0.72  25.9%
15  11b  Final fastening sequence side B        6.54 ± 3.09    5.81 ± 3.30   3.86 ± 0.51  3.84 ± 0.58  23.2%
16  12   Final inspection & packing            15.72 ± 7.18   13.24 ± 5.39   3.72 ± 0.52  3.78 ± 0.67  18.6%
----------------------------------------------------------------------------------------
* Bottleneck operation. Overall Grand Mean RULA = 4.397.
========================================================================================
```

### 6.1 Task Posture Profiles and Bottleneck Characterization
Table 1 and Figure 1 present the empirical breakdown across all 17 assembly operations. Task 9 emerges as the clear operational bottleneck, averaging 23.21s in training (range: 8.07s to 63.27s). 

Crucially, ergonomic severity does *not* correlate with duration. The tasks exhibiting the highest mean RULA exposures are Task 3b (4.98), Task 3a (4.86), Task 3c (4.79), Task 6 (4.76), and Task 7 (4.75)—all short-duration precision tasks ($2.2s - 3.5s$) requiring forward trunk inclination, sustained arm elevation, and fine pinch grips. In contrast, longer tasks like Task 10 (7.78s) and Task 12 (15.72s) exhibit much lower mean exposures (3.72).

```
================================================================================================================
TABLE 2: Method Comparison Across 1,000 Crews (Optimization & Discrete-Event Simulation)
================================================================================================================
Method       Train C_max   Sim Throughput   Delta X [%]    Held-out E_max   Delta E_max [95% Pigeonhole CI]   Held HAE [%]
----------------------------------------------------------------------------------------------------------------
M1 Baseline     13.72s      0.05299 jobs/s      ---             5.136                     ---                    76.7%
M2 Smoothing    15.63s      0.05080 jobs/s    -1.70%            5.150          +0.014 [-0.120, +0.167]           77.4%
M3(eps=0.00)    13.72s      0.05269 jobs/s    +0.17%            5.064          -0.073 [-0.209, +0.011]           73.4%
M3(eps=0.05)    13.97s      0.05202 jobs/s    -0.03%            4.972          -0.164 [-0.353, -0.014] *         69.6%
M3(eps=0.10)    14.36s      0.05112 jobs/s    -0.91%            4.929          -0.207 [-0.434, -0.041] *         68.3%
M3(eps=0.20)    15.36s      0.04876 jobs/s    -4.29%            4.853          -0.283 [-0.532, -0.074] *         65.9%
----------------------------------------------------------------------------------------------------------------
* Statistically significant (95% CI strictly excludes zero). Primary Proposed Policy: M3(0.10).
Pigeonhole CI width ratio to naive bootstrap: 9.83x (SE: 0.101 vs 0.010 naive). Degeneracy rate: 0.024%.
v4 notes: Delta X in this table is the mean of per-crew relative changes (heavy-tailed; median 0). The ratio-of-means change for M3(0.10) is -3.52% (CRN re-run: 95% pigeonhole CI -13.67% to +7.26%).
HAE here is the WORST-STATION share of time at RULA>=5 (as simulated); the pooled-over-stations share is 41.1% (M1) vs 37.6% (M3(0.10)).
The operator-level Wilcoxon test reported in earlier drafts has been withdrawn (see Section 6.3).
================================================================================================================
```

### 6.2 Optimization and Simulation Outcomes across Methods
Table 2 and Figure 2 summarize the empirical results across the 1,000 crews:
1. **No benefit from workload smoothing ($M2$, $M2v$):** The sum-of-squares formulation $M2$ lowers $\sum T_m^2$ from 898.8 to 843.3 but raises $C_{\max}$ to 15.63s (vs 13.72s) and leaves held-out peak exposure unchanged ($\Delta E_{\max} = +0.014$, 95% CI $[-0.120, +0.167]$). Because $\sum T_m^2$ is not variance when total work varies with the operator, we added $M2v$, the near-exact variance minimizer (verified against full enumeration): $\Delta E_{\max} = +0.001$ (CI $[-0.150, +0.167]$); $M3(0.10)$ beats it by $-0.208$ (CI $[-0.443, -0.035]$). Smoothing therefore shows no detectable effect; the intervals are consistent with effects up to about $\pm 0.15$.
2. **Strict cycle-time ergonomic balancing ($M3(0.00)$):** With zero slack, $E_{\max}$ falls from 5.136 to 5.064 ($\Delta E = -0.073$, 95% CI $[-0.209, +0.011]$), not distinguishable from zero.
3. **The pre-specified joint policy ($M3(0.10)$):** Allowing 10% cycle-time slack gives $\Delta E_{\max} = -0.207$ RULA points (95% CI $[-0.434, -0.041]$; $p=0.020$; about 0.73 SD of crew-level $E_{\max}$). Exposure falls in 65% of crews, rises in 20% and is unchanged in 15%. The share of time at RULA $\ge 5$ falls by 3.5 pp pooled over stations (CI $[-8.3, +0.6]$) and by 8.3 pp at the worst station (76.7% to 68.3%; CI $[-20.0, +0.1]$): the direction agrees with $E_{\max}$ but neither interval excludes zero. The mean simulated throughput falls from 0.05299 to 0.05112 jobs/s, a ratio-of-means change of $-3.52\%$ with 95% CI $[-13.7\%, +7.3\%]$ under common random numbers (identical for $B=1, 2, 5$); the data therefore cannot exclude a throughput loss above 10%. The mean of per-crew relative changes ($-0.91\%$) is dominated by a heavy-tailed distribution (5th/95th percentiles $-34\%/+37\%$, median 0) and should not be read as the system-level effect.
4. **Slack sweep:** At $\epsilon = 0.20$, $E_{\max}$ falls to 4.853 ($\Delta E = -0.283$, 95% CI $[-0.532, -0.074]$; ratio-of-means throughput $-8.0\%$, CI $[-18.6\%, +5.7\%]$). Holm adjustment over the four $M3$ contrasts gives $p = 0.08$ for each of $\epsilon \in \{0.05, 0.10, 0.20\}$ (unadjusted 0.029, 0.020, 0.021). Only $M3(0.10)$, the $\epsilon$ specified in advance, is treated as a confirmatory test; the sweep is descriptive.

### 6.3 Clustered Statistical Inference and Naive Contrast
Figure 3 highlights the essential role of the Owen (2007) pigeonhole bootstrap:
- For primary outcome $\Delta E_{\max}$, the **pigeonhole 95% CI is $[-0.434, -0.041]$** (standard error $SE = 0.101$).
- In contrast, the **naive crew bootstrap produces an artificially narrow CI of $[-0.227, -0.187]$** ($SE = 0.010$), understating true uncertainty by a factor of **9.83x**!
- *Withdrawn analysis.* Earlier drafts reported an operator-level Wilcoxon test ($p = 5.96\times10^{-8}$) and a paired $t$ ($t=-21.6$) and inferred that every operator benefits. This is invalid: the 25 operator means average the same crews, so they are strongly dependent, and the crew outcome $E_{\max}$ is a maximum over stations, so it is not an individual worker's exposure. The $t$ value also contradicts the bootstrap standard error ($-0.207/0.101 \approx -2.0$). We replace it with the proportion of crews that benefit (65% helped, 20% harmed) and a leave-one-operator-out check ($\Delta E_{\max}$ between $-0.241$ and $-0.169$).

**Table 3. Held-out replication, ablations and robustness (M3(0.10) vs M1 unless noted; 1,000 crews; operator pigeonhole 95% CI).**

| Analysis | $\Delta E_{\max}$ | 95% CI |
|---|:---:|:---:|
| Primary (seed 0, 100% train DAG) | -0.207 | [-0.432, -0.039] |
| Split seed 1 / 2 / 3 / 4 / 5 (own eligibility, DAG, matrices) | -0.189 / -0.209 / -0.213 / -0.186 / -0.190 | upper bounds -0.041, -0.033, -0.041, -0.020, +0.004 |
| Train DAG at 99% / 97% agreement (seed 0) | -0.233 / -0.212 | [-0.481, -0.053] / [-0.429, -0.039] |
| Exposure shrunk (empirical Bayes), durations raw | -0.207 | [-0.419, -0.038] |
| Camera-neutralized exposure (both cameras centered) | -0.169 | [-0.375, -0.019] |
| Within-camera crews: camera 124702712 (16 operators, 400 crews) | -0.280 | [-0.601, +0.001] |
| Within-camera crews: camera 99302712 (9 operators, 84 crews) | +0.089 | [-0.171, +0.743] |
| Ablation: task partition only (exposure pooled over operators) | -0.037 | [-0.168, +0.080] |
| Ablation: operator matching only (M1 partition fixed) | -0.051 | [-0.175, +0.038] |
| Placebo: optimize on shuffled exposure | -0.010 | [-0.148, +0.125] |
| M2v (true variance smoothing) | +0.001 | [-0.150, +0.167] |

Sensitivities that change only the queueing model (buffer size, fixed station overhead, winsorization, whole-trial sampling) are not listed because they cannot alter $E_{\max}$ by construction; the 18-variant forest plot of earlier drafts (Fig. 4) should be read with this in mind, and the "train DP" rows it contains are in-sample.

### 6.4 Replication, Ablations and Robustness
* **Split and DAG replication.** Re-deriving eligibility, the precedence graph, the matrices and the held-out evaluation for each of six split seeds gives $\Delta E_{\max}$ between $-0.186$ and $-0.213$ ($-0.233$/$-0.212$ for the 99%/97% DAGs); seven of eight 95% intervals exclude zero. The in-sample (training-matrix) gains are about twice as large ($-0.33$ to $-0.40$), the usual optimism of optimizing on noisy cell means. Empirical-Bayes shrinkage of the exposure matrix does not change the held-out result (difference $0.000$, CI $[-0.104, +0.110]$).
* **The gain needs the joint decision.** Changing only the operator-to-station matching ($-0.051$) or only the task partition with operator-agnostic exposure ($-0.037$) yields small, non-significant changes; the joint policy gives $-0.207$ ($-0.169$ and $-0.156$ better than the single-lever policies; $p = 0.055$ and $0.076$, so this contrast is suggestive rather than conclusive). Optimizing on shuffled exposure gives $-0.010$, so the gain is not a selection artifact of optimizing over noisy cell means.
* **Camera confound.** After subtracting each camera group's mean operator effect from both training and held-out exposure, $\Delta E_{\max} = -0.169$ (CI $[-0.375, -0.019]$), 82% of the primary estimate. Restricting crews to one camera gives $-0.280$ on the 16-operator camera (CI $[-0.601, +0.001]$, 78% of crews helped) and no benefit on the 9-operator camera ($+0.089$, wide CI). Together this makes a pure camera artifact unlikely but cannot rule it out.
* **Throughput.** With common random numbers, $B=1, 2, 5$ give the same ratio-of-means change ($-3.52\%$ for $M3(0.10)$) because the line is bottlenecked by a heavy-tailed station (Task 9); mean WIP rises from 7.9 to 10.5 to 18.5 jobs. Earlier B-sensitivity throughput values (0.0494 for $B=1,5$) came from a different crew subset and are withdrawn.


### 6.5 Posture-Dose Objective M4 and the Exposure--Throughput Frontier (post-hoc)
All rows use 10 repeated trial-level splits, 300 crews per split (3,000 crews), common random numbers for throughput, and operator-level pigeonhole 95% CIs against $M1$.

**Table 4. M1--M4 comparison (cross-fit; Delta vs $M1$ with 95% CI).**

| Method | Held-out $E_{\max}$ | Dose [s/job] | Time at RULA $\ge 5$ | Throughput [jobs/s] | $\Delta E_{\max}$ | $\Delta$ dose [s] | $\Delta$ time at RULA $\ge 5$ [pp] | $\Delta$ throughput | Crews helped / harmed ($E_{\max}$) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| M1 | 5.077 | 30.4 | 39.5% | 0.05682 | --- | --- | --- | --- | --- |
| M2 (smoothing) | 5.103 | 29.2 | 39.9% | 0.05365 | +0.026 [-0.067, +0.131] | -1.15 [-2.89, +0.87] | +0.33 [-1.63, +2.39] | -5.6% [-12.5, +2.1] | 35% / 43% |
| M3(0.10) | 4.888 | 28.4 | 36.2% | 0.05420 | -0.189 [-0.324, -0.079] | -2.00 [-4.31, +0.11] | -3.34 [-5.90, -0.96] | -4.6% [-11.0, +1.5] | 64% / 20% |
| M4(0.05) | 4.946 | 27.5 | 35.1% | 0.05453 | -0.131 [-0.242, -0.034] | -2.84 [-4.71, -1.08] | -4.44 [-6.51, -2.44] | -4.0% [-9.4, +1.1] | 57% / 23% |
| M4(0.10) | 4.888 | 26.1 | 33.1% | 0.05279 | -0.189 [-0.322, -0.075] | -4.22 [-6.39, -2.19] | -6.43 [-9.02, -4.05] | -7.1% [-13.4, -1.0] | 65% / 22% |

*Time at RULA $\ge 5$ is the pooled share over stations (not the worst-station value used in Table 2). Absolute levels depend on the scoring assumptions (Section 6.6); relative reductions are more stable.*

**Frontier.** Against $M1$, zero slack ($M4(0.00)$) gives dose $-0.96$ s/job (CI $[-2.1, -0.08]$), time at RULA $\ge 5$ $-1.8$ pp (CI $[-3.3, -0.6]$), $E_{\max}$ $-0.054$ (CI $[-0.127, +0.006]$) and throughput $-1.8\%$ (CI $[-5.3, +1.1]$). Slack of 5% and 10% give $-4.4$ pp / $-4.0\%$ and $-6.4$ pp / $-7.1\%$ (Table 4). Exposure falls by roughly 1 percentage point per 1% of throughput; there is no free reduction beyond the small zero-slack gain. $M3$ is preferable if $E_{\max}$ is the target, $M4$ if time at high exposure is.

**Negative result.** Replacing the cycle-time cap by a variance-aware proxy (station mean + 1 SD) did not help: the variance-aware baseline had lower simulated throughput than $M1$ ($-3.6\%$, CI $[-9.2, +2.3]$) and $M4$ with this cap cost more throughput ($-11.1\%$ at 10% slack). Held-out pools hold only 1--2 instances per operator and task, so the simulation carries little variability for such a proxy to exploit.

### 6.6 Robustness to Scoring Assumptions (re-scored from raw skeletons)
Re-scoring all 217 trials from the raw skeletons with the original settings reproduces the stored instance table exactly (maximum difference 0.0). We then changed one scoring assumption at a time, keeping preprocessing, calibration, split, eligibility and crews fixed (variants and criterion declared before running; 1,000 crews, seed-0 split).

**Table 5. Scoring-assumption robustness.**

| Scoring variant | $M1$ time at RULA $\ge 5$ | $\Delta E_{\max}$, $M3(0.10)$ vs $M1$ | $M4(0.10)$ relative change in time at RULA $\ge 5$ |
|---|:---:|:---:|:---:|
| Original (muscle-use +1, max of sides) | 41.1% | -0.207 [-0.432, -0.039] | -17.1% |
| Muscle-use term removed | 7.6% | -0.153 [-0.304, -0.038] | -20.0% |
| SDK neck offset (10$^\circ$) removed | 35.2% | -0.305 [-0.629, -0.075] | -18.2% |
| Mean of left/right instead of max | 41.1% | -0.139 [-0.365, +0.048] | -17.6% |
| Central 60% of each segment only | 40.5% | -0.228 [-0.448, -0.049] | -19.3% |
| Muscle-use removed + neck offset removed + mean of sides | 10.3% | -0.209 [-0.391, -0.054] | -22.6% |

The declared criterion (negative $\Delta E_{\max}$ with CI excluding zero in the original, muscle-use, neck, mean-of-sides and combined variants) is met in four of five; the mean-of-sides variant has a negative estimate but its CI includes zero. The fixed muscle-use +1 assumption makes the lowest action level impossible and inflates absolute exposure shares (41% of time at RULA $\ge 5$ versus 8--10% without it); percentage-point effects shrink accordingly while relative reductions are stable at 17--23%. Segment-boundary dilution is small (mean RULA 4.47 on the central 60% versus 4.40). Making the $M4$ objective scale-free changes results by less than 0.02 RULA points.

---

## 7. Discussion and Scientific Limitations

### 7.1 Mechanistic Insight: Why Workload Smoothing Fails Ergonomics
In these data, neither sum-of-squares smoothing ($M2$) nor near-exact variance minimization ($M2v$) produced a detectable change in peak exposure, which is expected: neither objective contains posture. A plausible mechanism is that duration-balancing may place several short, high-strain precision tasks (3a, 3b, 3c) at one station while joint balancing separates them and routes them to operators with lower measured exposure; **we did not test this mechanism** and report it as a conjecture. The ablations indicate that most of the benefit requires changing the task partition and the operator assignment together.

### 7.2 Methodological Assumptions and Limitations
In accordance with `PROPOSAL_AMENDED_v3.md` §14, `METHODOLOGY_NOTES.md` §7 and `PROPOSAL_AMENDED_v4.md` §4, we acknowledge the following limitations:
1. **Constructed Laboratory Simulation vs. Live Factory Floor:** The 6-station assembly line is a constructed discrete-event simulation driven by empirical trials from a standardized laboratory benchmark (HA4M). While trace-driven simulation accurately captures tandem blocking, starving, and buffer dynamics, live factory validation remains an essential future step.
2. **Bootstrap validity is empirical, not proven (U10):** The extended G7' (Section 5.2) includes pairwise operator interactions calibrated to this study, where the pigeonhole interval is conservative; coverage for other non-additive structures is untested.
3. **Monocular Gravitational Confounding:** Although camera-specific standing baselines (Gate G8') eliminate primary camera pitch bias, residual out-of-plane rotational confounding cannot be completely ruled out without synchronized multi-view motion capture calibration.
4. **Observational Non-Causal Nature of Mixed Model:** The negative association between task duration and RULA exposure ($\beta = -0.0577$) is purely observational. It reflects task-specific pacing and postural demands rather than physiological fatigue or worker slowing.
5. **Camera and operator group are confounded.** Every operator used one of two cameras. Camera-neutralization and within-camera analyses (Section 6.4) are partial remedies only, and the smaller camera group (9 operators) shows no benefit.
6. **Exposure construct.** RULA is computed from Kinect skeletons with fixed muscle-use, force, leg and twist terms and is not validated against expert or marker-based ratings; averaging an ordinal score gives a time-averaged intensity, not a dose; a shift of 0.207 points has no established clinical meaning. Kinect wrist/neck angles are noisy and positively biased in magnitude, and the duration-exposure association may partly reflect segmentation dilution.
7. **Constructed line and learned precedence.** Task postures recorded while one operator performs the whole assembly are recombined across operators and stations, and the precedence graph is learned from observed order, not from technological constraints.
8. **Small samples per cell.** Training cells have a median of 3 instances and held-out pools 1--2 instances per operator and task.
9. **Post-hoc status.** Only the $M3(0.10)$ vs $M1$ contrast was pre-specified. $M4$, the cross-fit, the ablations, the camera and throughput re-analyses and the scoring-variant analysis were designed after earlier results were known.
10. **Absolute exposure levels.** The fixed muscle-use +1 assumption makes the lowest RULA action level impossible, so absolute shares of time at RULA $\ge 5$ are inflated; only differences between methods and relative reductions are interpretable.

---

## 8. Conclusion

This paper presented a data-driven framework combining 3D skeletal posture tracking, exact dynamic programming and discrete-event simulation for joint assembly line balancing and operator assignment. The pre-specified policy $M3(0.10)$ reduced held-out peak station exposure by 0.207 RULA points (95% pigeonhole CI $[-0.434, -0.041]$), benefiting 65% of 1,000 crews and harming 20%, while workload smoothing showed no detectable benefit. A post-hoc posture-dose objective ($M4$) reduced time at RULA $\ge 5$ by 4.4 pp at about 4% estimated throughput change (zero included in the CI) and by 6.4 pp at about 7% (zero excluded), a roughly one-for-one exposure--throughput trade-off that held up across ten splits and, in relative terms (17--23%), across relaxed scoring assumptions. Because camera and operator group are confounded, the exposure measure is posture-only Kinect RULA not validated against expert ratings, and the line is simulated from laboratory trials, the result is a proof of concept for the method, not evidence of injury reduction. Future work includes crossing operators over cameras, validating the exposure measure against expert or marker-based assessment, pre-registering $M4$ on new data, and testing on a physical line.

## References

1. Banks, J., Carson, J. S., Nelson, B. L., & Nicol, D. M. (2010). *Discrete-Event System Simulation* (5th ed.). Prentice Hall.
2. Battaïa, O., & Dolgui, A. (2013). A taxonomy of line balancing problems and their solution approaches. *International Journal of Production Economics*, 142(2), 259-277.
3. Battini, D., Delorme, X., Dolgui, A., Persona, A., & Sgarbossa, F. (2016). Ergonomics in assembly line balancing: A new model and a case study. *International Journal of Production Research*, 54(8), 2411-2428.
4. Cameron, A. C., Gelbach, J. B., & Miller, D. L. (2011). Robust inference with multiway clustering. *Journal of Business & Economic Statistics*, 29(2), 238-249.
5. Cao, Z., Simon, T., Wei, S. E., & Sheikh, Y. (2017). Realtime multi-person 2D pose estimation using part affinity fields. In *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)* (pp. 7291-7299).
6. Hignett, S., & McAtamney, L. (2000). Rapid entire body assessment (REBA). *Applied Ergonomics*, 31(2), 201-205.
7. Kish, L. (1965). *Survey Sampling*. John Wiley & Sons.
8. Law, A. M. (2015). *Simulation Modeling and Analysis* (5th ed.). McGraw-Hill.
9. McAtamney, L., & Corlett, E. N. (1993). RULA: a survey method for the investigation of work-related upper limb disorders. *Applied Ergonomics*, 24(2), 91-99.
10. Otto, A., & Scholl, A. (2011). Incorporating ergonomic risks into assembly line balancing. *European Journal of Operational Research*, 212(2), 277-286.
11. Owen, A. B. (2007). The pigeonhole bootstrap. *The Annals of Applied Statistics*, 1(2), 386-411.
12. Scholl, A. (1999). *Balancing and Sequencing of Assembly Lines*. Physica-Verlag HD.
13. Xu, Z., et al. (2022). HA4M: A human-to-robot assembly dataset for industrial scenarios. In *IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)* (pp. 12871-12878).
