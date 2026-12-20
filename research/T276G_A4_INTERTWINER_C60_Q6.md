# T276-G — Explicit common-A4 intertwiners between C60 and Q6

**Status:** exact finite-group audit implemented; CI is the executable verification gate.  
**Base:** T276-F-Singer / PR #1622.  
**Scope:** representation-theoretic bridge only; no geometric or kinematic map is asserted.

## 1. The two A4 actions

On the Q6 state set
\[
X_Q=\mathbb F_2^3\times\mathbb F_2^3,\qquad |X_Q|=64,
\]
the audit finds an explicit subgroup
\[
H_Q\cong A_4<GL(3,2)
\]
and lets it act diagonally:
\[
h\cdot(u,v)=(hu,hv).
\]

On the C60 rotational torsor, use the regular action of
\[
A_5=I\curvearrowright X_C,\qquad |X_C|=60.
\]
Choose the point stabilizer
\[
H_C=\{\sigma\in A_5:\sigma(4)=4\}\cong A_4.
\]
A generator-word map identifies the concrete subgroup H_Q with H_C. The audit checks all 144 products, not just the generator relations.

## 2. Orbit structure

The C60 torsor restricts to five regular H-orbits:
\[
60=5\cdot12.
\]
The Q6 action contains a regular H-orbit of size 12. The script searches the 64 states and records an explicit seed.

For each of the five C60 cosets, the audit constructs a sparse matrix
\[
M_i:\mathbb Q[X_C]\longrightarrow\mathbb Q[X_Q],
\qquad M_i\in\{0,1\}^{64\times60},
\]
whose support is the graph of the H-equivariant bijection between that C60 coset and the chosen regular Q6 orbit.

The exact equivariance identity is
\[
M_i(\rho_C(h)g,\rho_Q(h)q)=M_i(g,q)
\quad (h\in H).
\]
Each matrix has 12 nonzero entries and rank 12 over Q. Their source supports are disjoint, so the five maps are linearly independent elements of
\[
\operatorname{Hom}_{\mathbb Q[ A_4 ]}
(\mathbb Q[X_C],\mathbb Q[X_Q]).
\]

This is an actual nonzero intertwiner, not merely a shared subgroup name.

## 3. What it does not prove

- It is A4-equivariant, **not** A5-equivariant.
- It is not a canonical map C60→Q6; it depends on the chosen subgroup identification, free orbit and coset.
- It does not preserve the Q6 Hamming graph or its cubical boundary operators.
- It does not identify a Singer C7 with a C60 rotation. Such an embedding is impossible because 7 does not divide |A5|=60.
- It does not establish a mechanical Jitterbug path, a molecular correspondence, or a physical transport law.

## 4. Why this is useful

The obstruction to a direct Singer/A5 identification remains intact, but restriction to A4 produces a concrete common representation category in which nonzero maps exist. This is the correct mathematical level for the next comparison with:
- the Fano degree-seven module restricted to A4;
- the GAP permutation quotient of Q6;
- the 2T⊂2I binary lift;
- the 4-state invariant submodule and the 60-dimensional quotient.

The next audit should compare irreducible multiplicities and the GAP quotient's A4 restriction, then test whether any of these explicit intertwiners descends to a map compatible with Q6 incidence, Hodge operators, or complement duality. Do not infer this from the present permutation-module map.

## 5. Reproduction

```bash
PYTHONPATH=. python3 scripts/audits/t276g_a4_intertwiner.py
PYTHONPATH=. python3 -m unittest tests.test_t276g_a4_intertwiner -v
```

Epistemic labels:
- **EXACT_CERTIFICATE:** finite group orders, explicit A4 subgroup isomorphism, orbit calculations, sparse intertwiner entries, rank and equivariance.
- **OPEN:** canonical/geometric map, Hamming/cubical compatibility, A5 extension, GAP quotient compatibility, and physical interpretation.
