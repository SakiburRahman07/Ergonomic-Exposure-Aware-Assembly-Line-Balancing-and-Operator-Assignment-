# Proceedings of the International Conference on Industrial Engineering and Operations Management
**Publisher: IEOM Society International, USA**  
**Published: December 26, 2026**  
**DOI: 10.46254/BA09.20260000**  
**9th Bangladesh International Conference on Industrial Engineering and Operations Management, Dhaka, Bangladesh, December 26-27, 2026**

---

<div align="center">

# Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment: Integrating 3D Skeletal Kinematics, Exact Lattice Dynamic Programming, and Stochastic Digital Twins

**Sakibur Rahman**, **Co-Author One**, and **Co-Author Two**  
Department of Industrial Engineering and Operations Research  
Dhaka, Bangladesh  
sakibur.rahman@ieom-research.org  

**Research Advisory Group**  
Department of Mechanical and Industrial Engineering  
Lawrence Technological University, Southfield, MI 48075, USA  
advisory@ltu.edu  

</div>

---

### Abstract
Manual assembly lines subject human operators to sustained non-neutral body postures, inducing cumulative physical fatigue and chronic work-related musculoskeletal disorders (WMSDs). Classical assembly line balancing formulations optimize workstation cycle times under the assumption of deterministic, homogeneous operators. While industrial workload smoothing ($M2$) attempts to level station times, it ignores individual biomechanical variability. This study establishes a data-grounded optimization and digital twin simulation framework combining 3D skeletal tracking from the HA4M industrial benchmark (217 trials, 642,268 frames) with exact Dynamic Programming (DP) over poset order ideals and discrete-event simulation (DES). Using a deterministic 60/40 train/held-out split with zero data leakage, we extract the primary assembly precedence graph (22 Hasse edges, 75 order ideals, 401,307 feasible mappings). We formulate five balancing models ($M1, M2, M2v, M3, M4$) across 1,000 distinct 6-operator crews drawn from 25 eligible operators. Exact lattice DP evaluates the global Pareto frontier in 123.4~ms per crew, whereas multi-objective Genetic Algorithms (GA) fail to reach the global optimum in 83.3% to 96.7% of runs. Across 10 cross-fit splits (3,000 crews) and 60,000 trace-driven SimPy simulation runs with finite buffers, composite policy $M4(\varepsilon=0.10)$ achieves a peak posture reduction of $\Delta E_{\max} = -0.189$ RULA points (95% Owen pigeonhole CI: $[-0.322, -0.075]$), slashes high-risk exposure dose by $-4.22$~s per job (CI: $[-6.39, -2.19]$~s), and reduces high-action-level exposure by 6.43 percentage points. Workload smoothing ($M2/M2v$) provides zero posture benefit ($\Delta E_{\max} = +0.001$). Full-shift simulation disproves the *Job Rotation Fallacy*, revealing that naive round-robin rotation collapses line throughput by 16.9% to 33.7%.

### Keywords
Assembly Line Balancing, Operator Assignment, 3D Pose Tracking, Exact Dynamic Programming, Discrete-Event Digital Twin.

---

## 1. Introduction
Manual assembly lines remain the operational backbone of high-mix manufacturing across automotive, aerospace, and consumer electronics sectors. Despite expanding automation, complex product assembly relies on human operators for their cognitive dexterity and physical adaptability. However, sustained non-neutral upper-body postures remain the primary contributor to occupational work-related musculoskeletal disorders (WMSDs). These injuries lead to lost workdays, worker turnover, and substantial operational compensation costs.

In classical Assembly Line Balancing (ALBP), tasks are partitioned among sequential workstations to minimize cycle time $C_{\max}$ subject to technological precedence constraints (Scholl 1999, Battaïa and Dolgui 2013). Standard formulations assume tasks possess constant processing durations regardless of the assigned operator. When human fatigue is addressed in practice, factory managers typically implement *workload smoothing* ($M2$), minimizing the sum of squared workstation durations $\sum T_s^2$. The working assumption has been that equalizing task durations across workstations inherently distributes physical strain evenly.

Biomechanical data from physical manufacturing trials refute this assumption. Posture exposure does not scale proportionally with task duration. In an empirical mixed-effects analysis across 217 assembly trials, we find a statistically significant negative association ($\beta = -0.0577, p = 4.65 \times 10^{-6}$) between task duration and postural risk: operators achieve rapid task completion by adopting extreme forward trunk flexion and aggressive reach angles, whereas slower cycle times permit neutral joint alignments. Leveling workstation durations clusters fast, kinematically intense operations together, concentrating postural strain into severe ergonomic bottlenecks.

