# Mathematical audit of the four Q6 monitoring suites

**Date:** 30 November 2026  
**Scope:** mathematical reconstruction of the code merged in PR #631 and PR #633.  
**Status:** independent audit draft. It does not claim that every implementation detail has already been formally proved or physically validated.

## 0. Epistemic contract

This dossier separates five kinds of evidence:

1. **Theorem/proof:** follows from stated mathematical hypotheses by derivation.
2. **Exact certificate:** finite integer/rational computation, reproducible without floating-point rank decisions.
3. **Numerical regression:** floating-point computation with tolerances and specified software/runtime.
4. **Statistical diagnostic:** an estimator or screening rule whose inferential validity requires stochastic assumptions.
5. **Physical validation:** requires a specified physical model, observables, units, thermodynamic state and independent experiment/simulation.

A passing unit test is evidence for the implementation of a stated finite calculation. It is not, by itself, a proof of a theorem, a guarantee of statistical generalization, a physical measurement, or a blockchain validity/security certificate.

The four components are: **(I) Q6 cellular Hodge**, **(II) Green–Kubo and block-bootstrap plateau screening**, **(III) Koopman/EDMD**, and **(IV) anomaly-monitoring and event evaluation**.

---

# I. Q6 cubical chain complex and cellular Hodge theory

## I.1 Cells and dimensions

Let I=[0,1] be the unit interval as a one-dimensional CW complex, with two vertices and one oriented edge. The six-dimensional cube is Q6=I^6. A k-cell is specified by choosing k free coordinate directions and fixing each of the other 6-k coordinates to either 0 or 1. Therefore
\[
N_k=\binom{6}{k}2^{6-k}.
\]
In particular,
\[
N_0=2^6=64,\quad N_1=6\,2^5=192,\quad
N_2=\binom62 2^4=240,\quad N_3=\binom63 2^3=160.
\]
This proves the counts used by Q6-01. It also explains why the monitoring complex is specifically the 2-skeleton: it retains C0,C1,C2, but omits C3 and higher cells.

## I.2 Orientation and the boundary formula

Order the coordinate directions 1<...<6. If a k-cell has free directions i1<...<ik, orient it by dx_i1 wedge ... wedge dx_ik. Its cellular boundary is
\[
\partial_k [i_1,\ldots,i_k]
 =\sum_{r=1}^k(-1)^{r-1}
 \bigl([x_{i_r}=1]-[x_{i_r}=0]\bigr),
\]
with all other free directions and fixed coordinates retained.

For two distinct directions i_r,i_s, the codimension-two face obtained by fixing both coordinates occurs twice in ∂_{k-1}∂_k: once by fixing i_r first and then i_s, and once in the reverse order. The two coefficients differ by one transposition in the alternating sign, hence cancel. Every codimension-two face is obtained in exactly these two orders. Thus
\[
\boxed{\partial_{k-1}\partial_k=0.}
\]
In matrix notation this is B_{k-1}B_k=0. For the edge/face boundary matrices this gives B1 B2=0, the exact integer identity in Q6-05. The analogous identity B2 B3=0 is checked by the independent degree-three audit.

The entries 0,±1 and the two positive/two negative entries in each square boundary follow from this orientation convention (Q6-03/04); they are not independent physical assumptions.

## I.3 Exact ranks and Betti numbers

The rank statements can be derived without a floating-point SVD.

Over a field F, the cellular chain complex of Q6 is the tensor product of six copies of the interval chain complex. The interval has
\[
0\longrightarrow F
\xrightarrow{\partial_1}
F^2\longrightarrow0,\qquad
\partial_1(e)=v_1-v_0.
\]
Its only homology is one-dimensional in degree zero: ker ∂1=0 and F^2/im ∂1 is isomorphic to F. Since tensor products of chain complexes over a field obey the Künneth formula, the product cube has
\[
H_0(Q_6;F)\cong F,\qquad H_k(Q_6;F)=0\quad(k>0).
\]
The graph Q6^(1) is connected, so
\[
\operatorname{rank}B_1=N_0-\beta_0=64-1=63.
\]
Adding cells of dimension 3 cannot change H1, so the 2-skeleton also has β1=0. Rank-nullity gives
\[
\operatorname{rank}B_2
=\dim\ker B_1-\beta_1
=(192-63)-0=129.
\]
For the full cube, β2=0, and hence
\[
\operatorname{rank}B_3=\dim\ker B_2=240-129=111.
\]
For the 2-skeleton there are no 3-cells in its chain complex, so its second Betti number is instead
\[
\beta_2(Q_6^{(2)})=\dim\ker B_2=240-129=111.
\]
Thus
\[
\boxed{(\beta_0,\beta_1,\beta_2)_{Q_6^{(2)}}=(1,0,111)}
\]
while the full six-cube has zero higher Betti numbers. These are not contradictory: the 111 two-dimensional cycles are filled by 3-cells in the full cube.

The rank values 63,129,111 therefore have a topological derivation. The independent script audits/q6_face_cochain_green_kubo.py also computes the ranks by sparse rational Gaussian elimination (Fraction) and checks both boundary compositions exactly. In contrast, calls to numpy.linalg.matrix_rank in tests are floating-point cross-checks, not exact certificates. The proof and exact rational audit are the primary evidence; floating-point rank checks are secondary.

## I.4 Discrete Hodge decomposition

Equip each cellular chain/cochain space with the standard Euclidean inner product in the declared oriented basis. On edge cochains f in C1(Q6;R), define
\[
\Delta_1=B_1^\top B_1+B_2B_2^\top.
\]
For every f,
\[
\langle f,\Delta_1f\rangle
=\|B_1f\|_2^2+\|B_2^\top f\|_2^2\ge0.
\]
Therefore Δ1 is symmetric positive semidefinite (Q6-08).

