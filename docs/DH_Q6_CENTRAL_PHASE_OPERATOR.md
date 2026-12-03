# Davenport–Heilbronn phase lifted to the Q6 cubical cochain complex

**Status:** exact finite combinatorial construction and numerical Cayley-operator tests; not a derivation of the fine-structure constant. The operator is canonical after selecting the order-four conjugacy class, but that selection is not yet forced by a physical variational principle.

## 1. Arithmetic input

For the primitive odd quartic character modulo 5, the normalized Gauss-sum root number is
\[
W_5=\frac{\tau(\chi)}{i\sqrt5}
=\frac{1+i\kappa_5}{1-i\kappa_5},\qquad
\kappa_5=\frac{\sqrt{10-2\sqrt5}-2}{\sqrt5-1}.
\]
This is the q=5 Davenport–Heilbronn phase. It is not the q=7 order-six parameter \(\kappa_7\) in the existing heptagon/vesica/C6 audit.

## 2. Canonical order-four class in the automorphism group of Q6

The coordinate permutation group \(S_6\) acts by cubical automorphisms on
\[
Q_6=\{0,1\}^6.
\]
Its conjugacy class of cycle type \((4,1,1)\) contains
\[
\binom64(4-1)!=90
\]
four-cycles. Each induces orthogonal signed permutation actions
\[
\rho_q(g):C^q(Q_6;\mathbb C)\to C^q(Q_6;\mathbb C),
\quad q=0,1,2,
\]
on oriented cubical cochains. The cochain dimensions are 64, 192 and 240.

Define the inverse-closed class average
\[
A_q=\frac1{90}\sum_{g\in\mathcal C_{(4,1,1)}}\rho_q(g).
\]
Since inversion preserves the class, \(A_q^*=A_q\). Since each \(g\) is a cubical automorphism,
\[
D_0A_0=A_1D_0,\qquad D_1A_1=A_2D_1.
\]
The implementation checks these identities on the full integer incidence matrices.

The average is central for the coordinate-permutation action of \(S_6\), so no preferred four-tuple of axes is selected.

## 3. Lift the DH phase by Cayley functional calculus

Set
\[
\boxed{U_q(\kappa_5)=
(I+i\kappa_5 A_q)(I-i\kappa_5 A_q)^{-1}.}
\]
Because \(A_q\) is Hermitian and \(\kappa_5\) is real, \(U_q\) is unitary. The coboundary identities imply
\[
D_0U_0=U_1D_0,\qquad D_1U_1=U_2D_1.
\]
Thus this is a unitary operator on the Q6 cubical cochain complex, compatible with its differential. With the standard cochain inner products it also commutes with the corresponding combinatorial Hodge Laplacians.

Every coordinate permutation fixes the constant zero-cochain. Therefore \(A_0\mathbf1=\mathbf1\), and
\[
U_0\mathbf1=W_5\mathbf1.
\]
This is the precise operator-level insertion of the DH root phase into Q6.

### Six-direction sector

The normalized subspace of edge cochains constant on each of the six coordinate-direction classes is invariant. The compression of \(A_1\) to this sector is
\[
A_{\rm dir}=\frac15 I_6+\frac{2}{15}\mathbf1\mathbf1^T.
\]
Its eigenvalues are 1 on the trivial direction and 1/5 on the five-dimensional standard direction sector. The audit verifies the compression from the full 192-edge action.

## 4. What this does and does not establish

**Established by construction and tests**
- the 90-element order-four conjugacy class in \(S_6\);
- its induced actions on 64 vertices, 192 edges and 240 square faces;
- exact integer cochain equivariance;
- symmetric class-average operators;
- unitary Cayley transforms compatible with \(D_0,D_1\);
- the DH root number \(W_5\) as eigenphase on the constant zero-cochain mode;
- the six-direction compression above.

**Still open**
- whether this order-four class average is uniquely selected by the DH character rather than a natural candidate;
- derivation of the sphere model's angular coefficient from \(A_q\);
- derivation of alpha from the spectrum of \(U_q\);
- identification with the q=7 \(C_6\)/Eisenstein multiplication operator beyond the shared Q6 cochain setting;
- a map from these operators to De Aquino's superparticle mass, temperature and absorption parameters;
- any validated H2+ prediction.

The naive substitution \(k=\kappa_5\) in the sphere closure ansatz \(s=1-k\alpha\) does not reproduce the earlier tree-level result: it gives inverse coupling approximately 26.57. The value approximately 137.19 requires \(k=\sqrt2\) and the uniform-angle prescription. Thus the DH Cayley coordinate cannot simply be identified with the geometric coefficient.

De Aquino's equation remains a separate model-specific proposal. A common physical scalar map must be derived from an action or observable without inserting alpha as a target.

## 5. Reproducibility

Run the module audits.dh_q6_central_phase_operator and its corresponding unittest module. The script uses NumPy. Integer incidence and group-sum identities are checked exactly; the Cayley matrix identities are checked to floating-point tolerance.

## References and internal crosswalk

- q=5 phase audit: audits/davenport_heilbronn_de_aquino_bridge.py
- two-sphere closure: audits/independent_alpha_phase_closure.py
- q=7 heptagon/vesica/C6 intertwiner: audits/q6_c6_gauss_vesica_intertwiner.py and docs/Q6_C6_GAUSS_VESICA_INTERTWINER.md
- q=7 Eisenstein multiplication operator: audits/vesica_eisenstein_c6_kappa7_bridge.py and docs/VESICA_EISENSTEIN_C6_KAPPA7_BRIDGE_2026-12-01.md
- De Aquino source audit: docs/DAVENPORT_HEILBRONN_DE_AQUINO_ALPHA_BRIDGE.md

The q=5 and q=7 arithmetic strands remain distinct.
