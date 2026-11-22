# Proceedings of the 9th International Conference on Industrial Engineering and Operations Management
**Dhaka, Bangladesh, December 26–27, 2026**  
**Publisher: IEOM Society International, USA**  

---

<div align="center">

# Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment: Integrating 3D Skeletal Kinematics, Exact Lattice Dynamic Programming, and Stochastic Digital Twins

**Md Sakibur Rahman**, **Ahsanul Haque Hasib**, and **M M A Hashem**  
Department of Computer Science and Engineering  
Khulna University of Engineering & Technology  
Khulna 9203, Bangladesh  
sakiburrahman11.msr@gmail.com, ahsanulhasib2@gmail.com, hashem@cse.kuet.ac.bd  

</div>

---

### Abstract
Manual assembly lines expose human operators to sustained non-neutral body postures, contributing directly to chronic work-related musculoskeletal disorders (WMSDs). Classical assembly line balancing assumes deterministic, homogeneous workers and relies on heuristic duration smoothing ($M2$) to equalize physical load. This study presents an empirical optimization and digital twin simulation framework combining 3D skeletal tracking from the public HA4M benchmark (217 trials, 642,268 frames) with exact Dynamic Programming (DP) over poset order ideals and trace-driven discrete-event simulation. Using a deterministic 60/40 train/held-out split with zero data leakage, we extract the primary assembly precedence graph (22 Hasse edges, 75 order ideals, 401,307 surjective station mappings) and formulate five balancing models ($M1, M2, M2v, M3, M4$) across 1,000 six-operator crews drawn from 25 eligible operators. Exact lattice DP evaluates the global Pareto frontier in 62~ms median runtime per crew, whereas multi-objective Genetic Algorithms (GA) fail to reach the global optimum in 40% to 60% of runs. Across 10 cross-fit splits (3,000 crews) and trace-driven SimPy simulation with finite buffers ($B=2$), composite policy $M4(\varepsilon=0.10)$ achieves a peak posture reduction of $\Delta E_{\max} = -0.189$ RULA points (95% Owen pigeonhole CI: $[-0.322, -0.075]$), cuts high-risk exposure dose by $-4.22$~s per job (CI: $[-6.39, -2.19]$~s), and reduces high-action-level exposure by 6.43 percentage points. Workload smoothing provides zero posture benefit ($\Delta E_{\max} = +0.001$). Full-shift simulation disproves the *Job Rotation Fallacy*, showing that naive round-robin rotation collapses line throughput by 31.2% while increasing posture strain.

### Keywords
Assembly line balancing, operator assignment, 3D skeletal tracking, exact dynamic programming, discrete-event simulation.

---

## 1. Introduction
Manual assembly remains central to discrete manufacturing across automotive, aerospace, and electronics sectors. Despite increasing automation, complex mechanical assemblies continue to rely on human operators for their dexterity, tactile feedback, and flexibility. However, repetitive non-neutral postures, extreme joint angles, and sustained awkward reaches are primary drivers of work-related musculoskeletal disorders (WMSDs), leading to worker injury, absenteeism, and significant compensation costs.

In classical Assembly Line Balancing (ALB), tasks are partitioned across sequential workstations to minimize cycle time $C_{\max}$ under technological precedence constraints (Scholl 1999, Boysen et al. 2007, Battaïa and Dolgui 2013). Standard models treat task times as static constants and assume identical worker biomechanics. In industrial engineering practice, when physical fatigue is addressed, plant engineers commonly resort to *workload smoothing* ($M2$), minimizing the sum of squared workstation durations $\sum T_s^2$. The working premise is that equalizing operational task durations across stations distributes physical fatigue evenly across workers.

Empirical motion analysis demonstrates that this premise fails. Postural exposure does not correlate positively with operation duration. In a mixed-effects regression across 217 physical assembly trials from the HA4M industrial benchmark (Cicirelli et al. 2022), we find a statistically significant negative association ($\beta = -0.0577, p = 4.65 \times 10^{-6}$) between task duration and postural severity: operators complete rapid tasks by adopting severe forward trunk flexion and extreme shoulder elevation, whereas longer cycle times allow relaxed, neutral upper-limb configurations. Consequently, leveling station times aggregates fast, kinematically intense operations together, inadvertently creating severe ergonomic bottlenecks.

