# T301-D — Harmonic theta series distinguish the two primes above 7

**Status:** exact first-shell separation certificate; modularity follows from the classical harmonic-theta theorem; the arithmetic-to-Q6 intertwiner remains OPEN.

## 1. Why the ordinary theta series cannot distinguish the primes

Let
\[
\mathcal O=\mathbb Z[\omega],\qquad \omega^2+\omega+1=0,
\qquad N(a+b\omega)=a^2-ab+b^2.
\]
The prime 7 splits:
\[
(7)=\mathfrak p\bar{\mathfrak p},\qquad
\mathfrak p=(\pi),\quad \pi=2-\omega,\qquad
\bar{\mathfrak p}=(\bar\pi),\quad \bar\pi=2-\bar\omega=3+\omega.
\]
Both generators have norm 7. The unweighted norm theta series is invariant under complex conjugation, so it cannot label the two orientations:
\[
\sum_{z\in\mathfrak p}q^{N(z)}
=
\sum_{z\in\bar{\mathfrak p}}q^{N(z)}.
\]
A residue character depending only on the norm would retain this conjugation symmetry and would not solve the separation problem.

## 2. Add an angular harmonic weight

Use the complex embedding \(z=x+iy\) of the Eisenstein plane and the homogeneous polynomial
\[
P_6(z)=z^6.
\]
It is harmonic because its real and imaginary parts are harmonic homogeneous polynomials on \(\mathbb R^2\). It is invariant under all six units \(u\in\mathcal O^\times\), since \(u^6=1\). Thus it is compatible with the six associates of a principal generator.

Define
\[
\Theta_{\mathfrak p,6}(\tau)
=\sum_{z\in\mathfrak p}z^6q^{N(z)},\qquad
\Theta_{\bar{\mathfrak p},6}(\tau)
=\sum_{z\in\bar{\mathfrak p}}z^6q^{N(z)},
\quad q=e^{2\pi i\tau}.
\]
These series converge absolutely for \(\operatorname{Im}\tau>0\). Since \(\mathfrak p=\pi\mathcal O\),
\[
\Theta_{\mathfrak p,6}(\tau)
=\pi^6\Theta_{\mathcal O,6}(7\tau),
\qquad
\Theta_{\bar{\mathfrak p},6}(\tau)
=\bar\pi^6\Theta_{\mathcal O,6}(7\tau).
\]
This is the key orientation-sensitive refinement: the angular factor retains the phase of the chosen prime generator.

## 3. Exact first coefficient separates the conjugates

The norm-one shell of \(\mathcal O\) is exactly its six units. Each unit has sixth power 1. Therefore the first nonzero term is at \(q^7\), with
\[
[q^7]\Theta_{\mathfrak p,6}=6\pi^6,
\qquad
[q^7]\Theta_{\bar{\mathfrak p},6}=6\bar\pi^6.
\]
In \(\mathbb Z[\omega]\), reducing with \(\omega^2=-1-\omega\), exact integer arithmetic gives
\[
\pi^6=-323-360\omega,\qquad
\bar\pi^6=37+360\omega.
\]
Hence
\[
\boxed{
[q^7](\Theta_{\mathfrak p,6}-\Theta_{\bar{\mathfrak p},6})
=-2160(1+2\omega)
=-2160i\sqrt3\ne0.
}
\]
This proves that the two weighted theta series are distinct. It is an exact algebraic certificate, not a floating-point comparison.

## 4. Modular weight, level and character

The lattice \(\mathfrak p\), with quadratic form \(Q(z)=N(z)\), has Gram matrix
\[
S_{\mathfrak p}
=7\begin{pmatrix}2&-1\\-1&2\end{pmatrix},
\qquad \det S_{\mathfrak p}=147.
\]
Its level is 21: indeed
\[
21S_{\mathfrak p}^{-1}
=\begin{pmatrix}2&1\\1&2\end{pmatrix}
\]
is integral with even diagonal, and 21 is minimal. The same holds for \(\bar{\mathfrak p}\).

The classical Hecke–Schoeneberg theorem for a positive-definite even lattice of rank 2 and a homogeneous harmonic polynomial of degree 6 gives weight
\[
k=\frac{2}{2}+6=7,
\]
level 21, and lattice character
\[
d\longmapsto\left(\frac{(-1)^1\det S_{\mathfrak p}}{d}\right)
=\left(\frac{-147}{d}\right),
\]
which on integers coprime to 21 is the character \(\chi_{-3}(d)\). Because the polynomial degree is positive, these harmonic theta series are cusp forms. The same modular data apply to the conjugate ideal.