The chain identity implies
\[
\operatorname{im}B_1^\top\perp\operatorname{im}B_2,
\]
because <B1^T u,B2 v>=<u,B1 B2 v>=0. Moreover
\[
\ker\Delta_1=\ker B_1\cap\ker B_2^\top.
\]
In finite dimension,
\[
\boxed{C^1
=\operatorname{im}B_1^\top
\oplus\operatorname{im}B_2
\oplus\ker\Delta_1.}
\]
These are respectively exact/gradient, coexact/curl, and harmonic components. This is the finite-dimensional discrete Hodge theorem. The dimensions of the harmonic spaces equal the Betti numbers for the corresponding finite complex with this inner product.

For the full Q6 2-skeleton, β1=0, so ker Δ1={0}. If faces are masked, the new complex has fewer 2-cells; its first homology can become nonzero, and the harmonic edge component can therefore be nonzero. Q6-10 uses the perimeter of a square without its filling face: its single independent cycle gives β1=1.

The SVD projectors in hodge_features are numerical realizations of the orthogonal projections onto im B1^T and im B2. The rank tolerance is a numerical parameter; it does not replace the exact rank proof above. The returned harmonic component is the complement after these two orthogonal projections.

## I.5 Orientation-gauge covariance

Reversing selected edge orientations is represented by S=diag(s_e), s_e in {-1,+1}. The same chain complex in the new edge basis has
\[
B'_1=B_1S,\qquad B'_2=SB_2.
\]
Consequently
\[
\Delta'_1=(B'_1)^\top B'_1+B'_2(B'_2)^\top
=S\Delta_1S.
\]
Since S^T=S and S^2=I, this is an orthogonal similarity transformation. Thus the spectrum is invariant. This proves the mathematical content of Q6-09.

### Q6 test-to-proof crosswalk

| Test | Mathematical statement | What passing does not prove |
|---|---|---|
| Q6-01 | N0=64,N1=192,N2=240 from cell counting | No physical interpretation of Q6 |
| Q6-02 | Each cube vertex has degree 6 | No dynamics or security |
| Q6-03 | Oriented square boundary has two +1, two -1 incidences | No uniqueness of a physical orientation |
| Q6-04 | Boundary matrices have integer entries in {0,±1} and declared dimensions | No exact rank by itself |
| Q6-05 | B1 B2=0 in exact integer arithmetic | No guarantee arbitrary imported data are a valid complex |
| Q6-06 | Ranks 63,129 | Floating matrix_rank is not an exact certificate; cite tensor-product proof/rational audit |
| Q6-07 | 2-skeleton Betti vector (1,0,111), cross-checked against B3 rank | Do not call β2=111 logical qubits |
| Q6-08 | Δ1 symmetric PSD and Hodge energies nonnegative | No continuum Hodge-star metric or physical energy law |
| Q6-09 | Edge-orientation changes preserve the spectrum | No invariance under arbitrary geometric deformation |
| Q6-10 | Unfilled square has β1=1 | No claim about arbitrary masked Q6 subcomplexes |

---

# II. Green–Kubo, finite-time integration and block-bootstrap plateau screening

## II.1 Physical Green–Kubo identity and its hypotheses

For an equilibrium system at temperature T, let P_xy(t) be an intensive off-diagonal microscopic pressure/stress component, with its equilibrium mean removed:
\[
\delta P_{xy}(t)=P_{xy}(t)-\langle P_{xy}\rangle.
\]
Under equilibrium statistical mechanics, linear response, suitable stationarity/ergodicity and integrability of the stress autocorrelation, the shear viscosity is
\[
\boxed{\eta
=\frac{V}{k_BT}\int_0^\infty
\langle\delta P_{xy}(t)\delta P_{xy}(0)\rangle\,dt.}
\]
The equivalent formula uses the extensive momentum flux Π_xy=V P_xy with prefactor 1/(V k_B T). One must not mix the intensive and extensive conventions. The formula is a linear-response relation between a transport coefficient and the equilibrium correlation of its conjugate flux; it is not a definition of viscosity for an arbitrary scalar time series.

The finite-time estimator implemented in green_kubo_viscosity first demeans the supplied one-dimensional series p_0,...,p_{N-1}, computes
\[
\widehat C_\ell
=\frac{1}{N-\ell}\sum_{j=0}^{N-\ell-1}
(p_{j+\ell}-\bar p)(p_j-\bar p),
\]
and uses the trapezoidal rule
\[
\widehat I_L
=\Delta t\left[
\frac12\widehat C_0+
\sum_{\ell=1}^{L-1}\widehat C_\ell+
\frac12\widehat C_L
\right],
\qquad
\widehat\eta_L=\frac{V}{k_BT}\widehat I_L.
\]
This is a finite-sample, finite-cutoff estimator. It is not the infinite-time integral unless a separate convergence argument or validated physical plateau justifies that approximation.

**Important code boundary:** the function checks that a finite 1-D array is supplied, that the lag is admissible and that Δt,V,T,k_B are positive. It cannot determine whether the array really is a microscopic stress tensor component, whether it has the correct units, whether the stress is intensive, whether the trajectory is equilibrated, or whether the ensemble and dynamics satisfy linear-response assumptions. GK-P08 proves only input rejection/acceptance behavior for this API, not the physical identity of the input.

## II.2 Cumulative integral and plateau screening

Define the cumulative estimate
\[
\widehat\eta(t_L)=\frac{V}{k_BT}
\int_0^{t_L}\widehat C(t)\,dt.
\]
A plateau is a finite interval on which this cumulative curve is approximately stable. In the implementation, a candidate window W=[i,j) is screened by
\[
R(W)=\frac{\max_{k\in W}y_k-\min_{k\in W}y_k}
{\max(|\operatorname{median}_{k\in W}y_k|,\epsilon)}
\]
and
\[
S(W)=\frac{|\widehat b_W|(t_{j-1}-t_i)}
{\max(|\operatorname{median}_{k\in W}y_k|,\epsilon)},
\]
where b_W is the least-squares slope of y against time on the window. A candidate is retained when R(W) and S(W) are below the supplied relative limits.

