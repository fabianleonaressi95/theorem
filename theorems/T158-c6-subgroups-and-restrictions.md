# T158 WP1–WP2 — Cyclic \(C_6\) subgroups of \(2I\) and exact restrictions

**Status:** exact finite-group classification and exact character restriction theorem, using the T035 quaternion model, T034 character table, and T157 class convention.

## 1. Classification of \(C_6\leq 2I\)

The binary icosahedral group has order \(120\). In the fixed T034 class convention, its unique order-six conjugacy class has size \(20\). Every element \(r\) of order six generates a cyclic subgroup containing the central element \(-1=r^3\). Each subgroup has exactly two generators of order six, \(r\) and \(r^{-1}\). Hence
\[
\#\{C_6\leq 2I\}=\frac{20}{2}=10.
\]

The exact quaternion audit constructs all 120 elements, enumerates all order-six elements, generates the ten subgroups, and checks that they form one conjugacy orbit. Thus there is one conjugacy class of \(C_6\) subgroups. The normalizer of each has order
\[
|N_{2I}(C_6)|=\frac{120}{10}=12.
\]
The audit also finds an element \(x\notin C_6\) with
\[
x^2=-1=r^3,\qquad xrx^{-1}=r^{-1},
\]
so the normalizer is the binary dihedral group
\[
\operatorname{Dic}_3
=\langle r,x\mid r^6=1,\ x^2=r^3,\ xrx^{-1}=r^{-1}\rangle,
\]
of order \(12\).

The quotient \(C_6/\{\pm1\}\) has order three. Equivalently, each \(C_6\) is the full inverse image of a cyclic order-three subgroup of \(A_5=2I/\{\pm1\}\).

### Geometric consequence

The unmarked 600-cell does **not** select one \(C_6\) subgroup: its ten candidates form a single conjugacy orbit. A marked threefold axis (or an equivalent marked order-six quaternion generator) selects one. Thus an embedding of the Vesica's oriented \(C_6\) rotation into \(2I\) is canonical only relative to such a marking; without it, the result is defined up to conjugacy.

## 2. Exact restriction of all nine irreducibles

Fix any order-six generator \(r\). Its powers lie in the T034 classes in the order
\[
1A,\ 6A,\ 3A,\ (-1),\ 3A,\ 6A.
\]
Let \(\chi_k\) denote the one-dimensional character of \(C_6\) with
\[
\chi_k(r)=\zeta_6^k,\qquad \zeta_6=e^{\pi i/3},\quad k=0,\ldots,5.
\]
For a real-valued \(2I\) character with values
\[
(d,c_6,c_3,c_{-1},c_3,c_6)
\]
on these powers, Fourier inversion gives
\[
\begin{aligned}
m_0&=(d+2c_6+2c_3+c_{-1})/6,\\
m_1=m_5&=(d+c_6-c_3-c_{-1})/6,\\
m_2=m_4&=(d-c_6-c_3+c_{-1})/6,\\
m_3&=(d-2c_6+2c_3-c_{-1})/6.
\end{aligned}
\]
Applying these formulas to the exact T034 table gives:

| \(2I\) irrep | Dimension | \(\operatorname{Res}_{C_6}\) |
|---|---:|---|
| \(1\) | 1 | \(\chi_0\) |
| \(2\) | 2 | \(\chi_1+\chi_5\) |
| \(2'\) | 2 | \(\chi_1+\chi_5\) |
| \(3\) | 3 | \(\chi_0+\chi_2+\chi_4\) |
| \(3'\) | 3 | \(\chi_0+\chi_2+\chi_4\) |
| \(4\) | 4 | \(2\chi_0+\chi_2+\chi_4\) |
| \(4'\) | 4 | \(\chi_1+2\chi_3+\chi_5\) |
| \(5\) | 5 | \(\chi_0+2\chi_2+2\chi_4\) |
| \(6\) | 6 | \(2\chi_1+2\chi_3+2\chi_5\) |

Every multiplicity is a nonnegative integer, and the dimensions reconstruct exactly. The audit independently reconstructs all six character values from each restriction.

## 3. Comparison with the Vesica module

The oriented Eisenstein plane is the rational two-dimensional \(C_6\)-module
\[
W_{\mathrm{Vesica}}\otimes_{\mathbb Q}\mathbb C
=\chi_1\oplus\chi_5,
\]
with the generator acting by primitive sixth roots \(\zeta_6,\zeta_6^{-1}\). The restriction table shows that this module occurs:
- once in \(2\);
- once in \(2'\);
- once in \(4'\);
- twice in \(6\).

Thus the representation-theoretic compatibility is real and exact, but it is not unique. Even after selecting a particular \(C_6\leq2I\), the Vesica plane has multiple possible extensions to \(2I\); the two inequivalent spinorial representations \(2\) and \(2'\) already give distinct extensions with the same restricted \(C_6\)-module. The \(6\)-dimensional irrep contains two copies, adding a multiplicity-space choice.

## 4. WP4 — exact obstruction to extending the K7 glue action to all of \(2I\)

T159 gives the order-three glue group
\[
H_{\mathrm{glue}}=\langle h\rangle,\qquad h=[st],\qquad \sigma(h)=-h,
\]
where \(\sigma\) generates the cyclic Galois group \(C_6\). The selected subgroup \(C_6=\langle r\rangle\leq2I\) can therefore act on the glue group by identifying \(r\mapsto\sigma\). This is a valid, nontrivial \(C_6\)-action: \(r\) sends \(h\) to \(-h\).

However, this action cannot extend to all of \(2I\) while preserving the same glue subgroup. The exact quaternion audit checks all \(120^2=14,400\) commutators and finds
\[
\{ghg^{-1}h^{-1}:g,h\in2I\}=2I.
\]
In particular \(2I=[2I,2I]\) is perfect. Since
\[
\operatorname{Aut}(H_{\mathrm{glue}})
\cong\operatorname{Aut}(C_3)\cong C_2
\]
is abelian, every homomorphism \(2I\to\operatorname{Aut}(H_{\mathrm{glue}})\) is trivial. Its restriction to any \(C_6\) would therefore also be trivial, contradicting \(r(h)=-h\).

Hence:
\[
\boxed{\text{The nontrivial T159 }C_6\text{ glue action does not extend to }2I
\text{ if }\langle h\rangle\text{ is preserved.}}
\]
This is a genuine group-theoretic obstruction, not a numerical mismatch. It does not exclude a different construction in which the full \(2I\) action changes the lattice/glue data or does not preserve this order-three subgroup; such a construction would no longer be the T159 \(L_0\subset\mathcal O_{K_7}\) gluing action.

The distinction is important: the **two-dimensional Vesica plane** does occur as a \(C_6\)-submodule inside several \(2I\)-irreducibles (WP2), but the **one-dimensional order-three glue module** with its nontrivial \(C_6\) action cannot itself be extended as an invariant line for the full perfect group \(2I\).

## 5. WP5 — the exact Molien–Green spectral pairing

Let \(U=\mathbb C^2\) be the defining \(SU(2)\)-representation of \(2I\), and let \(b_{k,\rho}\) be the multiplicity of \(\rho\) in \(\operatorname{Sym}^k U\). Define the cumulative Molien multiplicity
\[
B_\rho(m)=\sum_{k=0}^{m}b_{k,\rho}.
\]
Its generating function is
\[
\sum_{m\geq0}B_\rho(m)t^m
=\frac{1}{1-t}\,
\frac1{120}\sum_{g\in2I}
\frac{\overline{\chi_\rho(g)}}{\det(I-t\,U(g))}.
\]

### 5.1 Exact leading and linear coefficients

Only the identity has eigenvalue \(1\) in the faithful defining representation \(U\). Its Molien summand is
\[
\frac{d_\rho}{120(1-t)^2}.
\]
After cumulative summation this becomes \(d_\rho/[120(1-t)^3]\), whose coefficient of \(t^m\) is
\[
\frac{d_\rho}{120}\binom{m+2}{2}
=\frac{d_\rho}{240}m^2+\frac{d_\rho}{80}m+\frac{d_\rho}{120}.
\]
Thus, for all nine irreducibles,
\[
\boxed{[m^2]B_\rho(m)=\frac{d_\rho}{240}.}
\]
This is a theorem from the Molien pole at \(t=1\), not a finite-range conjecture.

The only other double pole comes from the central element \(-I\), whose character is \(\epsilon_\rho d_\rho\), with \(\epsilon_\rho\in\{+1,-1\}\). Its cumulative summand is
\[
\frac{\epsilon_\rho d_\rho}{120(1-t)(1+t)^2}.
\]
All noncentral elements contribute at most simple poles and hence only bounded periodic terms. Consequently the exact linear coefficient is
\[
\boxed{
\ell_\rho(m)=\frac{d_\rho}{240}
\left(3+\epsilon_\rho(-1)^m\right).
}
\]
In particular it alternates between \(d_\rho/60\) and \(d_\rho/120\); the order is determined by the central character. This corrects the earlier T144 wording that gave \(0\) and \(d_\rho/120\). The additive constant \(1/2\) in the separate comparison polynomial \(f\) is not explained by this pole calculation.

### 5.2 The central Molien operator and Green operator

Let \(P_\rho\) be the central isotypic projector in the regular representation \(\mathbb C[2I]\). Its rank is \(d_\rho^2\). Define the cumulative Molien operator
\[
\mathcal M_m=\sum_\rho B_\rho(m)P_\rho.
\]
For the T157 Cayley graph, the Laplacian and its Moore–Penrose inverse are central:
\[
L=\sum_\rho\lambda_\rho P_\rho,\qquad
L^+=\sum_{\rho\ne\mathbf1}\lambda_\rho^{-1}P_\rho.
\]
They commute with \(\mathcal M_m\). The canonical trace pairing is therefore
\[
\boxed{
\mathcal T(m)=\operatorname{Tr}(L^+\mathcal M_m)
=\sum_{\rho\ne\mathbf1}
\frac{d_\rho^2}{\lambda_\rho}B_\rho(m).
}
\]
This is the Molien–Green transform established here: a linear, central spectral pairing, with no fitted normalization and no identification of Molien degree with graph distance.

The T157 exact spectrum gives
\[
\operatorname{Tr}(L^+)=\sum_{\rho\ne\mathbf1}\frac{d_\rho^2}{\lambda_\rho}
=\frac{3701}{315}.
\]
Combining the Molien quadratic coefficients with the regular-representation ranks gives
\[
[m^2]\mathcal T(m)
=\frac1{240}\sum_{\rho\ne\mathbf1}\frac{d_\rho^3}{\lambda_\rho}
=\boxed{\frac{30223}{151200}}.
\]
The corresponding linear coefficients of the transformed quasipolynomial are
\[
[m]_{\mathrm{even}}\mathcal T(m)=\frac{21863}{37800},
\qquad
[m]_{\mathrm{odd}}\mathcal T(m)=\frac{46943}{75600}.
\]
The T032 Molien numerators have degree at most \(30\) and denominator
\((1-t^{12})(1-t^{20})\). After cumulative summation, the common denominator is
\((1-t)(1-t^{12})(1-t^{20})\), which divides \((1-t^{60})^3\). Therefore \(\mathcal T(m)\) is an exact degree-two quasipolynomial of period dividing \(60\) after the finite initial range; the audit verifies the third \(60\)-step difference vanishes for \(m\geq180\) in the executable recurrence check.

### 5.3 Scope

**PROVED / EXACT_CERTIFICATE**
- The Molien quadratic coefficient \(d_\rho/240\) for all nine irreducibles.
- The parity-dependent linear coefficient \(d_\rho(3+\epsilon_\rho(-1)^m)/240\).
- The central operator formula for \(\mathcal T(m)\).
- The exact leading coefficient \(30223/151200\) and the two linear coefficients above.
- The exact \(60\)-step third-difference recurrence.

**NOT CLAIMED**
- An equality between Molien multiplicities \(B_\rho(m)\) and graph spectral multiplicities \(d_\rho^2\).
- A map from polynomial degree \(m\) to graph distance.
- A pointwise identity between the Molien generating functions and the graph Green kernel.
- A physical Green–Kubo law or an explanation of the additive constant \(1/2\) in \(f\).

Reproduce with:
\`\`\`bash
python audits/t158_molien_green_pairing.py
python -m pytest -q tests/test_t158_molien_green_pairing.py
\`\`\`

## 6. Epistemic status and next gate

**PROVED / EXACT_CERTIFICATE**
- There are exactly ten cyclic order-six subgroups of \(2I\).
- They form one conjugacy class; each normalizer has order twelve and is binary dihedral.
- The exact restriction table for all nine irreducibles is as displayed.
- The Vesica rational \(C_6\)-plane occurs in four irreducible \(2I\)-representations, with multiplicity two in the \(6\).
- The Molien–Green central trace pairing and its exact leading/linear coefficients are proved in WP5.
- The exact quaternion model verifies that every element of \(2I\) is a commutator; in particular \(2I\) is perfect.

**OBSTRUCTION TO CANONICITY**
- The unmarked 600-cell does not distinguish one of the ten \(C_6\) subgroups.
- The Vesica \(C_6\)-module does not determine a unique \(2I\)-irrep extension.
- The T159 glue line admits no nontrivial extension of its \(C_6\) action to all of \(2I\).

**STILL OPEN**
- A marked 600-cell axis/incidence datum that selects one subgroup and a specific representation extension.
- Any alternative full-\(2I\) lattice action that changes or enlarges the T159 glue data.
- A stronger operator intertwiner between the Molien covariant spaces and graph functions; WP5 establishes only the central trace pairing.

Reproduce with:
\`\`\`bash
python audits/t158_c6_2i_restrictions.py
python -m pytest -q tests/test_t158_c6_2i_restrictions.py
\`\`\`