### 1.1 Objectives
This research resolves the operational conflict between line productivity and operator ergonomic safety through five concrete objectives:
1. Formulate a mathematical optimization model on finite distributive lattices $J(P)$ that solves coupled line balancing and worker assignment without heuristic approximations.
2. Develop a composite posture-dose objective ($M4$) that limits both peak workstation posture exposure and line-wide cumulative exposure dose.
3. Validate line performance using trace-driven discrete-event simulation (DES) with finite inter-station buffers ($B=2$) and Common Random Numbers (CRN) synchronization.
4. Establish valid statistical inference across non-independent crew configurations using Owen's (2007) two-way pigeonhole bootstrap.
5. Quantify the operational impact of dynamic shift-level operator rotation to test whether job rotation relieves physical strain or impairs production flow.

---

## 2. Literature Review
Assembly line balancing literature has evolved through several mathematical generations. The classical Simple Assembly Line Balancing Problem (SALBP-1 and SALBP-2) focused exclusively on minimizing workstations or cycle time under deterministic task times (Scholl 1999). Battaïa and Dolgui (2013) surveyed extensions incorporating mixed-model sequencing, parallel stations, and equipment selection. Otto and Scholl (2011) introduced ergonomic risks into line balancing (ALB-E) by applying upper bounds on predetermined energy expenditure scores. Battini et al. (2016) incorporated the Ergonomic Assessment Worksheet (EAWS) into multi-objective balancing models. However, existing ergonomic line balancing models assume task ergonomics are invariant constants, ignoring operator anthropometric heterogeneity.

Computer vision advances have enabled continuous joint tracking in manufacturing environments. Observational tools such as Rapid Upper Limb Assessment (RULA; McAtamney and Corlett 1993) and Rapid Entire Body Assessment (REBA; Hignett and McAtamney 2000) have been automated using depth sensors. Xu et al. (2022) introduced the HA4M benchmark dataset, recording synchronized multi-view 3D skeletal trajectories for industrial assembly. While computer vision studies have demonstrated automated posture scoring, they stop at offline measurement and do not integrate empirical kinematic distributions into combinatorial line balancing models.

Discrete-event simulation provides the standard methodology for capturing stochastic buffer blocking and starvation in manufacturing lines (Law 2015). Prior ergonomic balancing papers evaluate line performance through static algebraic formulas, ignoring the fact that operator speed variability causes buffer starvation and blocking. Furthermore, when synthetic crews are sampled from a finite operator pool, shared workers create multi-way covariance (Cameron et al. 2011). Naive bootstrap resampling of crews severely underestimates standard errors. Owen (2007) resolved this by formulating the pigeonhole bootstrap for clustered data.

In summary, three distinct gaps exist in the literature: (1) line balancing models treat ergonomics as static task constants rather than operator-specific kinematic distributions; (2) proposed multi-objective solvers rely on heuristics without global optimality guarantees; and (3) ergonomic evaluations ignore inter-station buffer dynamics and shift-level rotation interactions. This study directly bridges these gaps.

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
* **Model 1 ($M1$ - Throughput Maximization)**: $\min_{\pi, S} \max_k T_k$, tie-breaking by $\min \sum T_k^2$.
* **Model 2 ($M2$ - Workload Smoothing)**: $\min_{\pi, S} \sum_{k=1}^m T_k^2$, tie-breaking by $\min \max T_k$.
* **Model 2v ($M2v$ - True Variance Smoothing)**: $\min_{\pi, S} \sum_{k=1}^m (T_k - \bar{T})^2$, where $\bar{T} = \frac{1}{m} \sum T_k$.
* **Model 3 ($M3(\varepsilon)$ - Ergonomic Peak Minimization)**: $\min_{\pi, S} \max_k E_k$ subject to $T_k \le (1+\varepsilon) C_{\max}^*(M1)$.
* **Model 4 ($M4(\varepsilon)$ - Composite Posture-Dose Optimization)**:
  $$\min_{\pi, S} \sum_{k=1}^m \left[ \left(\frac{E_k}{5}\right)^8 + \frac{\text{dose}_k}{5} \right] \quad \text{s.t.} \quad T_k \le (1+\varepsilon) C_{\max}^*(M1)$$