plateau_window_report then:
1. retains inclusion-maximal candidate windows to avoid bootstrapping every nested subwindow;
2. divides each candidate into adjacent, non-overlapping chunks of min_points and counts the longest consecutive run of stable chunks;
3. applies the circular moving-block bootstrap to the values of the cumulative-integral curve inside the candidate window for each usable block length;
4. calculates the percentile interval for the mean of those window values;
5. accepts a candidate only if the persistence count is at least persistence_windows and every relative interval width is below ci_relative_limit.

This is a transparent screening rule. It is not a theorem that the infinite-time integral converges, that the system is at equilibrium, or that the selected plateau is the correct physical viscosity.

**Inferential limitation:** the bootstrap interval currently computed is an interval for the mean of cumulative-integral values within a selected window. It is not automatically a confidence interval for η_infinity, the terminal value of the cumulative integral, nor for the physical transport coefficient. The output should call it a *window-mean stability interval*, unless the estimator is changed and separately justified.

## II.3 Circular moving-block bootstrap

For observations x_0,...,x_{n-1} and block length b, the code chooses m=ceil(n/b) start indices uniformly and independently from {0,...,n-1}, takes circular blocks
\[
(x_s,x_{s+1},\ldots,x_{s+b-1})\quad(\text{indices mod }n),
\]
concatenates them and truncates to length n. The bootstrap statistic is the resampled sample mean. Repeating this B times yields percentile limits from the empirical bootstrap distribution.

The resampling construction is exact as an algorithm. Its use for inferential confidence intervals requires assumptions: typically stationarity and sufficiently weak dependence/mixing, with a block length that grows with sample size but remains small relative to n, e.g. b→infinity, b/n→0, under conditions appropriate to the statistic. A fixed grid such as (4,8,16) and a finite number of replicates is a sensitivity analysis, not an asymptotic consistency proof. Circular wrap-around is a resampling convention; it does not assert that the observed physical trajectory is periodic.

The AR(1) tests GK-P04/05 demonstrate on selected seeded examples that the block-bootstrap interval can be wider than the iid-bootstrap interval and that block-length sensitivity is reported. They do not prove this inequality for all dependent processes.

## II.4 Counterexample: local flatness does not imply convergence

Let y(t)=t, a strictly increasing unbounded cumulative curve. On a late window [T,T+L],
\[
\frac{\operatorname{range}(y)}{|\operatorname{median}(y)|}
\sim\frac{L}{T+L/2}\longrightarrow0
\quad\text{as }T\to\infty
\]
for fixed L. The normalized slope statistic has the same order. Thus a monotone linear drift can satisfy any fixed positive relative-flatness threshold on a sufficiently late fixed-width window, even though no finite plateau exists.

The existing GK-P03 exponential-growth test does not catch this counterexample. An adversarial regression must include linear drift at late times and a slowly varying unbounded curve. This is a genuine limitation of the relative criteria, not a reason to relabel a failed test as success.

### GK-P test-to-proof crosswalk

| Test | What is actually checked | What it does not prove |
|---|---|---|
| GK-P01 | Synthetic exponential correlation has known finite integral; screening finds a candidate near the analytic value | Physical GK validity or asymptotic convergence |
| GK-P02 | A synthetic constant tail is accepted | That real trajectories reach equilibrium |
| GK-P03 | One exponential-growth curve is rejected | Rejection of linear/slow drift or all nonstationarity |
| GK-P04 | One seeded AR(1) has wider block than iid interval | Universal superiority or bootstrap consistency |
| GK-P05 | One seed shows sensitivity to block length and reports it | Optimal block length or valid coverage |
| GK-P06 | Two scalar channels remain distinct; matrix input is rejected | Correct tensorial GK implementation |
| GK-P07 | Deterministic output does not depend on unrelated RNG use or labels | Independence from all held-out/test information in the caller |
| GK-P08 | Missing/nonfinite/short stress input is rejected | That supplied values are physically meaningful stress |

The current causal_green_kubo routine in q6_dynamical_monitor.py is a six-channel finite-history lag-correlation/memory descriptor. It is not the physical viscosity estimator. It demeans using the supplied history as a whole and should not be described as a strictly online causal filter unless its use is restricted to past-only windows.

---

# III. Koopman observables and EDMD

## III.1 Koopman operator and finite dictionary

Let F:X→X be a discrete-time state map. The Koopman operator acts on scalar observables g:X→C by
\[
(\mathcal K g)(x)=g(F(x)).
\]
Choose a finite dictionary Ψ(x)=(ψ_1(x),...,ψ_p(x))^T. EDMD seeks a finite matrix K such that
\[
\Psi(F(x))\approx K\Psi(x).
\]
For training transitions x_0,...,x_M, form row matrices
X_{j,:}=Ψ(x_j)^T and Y_{j,:}=Ψ(x_{j+1})^T. The ridge least-squares problem is
\[
\min_A\|XA-Y\|_F^2+\lambda\|A\|_F^2,
\]
whose normal-equation solution for λ>0 is
\[
A=(X^\top X+\lambda I)^{-1}X^\top Y.
\]
The implementation stores K=A^T, so that the column-observable convention is Ψ(x_{t+1})≈KΨ(x_t). This transpose convention must be preserved when interpreting eigenvectors.

With control/input features u_t, the regression is Y≈XA+UB, and the state-observable map and input map are the corresponding transposed blocks. Ridge regularization makes the finite-dimensional solve well-defined for λ>0; it does not guarantee that the chosen dictionary is Koopman-invariant or that the resulting eigenvalues approximate the true Koopman spectrum.

## III.2 Training-only scaling and chronological holdout

