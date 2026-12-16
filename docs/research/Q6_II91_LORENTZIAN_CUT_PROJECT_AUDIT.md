# Q6–II_{9,1} Lorentzian cut-and-project: first exact audit

**Status:** exact lattice/Coxeter identities plus a numerical eigenvalue-location diagnostic.  
**Primary source:** L. Boyle and S. Mygdalas, *Spacetime Quasicrystals*, arXiv:2601.07769v2 (13 Feb 2026), §IV.D.2.

## 1. What the source actually constructs

The source uses the even unimodular Lorentzian lattice II_{9,1}, with the E10 simple-root Gram (Schläfli) matrix. Its Coxeter element has one real reciprocal eigenvalue pair and four complex-conjugate pairs. The authors choose the real pair and one of the four complex pairs to define a four-dimensional invariant physical space of signature (3,1). The complementary invariant space is six-dimensional Euclidean, R^{6,0}. Thus there are four inequivalent 3+1 physical / 6D internal splittings.

This is **not** a direct orthogonal decomposition II_{9,1} = D6 ⊕ (Minkowski lattice). The irrational invariant subspaces are real subspaces of R^{9,1}; the lattice is the full rank-10 Lorentzian lattice.

## 2. Exact reconstruction in the simple-root basis

Let S be the 10x10 symmetric matrix with diagonal entries 2 and off-diagonal entries -1 at the E10 diagram edges:
(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(1,8),(8,9).
All other off-diagonal entries vanish.

For column vectors, the simple reflection in root i is
R_i = I - e_i(e_i^T S).
The Coxeter element is C = R_0 R_1 ... R_9. The audit checks exactly:
- det S = -1, and the exact LDL/Sylvester pivots have nine positive and one negative entry (signature (9,1));
- S is integral and even (diagonal root norms 2; since S is integral symmetric with even diagonal, x^T S x is even for every integer x);
- C is integral, det C = 1, and C^T S C = S;
- the characteristic polynomial is
  lambda^10 + lambda^9 - lambda^7 - lambda^6 - lambda^5 - lambda^4 - lambda^3 + lambda + 1.

These are exact integer/rational certificates. The numerical root-location diagnostic finds two real reciprocal roots and eight unit-circle roots. Selecting one of the four unit-circle conjugate pairs with the real pair gives the paper's four candidate 4D physical invariant subspaces; the remaining six dimensions form the internal invariant subspace. The spectral classification is marked NUMERIC here, not an exact algebraic root-isolation proof.

## 3. Relation to the existing Q6 work

The repository already contains three distinct constructions that must not be conflated:

1. Q6_D6_H3_CUT_AND_PROJECT_AUDIT: the Euclidean D6 / Z6 -> R3 ⊕ R3 golden projection.
2. Q6_MINKOWSKI_HOPF_S2_BRIDGE: a conformal (2,4)-signature Clifford/Hopf chart, dependent on a chosen 2+4 coordinate split.
3. Q6_MINKOWSKI_CUT_PROJECT_C5_C6_AUDIT: the cyclotomic Q(zeta_30) rank-eight construction with R2 ⊕ R6.

The present audit concerns a fourth object: the E10 Coxeter action on II_{9,1}, with four possible invariant R^{3,1} ⊕ R^6 decompositions.

The shared dimension six is a research lead, not an identification. In particular, the 6D internal real subspace is not automatically the root lattice D6, and Q6's 64 Boolean states are not yet mapped into it.

## 4. Next exact gates

- **G1 — source matrix replay:** done by this audit.
- **G2 — exact algebraic splitting:** isolate the Salem real pair and the four unit-circle quadratic factors over their algebraic number fields; construct exact spectral projectors.
- **G3 — internal representation comparison:** express the four 6D internal representations in an exact basis and compare their characteristic polynomials, invariant forms and integral structures with the existing D6 -> H3 representation.
- **G4 — Q6 intertwiner:** seek an explicit map from the six-coordinate Q6 carrier into the 10D lattice or its internal representation, preserving the stated Boolean labels and testing rank/kernel/equivariance. Do not identify the 49-dimensional mixed sector with six internal coordinates.
- **G5 — cut-and-project acceptance:** specify a bounded internal window/weight and physical sampling rule for II_{9,1}; verify regularity and a finite patch. The Q6 shell alone is not the infinite model set.
- **G6 — null cone and spinors:** only after G2–G5, compare the induced Lorentzian physical sector with the standard null cone, celestial sphere and SL(2,C) spin lift.

## 5. Reproduction

Run: python scripts/audit_ii91_e10_coxeter.py  
Run: python -m pytest tests/test_ii91_e10_coxeter.py -q

The script uses SymPy. Exact lattice and Coxeter identities are separated from the floating-point eigenvalue-location diagnostic.


## 6. Exact comparison: D6 versus E10 Coxeter generators

A second audit constructs the finite D6 Coxeter element from the D6 Dynkin diagram
(three arms of lengths 3, 1, 1) and compares it with the E10 Coxeter element
used above. It obtains the exact D6 characteristic polynomial
\[
\chi_{D6}(x)=(x+1)^2\Phi_{10}(x)
=(x+1)^2(x^4-x^3+x^2-x+1),
\]
and verifies \(C_{D6}^{10}=I\), \(C_{D6}^{5}\ne I\).

For the E10 element, exact polynomial gcd calculations give
\[
\gcd(\chi_{E10}(x),x^{10}-1)=1,
\qquad
\gcd(\chi_{E10}(x),x^{30}-1)=1.
\]
Therefore none of the E10 Coxeter eigenvalues is a 10th or 30th root of unity.
In particular, no invariant restriction of this E10 element can be conjugate
to the selected finite D6 Coxeter generator (nor to a finite order-30 Coxeter
generator) as a linear operator: the minimal polynomial of a restriction
would still have to divide the full characteristic polynomial, while a
finite-order restriction has only roots of unity as eigenvalues.

**Scope:** this is a precise obstruction to identifying these particular
Coxeter generators. It does not rule out an embedding of W(D6) or H3 through
a different subgroup/action, an intertwiner involving another E10 element,
or a Q6 Boolean-module map into the internal space.

Reproduction:
- `python scripts/audit_d6_e10_coxeter_obstruction.py`
- `python -m pytest tests/test_d6_e10_coxeter_obstruction.py -q`

Classification: `EXACT_CERTIFICATE` for the characteristic-polynomial gcd obstruction.