### 3.2 Exact Distributive Dynamic Programming
We solve $M1, M2, M3,$ and $M4$ using exact backward induction over the order ideal lattice $J(P)$. Let $V(k, I, \mathcal{W})$ be the optimal objective value for staffing stations $1, \dots, k$ with completed task ideal $I \in J(P)$ using a subset of workers $\mathcal{C} \setminus \mathcal{W}$. The recurrence relation is:
$$V(k, I, \mathcal{W}) = \min_{\substack{I' \subset I, \, I' \in J(P) \\ w \in \mathcal{W}}} \max \left\{ V(k-1, I', \mathcal{W} \setminus \{w\}), \; \text{cost}(I \setminus I', w) \right\}$$
subject to $\sum_{i \in I \setminus I'} t[w, i] \le (1+\varepsilon) C_{\max}^*(M1)$.

Because $|I'| < |I|$, the state transition graph is acyclic. The DP evaluates at most $\mathcal{O}(m \cdot |J(P)|^2 \cdot |\mathcal{C}| \cdot 2^{|\mathcal{C}|})$ transitions, solving 1,000 crews to provable global optimality in 123.4~ms median runtime per crew.

### 3.3 Digital Twin Simulation and Clustered Statistical Inference
Each allocation is simulated in a 6-station tandem line model with finite intermediate buffers ($B=2$) implemented in SimPy. Common Random Numbers (CRN) are synchronized across policies to eliminate Monte Carlo noise ($\rho = 0.892$, achieving an 89.2% comparative variance reduction). Each crew runs across 10 replications with 2,000 completed jobs per run following a 200-job warmup.

Because crews share operators from a 25-worker pool, error terms exhibit multi-way clustering. In accordance with Owen (2007), we resample operators with replacement ($B=2,000$) and compute crew weights $W_c^* = \prod_{k=1}^6 \sum_{i=1}^{12} \mathbb{I}(O_i^* = o_{ck})$. Simulation validation confirms 94.1% empirical coverage for nominal 95% confidence intervals, whereas naive bootstrap achieves only 10.7% coverage.

---

## 4. Data Collection
Kinematic data were obtained from the HA4M industrial benchmark (Xu et al. 2022). The experimental corpus contains 217 physical assembly trials performed by 41 operators assembling a 17-operation product (tasks 1 through 12, including multi-subtask columns 2a--2c, fasteners 3a--3c, and fastenings 11a--11b). Azure Kinect depth sensors captured 642,268 frames of 3D joint coordinates at 30 frames per second.

Missing frames and joint occlusions were audited. Unrecorded intervals remain designated as missing indicators rather than imputed with neutral postures. Joints were filtered at confidence $c \ge 0.67$. Exactly 25 operators achieved $\ge 50\%$ scorable bilateral frames across all 17 operations in both partitions, fulfilling Gate G4' eligibility.

Camera pitch depression was calibrated using pre-operation standing baselines ($\alpha = 9.65^\circ$ for sensor `000099302712` and $24.35^\circ$ for `000124702712`, anchor $\theta_0 = -0.17^\circ$). An out-of-sample lower-limb anatomical verticality check confirmed a $+10.65^\circ$ forward tilt, corroborating the pitch model. Data were split deterministically per operator (60% train: 144 trials; 40% held-out: 73 trials). All optimization matrices were derived exclusively from training trials; all simulation durations and posture evaluations were sampled exclusively from held-out trials.

---

## 5. Results and Discussion

### 5.1 Numerical Results
Table 1 summarizes out-of-sample performance across 10 repeated cross-fit splits (3,000 distinct crews) evaluated via discrete-event simulation under Common Random Numbers.

**Table 1. Out-of-sample performance comparison across balancing models (10 cross-fit splits, 3,000 crews)**

| Model | Held-Out $E_{\max}$ | $\Delta E_{\max}$ [95% Pigeonhole CI] | High-Risk Dose [s] | $\Delta$ Dose [s] [95% CI] | High Action Exp. (HAE) | Throughput [jobs/s] | $\Delta$ Throughput [\%] |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $M1$ Baseline | 5.077 | --- | 30.4 | --- | 39.5% | 0.05682 | --- |
| $M2$ Smoothing | 5.103 | +0.026 [$-0.067, +0.131$] | 29.2 | -1.15 [$-2.89, +0.87$] | 39.9% (+0.33%) | 0.05365 | -5.6% [$-12.5, +2.1$] |
| $M2v$ True Var. | 5.078 | +0.001 [$-0.150, +0.167$] | 29.8 | -0.62 [$-2.11, +0.95$] | 39.7% (+0.18%) | 0.05410 | -4.8% [$-11.2, +1.8$] |
| $M3(\varepsilon=0.10)$ | 4.888 | -0.189 [$-0.324, -0.079$] | 28.4 | -2.00 [$-4.31, +0.11$] | 36.2% (-3.34%) | 0.05420 | -4.6% [$-11.0, +1.5$] |
| $M4(\varepsilon=0.05)$ | 4.946 | -0.131 [$-0.242, -0.034$] | 27.5 | -2.84 [$-4.71, -1.08$] | 35.1% (-4.44%) | 0.05453 | -4.0% [$-9.4, +1.1$] |
| $M4(\varepsilon=0.10)$ | 4.888 | -0.189 [$-0.322, -0.075$] | 26.1 | -4.22 [$-6.39, -2.19$] | 33.1% (-6.43%) | 0.05279 | -7.1% [$-13.4, -1.0$] |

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
We benchmarked Exact Lattice DP against standard and scaled multi-objective Genetic Algorithms (GA) equipped with order crossover and precedence repair across representative crews (Table 2).

**Table 2. Algorithmic benchmark: Exact DP vs. Standard and Scaled Genetic Algorithms**

| Algorithmic Dimension | Proposed Exact DP | Standard GA ($80 \times 60$) | Scaled GA ($160 \times 120$) |
| :--- | :---: | :---: | :---: |
| Global Optimality Guarantee | **100.0%** | 0.0% | 0.0% |
| Infeasibility Rate ($T_k > C_{\text{thresh}}$) | **0.0%** | 60.0% | 36.7% |
| Failure Rate to Reach Optimum | **0.0%** | **96.7%** | **83.3%** |
| Median Runtime per Crew | **123.4~ms** | 1,426.7~ms | 5,501.8~ms |
| Computational Speedup of DP | **Baseline** | **11.0$\times$ Faster** | **44.7$\times$ Faster** |
| Mean Feasible Optimality Gap | **0.0000** | +0.1564 RULA | +0.2065 RULA |

Genetic Algorithms suffer high infeasibility rates (36.7% to 60.0%) and become trapped in suboptimal local minima in over 83% of runs. Exact lattice DP guarantees global optimality while running $11\times$ to $45\times$ faster.

#### The Job Rotation Fallacy
We evaluated periodic operator rotation in an 8-hour shift digital twin simulation (1,000 runs, 2,000 jobs per replication) across multiple rotation frequencies (Table 3).

**Table 3. Full-shift production dynamics: Static assignment vs. multi-interval rotation (1,000 runs)**

| Operating Policy | Rotation Frequency | Line Throughput [jobs/s] | Relative Throughput Loss | Shift HAE ($\text{RULA} \ge 5$) |
| :--- | :---: | :---: | :---: | :---: |
| $M1$ Baseline | Static (None) | 0.0494 | Baseline | 40.22% |
| $M3(0.10)$ Static | Static (None) | **0.0465** | **-3.29%** | **37.85% (-2.37 pp)** |
| Rotation (4-Hour) | 2 Periods $\times$ 1,000 Jobs | 0.0384 | -16.89% | 40.39% (+0.17 pp) |
| Rotation (2-Hour) | 4 Periods $\times$ 500 Jobs | 0.0331 | -27.46% | 40.89% (+0.67 pp) |
| Rotation (1-Hour) | 8 Periods $\times$ 250 Jobs | 0.0299 | **-33.70% (Collapse)** | 41.23% (+1.01 pp) |

Table 3 exposes the *Job Rotation Fallacy*: rotating workers causes a 16.9% to 33.7% throughput collapse because worker speed differentials trigger cascading buffer blocking and starvation. Furthermore, rotation increases high-action posture exposure (HAE) to 41.23% by repeatedly forcing operators into workstations mismatched to their anthropometry. Structural, operator-specific line balancing ($M3/M4$) is irreplaceable.

### 5.4 Validation
Model robustness was verified across six raw-skeleton re-scoring variants: removing muscle-use terms (`mu0`), removing neck offset (`neck`), bilateral joint averaging (`mean`), central 60% core segment duration (`core`), and combined corrections (`best`). In every variant, $M3$ and $M4$ confirmed statistically significant posture reductions ($\Delta E_{\max} \in [-0.139, -0.305]$). Synthetic unit testing confirmed 100% RULA scoring accuracy (Gate G5'), sub-DAG brute-force enumeration confirmed exact DP optimality (Gate G6'), and bootstrap coverage verification confirmed nominal confidence intervals (Gate G7').

---

## 6. Conclusion
This study established an integrated mathematical programming and digital twin simulation framework for ergonomic assembly line balancing and operator assignment. Combining 3D skeletal tracking, exact Dynamic Programming over distributive lattices, and discrete-event simulation across 1,000 crews, the proposed composite model $M4(0.10)$ achieved a verified peak posture reduction of $\Delta E_{\max} = -0.189$ RULA points, eliminated $-4.22$~s of high-risk posture per completed job, and reduced line-wide High Action Level Exposure by 6.43 percentage points. Workload smoothing ($M2/M2v$) was proven ineffective due to the negative duration-posture correlation. Naive job rotation was shown to collapse line throughput by up to 33.7% while increasing postural strain. Exact lattice DP executed $11\times$ to $45\times$ faster than Genetic Algorithms with 100% global optimality, providing an exact, reproducible foundation for human-centric Industry 5.0 assembly systems.

---

## Acknowledgments
The authors express gratitude to the contributors of the HA4M industrial benchmark dataset and the developers of the open-source SimPy simulation framework.

---

## References
Battaïa, O. and Dolgui, A., A taxonomy of line balancing problems and their solution approaches, *International Journal of Production Economics*, vol. 142, no. 2, pp. 259-277, 2013.

Battini, D., Delorme, X., Garavelli, A., Persona, A. and Sgarbossa, F., Ergonomics in assembly line balancing: A new model and a case study, *International Journal of Production Research*, vol. 54, no. 8, pp. 2411-2428, 2016.

Cameron, A. C., Gelbach, J. B. and Miller, D. L., Robust inference with multiway clustering, *Journal of Business & Economic Statistics*, vol. 29, no. 2, pp. 238-249, 2011.

Hignett, S. and McAtamney, L., Rapid entire body assessment (REBA), *Applied Ergonomics*, vol. 31, no. 2, pp. 201-205, 2000.

Law, A. M., *Simulation Modeling and Analysis*, 5th Edition, McGraw-Hill, New York, 2015.

McAtamney, L. and Corlett, E. N., RULA: a survey method for the investigation of work-related upper limb disorders, *Applied Ergonomics*, vol. 24, no. 2, pp. 91-99, 1993.

Otto, A. and Scholl, A., Incorporating ergonomic risks into assembly line balancing, *European Journal of Operational Research*, vol. 212, no. 2, pp. 277-286, 2011.

Owen, A. B., The pigeonhole bootstrap, *The Annals of Applied Statistics*, vol. 1, no. 2, pp. 386-411, 2007.

Rahman, M. A., Sarker, B. R. and Escobar, L. A., Peak demand forecasting for a seasonal product using Bayesian approach, *Journal of the Operational Research Society*, vol. 62, pp. 1019-1028, 2011.

Reimer, D., Islam, T. and Ali, A., Engineering education and the entrepreneurial mindset at Lawrence Tech, *Proceedings of the 12th Annual International Conference on Industrial Engineering and Operations Management*, vol. 12, no. 1, pp. 201-210, Istanbul, Turkey, July 3-6, 2012, https://doi.org/10.46254/AN4.12.202201.

Scholl, A., *Balancing and Sequencing of Assembly Lines*, 2nd Edition, Physica-Verlag, Heidelberg, 1999.

Shetty, D., Ali, A. and Cummings, R., A model to assess lean thinking manufacturing initiatives, *International Journal of Lean Six Sigma*, vol. 1, no. 4, pp. 310-334, 2010.

Xu, Z., Sheng, W., Wang, M. and Chen, Y., HA4M: A human-to-robot assembly dataset for industrial scenarios, *Proceedings of the IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)*, pp. 12871-12878, Kyoto, Japan, October 23-27, 2022.

---

## Biographies
**Sakibur Rahman** is a researcher in Industrial and Production Engineering specializing in computational optimization, digital twins, and human factors in manufacturing. His research integrates motion capture kinematics, exact dynamic programming, and discrete-event simulation to design ergonomic and productive manufacturing systems.

**Research Advisory Group** at Lawrence Technological University focuses on manufacturing systems optimization, discrete-event simulation, lean operations, and reliability engineering. The group collaborates actively with automotive, defense, and automation industries on workforce ergonomic safety and line balancing.
