# Issue #398 — T142-to-Gray full panel-frame transport

**Status:** exact discrete C6/panel-contact correspondence; numerical full-path frame continuation; measured-phase-to-mechanical-parameter calibration remains OPEN.

## 1. What is now connected

The eight T101 trigrams are indexed by (t=4b_2+2b_1+b_0) and mapped to the eight sign-triple Jitterbug panels by
[
epsilon(t)=((-1)^{b_2},(-1)^{b_1},(-1)^{b_0}).
]
This is an exact label bijection and intertwines (tmapsto tmathbin{mathrm{xor}}7) with panel antipodality.

The six T142 Vesica states, in cyclic order
[
1,-omega^2,omega,-1,omega^2,-omega,
]
carry the trigram labels
[
(1,3,2,6,4,5).
]
Their image is the induced (C_6) in the panel-contact graph (Q_3), with the complementary panels (000) and (111) omitted. This is a six-panel subgraph, not a six-to-eight bijection. The two omitted panels are retained in the full frame computation.

## 2. The Gray-path lift of the panel frames

Let (s) denote the numerical pseudo-arclength parameter of the existing Gray constraint continuation. For each trigram (t), let (I_t) be the ordered triple of cuboctahedral joint indices of its panel. The existing frame-field reconstruction gives
[
c_t(s)=rac13sum_{ain I_t}X_a(s),
]
and, using the ordered panel vertices (X_{a_0},X_{a_1},X_{a_2}),
[
e_{1,t}(s)=rac{X_{a_1}(s)-X_{a_0}(s)}
                 {lVert X_{a_1}(s)-X_{a_0}(s)Vert},
]
[
n_t(s)=rac{(X_{a_1}-X_{a_0})	imes(X_{a_2}-X_{a_0})}
              {lVert (X_{a_1}-X_{a_0})	imes(X_{a_2}-X_{a_0})Vert},
qquad e_{2,t}(s)=n_t(s)	imes e_{1,t}(s).
]
Thus
[
F_t(s)=
egin{pmatrix}
e_{1,t}(s)&e_{2,t}(s)&n_t(s)&c_t(s)\
0&0&0&1
end{pmatrix}
]
is the numerically reconstructed right-handed homogeneous frame of panel (t).

The new audit follows all eight (F_t(s)), and separately restricts to the six labels selected by T142. It tests:
- the six-cycle incidence inside the eight-panel contact graph;
- (R_t(s)^TR_t(s)=I) and (det R_t(s)=1) at every sampled configuration;
- unit edge length of every rigid panel throughout the sampled Gray path;
- temporal frame increments and centroid increments;
- the separately measured Gray (gamma_+) and (gamma_-) ranges.

The temporal increments (R_t(s_{k+1})R_t(s_k)^T) describe the motion of one panel along the path. They are **not** the hinge connection between two different panels and are not reported as cross-panel holonomy.

## 3. What the bridge does not identify

T101 supplies two sets of eight measured angular phases (	heta_t^+) and (	heta_t^-) on opposite circles, with relative registration
[
ho(	heta)=sigma	heta+chipmod{2pi}.
]
The cross-circle complement residual is
[
epsilon_t^{m phase}
=operatorname{wrap}igl(	heta_{tmathbin{mathrm{xor}}7}^-
-sigma	heta_t^+-chiigr).
]
These are measurable phase observables. The discrete label (t) selects a panel frame, but the phase residuals do not yet rotate that frame or determine (s).

In particular, this audit does not assert
[
	heta_t^pm=s,qquad
	heta_t^pm=gamma,qquad
	heta_t^pm=	heta_{m Gray},
]
nor any unproved formula between the Vesica branch coordinate, the gradient-polar angle, pentagonal (alpha), Jitterbug (	heta), and Gray (gamma). The Gray path coordinate is pseudo-arclength, not physical time.

A genuine continuous phase-to-kinematics calibration requires phase measurements (	heta_t^pm(s_k)) at multiple configurations on the same mechanically tracked branch, together with the circle-frame registration ((sigma,chi)), branch labels, and uncertainty. A single static set of eight phase pairs cannot identify a function of the mechanical path parameter without additional assumptions.

## 4. Evidence ledger

| Claim | Status |
|---|---|
| T101 eight-trigram to eight-panel sign map | **EXACT_COMBINATORIAL** |
| T142 six-state restriction to induced panel (C_6) | **EXACT_COMBINATORIAL** |
| All eight panel frames along sampled Gray path | **NUMERIC** |
| Panel rigidity and (SO(3)) residuals | **NUMERIC**, with reported tolerances |
| Continuous ((	heta_t^+,	heta_t^-)mapsto s_{m Gray}) law | **OPEN** |
| Identification with physical time/actuator phase | **OPEN** |
| Cross-panel hinge connection and its holonomy | **OPEN**; not replaced by a telescoping ambient-frame product |

## 5. Reproduction

```bash
python scripts/audit_t142_gray_panel_frame_transport.py --ds 0.05
python -m unittest tests.test_t142_gray_panel_frame_transport -v
```

The focused GitHub Actions workflow runs the audit and tests. The generated numerical report is a CI artifact; numerical claims are considered verified only after the workflow succeeds.
