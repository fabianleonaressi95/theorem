# D6 Quaternionic Multiplicity Extension v0.1

**Result:** minimal multiplicity doubling admits a D6-equivariant antiunitary complex structure with square -I. Algebraic construction; no physical implementation is claimed.

## 1. Starting representation

The existing six-channel representation is V_Q=C^2_sheet tensor C^3_mode, is real, and decomposes into four pairwise inequivalent real-type irreducibles of dimensions 1,1,2,2, each once. Its commutant is C^4, of complex dimension 4. No D6-commuting antiunitary with square -I exists on this multiplicity-free space.

## 2. Minimal enlargement

Set V_tilde=V_Q tensor C^m and rho_tilde(g)=rho(g) tensor I_m. Each irreducible now has multiplicity m and End_D6(V_tilde)=direct_sum_4 M_m(C). For m=2 let epsilon=[[0,1],[-1,0]], epsilon^2=-I, and define Sigma=(I_6 tensor epsilon)K. Because the D6 generators are real and epsilon acts only on multiplicity, Sigma commutes with the full lifted D6 action and Sigma^2=-I_12.

## 3. Minimality

On each real-type irreducible block Schur's lemma reduces a commuting antiunitary to B K on the multiplicity space. The square condition is B conjugate(B)=-I_m. Taking determinants gives |det B|^2=(-1)^m, so m must be even. m=2 is minimal; every even m admits a direct sum of this 2x2 structure. This is a representation-theoretic multiplicity statement, not a claim that every physical enlargement must use a two-level ancilla.

## 4. D6- and SU(2)-compatible Jones fibre

The six-channel representation contains the trivial line v0=(1,1,1,1,1,1)/sqrt(6). Define Phi:J -> v0 tensor J in V_tilde, with SU(2) acting on the added C2. Let Sigma=(I6 tensor epsilon)K and Theta=epsilon K. Then Phi is D6-equivariant for the trivial D6 action on the Jones source, SU(2)-equivariant, and Sigma Phi(J)=Phi(Theta J). The pseudoreality identity epsilon conjugate(U)=U epsilon makes Sigma commute with the lifted SU(2) action.

This is a genuine bridge on the D6-singlet fibre, not an embedding of the entire six-channel representation as a Jones doublet.

## 5. What this does not repair

The unitary sheet exchange remains tau=r^3 with tau^2=+I. Sigma is a distinct antiunitary with square -I, not tau. Therefore the old equation Phi Theta=tau Phi remains impossible: multiplicity enlargement does not alter the linear/antilinear parity mismatch.

## 6. Reproducibility

Run python -m audits.d6_quaternionic_multiplicity and pytest -q tests/test_d6_quaternionic_multiplicity.py. The audit checks Sigma^2=-I, commutation with both D6 generators, SU(2) compatibility on the Jones fibre, the D6-singlet embedding, and commutant dimension 16. Tests are included but have not been executed in this authoring session.

## 7. Epistemic status

- PROVED (representation theory): even multiplicity is necessary for a commuting quaternionic structure on each real-type isotypic block.
- EXACT CONSTRUCTION: m=2, Sigma=(I6 tensor epsilon)K.
- NUMERIC CHECKS: commutators, square, and intertwining residuals are included.
- OPEN: physical identification of the added multiplicity with an optical/ionic degree of freedom.
- OPEN: encoding of all 64 Q6 vertices and experimental predictive advantage.