fit_edmd fixes a chronological cut before fitting the robust center/scale. The normalization statistics use only z_0,...,z_cut. The EDMD regression uses transitions before the cut; the residual calibration uses later transitions. This avoids direct leakage of held-out feature values into the fitted center and scale.

However, if successive z_t are overlapping windows or include a memory vector built from a long history, a chronological split alone does not ensure statistical independence between train and held-out data. A purge gap at least as large as the maximum feature memory/window overlap must be enforced by the data-preparation layer. The current function has no explicit purge_gap parameter, so this is a caller-side contract, not an API-enforced property.

## III.3 Eigenfunction residuals

If K^T w=λw, then the linear observable φ_w(x)=w^T Ψ(x) is an approximate Koopman eigenfunction:
\[
\varphi_w(F(x))-\lambda\varphi_w(x)\approx0.
\]
For held-out transitions, the code computes a normalized residual of the form
\[
r_w=
\frac{\|Y_{\rm val}w-\lambda X_{\rm val}w-\text{input contribution}\|_2}
{\|X_{\rm val}w\|_2+\epsilon}.
\]
The empirical quantile of these residuals is used as a calibration threshold τ_res. This is an empirical threshold for the selected finite dictionary and trajectory, not a residual bound valid for all states, not a spectral perturbation theorem, and not a formal ResDMD certificate.

The EDMD convergence literature gives operator/Galerkin convergence under sampling and function-space hypotheses; it does not imply convergence for an arbitrary finite feature dictionary or arbitrary nonstationary data. The Q6 dictionary's selected coordinates, squares, signed logarithms and optional De Aquino block are a modelling choice. No theorem currently proves that this dictionary spans an invariant subspace or that the De Aquino features correspond to an established physical law.

## III.4 Koopman channel aggregation

For nonnegative normalized component scores s=(s_pred,s_spec,s_drift) and weights w_i≥0, sum_i w_i=1, define
\[
A=\sum_iw_i s_i,\qquad c_i=w_i s_i.
\]
If A>0, attribution shares are q_i=c_i/A and sum_i q_i=1. If A=0, the implementation returns all shares zero to avoid division by zero. The optional bounded score is
\[
A_\kappa=1-e^{-\kappa A},\qquad \kappa>0.
\]
It satisfies 0≤Aκ<1 and dAκ/dA=κe^{-κA}>0, so it is a monotone compression, not a calibrated probability. The weights and contribution decomposition preserve channel attribution; they do not prove causal attribution of an anomaly.

### EDMD/Koopman audit obligations

- Check the regression convention and transpose at every eigenpair calculation.
- Report dictionary size, condition number, ridge parameter and sensitivity to dictionary changes.
- Report eigenvector/eigenfunction conditioning; nonnormal matrices can have highly sensitive eigenvalues/eigenvectors.
- Keep training, calibration and final test trajectories disjoint with a purge gap appropriate to feature memory.
- Treat held-out residuals as empirical diagnostics; do not call them formal ResDMD certificates without the required operator-norm/residual machinery.

---

# IV. Monitoring, calibration and event metrics

## IV.1 Robust normalization and the two distinct thresholds

For training-normal observations x_1,...,x_n, define
\[
m=\operatorname{median}(x),\quad
s_{\rm MAD}=1.4826\,\operatorname{median}|x_i-m|,
\]
and
\[
s_{\rm IQR}=0.7413\,(Q_{0.75}-Q_{0.25}).
\]
The implementation chooses MAD, IQR or their maximum (hybrid), then applies the positive scale floor s=max(s_raw,σ_min). A normalized one-sided score is
\[
z_t=\max\left(0,\frac{x_t-m}{s}\right).
\]
This construction is deterministic given the training sample and method. The numerical constants are normal-consistency factors for Gaussian data; they do not make the underlying signal Gaussian.

The spectral excess threshold is a different operation. For nonnegative modal weights a_j and residuals r_j,
\[
S_{\rm spec}
=\frac{\sum_j a_j(r_j-\tau_{\rm res})_+}
{\sum_j a_j+\epsilon}.
\]
Thus τ_res determines which residual excesses enter the numerator; σ_min lower-bounds the scale in the subsequent normalization. They must be calibrated and reported separately. Increasing the floor cannot be described as changing the residual-exceedance set.

The joint sweep obtains τ_res from training-normal residual quantiles, constructs the raw spectral score, fits center/scale on training-normal values and evaluates frozen candidates on validation-normal and validation-perturbation data. It does not accept a final-test argument. This is a useful API design, but it does not prevent a caller from accidentally passing contaminated data as training-normal; provenance and split enforcement remain responsibilities of the orchestration layer.

## IV.2 Load-conditioned normalizers

Training load values are partitioned by empirical quantile edges. For each signal channel and bin, robust center/scale statistics are estimated from training-normal observations only. Empty bins use global training statistics. Sparse bins use
\[
\gamma_n=\frac{n}{n+\kappa},\qquad
m_b=\gamma_n m_b^{\rm local}+(1-\gamma_n)m^{\rm global},
\]
\[
s_b=\gamma_n s_b^{\rm local}+(1-\gamma_n)s^{\rm global}.
\]
For n=0, the implementation uses the explicit global fallback. This is a shrinkage rule, not a Bayesian posterior unless a probabilistic model/prior is specified. The chosen κ, bin count and minimum count are hyperparameters and must be selected without final-test feedback.

## IV.3 Alarm confirmation and latching

Let u_t=1{s_t>θ}, and let m≥1 be the confirmation count. Define the run length
\[
r_t=\begin{cases}
r_{t-1}+1,&u_t=1,\\
0,&u_t=0.
\end{cases}
\]
The confirmed alarm is a_t=1{r_t≥m}. This is causal: a_t depends only on s_0,...,s_t. The implementation's active flag remains true after confirmation until the first subthreshold score, which resets the run and alarm. For any two sequences agreeing through time T, their alarm masks agree through T. This is the formal statement behind MON-02.

