# Dossier 23 — Supplement C
## Binocular Listing-plane geometry, relative Q and calibrated stereo depth

**Parent:** PR #2017, `research/q6-observer-so3-majorana-v01`  
**Scope:** an explicit symmetric-fixation test linking the relative frame (Q), vergence and pinhole stereo projection. This supplement does not identify the Majorana triples with anatomical eye frames; it tests the geometric map that such an identification would have to reproduce.

## 1. Geometric setup

Use a cyclopean Cartesian frame with primary gaze along (+z). Put the two optical centres at
[
r_L=(-b/2,0,0),qquad r_R=(+b/2,0,0),
]
and a fixation target at
[
p=(0,0,Z),qquad b,Z>0.
]
The two unit sight directions are
[
n_L=rac{(b/2,0,Z)}{sqrt{Z^2+b^2/4}},qquad
n_R=rac{(-b/2,0,Z)}{sqrt{Z^2+b^2/4}}.
]
Define
[
alpha=arctanrac{b}{2Z},qquad
artheta=2alpha.
]
The symmetric eye orientations are the minimal rotations taking (+z) to (n_L,n_R):
[
R_L=R_y(alpha),qquad R_R=R_y(-alpha).
]
Their rotation vectors are along (+y) and (-y), with zero component along the primary gaze axis (z). Thus this particular symmetric horizontal convergence lies in the primary Listing plane. This is a restricted kinematic test, not a complete statement of binocular Listing's law for all eye movements.

## 2. Relative rotation and the Q6 pairing

With the convention that (R_L,R_R) map eye-local axes into the common cyclopean frame, define
[
Q=R_L^TR_R.
]
Then
[
Q=R_y(-2alpha),qquad
operatorname{angle}(Q)=2alpha=artheta.
]
The sign of the rotation angle depends on the left/right and active/passive convention; its magnitude is the vergence angle.

The Q6-compatible transported complex structure is the already constructed
[
J_Q=egin{pmatrix}0&-Q^T\Q&0end{pmatrix},qquad
J_Q^2=-I_6,quad J_Q^TJ_Q=I_6,
]
with cross-bivector
[
Omega_Q=sum_{i,a}Q_{ai},e_{L,i}wedge e_{R,a}.
]
Thus the optical relative frame supplies a candidate parameter for the same (Q)-dependent Majorana pairing. This is a representation map conditional on the physical identification of the two triples; it is not evidence that the six Majoranas are literally ocular degrees of freedom.

## 3. Calibrated depth and disparity

For a rectified pinhole camera with focal length (f), the central target has image coordinates
[
x_L=frac{b}{2Z},qquad
x_R=-frac{b}{2Z}.
]
Therefore the disparity is
[
d=x_L-x_R=rac{fb}{Z}.
]
Since (artheta=2arctan(b/(2Z))),
[
oxed{Z=rac{b}{2	an(artheta/2)}},
qquad
oxed{d=2f	an(artheta/2)}.
]
The relative rotation (Q) determines (artheta). Hence, **in this symmetric central-fixation model**, a calibrated baseline (b) makes the fixation depth recoverable from (Q), and a calibrated focal length (f) predicts the rectified disparity.

The executable audit tests several depths and verifies, to floating-point tolerance, the equality between the relative-rotation angle and vergence, depth recovery, the disparity identity, and orthogonality of (Q).

## 4. The decisive limitation: scale ambiguity

If both baseline and depth are multiplied by the same positive factor (lambda),
[
(b,Z)longmapsto(lambda b,lambda Z),
]
then (b/Z), (artheta), and (Q) are unchanged. Consequently:
- (Q) alone does not determine absolute depth;
- a known baseline removes this scale ambiguity in the symmetric fixation model;
- focal-length and image calibration are needed to compare with pixel disparity;
- for arbitrary scenes, two sight directions and (Q) alone are insufficient: one also needs the baseline, camera/eye intrinsics, image correspondences and a triangulation model.

This is the distinction between a relative orientation and an observable metric reconstruction. The earlier statement that (Q) alone cannot determine stereoscopic depth remains correct without calibration and scene constraints. The present result refines it: under symmetric fixation and known baseline, the vergence angle does determine the fixation distance.

## 5. Relation to the observer vierbein and four-momentum bridge

Let (u^mu) be the observer's unit future timelike vector and let (n_L^mu,n_R^mu) be the unit spacelike sight directions in its orthogonal rest space:
[
u_mu n_{L,R}^mu=0,qquad
n_{L,R,mu}n_{L,R}^mu=1.
]
The corresponding future null directions are
[
ell_L^mu=u^mu+n_L^mu,qquad
ell_R^mu=u^mu+n_R^mu,
]
and a monochromatic light ray measured with energy (E) by this observer has
[
p_{L,R}^mu=E(u^mu+n_{L,R}^mu)
]
(up to the chosen units and normalization). The eye-frame rotations act in the observer's spatial triad; they do not replace the Lorentzian four-vector description. The relative (Q) is therefore a spatial, observer-dependent quantity, while (p^mu) retains the spacetime energy-momentum information.

For a general observer field and general curved spacetime, the spatial frames and (Q(x)) must be transported with the induced observer connection. The covariant derivative from Supplement B remains
[
DQ=dQ+A_RQ-QA_L,
]
and its integrability condition is
[
D^2Q=F_RQ-QF_L.
]
The present stereo test does not yet construct a spacetime-dependent solution of (DQ=0), nor does it establish boost covariance.

## 6. Reproducibility

Run:
```bash
python scripts/audit_q6_binocular_listing_stereo.py
python -m unittest tests.test_q6_binocular_listing_stereo -v
```

The dedicated GitHub Actions workflow runs both the original Q6 observer/Majorana audit and this binocular geometry regression suite.

## 7. Epistemic status

| Claim | Status |
|---|---|
| (Q=R_L^TR_R) has angle equal to symmetric vergence | PROVED analytically in the stated convention |
| The symmetric rotations lie in the primary Listing plane | PROVED for this restricted model |
| (Z=b/[2	an(artheta/2)]) | PROVED for symmetric central fixation |
| (d=2f	an(artheta/2)) | PROVED for rectified pinhole projection |
| Numerical regression cases | NUMERIC certificate |
| (Q) alone determines absolute depth | FALSE; scale ambiguity |
| Calibrated (Q) gives fixation depth in this model | CONDITIONAL on known baseline and symmetric fixation |
| Arbitrary-scene stereo reconstruction from (Q) alone | OPEN / underdetermined |
| Identification of Q6 Majorana triples with physical eye frames | OPEN |
| General curved-spacetime transport, (DQ), and boost covariance | OPEN |

**Conclusion.** The relative frame (Q) is not merely an abstract parameter in the symmetric fixation model: its rotation angle is the vergence angle, and with a known baseline it determines fixation depth. But this does not make (Q) a universal depth observable. The calibrated stereo geometry supplies the physical test that the Q6 binocular interpretation must pass.