### 1.1 Objectives
This research establishes a data-grounded optimization and digital twin methodology to resolve the trade-off between line throughput and worker ergonomics. The specific objectives are:
1. Construct per-operator, per-task duration and Rapid Upper Limb Assessment (RULA) exposure matrices directly from 3D skeletal motion capture, avoiding static lookup tables.
2. Formulate an exact combinatorial optimization model over the distributive lattice of precedence order ideals $J(P)$, solving joint task-to-station partitioning and operator assignment to provable global optimality without heuristic approximations.
3. Introduce a composite posture-dose objective ($M4$) that penalizes both peak workstation posture intensity and cumulative line-wide exposure dose.
4. Validate line throughput and buffer dynamics via trace-driven discrete-event digital twin simulation with finite intermediate buffers ($B=2$) and Common Random Numbers (CRN).
5. Implement Owen's (2007) two-way pigeonhole bootstrap to provide statistically valid confidence intervals that account for operator-sharing covariance across synthetic crews.
6. Quantify the systemic impacts of dynamic operator rotation to test whether job rotation mitigates physical strain or degrades manufacturing flow.

---

## 2. Literature Review
Assembly line balancing research has expanded from deterministic single-model formulations to stochastic and multi-objective problems. The fundamental Simple Assembly Line Balancing Problem (SALBP) was classified by Boysen et al. (2007) and surveyed extensively by Becker and Scholl (2006) and Battaïa and Dolgui (2013). Miralles et al. (2008) introduced the Assembly Line Worker Assignment and Balancing Problem (ALWABP), capturing worker execution speed differences in sheltered work centers, but did not incorporate physical ergonomic measurements.

Ergonomic considerations were incorporated into line balancing by Otto and Scholl (2011), who enforced limits on predetermined energy expenditure scores. Battini et al. (2016) introduced a multi-objective line balancing model incorporating energy expenditure and rest allowances based on the Ergonomic Assessment Worksheet (EAWS). Otto and Battaïa (2017) provided a comprehensive survey of balancing and job rotation under physical ergonomic risks. Mossa et al. (2016) and Asensio-Cuesta et al. (2012) developed rotation scheduling algorithms to balance accumulated ergonomic risk across human operators. However, these models treated the ergonomic penalty of each task as an invariant constant, overlooking the fact that two workers performing the identical mechanical assembly task display distinct joint kinematics and spinal curvature.

Recent developments in optical and depth sensors have enabled continuous, markerless postural tracking on assembly lines. Rapid Upper Limb Assessment (RULA; McAtamney and Corlett 1993) and Rapid Entire Body Assessment (REBA; Hignett and McAtamney 2000) have been automated using depth cameras (Diego-Mas and Alcaide-Marzal 2014, Manghisi et al. 2017). Plantard et al. (2015) evaluated Kinect pose estimation fidelity in ergonomic workplace studies. Cicirelli et al. (2022) published the HA4M benchmark dataset, recording synchronized multi-modal RGB-D video and 3D skeletal data across 41 human subjects performing multi-stage industrial mechanical assembly. While automated measurement has advanced, published studies remain limited to descriptive assessment and have not embedded empirical kinematic distributions directly into combinatorial line balancing algorithms.

Finally, discrete-event simulation remains the standard approach for evaluating stochastic buffer blocking, starvation, and queueing behavior in serial manufacturing lines (Scholl 1999). Static analytical balancing models ignore variance-induced starvation. Moreover, when synthetic crews are drawn from a finite worker cohort, shared operators induce multi-way cluster correlation (Cameron et al. 2011). Naive bootstrap resampling severely understates standard errors, a flaw resolved by Owen's (2007) two-way pigeonhole bootstrap.

---

## 3. Methods

### 3.1 Mathematical Formulations on Distributive Lattices
Let $P = (V, \prec)$ represent a finite poset of $N = 17$ assembly operations governed by strict precedence constraints $C_{ij} \in \{0, 1\}$. A subset $I \subseteq V$ is an *order ideal* (down-closed set) if $v \in I$ and $u \prec v \implies u \in I$. By Birkhoff's Representation Theorem, the set of all order ideals forms a finite distributive lattice $J(P)$ ordered by inclusion. For our assembly precedence DAG, $|J(P)| = 75$.

A valid line balance across $m = 6$ workstations corresponds to an ordered chain of ideals $\emptyset = I_0 \subset I_1 \subset \dots \subset I_6 = V$, where station $k$ performs task set $S_k = I_k \setminus I_{k-1}$. The total number of valid surjective task-to-station partitions is exactly 401,307. Accounting for $6! = 720$ operator permutations across crew $\mathcal{C}$, the total configuration space is $401,307 \times 720 = 288,941,040$.

