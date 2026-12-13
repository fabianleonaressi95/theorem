# Numerical Rizzo scaling test with Kerr Weyl curvature

**Classification: NUMERIC (explicit proxy); physical throat result OPEN.**

## Model

For Kerr's type-D vacuum curvature,
\[
\mathcal W=\sqrt{(C.C)^2+({}^{\star}C.C)^2}
=\frac{48M^2}{(r^2+a^2\cos^2\theta)^3}.
\]
Use the signed-l proxy \(r(l)=\sqrt{l^2+r_0^2}\), \(a=\chi M\), and, for this test only,
\[
dV_{\rm proxy}=r(l)^2dl\,d\Omega,\quad
I_n=\int_{\mathbb R\times S^2}|l|^n\mathcal W^2dV_{\rm proxy},
\quad \bar r=\sqrt{I_4/I_2}.
\]
This is an Ellis/spherical proxy volume, **not** the induced spatial volume of Kerr. It evaluates a Kerr exterior invariant at \(r(l)\); it does not solve for a regular rotating throat.

## Numerical pair

In geometrized units:
\[
(M_1,r_{0,1},\chi)=(1,2,0.6),\quad
(M_2,r_{0,2},\chi)=(0.5,4,0.6).
\]
Gauss–Legendre quadrature:

| Quantity | Configuration 1 | Configuration 2 |
|---|---:|---:|
| \(I_2\) | 24.6973279976 | 0.01344804029 |
| \(I_4\) | 61.2193602734 | 0.12938995638 |
| \(\bar r\) | 1.5744156887 | 3.1018499298 |
| \(M\bar r\) | 1.5744156887 | 1.5509249649 |

Thus \(\bar r_2/\bar r_1=1.97015944\) and
\((M\bar r)_2/(M\bar r)_1=0.98507972\). The radius nearly doubles; the product is about 1.49% below its first value. The deviation is due to the change in \(a/r_0=\chi M/r_0\) by a factor four. This is a result of this proxy, not a universal Kerr prediction.

## Nonrotating control

For \(\chi=0\):
\[
\bar r_1=1.5491933385,\quad
\bar r_2=3.09838667697,\quad
\bar r_2/\bar r_1=2,\quad
(M\bar r)_2/(M\bar r)_1=1.
\]
The nonrotating proxy obeys the scale relation exactly.

## Interpretation

1. The proposed fourth-to-second Weyl moment reproduces Rizzo's doubling in the nonrotating self-similar control.
2. At fixed dimensionless Kerr spin, the chosen pair is not exactly self-similar because \(a/r_0\) changes.
3. The positive scalar \(\mathcal W\) is even under \(a\mapsto-a\); it does not encode the sign of rotation. Retain the oriented pseudoscalar Weyl invariant and tetrad data separately.
4. The mirrored profile forces \(I_3^{\rm signed}=0\). A PSU/Anti-Twin imbalance requires an asymmetric solution, source, boundary condition, or explicitly odd field.
5. The physical calculation requires the actual regular rotating metric and its induced spatial volume before repeating the integrals and projecting onto Q6.

## Reproducibility

Run the script at `scripts/audit_rizzo_kerr_weyl_moments.py`; test with
`python -m unittest tests.test_rizzo_kerr_weyl_moments`.