This modularity statement is an application of the standard harmonic theta theorem; the explicit coefficient separation above is independently certified by the included exact script. See the harmonic-theta formulation of the Hecke–Schoeneberg theorem and the general lattice theta framework.

## 5. Relation to the period-7 Davenport–Heilbronn series

The recovered period-7 series is
\[
f_3(s)=1-\frac{1+\alpha}{2^s}-\frac{\alpha}{3^s}
+\frac{\alpha}{4^s}+\frac{1+\alpha}{5^s}-\frac1{6^s}+\cdots,
\quad
\alpha=\frac1{2\cos(2\pi/7)}.
\]
For the primitive order-6 character modulo 7 defined by \(\chi(3)=e^{2\pi i/6}\), its coefficient vector has the finite Fourier decomposition
\[
f_3(s)=\frac{1+it_7}{2}L(s,\chi)
+\frac{1-it_7}{2}L(s,\bar\chi),
\qquad
t_7=\frac{\sqrt3(2\alpha+1)}3.
\]
The existence and coefficient formula for \(f_3\) are in Balanzario–Sánchez-Ortiz, *Zeros of the Davenport–Heilbronn counterexample*, Math. Comp. 76 (2007), §4, formula (9). The finite Fourier expansion is reproduced in the repository note `docs/research/davenport_heilbronn_mod7_dirichlet_characters.md`.

Exact phase update: the relation between \\(t_7\\) and the order-6 Gauss root number is now certified in \\(\\mathbb Q(\\zeta_{42})\\) by `scripts/audits/t301_mod7_gauss_phase_exact.py`. This finite cyclotomic certificate still does not identify either weighted ideal theta series with \\(f_3\\), nor does it produce a map from the order-6 character space to Q6.

## 6. Q6 interface: what is proved and what remains open

Keep the existing distinctions:
- \(\mathbb F_7\) and \(\mathbb F_8\) are different fields;
- the order-6 unit group \(\mathbb F_7^\times\) is not the seven-point set of the Fano plane;
- the seven nonzero vectors of \(\mathbb F_2^3\) can be cyclically labelled by a Singer cycle, but this is an incidence-compatible labelling, not a field isomorphism;
- the 49 mixed Q6 states are a separate finite set, not automatically the lattice \(\mathfrak p\) or a theta coefficient space.

**PROVED / EXACT CERTIFICATE**
1. \((7)=\mathfrak p\bar{\mathfrak p}\) with the displayed generators.
2. \(P_6(z)=z^6\) is harmonic and invariant under the six Eisenstein units.
3. The first weighted coefficients are \(6\pi^6\) and \(6\bar\pi^6\).
4. Their difference is exactly \(-2160i\sqrt3\ne0\).
5. The included standard-library audit verifies all ring arithmetic and the norm-one shell exactly.
6. The companion cyclotomic audit verifies the period-7 Fourier coefficients and Gauss-phase identity exactly in \\(\\mathbb Q(\\zeta_{42})\\).
7. T301-E supplies an exact Q6/Fano point-line incidence model and the Singer-normalizer quotient \\(C_6\\), with the nonsquare multipliers realized by dualities.

**STANDARD THEOREM**
- Harmonic theta modularity gives weight 7, level 21, character \(\chi_{-3}\), and cuspidality for this degree-6 weight.

**OPEN**
1. Derive the completed analytic functional equation, including the gamma factors and all normalizations, directly from the two completed Dirichlet L-functions; the finite Gauss-phase identity is already exact.
2. Construct the normalized Fourier intertwiner from the two primitive order-6 Dirichlet character spaces to the point/line channel coefficient spaces.
3. Insert the exact Gauss-phase coefficient into the 7-by-7 incidence coupling or its spectral projectors.
4. Compare the weighted Eisenstein theta coefficients with the 49-state mixed Q6 module; T301-E defines the incidence geometry but not this theta identification.

**Finite Q6/Fano bridge:** the exact point-line interpretation and the (C_6) Singer-normalizer quotient are now developed in `research/t301_q6_fano_c6_intertwiner.md` and checked by `scripts/audits/t301_q6_fano_c6_intertwiner_audit.py`.

## 7. Reproducibility

Run:
\`python scripts/audits/t301_weighted_eisenstein_theta_audit.py\`

The weighted-theta script uses only the Python standard library and exact integer pairs for \\(\\mathbb Z[\\omega]\\). The companion `t301_mod7_gauss_phase_exact.py` also uses only the standard library and exact rational arithmetic in \\(\\mathbb Q(\\zeta_{42})\\). Neither script claims to verify analytic continuation or the completed functional equation of \\(f_3\\).