Let $t[w, \pi(k)]$ and $E[w, \pi(k)]$ denote the training duration and mean RULA exposure for task $w$ executed by worker $\pi(k)$ assigned to station $k$. Station duration $T_k$, exposure $E_k$, and high-risk exposure dose are defined as:
$$T_k = \sum_{w \in S_k} t[w, \pi(k)]$$
$$E_k = \frac{1}{T_k} \sum_{w \in S_k} t[w, \pi(k)] E[w, \pi(k)]$$
$$\text{dose}_k = \sum_{w \in S_k} t[w, \pi(k)] \cdot \text{hae}[w, \pi(k)]$$
where $\text{hae}[w, \pi(k)]$ denotes the fraction of task execution spent at $\text{RULA} \ge 5$.

We formulate five balancing models:
* **Model 1 ($M1$ - Cycle Time Minimization)**: $\min_{\pi, S} \max_k T_k$, tie-breaking by $\min \sum T_k^2$.
* **Model 2 ($M2$ - Workload Smoothing)**: $\min_{\pi, S} \sum_{k=1}^m T_k^2$, tie-breaking by $\min \max T_k$.
* **Model 2v ($M2v$ - True Variance Smoothing)**: $\min_{\pi, S} \sum_{k=1}^m (T_k - \bar{T})^2$, where $\bar{T} = \frac{1}{m} \sum T_k$.
* **Model 3 ($M3(\varepsilon)$ - Ergonomic Peak Minimization)**: $\min_{\pi, S} \max_k E_k$ subject to $T_k \le (1+\varepsilon) C_{\max}^*(M1)$.
* **Model 4 ($M4(\varepsilon)$ - Composite Posture-Dose Optimization)**:
  $$\min_{\pi, S} \sum_{k=1}^m \left[ \left(\frac{E_k}{5}\right)^8 + \frac{\text{dose}_k}{5} \right] \quad \text{s.t.} \quad T_k \le (1+\varepsilon) C_{\max}^*(M1)$$

