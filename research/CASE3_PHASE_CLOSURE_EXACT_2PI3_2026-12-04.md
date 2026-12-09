# Exact degenerate Case-3 phase closure at \(\theta_C=\theta_D=2\pi/3\)

**Status:** exact symbolic existence witness for a degenerate static closure. This is not a nonexistence theorem for nondegenerate closures.

## Spherical data

At \(\theta_C=\theta_D=2\pi/3\), both four-bar closing azimuths are \(\pi/3\). The six labelled unit normals are

\[
\begin{aligned}
A&=(0,0,1),\\
B&=(2\sqrt2/3,0,1/3),\\
C=E&=(-\sqrt2/3,\sqrt6/3,1/3),\\
D=F&=(\sqrt2/3,\sqrt6/3,-1/3).
\end{aligned}
\]

The equality \(C=E\) and \(D=F\) is the spherical normal identification at the diagonal parameter. It does not by itself identify physical joints.

## Exact phase assignment

In panel order \((K123,K124,K135,K145,K236,K246,K356,K456)\), choose the cyclic-order parity \(s_P=-1\) for all eight panels and phases

\[
\left(-\frac{2\pi}{3},-\frac{\pi}{3},0,-\frac{\pi}{3},
-\frac{5\pi}{6},\frac{2\pi}{3},\pi,-\frac{\pi}{2}\right).
\]

Using the exact right-handed tangent frames and circumradius \(R=1/\sqrt3\), the twelve shared-joint equations reduce to \(BC=D\). SymPy solves this system exactly over \(\mathbb Q(\sqrt2,\sqrt3)\); after imposing zero centroid, the panel centres and all twelve joint coordinates are recorded by the executable certificate.

All 24 panel-side squared lengths are exactly 1 and all twelve shared-joint vector closure equations are exactly zero.

## Exact collision witness

Despite exact panel metrics and exact vector closure, the twelve labelled physical joints occupy only nine distinct points. The following three pairs coincide exactly:

\[
\begin{aligned}
K123\! -\! K135&=K246\! -\! K456,\\
K123\! -\! K236&=K124\! -\! K246,\\
K135\! -\! K356&=K145\! -\! K456.
\end{aligned}
\]

Here each expression such as \(K123-K135\) denotes a physical joint shared by the two labelled panels, not subtraction of normal vectors.

## Reproducibility and epistemic limit

Run:

```bash
python scripts/verify_case3_phase_exact_2pi3.py
python -m pytest -q tests/test_case3_phase_exact_2pi3.py
```

Files: `scripts/verify_case3_phase_exact_2pi3.py` and `tests/test_case3_phase_exact_2pi3.py`.

This is a rigorous **existence certificate for one degenerate static closure**. It proves that the phase-cycle equations can close at this diagonal parameter while the physical-joint distinctness condition fails. It does **not** prove that every phase closure at \(2\pi/3\) is degenerate, nor that no nondegenerate closure exists at other parameter values. The finite multistart searches in PR #791 remain numerical evidence only.