Caution: the MON-02 test currently perturbs only the future values passed to confirmed_alarm_mask. It proves the recurrence is causal, not that every upstream feature generator (Hodge, GK, Koopman, load binning, smoothing, normalization) is causal. That requires an end-to-end future-perturbation test on the raw trajectory and full pipeline.

## IV.4 Threshold calibration and finite-sample false-alarm control

calibrate_alarm_threshold returns the empirical (1-α)-quantile of validation-normal scores using NumPy's method="higher". This freezes a threshold based on normal validation data. It does not by itself guarantee an out-of-sample false-positive probability at most α, particularly with temporal dependence, distribution shift or a small calibration sample.

Under exchangeability, a finite-sample conformal upper-tail threshold can be based on the order statistic with index
\[
k=\left\lceil(n+1)(1-\alpha)\right\rceil,
\]
with threshold +infinity if k>n, and alarm rule s_new>q_(k). Even this guarantee requires exchangeability between calibration and future normal scores; time-series dependence generally requires block/conformal methods and additional assumptions. The current quantile method should therefore be described as empirical validation quantile calibration, not conformal FPR control.

## IV.5 FPR, FAR, detection delay and lead time

Let a_t in {0,1} be the confirmed alarm mask, and let R be a subset of windows in a declared normal regime. The implementation reports window-level false-positive occupancy
\[
\operatorname{FPR}(R)=
\frac{\sum_{t\in R}a_t}{|R|}.
\]
It separately counts contiguous alarm episodes after applying the selected merge_gap convention and reports
\[
\operatorname{FAR}_{1000}
=1000\frac{N_{\rm false\ alarm\ episodes}}{N_{\rm normal\ windows}}.
\]
These two quantities are not interchangeable: FPR is the fraction of normal windows flagged, while FAR is an episode count normalized by exposure.

For a labelled event with onset t0 and end t1, the first alarm in the event window is
\[
t_a=\min\{t\in[t_0,t_1]:a_t=1\}.
\]
If no such t exists, the event is missed. Otherwise TTD=t_a-t0 and TTD_seconds=(t_a-t0)Δt. If an independently defined reference time t_ref is supplied, lead time is t_ref-t_a. It must not be inferred from the alarm itself.

The metric implementation is deterministic given scores, labels, events and parameters. Its interpretation depends on correct event annotations, a declared sampling interval, a defensible merge-gap convention and a representative evaluation set. An additional edge case needs explicit treatment: FAR is currently computed by applying the normal-regime mask to the alarm mask and then counting episodes. If a single alarm episode starts during a perturbation and remains latched into a normal regime, this intersection can count its normal fragment as a false-alarm episode. The intended episode attribution rule (episode onset in normal time versus any alarm occupancy in normal time) must be declared and tested.

## IV.6 Three-sensor comparison and time alignment

The Hodge, GK and Koopman channels are evaluated separately using their own frozen thresholds. The comparison reports their per-channel FPR/FAR/TTD/misses and alert-time differences relative to Hodge. It does not fuse them into a single validity bit, and no channel is allowed to certify a cryptographic or ledger state transition.

**Implementation gap:** compare_hodge_gk_koopman receives arrays and labels but no timestamp vectors. Its shape checks can detect different lengths, not two same-length arrays sampled on different time grids. MON-01 currently tests only a length mismatch. A mathematical assertion of common temporal alignment requires explicit timestamps or a shared immutable window-index object, plus equality/monotonicity checks.

**Protocol gap:** unseen-test isolation is described in the register and reflected in the function signatures, but the code cannot prove the caller did not fit a threshold on unseen values and then pass it as normal_validation_scores. Add split provenance or a pipeline object that owns immutable train/validation/test partitions.

### MON test-to-proof crosswalk

| Test | Actual statement checked | Limitation |
|---|---|---|
| MON-01 | Different array lengths are rejected | Same-length timestamp mismatch is not detected |
| MON-02 | Confirmation/latch recurrence is prefix-causal | Upstream feature pipeline not tested for leakage |
| MON-03 | Threshold equals the requested empirical normal quantile | No finite-sample out-of-sample FPR guarantee |
| MON-04 | FPR is separately reported by declared regime | Depends on correct labels and sample representativeness |
| MON-05 | Episode counter obeys selected merge-gap rule on one example | No universal event-segmentation correctness; onset-regime attribution at normal/perturbation boundaries remains unspecified |
| MON-06 | TTD, seconds, misses and detection rate match a constructed example | Depends on event-window annotations |
| MON-07 | Lead time is computed only when an external reference is supplied | Does not establish that reference is physically meaningful |
| MON-08 | The test constructs a frozen threshold before adding an unseen event | API does not enforce data provenance |
| MON-09 | Single-channel and combined-report outputs agree | Does not prove sensor independence or superiority |
| MON-10 | Output schema contains no validity/consensus verdict | No guarantee downstream consumers will not misuse scores |

---

# V. Consolidated issues and required next tests

The following are open audit findings, not reasons to conceal or reinterpret the green CI:

1. **GK linear-drift counterexample:** add a late-window linear drift and slow unbounded drift regression; revise the plateau acceptance rule or explicitly report its false-positive limitation.
2. **Plateau uncertainty target:** rename the current bootstrap interval as a window-mean stability interval; if an interval for the plateau endpoint/physical η is required, define that estimator and bootstrap the estimator under justified assumptions.
3. **Physical stress typing:** introduce an explicit stress-observable contract containing tensor component, intensive/extensive convention, units, V,T,k_B,Δt, source/provenance and equilibrium/linear-response declarations. Validation can check metadata consistency but cannot prove the physical simulation was equilibrated.
4. **Time-grid identity:** pass timestamps/window IDs into the three-channel comparison; reject same-length but nonidentical grids.
5. **End-to-end causality:** perturb future raw observations, rerun all feature extraction and normalization, and prove the prefix scores/alarms are unchanged.
6. **Purged EDMD split:** expose a purge gap or accept pre-separated transition sets; test overlapping windows and memory features.
7. **Threshold uncertainty:** report calibration sample size and order-statistic index; consider conformal/block-conformal calibration only with explicit dependence assumptions.
8. **Event schema:** validate unique event names, bounds, positive dt_seconds, nonnegative merge gap and finite thresholds. Define whether false-alarm episodes are attributed by their onset regime or by any overlap with normal windows; test an alarm episode that crosses a perturbation/normal boundary.
9. **Exact ranks:** keep the Fraction-based exact audit as the certificate; do not elevate NumPy rank output to an exact theorem.
10. **Downstream semantics:** maintain the invariant anomaly detection ≠ attack attribution ≠ proof of violation ≠ ledger validity.

---

# VI. Literature crosswalk (DOI-first)

1. **Cellular Hodge decomposition:** Hansen & Ghrist, *Toward a spectral theory of cellular sheaves*, Journal of Applied and Computational Topology (2019), DOI https://doi.org/10.1007/s41468-019-00038-7. Supports the finite-dimensional Hilbert chain-complex decomposition and harmonic representatives. The Q6 proof above specializes the theorem to the ordinary cellular complex with Euclidean inner products.
2. **Hodge/combinatorial Laplacians:** Ribando-Gros et al., *Combinatorial and Hodge Laplacians: Similarities and Differences*, SIAM Review 66 (2024), DOI https://doi.org/10.1137/22M1482299. Important distinction: a purely combinatorial Laplacian uses incidence data; geometric Hodge stars/weights encode metric information. The present Q6 matrices use the standard unweighted Euclidean cell basis.
3. **Linear response:** R. Kubo, *Statistical-Mechanical Theory of Irreversible Processes. I*, Journal of the Physical Society of Japan 12 (1957), DOI https://doi.org/10.1143/JPSJ.12.570. Foundational response/correlation framework.
4. **Viscosity Green–Kubo:** Ryckaert, Bellemans, Ciccotti & Paolini, *Evaluation of transport coefficients of simple fluids by molecular dynamics: Comparison of Green–Kubo and nonequilibrium approaches for shear viscosity*, Physical Review A 39(1) (1989), 259–267, DOI https://doi.org/10.1103/PhysRevA.39.259. Provides an independent NEMD comparison under a sufficiently small velocity gradient/linear-response regime.
5. **Cumulative viscosity plateaus:** *Sampling the Bulk Viscosity of Water with Molecular Dynamics Simulation in the Canonical Ensemble*, Journal of Physical Chemistry B (2023), DOI https://doi.org/10.1021/acs.jpcb.2c06035. Explicitly describes stress-tensor autocorrelation, cumulative integrals and finite-time plateau selection; useful for checking the physical observable and plateau interpretation.
6. **Moving-block bootstrap:** H. R. Künsch, *The Jackknife and the Bootstrap for General Stationary Observations*, Annals of Statistics 17 (1989), 1217–1241, DOI https://doi.org/10.1214/aos/1176347265. Consistency requires assumptions and a block-length regime; fixed finite block sizes alone are not a theorem.
7. **Stationary bootstrap alternative:** Politis & Romano, *The Stationary Bootstrap*, JASA 89 (1994), 1303–1313, DOI https://doi.org/10.1080/01621459.1994.10476870. Useful alternative when random block lengths and conditional stationarity are desired.
8. **EDMD:** Williams, Kevrekidis & Rowley, *A Data–Driven Approximation of the Koopman Operator: Extending Dynamic Mode Decomposition*, Journal of Nonlinear Science 25 (2015), 1307–1346, DOI https://doi.org/10.1007/s00332-015-9258-5. Establishes the Galerkin/sampling interpretation and highlights limitations from incomplete observables.
9. **EDMD convergence:** Korda & Mezić, *On Convergence of Extended Dynamic Mode Decomposition to the Koopman Operator*, Journal of Nonlinear Science 28(2) (2018), 687–710, DOI https://doi.org/10.1007/s00332-017-9423-0. Convergence statements depend on sampling and approximation hypotheses; they are not automatic for a fixed arbitrary dictionary.
10. **Anomaly metric selection:** Sørbø & Ruocco, *Navigating the metric maze: a taxonomy of evaluation metrics for time series anomaly detection*, Data Mining and Knowledge Discovery 38 (2024), 1027–1068 (published online 18 November 2023), DOI https://doi.org/10.1007/s10618-023-00988-8. Supports the need to distinguish event/window metrics and to choose metrics according to task semantics.

**Bibliographic verification status:** DOI and publisher/index records were located for the sources above. This is not yet a full text-by-text citation-context audit. The external literature reviewer must check theorem statements, assumptions and page/equation numbers against the full papers before publication.

---

# VII. Reproducibility and source mapping

Primary implementation:
- scripts/q6_dynamical_monitor.py
- scripts/q6_monitoring_validation.py
- audits/q6_face_cochain_green_kubo.py
- models/qc_chain_hodge.py

Regression suites:
- tests/test_q6_dynamical_monitor.py
- tests/test_q6_monitoring_validation.py
- tests/test_q6_hgk_monitoring_suite.py

CI:
- .github/workflows/q6-dynamical-monitor.yml

PR #633 is merged (merge commit eb4f4136bf403bee6acb6ac525bd32c0307b3d3b). Its head commit f9435b6627bebc30e4b33f88fb548ba71b4f329c has a successful q6-dynamical-monitor check (Actions run 46446186144). GitHub Actions run 46446186144 was inspected directly: NumPy 2.5.5 / Python 3.12.16; 51 passed in 2.59 s.


---