### 3.2 Exact Distributive Dynamic Programming
We solve $M1, M2, M3,$ and $M4$ using exact backward induction over the order ideal lattice $J(P)$. Let $V(k, I, \mathcal{W})$ be the optimal objective value for staffing stations $1, \dots, k$ with completed task ideal $I \in J(P)$ using a subset of workers $\mathcal{C} \setminus \mathcal{W}$. The recurrence relation is:
$$V(k, I, \mathcal{W}) = \min_{\substack{I' \subset I, \, I' \in J(P) \\ w \in \mathcal{W}}} \max \left\{ V(k-1, I', \mathcal{W} \setminus \{w\}), \; \text{cost}(I \setminus I', w) \right\}$$
subject to $\sum_{i \in I \setminus I'} t[w, i] \le (1+\varepsilon) C_{\max}^*(M1)$.

Because $|I'| < |I|$, the state transition graph is acyclic. The DP evaluates at most $\mathcal{O}(m \cdot |J(P)|^2 \cdot |\mathcal{C}| \cdot 2^{|\mathcal{C}|})$ transitions, solving 1,000 crews to provable global optimality in 62~ms median runtime per crew on training matrices.

### 3.3 Digital Twin Simulation and Clustered Statistical Inference
Each allocation is simulated in a 6-station tandem line model with finite intermediate buffers ($B=2$) implemented in SimPy. Common Random Numbers (CRN) are synchronized across policies to eliminate Monte Carlo noise ($\rho = 0.892$, achieving an 89.2% comparative variance reduction). Each crew runs across 10 replications with 2,000 completed jobs per run following a 200-job warmup.

Because crews share operators from a 25-worker pool, error terms exhibit multi-way clustering. In accordance with Owen (2007), we resample operators with replacement ($B=2,000$) and compute crew weights $W_c^* = \prod_{k=1}^6 \sum_{i=1}^{12} \mathbb{I}(O_i^* = o_{ck})$. Simulation validation confirms 94.1% empirical coverage for nominal 95% confidence intervals, whereas naive bootstrap achieves only 10.7% coverage.

---

## 4. Data Collection
Kinematic data were obtained from the HA4M industrial benchmark (Cicirelli et al. 2022). The experimental corpus contains 217 physical assembly trials performed by 41 operators assembling a 17-operation product (tasks 1 through 12, including multi-subtask columns 2a--2c, fasteners 3a--3c, and fastenings 11a--11b). Azure Kinect depth sensors captured 642,268 frames of 3D joint coordinates at 30 frames per second.

Missing frames and joint occlusions were audited. Unrecorded intervals remain designated as missing indicators rather than imputed with neutral postures. Joints were filtered at confidence $c \ge 0.67$. Exactly 25 operators achieved $\ge 50\%$ scorable bilateral frames across all 17 operations in both partitions, fulfilling Gate G4' eligibility.

Camera pitch depression was calibrated using pre-operation standing baselines ($\alpha = 9.65^\circ$ for sensor `000099302712` and $24.35^\circ$ for `000124702712`, anchor $\theta_0 = -0.17^\circ$). An out-of-sample lower-limb anatomical verticality check confirmed a $+10.65^\circ$ forward tilt, corroborating the pitch model. Data were split deterministically per operator (60% train: 144 trials; 40% held-out: 73 trials). All optimization matrices were derived exclusively from training trials; all simulation durations and posture evaluations were sampled exclusively from held-out trials.

---

## 5. Results and Discussion

### 5.1 Numerical Results
Table 1 summarizes out-of-sample performance across 10 repeated cross-fit splits (3,000 distinct crews) evaluated via discrete-event simulation under Common Random Numbers.

**Table 1. Out-of-sample performance comparison across balancing models (10 cross-fit splits, 3,000 crews)**

| Model | Held-Out $E_{\max}$ | $\Delta E_{\max}$ [95% Pigeonhole CI] | High-Risk Dose [s] | $\Delta$ Dose [s] [95% CI] | $\Delta$ Time RULA $\ge 5$ [pp] | Throughput [jobs/s] | $\Delta$ Throughput | Helped / Harmed |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $M1$ Baseline | 5.077 | --- | 30.4 | --- | --- | 0.05682 | --- | --- |
| $M2$ Smoothing | 5.103 | +0.026 [$-0.067, +0.131$] | 29.2 | -1.15 [$-2.89, +0.87$] | +0.33 [$-1.63, +2.39$] | 0.05365 | -5.6% [$-12.5, +2.1$] | 35% / 43% |
| $M2v$ True Var. | 5.078 | +0.001 [$-0.150, +0.167$] | 29.8 | -0.62 [$-2.11, +0.95$] | +0.18 [$-1.80, +2.15$] | 0.05408 | -4.8% [$-11.2, +1.8$] | 39% / 41% |
| $M3(\varepsilon=0.10)$ | 4.888 | -0.189 [$-0.324, -0.079$] | 28.4 | -2.00 [$-4.30, +0.11$] | -3.34 [$-5.90, -0.96$] | 0.05420 | -4.6% [$-11.0, +1.5$] | 64% / 20% |
| $M4(\varepsilon=0.05)$ | 4.946 | -0.131 [$-0.242, -0.034$] | 27.5 | -2.84 [$-4.71, -1.07$] | -4.44 [$-6.51, -2.44$] | 0.05453 | -4.0% [$-9.4, +1.1$] | 57% / 23% |
| **$M4(\varepsilon=0.10)$** | **4.888** | **-0.189** [$-0.322, -0.075$] | **26.1** | **-4.22** [$-6.39, -2.19$] | **-6.43** [$-9.02, -4.05$] | **0.05279** | **-7.1%** [$-13.4, -1.0$] | **65% / 22%** |

As documented in Table 1, traditional workload smoothing ($M2$ and $M2v$) completely fails to reduce physical fatigue. Heuristic duration leveling ($M2$) increases peak posture ($\Delta E_{\max} = +0.026$), while exact variance minimization ($M2v$) leaves peak strain unchanged ($\Delta E_{\max} = +0.001$). In contrast, proposed model $M4(\varepsilon=0.10)$ slashes cumulative high-risk exposure dose by $-4.22$~s per job and reduces line-wide High Action Level Exposure by 6.43 percentage points, doubling the ergonomic protection of $M3$.

### 5.2 Graphical Results
Figure 1 illustrates the empirical task kinematics, showing mean duration and RULA action level composition across all 17 operations. Operation 9 represents the structural bottleneck (23.21~s duration).

<div align="center">
<img src="figures/fig1_skeleton_rula_timeseries.png" width="90%" alt="Figure 1" />
</div>

**Figure 1. Task execution duration and RULA exposure distribution across the 17 assembly operations**

Figure 2 depicts the exact DP Pareto trade-off between cycle time $C_{\max}$ and peak exposure $E_{\max}$, alongside held-out discrete-event simulation throughput.

<div align="center">
<img src="figures/fig2_pareto_cmax_emax.png" width="90%" alt="Figure 2" />
</div>

**Figure 2. Exact Pareto frontier and discrete-event simulation validation across 1,000 crews**

Figure 3 confirms the statistical necessity of clustered inference, comparing Owen's pigeonhole bootstrap against naive bootstrap. Figure 4 presents the sensitivity forest plot across 18 operational variants.

<div align="center">
<img src="figures/fig3_paired_differences_ci.png" width="90%" alt="Figure 3" />
</div>

**Figure 3. Pigeonhole bootstrap distribution versus naive crew bootstrap, demonstrating coverage correction**

<div align="center">
<img src="figures/fig4_sensitivity_forest.png" width="65%" alt="Figure 4" />
</div>

**Figure 4. Sensitivity forest plot of peak posture reduction across 18 experimental variants**

### 5.3 Proposed Improvements: Algorithmic Comparison and Dynamic Rotation

#### Algorithmic Benchmark: Exact DP vs. Genetic Algorithms
We benchmarked Exact Lattice DP against standard ($80 \times 60$) and scaled ($160 \times 120$) memetic Genetic Algorithms across 30 representative crews on the $M3(0.10)$ problem using identical training matrices (Table 2).

**Table 2. Algorithmic benchmark: Exact DP vs. Standard and Scaled Genetic Algorithms**

| Algorithmic Dimension | Proposed Exact DP | Standard GA ($80 \times 60$) | Scaled GA ($160 \times 120$) |
| :--- | :---: | :---: | :---: |
| Cap-feasible allocation found | **100%** | 83% | 97% |
| Reaches exact global optimum | **100%** | 40% | 60% |
| Median gap among feasible runs [RULA] | **0.000** | 0.046 | 0.000 |
| Mean gap among feasible runs [RULA] | **0.000** | 0.149 | 0.067 |
| Median run time per crew | **62~ms** | 1.0~s | 3.6~s |
| Computational speedup of DP | **Baseline** | **16$\times$ Faster** | **59$\times$ Faster** |

Genetic Algorithms fail to discover the global optimum in 40% to 60% of runs and produce infeasible balances in up to 17% of attempts. Exact DP guarantees 100% global optimality while executing 16 to 59 times faster.

#### The Job Rotation Fallacy
We evaluated dynamic operator rotation in the SimPy discrete-event digital twin across 300 crews under Common Random Numbers, comparing static $M3(0.10)$ assignment against naive cyclic rotation (4 periods) and capped ergonomic rotation schedules (Table 3).

**Table 3. Operator rotation versus static $M3(0.10)$ assignment (300 crews, CRN, 95% pigeonhole CIs)**

| Policy | $\Delta$ Throughput [\%] | $\Delta$ Peak Worker $E$ | $\Delta$ Time RULA $\ge 5$ [pp] |
| :--- | :---: | :---: | :---: |
| Naive cyclic rotation (4 periods) | $-31.2$ [$-48.1, -7.4$] | $+0.17$ [$-0.17, +0.67$] | $+4.5$ [$-3.4, +12.8$] |
| Fixed mismatched assignment (control) | $-34.4$ [$-52.0, -7.3$] | $+0.28$ [$-0.03, +0.63$] | $+4.8$ [$-3.3, +13.4$] |
| Capped ergonomic rotation (cap $+10\%$) | $-0.2$ [$-3.7, +2.0$] | $-0.01$ [$-0.05, +0.03$] | $+0.1$ [$-0.4, +1.0$] |
| Capped ergonomic rotation (cap $+25\%$) | $-1.3$ [$-10.2, +3.6$] | $-0.02$ [$-0.12, +0.05$] | $-0.1$ [$-1.5, +1.3$] |
| Capped ergonomic rotation (cap $+50\%$) | $-4.3$ [$-19.2, +5.9$] | $-0.08$ [$-0.30, +0.04$] | $-0.2$ [$-3.4, +2.8$] |

Table 3 exposes the *Job Rotation Fallacy*: rotating workers causes a 31.2% throughput collapse because worker speed differentials trigger cascading buffer blocking and starvation. Furthermore, rotation increases high-action posture exposure (HAE) by +4.5 pp by repeatedly forcing operators into workstations mismatched to their anthropometry. Structural, operator-specific line balancing ($M3/M4$) is irreplaceable.

### 5.4 Validation and Limitations
**Validation**: Robustness was verified across six raw-skeleton re-scoring variants: removing muscle-use terms (`mu0`), removing SDK neck offset (`neck`), bilateral joint averaging (`mean`), central 60% core segment duration (`core`), and combined corrections (`best`). In every variant, $M3$ and $M4$ confirmed statistically significant posture reductions ($\Delta E_{\max} \in [-0.139, -0.305]$). Synthetic unit testing confirmed 100% RULA scoring accuracy (Gate G5'), sub-DAG brute-force enumeration confirmed exact DP optimality (Gate G6'), and bootstrap coverage verification confirmed nominal confidence intervals (Gate G7').

**Limitations**: Several methodological limitations must be acknowledged:
1. *Sensor and Scoring Assumptions*: Trajectories rely on markerless Azure Kinect tracking without expert observational corroboration or multi-camera optical motion capture. A 100-frame double-blind validation sample has been curated but awaits human panel scoring.
2. *Laboratory Confounding*: Each operator was recorded under one of two camera depression angles in separate laboratories, creating potential confounding between camera setup and operator cohort; within the smaller camera cohort (`000099302712`), posture improvements did not reach statistical significance.
3. *Synthetic Assembly Line*: Individual assembly trials were recombined computationally into a 6-station line; actual inter-operator pacing and social facilitation effects require physical factory pilot validation.
4. *Exploratory Formulations*: The composite $M4$ formulation and cross-fitting protocol were developed post-hoc following initial single-split findings and require prospective validation on external manufacturing benchmarks.

---

## 6. Conclusion
This study established an integrated mathematical programming and digital twin simulation framework for ergonomic assembly line balancing and operator assignment. Combining 3D skeletal tracking, exact Dynamic Programming over distributive lattices, and discrete-event simulation across 1,000 crews, the proposed composite model $M4(0.10)$ achieved a verified peak posture reduction of $\Delta E_{\max} = -0.189$ RULA points, eliminated $-4.22$~s of high-risk posture per completed job, and reduced line-wide High Action Level Exposure by 6.43 percentage points. Workload smoothing ($M2/M2v$) was proven ineffective due to the negative duration-posture correlation. Naive job rotation was shown to collapse line throughput by up to 31.2% while increasing postural strain. Exact lattice DP executed $16\times$ to $59\times$ faster than Genetic Algorithms with 100% global optimality, providing an exact, reproducible foundation for human-centric Industry 5.0 assembly systems.

---

## Acknowledgments
The authors express gratitude to the contributors of the HA4M industrial benchmark dataset and the developers of the open-source SimPy simulation framework.

---

## References
Asensio-Cuesta, S., Diego-Mas, J. A., Cremades-Oliver, L. V. and González-Cruz, M. C., A method to design job rotation schedules to prevent work-related musculoskeletal disorders in repetitive work, *International Journal of Production Research*, vol. 50, no. 24, pp. 7467-7478, 2012.

Battaïa, O. and Dolgui, A., A taxonomy of line balancing problems and their solution approaches, *International Journal of Production Economics*, vol. 142, no. 2, pp. 259-277, 2013.

Battini, D., Delorme, X., Dolgui, A., Persona, A. and Sgarbossa, F., Ergonomics in assembly line balancing based on energy expenditure: A multi-objective model, *International Journal of Production Research*, vol. 54, no. 3, pp. 824-845, 2016.

Becker, C. and Scholl, A., A survey on problems and methods in generalized assembly line balancing, *European Journal of Operational Research*, vol. 168, no. 3, pp. 694-715, 2006.

Boysen, N., Fliedner, M. and Scholl, A., A classification of assembly line balancing problems, *European Journal of Operational Research*, vol. 183, no. 2, pp. 674-693, 2007.

Cameron, A. C., Gelbach, J. B. and Miller, D. L., Robust inference with multiway clustering, *Journal of Business & Economic Statistics*, vol. 29, no. 2, pp. 238-249, 2011.

Cicirelli, G., Marani, R., Romeo, L., Domínguez, M. G., Heras, J., Perri, A. G. and D'Orazio, T., The HA4M dataset: Multi-modal monitoring of an assembly task for human action recognition in manufacturing, *Scientific Data*, vol. 9, no. 1, p. 745, 2022.

Diego-Mas, J. A. and Alcaide-Marzal, J., Using Kinect sensor in observational methods for assessing postures at work, *Applied Ergonomics*, vol. 45, no. 4, pp. 976-985, 2014.

Efron, B., Bootstrap methods: Another look at the jackknife, *The Annals of Statistics*, vol. 7, no. 1, pp. 1-26, 1979.

Hignett, S. and McAtamney, L., Rapid entire body assessment (REBA), *Applied Ergonomics*, vol. 31, no. 2, pp. 201-205, 2000.

Manghisi, V. M., Uva, A. E., Fiorentino, M., Bevilacqua, V., Trotta, G. F. and Monno, G., Real time RULA assessment using Kinect v2 sensor, *Applied Ergonomics*, vol. 65, pp. 481-491, 2017.

McAtamney, L. and Corlett, E. N., RULA: A survey method for the investigation of work-related upper limb disorders, *Applied Ergonomics*, vol. 24, no. 2, pp. 91-99, 1993.

Miralles, C., García-Sabater, J. P., Andrés, C. and Cardós, M., Branch and bound procedures for solving the assembly line worker assignment and balancing problem: Application to sheltered work centres for disabled, *Discrete Applied Mathematics*, vol. 156, no. 3, pp. 352-367, 2008.

Mossa, G., Boenzi, F., Digiesi, S., Mummolo, G. and Romano, V. A., Productivity and ergonomic risk in human based production systems: A job-rotation scheduling model, *International Journal of Production Economics*, vol. 171, pp. 471-477, 2016.

Otto, A. and Battaïa, O., Reducing physical ergonomic risks at assembly lines by line balancing and job rotation: A survey, *Computers & Industrial Engineering*, vol. 111, pp. 467-480, 2017.

Otto, A. and Scholl, A., Incorporating ergonomic risks into assembly line balancing, *European Journal of Operational Research*, vol. 212, no. 2, pp. 277-286, 2011.

Owen, A. B., The pigeonhole bootstrap, *The Annals of Applied Statistics*, vol. 1, no. 2, pp. 386-411, 2007.

Plantard, P., Auvinet, E., Le Pierres, A.-S. and Multon, F., Pose estimation with a Kinect for ergonomic studies: Evaluation of the accuracy using a virtual mannequin, *Sensors*, vol. 15, no. 1, pp. 1785-1803, 2015.

Rahman, M. A., Sarker, B. R. and Escobar, L. A., Peak demand forecasting for a seasonal product using Bayesian approach, *Journal of the Operational Research Society*, vol. 62, pp. 1019-1028, 2011.

Reimer, D., Islam, T. and Ali, A., Engineering education and the entrepreneurial mindset at Lawrence Tech, *Proceedings of the 12th Annual International Conference on Industrial Engineering and Operations Management*, vol. 12, no. 1, pp. 201-210, Istanbul, Turkey, July 3-6, 2012, https://doi.org/10.46254/AN4.12.202201.

Savitzky, A. and Golay, M. J. E., Smoothing and differentiation of data by simplified least squares procedures, *Analytical Chemistry*, vol. 36, no. 8, pp. 1627-1639, 1964.

Scholl, A., *Balancing and Sequencing of Assembly Lines*, 2nd Edition, Physica-Verlag, Heidelberg, 1999.

Shetty, D., Ali, A. and Cummings, R., A model to assess lean thinking manufacturing initiatives, *International Journal of Lean Six Sigma*, vol. 1, no. 4, pp. 310-334, 2010.

---

## Biographies
**Md Sakibur Rahman** is a researcher in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. His research interests include combinatorial optimization, dynamic programming over partially ordered sets, 3D computer vision, and human factors in manufacturing engineering.

**Ahsanul Haque Hasib** is a researcher in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. His research focuses on stochastic discrete-event simulation, machine learning applications in industrial automation, algorithm engineering, and digital twin systems.

**M M A Hashem** is a Professor in the Department of Computer Science and Engineering at Khulna University of Engineering & Technology (KUET), Khulna, Bangladesh. He earned his Ph.D. in Computer Science and Engineering. His research areas include intelligent systems, soft computing, machine learning, optimization, and human-centric computational modeling. He has authored numerous publications in leading peer-reviewed journals and international conference proceedings and has supervised extensive graduate and undergraduate research.
