# Q6 / Theodorus torsion: exact audit of the two-block trial

**Status: EXACT_COMBINATORIAL for the stated trial; OPEN for the intended Q6 torsion construction.**

## 1. Geometric input from the Spiral of Theodorus

For unit successive legs, the right-triangle recurrence is
\[
r_{n+1}^2=r_n^2+1,\qquad r_1=1,
\]
hence \(r_n=\sqrt n\). In particular, the first two radii are \(1\) and \(\sqrt2\).

This establishes the geometric origin of those two numbers. It does **not**, by itself, specify a 3-form on \(\mathbb R^6\), a Q6 incidence rule, or an exchange operator. Those are additional mathematical data and must be stated rather than inferred from the picture.

## 2. A transparent first trial

Choose an orthonormal basis \(e_1,\ldots,e_6\), split into two orthogonal 3-planes, and take
\[
H_{\mathrm{trial}}=e_{123}+\sqrt2\,e_{456},
\qquad e_{ijk}=e_i\wedge e_j\wedge e_k.
\]
On the real exterior algebra \(\Lambda^*(\mathbb R^6)\), define
\[
K_{\mathrm{trial}}=\varepsilon(H_{\mathrm{trial}})
                  +\varepsilon(H_{\mathrm{trial}})^*.
\]
Write
\[
A=\varepsilon(e_{123})+\varepsilon(e_{123})^*,\qquad
B=\varepsilon(e_{456})+\varepsilon(e_{456})^*.
\]
Then \(K_{\mathrm{trial}}=A+\sqrt2 B\). Since the two 3-forms have disjoint supports and odd degree,
\[
AB+BA=0.
\]
Moreover, \(A^2=P_1\) and \(B^2=P_2\), where \(P_1\) (respectively \(P_2\)) projects onto exterior degrees 0 or 3 in the first (respectively second) 3-plane. Therefore
\[
K_{\mathrm{trial}}^2=P_1+2P_2.
\]

Each 3-plane has a 2-dimensional active subspace (degrees 0 and 3) and a 6-dimensional inactive subspace (degrees 1 and 2). Tensoring these gives the complete decomposition:

| First block | Second block | Dimension | Eigenvalues of \(K_{\mathrm{trial}}\) |
|---|---|---:|---|
| active | active | 4 | \(+\sqrt3\) (2), \(-\sqrt3\) (2) |
| active | inactive | 12 | \(+1\) (6), \(-1\) (6) |
| inactive | active | 12 | \(+\sqrt2\) (6), \(-\sqrt2\) (6) |
| inactive | inactive | 36 | 0 (36) |

Thus the exact spectrum is
\[
\boxed{(\pm\sqrt3)^2,\quad(\pm1)^6,\quad
       (\pm\sqrt2)^6,\quad 0^{36},}
\]
where the superscript on each signed pair denotes the multiplicity of **each** sign. In particular,
\[
\operatorname{rank}K_{\mathrm{trial}}=28,
\qquad
\operatorname{Tr}(K_{\mathrm{trial}}^2)
=4\cdot3+12\cdot1+12\cdot2=48.
\]
The rank 28 agrees with the previously quoted rank, but the previously quoted trace 32 and spectrum do not follow from this trial.

## 3. Symmetries: what is and is not proved

Because \(K_{\mathrm{trial}}\) changes exterior degree by an odd number, the degree-parity operator
\[
\Gamma|_{\Lambda^k}=(-1)^k I
\]
satisfies
\[
\Gamma K_{\mathrm{trial}}\Gamma^{-1}=-K_{\mathrm{trial}}.
\]
This proves spectral symmetry about zero.

By contrast, let \(S\) be the plain exterior lift of the block exchange
\((e_1,e_2,e_3)\leftrightarrow(e_4,e_5,e_6)\). Then
\[
SK_{\mathrm{trial}}S^{-1}=B+\sqrt2 A
\ne -A-\sqrt2 B=-K_{\mathrm{trial}}.
\]
So the plain block exchange is **not** the requested anticommuting symmetry. A different, explicitly defined exchange action (possibly with an additional sign or internal transformation) would have to be supplied and checked.

## 4. Comparison with the proposed target

The target previously stated was
\[
m(+\sqrt2)=m(-\sqrt2)=2,\qquad
m(+1)=m(-1)=12,\qquad m(0)=36.
\]
It has rank 28 and trace-square
\[
4\cdot2+24\cdot1=32.
\]
It is not the spectrum of \(H_{\mathrm{trial}}\). No coefficient adjustment is made here to force that target.

## 5. What remains necessary for the Q6 construction

To derive the target from the intended model, the following inputs must be fixed explicitly:

1. The map from each of the 64 Q6 states (or its two trigrams) to the coefficients and support of the 3-form \(H_\tau\).
2. The precise real inner product and induced adjoint on \(\Lambda^*(\mathbb R^6)\).
3. The exchange operator \(S\) on the exterior basis, including its signs.
4. The exact rule by which the successive Theodorus radii enter the state-dependent torsion. The first radii \(1,\sqrt2\) are geometric data; they do not determine this rule uniquely.

Until those data are supplied and the resulting 64-by-64 matrix is audited, the target spectrum must remain **OPEN**, not labelled as a theorem.

## 6. Reproducible exact audit

Run the following command from the repository root:

    python3 research/q6_theodorus_torsion_audit/audit_two_block_trial.py

The script uses only the Python standard library and exact arithmetic in \(\mathbb Q(\sqrt2)\). It constructs the 64-by-64 operator, checks self-adjointness, computes rank by exact Gaussian elimination, checks the diagonal of its square and its multiplicities, verifies the trace-square, and distinguishes degree-parity anticommutation from plain block exchange.

**Epistemic labels:** the Theodorus recurrence and the spectrum of this explicit trial are exact; the identification of this trial with the intended Q6/Borgi–Guadagnuolo–Naressi torsion, and the proposed target spectrum, remain **OPEN**.