# VII. Independent review intake, adversarial adjudication and literature corrections

**Review intake date:** 30 November 2026  
**Baseline dossier:** PR #637 merge commit 58168cff170bebc652279da0a8d471a94beb463a  
**Status:** review intake / errata; not external sign-off.

## VII.1 Provenance of external reviews

The following two reports were pasted into the project conversation and are treated as received review material, not as independently authenticated executions:

| Reviewer | Report received | Scope | Status |
|---|---|---|---|
| Perplexity | Literature matrix and citation corrections, dated 2026-11-30 | DOI-first source attribution, Green–Kubo, bootstrap, EDMD and De Aquino | RECEIVED-USER-SUPPLIED; source spot-check below |
| Grok 4 | Seven adversarial attacks, dated 2026-11-30 | GK plateau, bootstrap, masked homology, EDMD, leakage and semantics | RECEIVED-USER-SUPPLIED; adjudicated below |
| Gemini | None received in this dossier | Independent Q6 proof referee | PENDING |
| Claude | None received in this dossier | Code-to-equation and leakage audit | PENDING |
| Devin | None received in this dossier | Implementation and CI lane | PENDING |

A report is not an authenticated external review merely because its text names a model. Before changing a reviewer status to VERIFIED, store the complete response, model/version, date, exact prompt hash, reviewed commit SHA and artifact SHA-256. A model vote is never a substitute for a derivation or reproducible counterexample.

## VII.2 Adjudication of the Grok adversarial attacks

### Attack 1 — late linear drift falsely accepted as a plateau

**Verdict: CONFIRMED mathematical counterexample to the current screening implication.**

For y(t)=t and a fixed-width window W_T=[T,T+L], the relative range statistic obeys

    R(W_T) = L / (T + L/2 + O(1)) -> 0 as T -> infinity,

and the normalized slope statistic obeys the same O(L/T) bound because the slope is exactly one. Every fixed-size adjacent chunk has the same asymptotic property. Moreover, any bootstrap interval formed from values lying in this window has width bounded by L, while its relative normalization is of order T; its relative width therefore also tends to zero. Consequently, a strictly increasing unbounded curve can pass all current relative tests sufficiently late.

The existing exponential-growth regression does not test this case. Until the rule is changed, a returned candidate must be described as a locally flat relative window, not a converged plateau. Add late linear and slow unbounded drift regressions. A conservative trend warning/rejection is a screening policy, not a theorem about physical convergence.

### Attack 2 — block length near sample size

**Verdict: asymptotic concern confirmed; the supplied “necessarily artificially narrow” conclusion is not proved.**

For standard stationary block-bootstrap consistency, a representative regime is b_n -> infinity and b_n/n -> 0, under additional process and statistic assumptions. A finite-sample choice b approximately n is therefore outside the usual asymptotic regime and can yield an unstable/degenerate resampling design. It does not follow that every such choice must produce a narrow interval. Report b/n, flag large ratios, and perform block-length sensitivity analysis rather than imposing a universal theorem such as “b > n/2 is invalid.”

### Attack 3 — masked faces change homology

**Verdict: mathematical observation confirmed; API defect only if the caller assumes full-skeleton topology.**

For any face-selection matrix M, the masked boundary is B2,M = B2 M, and

    B1 B2,M = (B1 B2) M = 0.

Thus the chain identity remains true. Removing faces can nevertheless reduce rank(B2,M), increase beta_1, and create harmonic edge cochains. This is the correct homology of the masked subcomplex, not a violation of boundary nilpotency. The API must identify the active subcomplex and must not silently reuse the full-Q6 claim beta_1=0 after masking.

### Attack 4 — singular EDMD Gram matrix

**Verdict: conditional on the regularization parameter.**

If X is finite and lambda > 0, then for every nonzero v,

    v^T (X^T X + lambda I) v = ||Xv||_2^2 + lambda ||v||_2^2 > 0.

Therefore the ridge normal matrix is positive definite even when the dictionary is rank deficient. A singular solve is possible at lambda=0, or with invalid/nonfinite parameters. The implementation should reject nonfinite or nonpositive ridge values (or use an explicitly rank-revealing least-squares alternative) and report conditioning. The supplied counterexample uses ridge=0, not the positive default.

### Attack 5 — overlapping windows and future leakage

**Verdict: genuine conditional design gap; supplied snippet is not a standalone reproducer.**

A chronological cut and training-only scaling prevent direct fitting on held-out rows. They do not prevent leakage if the rows themselves contain raw samples from both sides of the cut, use look-ahead features, or have overlapping memory support. The exact purge gap must be derived from the support of the feature map. If features are pointwise snapshots with no overlap, a positive purge gap is not automatically required. The implementation contract must therefore specify feature support and either enforce a sufficient gap or accept pre-separated transition sets.

### Attack 6 — inclusion-maximal plateau windows

**Verdict: selection limitation confirmed, not necessarily an implementation bug.**

Inclusion-maximal means only that a candidate is not contained in a larger candidate satisfying the same numerical inequalities. It does not mean latest, most physically meaningful, or closest to an asymptotic transport coefficient. Preserve all disjoint maximal candidates and report their diagnostics; do not describe the pruning rule as a scientific selector.

### Attack 7 — semantic token ban

**Verdict: proposed static token ban rejected as overbroad.**

The documentation must use terms such as attack, violation and invalidity to explain why an anomaly score does not prove any of them. Enforce typed output schemas that do not emit cryptographic verdict fields; do not ban scientific vocabulary from prose.

## VII.3 Source-level implementation obligations

The current source review adds the following explicit regression obligations:

1. fit_edmd must validate ridge as finite and strictly positive if it uses the normal-equation solve. A positive ridge makes the Gram matrix positive definite; it does not cure dictionary misspecification or poor conditioning.
2. green_kubo_viscosity must validate dt, volume, temperature and kB as finite as well as positive. Comparisons such as NaN <= 0 are false, so positivity-only checks do not reject NaN. Validate max_lag as an integer.
3. compare_hodge_gk_koopman must accept and compare shared timestamps or immutable window IDs. Equal array lengths do not establish equal sampling grids.
4. The EDMD split must document the temporal support of every 500/504-dimensional feature. A purge gap is determined by the maximum overlap/memory support, not by an arbitrary constant.
5. The FAR episode convention must say whether an episode crossing a perturbation/normal boundary is attributed by its onset or by its normal-time occupancy. The current computation counts episodes on the intersected normal mask; test the boundary case explicitly.
6. Face masking must either recompute/report the masked complex's Betti data or mark the Hodge output as belonging to a masked subcomplex.

## VII.4 DOI-first literature spot-check and corrected attribution

The following primary-source records were checked independently against publisher, author-hosted or stable index records. The full equation/page-level bibliography review remains assigned to Perplexity.

| Topic | Verified source | Correct use and limitation |
|---|---|---|
| Finite-difference/combinatorial Hodge theory | J. Dodziuk, “Finite-Difference Approach to the Hodge Theory of Harmonic Forms,” American Journal of Mathematics 98(1), 79–104 (1976), DOI [10.2307/2373615](https://doi.org/10.2307/2373615) | Foundational finite-difference Hodge reference; do not make a single-author priority claim without a history review. |
| Combinatorial Laplacians | D. Horak and J. Jost, “Spectra of Combinatorial Laplace Operators on Simplicial Complexes,” Advances in Mathematics 244, 303–336 (2013), DOI [10.1016/j.aim.2013.05.007](https://doi.org/10.1016/j.aim.2013.05.007) | Supports simplicial combinatorial Laplacian definitions/spectral analysis; not automatically a theorem for arbitrary cubical weighted Hodge stars. |
| Fluid Green–Kubo | M. S. Green, “Markoff Random Processes and the Statistical Mechanics of Time-Dependent Phenomena. II. Irreversible Processes in Fluids,” Journal of Chemical Physics 22(3), 398–413 (1954), DOI [10.1063/1.1740082](https://doi.org/10.1063/1.1740082) | The fluid-specific Green paper for transport coefficients expressed through autocorrelation functions. |
| Shear-viscosity MD comparison | J.-P. Ryckaert, A. Bellemans, G. Ciccotti and G. V. Paolini, “Evaluation of Transport Coefficients of Simple Fluids by Molecular Dynamics: Comparison of Green–Kubo and Nonequilibrium Approaches for Shear Viscosity,” Physical Review A 39(1), 259–267 (1989), DOI [10.1103/PhysRevA.39.259](https://doi.org/10.1103/PhysRevA.39.259) | Directly compares Green–Kubo and NEMD shear-viscosity estimates in a linear-response setting. |
| Stationary dependent bootstrap | H. R. Künsch, “The Jackknife and the Bootstrap for General Stationary Observations,” Annals of Statistics 17(3), 1217–1241 (1989), DOI [10.1214/aos/1176347265](https://doi.org/10.1214/aos/1176347265) | Consistency requires an appropriate block regime; the paper states b_n -> infinity, b_n/n -> 0 under suitable conditions. |
| EDMD method | M. O. Williams, I. G. Kevrekidis and C. W. Rowley, “A Data-Driven Approximation of the Koopman Operator: Extending Dynamic Mode Decomposition,” Journal of Nonlinear Science 25(6), 1307–1346 (2015), DOI [10.1007/s00332-015-9258-5](https://doi.org/10.1007/s00332-015-9258-5) | Method/dictionary/snapshot-pair reference; not by itself a convergence guarantee for this fixed Q6 dictionary. |
| EDMD convergence | M. Korda and I. Mezić, “On Convergence of Extended Dynamic Mode Decomposition to the Koopman Operator,” Journal of Nonlinear Science 28(2), 687–710 (2018), DOI [10.1007/s00332-017-9423-0](https://doi.org/10.1007/s00332-017-9423-0) | State the sampling, measure and approximation hypotheses; do not imply convergence for arbitrary nonstationary input. |

**De Aquino provenance remains unresolved.** The arXiv record [physics/0212033](https://arxiv.org/abs/physics/0212033) identifies Fran De Aquino's Mathematical Foundations of the Relativistic Theory of Quantum Gravity and a 2010 Pacific Journal of Science and Technology reference. The particular xi_DA and 3 - 2 sqrt(1 + xi^2) expression has not yet been located at an exact equation/page in that primary text. Therefore its algebraic zero xi=sqrt(5)/2 is only conditional on the assumed function; do not present the formula's provenance or physical interpretation as verified.

## VII.5 Review allocation and acceptance matrix

| Reviewer | Exclusive responsibility | Required output | Current status |
|---|---|---|---|
| Gemini | Q6 proof referee | Independent derivations of cell counts, exact ranks/Betti, Hodge splitting/PSD, orientation covariance, masked-subcomplex cases | PENDING |
| Claude | Code-to-equation audit | Line-specific audit of EDMD, scaling, leakage, timestamps, alarms and executable counterexamples | PENDING |
| Perplexity | Literature referee | Primary-source DOI matrix, exact equation/page, corrected BibTeX, scope limitations | USER-SUPPLIED REPORT RECEIVED; independent primary-source check partly completed |
| Grok | Adversarial red team | Minimal counterexamples with exact claim falsified and severity | USER-SUPPLIED REPORT RECEIVED; attacks adjudicated above |
| Devin | Implementation lane | Separate patch branch, targeted/full CI, exact SHA and workflow IDs | PENDING |

No PR from this review stream is accepted solely because Actions is green. The reconciliation matrix must retain disagreements and classify each claim as theorem/proof, exact certificate, numerical regression, statistical diagnostic, physical validation or open.
