# Jitterbug eight-panel frame-field reconstruction

**Scope.** This record closes one finite kinematic subtask: extracting a canonical oriented frame for each of the eight rigid triangular panels along the already audited Gray constraint path. It does not claim the Vesica phase-to-panel map or a 64-TG dynamic immersion.

## 1. Canonical panel incidence

The verified Jitterbug uses the sign-triple index
\[
\varepsilon=(\varepsilon_1,\varepsilon_2,\varepsilon_3)\in\{+1,-1\}^3.
\]
The panel vertices are the ordered triple
\[
(\varepsilon_1,\varepsilon_2,0),\quad
(\varepsilon_1,0,\varepsilon_3),\quad
(0,\varepsilon_2,\varepsilon_3)
\]
in the repository's \(1/\sqrt2\) coordinate convention. The ordering is retained because it fixes the panel normal and handedness. The eight sign triples are labels, not eight Vesica phases.

The existing kinematics implementation supplies the 12-joint, 24-strut path by pseudo-arclength continuation. We reuse it without changing its constraint equations.

## 2. Oriented frame for each panel

For an ordered triangle \((p_0,p_1,p_2)\), define
\[
x=\frac{p_1-p_0}{\|p_1-p_0\|},\qquad
z=\frac{(p_1-p_0)\times(p_2-p_0)}
{\|(p_1-p_0)\times(p_2-p_0)\|},\qquad
y=z\times x.
\]
Then \(R=[x\ y\ z]\in SO(3)\), and the panel origin is
\[
c=\frac{p_0+p_1+p_2}{3}.
\]
This is a deterministic frame convention; it depends on the ordered incidence list. Reversing the panel ordering changes the normal and must be treated as an orientation change, not silently normalized away.

For path frame index \(k\) and panel label \(\varepsilon\), the reconstruction stores
\[
(c_{k,\varepsilon},R_{k,\varepsilon}),\qquad
\Delta R_{k,\varepsilon}=R_{k+1,\varepsilon}R_{k,\varepsilon}^{T}.
\]
Each \(R\) is checked for \(R^TR=I\) and \(\det R=+1\). The three side lengths of every panel are checked against the unit strut length along the full sampled continuation path.

## 3. Reproducibility

Run:
```bash
python audits/jitterbug_panel_frames.py --ds 0.02
python -m unittest discover -s tests -p 'test_jitterbug_panel_frames.py' -v
```

The report includes the 12/24/8 counts, all panel labels, frame orthogonality/determinant residuals, panel side-length residuals, centroid increments and relative frame-rotation increments. The continuation parameter is pseudo-arclength, not physical time.

## 4. What this does not close

- **Issue #398:** the global incidence-compatible map from Vesica/hexagram phase variables to the eight panel labels remains open. The planar six-state sector is not identified with eight panels and no 6-to-8 bijection is postulated.
- **Issue #399:** no constitutive/geometric law selecting the mixed Ehresmann block \(A_a{}^m\) is derived here.
- **Issue #400:** no full Cartan action or \(T B_\perp\) coupling is asserted.
- **Issue #401:** this frame field is a panel-level target for the 64-TG map, not an immersion of the 64 tetrahedra, 63 vertices or cell incidence complex into the mechanism.

**Epistemic status:** the sign-triple incidence and frame formulas are exact definitions; the moving frame data and residuals are numerical outputs of the existing finite constraint continuation; all four global constructions above remain open.
