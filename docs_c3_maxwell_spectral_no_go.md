# C3-equivariant Maxwell operators: an exact no-go theorem for the reduced spectrum {0,4,6}

## 1. Reciprocal three-phase constitutive operator

Let the three phase variables be indexed cyclically by Z/3Z. A real, reciprocal, phase-permutation-invariant linear constitutive operator has the symmetric circulant form

\[
M=\begin{pmatrix}
a&b&b\\
b&a&b\\
b&b&a
\end{pmatrix}
=(a-b)I+bJ.
\]

Equivalently, for a homogeneous three-phase inductance matrix, a is the self term and b the equal mutual term. The same symmetry form applies to a real symmetric phase-domain stiffness, capacitance, or resistive matrix.

Let

\[
P_0=\frac13J,\qquad P_{\mathrm{bal}}=I-\frac13J.
\]

Then

\[
M=(a+2b)P_0+(a-b)P_{\mathrm{bal}}.
\]

Therefore

\[
\boxed{\operatorname{spec}(M)=\{a+2b,\ a-b,\ a-b\}.}
\]

The common mode is one-dimensional; the balanced phase plane is two-dimensional and carries a repeated eigenvalue. This is the real representation-theoretic consequence of C3 symmetry plus reciprocity.

## 2. No-go theorem

**Theorem.** A real symmetric 3×3 operator commuting with the cyclic permutation representation of C3 cannot have three distinct eigenvalues.

**Proof.** Commutation with the cyclic shift makes the matrix circulant. Real symmetry forces the two off-diagonal circulant coefficients to coincide, giving M=(a-b)I+bJ. The common-mode and balanced projectors above diagonalize M, with the balanced eigenvalue repeated twice. QED.

Consequently, no reciprocal, homogeneous, exactly C3-symmetric three-phase Maxwell constitutive matrix can equal or be orthogonally similar to

\[
L_{\mathrm{red}}=\operatorname{diag}(0,4,6).
\]

The obstruction is not a missing choice of self/mutual inductance: it is the symmetry-enforced degeneracy of the balanced pair.

## 3. What the canonical cycle gives

For the cyclic incidence matrix

\[
B=\begin{pmatrix}1&-1&0\\0&1&-1\\-1&0&1\end{pmatrix},
\]

the phase Laplacian is

\[
B^TB=3P_{\mathrm{bal}}.
\]

It has eigenvalues 0,3,3. A uniform scalar factor from the local 12-degree soccer-ball defect, a uniform radius, or a common material coefficient only rescales the balanced eigenvalue; it cannot split the two-dimensional balanced representation.

Thus neither the 12-degree defect nor the Vesica factor \(\sqrt3\), when inserted as a C3-invariant scalar normalization, can by itself generate the distinct values 4 and 6.

## 4. What would be required to obtain {0,4,6}

At least one assumption must change:

1. **Break C3 symmetry:** unequal self/mutual parameters or a distinguished phase/axis. Then three distinct real eigenvalues can occur, but the model is no longer homogeneous three-phase symmetric.
2. **Enlarge the state space:** for example, include independent electric and magnetic/dual variables. The C3 irreducible sectors then have multiplicity spaces on which a larger constitutive operator can act. Any proposed 6×6 or larger operator must be derived from the Maxwell action and its boundary/material conditions.
3. **Use a non-reciprocal constitutive law:** gyrotropic/Hall terms can distinguish oriented phase sectors, but a real 3×3 non-symmetric operator does not automatically yield the desired real spectrum, and must satisfy passivity and constitutive constraints.

A valid derivation must specify the state vector, units, constitutive matrix, boundary conditions, and energy/passivity form before its spectrum is compared with {0,4,6}.

## 5. Relation to the response polynomial and soccer-ball curvature

The polynomial

\[
f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}
\]

is exactly determined by the prescribed reduced spectral data f(0)=1/2, f(4)=3/5, f(6)=7/10. The soccer-ball geometry independently gives a 12-degree defect at each of 60 vertices and total defect 4π. The count identities 120=2·60 and 240=4·60 are exact, but do not evade the C3 degeneracy theorem or derive the physical coefficients.

The quaternionic lift of the 120-degree rotation, q^3=-1 and q^6=1, describes the SU(2) double cover. It also preserves the C3 symmetry and therefore does not split the balanced doublet.

## 6. Exact computational audit

The companion script uses rational arithmetic to verify:
- the cyclic-shift commutant form;
- the two spectral projectors and eigenvalues a+2b, a-b, a-b;
- the repeated balanced eigenvalue for arbitrary rational a,b in sample cases;
- the canonical cycle spectrum {0,3,3};
- impossibility of matching three distinct eigenvalues {0,4,6} under the stated assumptions.

This is an exact algebraic no-go result, not a claim that every possible Maxwell system has this symmetry. The enlarged-state-space or symmetry-breaking routes remain open research tasks.
