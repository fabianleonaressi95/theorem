# Q6 Track B: exact obstruction to identifying derived neighbourhoods with literal vertex stars

**Date:** 2026-12-10  
**Status:** `PROVED` for the mismatch in the fixed barycentric derived-neighbourhood model; this is not a no-go theorem for every possible relative triangulation.

## 1. Fixed model

Let (M) be the fixed combinatorial PL (6)-sphere and let (Gammasubset M) be the full induced face-centre republic. Its 1-skeleton is connected: the 64 cube vertices induce the connected 6-cube graph, and each of the 240 square-centre vertices is joined to the four cube vertices of its square.

Fix the frozen order (v_1,ldots,v_{304}), and write
[
W_r={v_1,ldots,v_r},qquad Gamma_r=Gamma[W_r].
]
In (operatorname{sd}M), use the common derived-neighbourhood model
[
U=mathcal N(Gamma),qquad
N_r=mathcal N(Gamma_r),
]
where (mathcal N(K)) is the subcomplex formed by chains
[
F_0subsetneqcdotssubsetneq F_q
]
whose least face (F_0) belongs to (K). The vertex of (operatorname{sd}M) corresponding to a nonempty face (F) is denoted (b(F)).

## 2. Crossing-edge obstruction

**Lemma.** For every proper nonempty prefix (W_r), (1le rle303),
[
N_r
eigcup_{vin W_r}operatorname{st}_{U}(b({v})).
]

**Proof.** Since the 1-skeleton of (Gamma) is connected and (W_r) is a nonempty proper subset of its vertices, there is an edge
[
e={u,z}inGamma^{(1)},qquad uin W_r,quad z
otin W_r.
]
The strict face chain ({u}subsetneq e) is a simplex of (operatorname{sd}M). Its least face ({u}) belongs to (Gamma), so the chain simplex
[
[b({u}),b(e)]
]
belongs to (U). Therefore its face ([b(e)]) belongs to the closed star of (b({u})) in (U), and hence
[
b(e)inigcup_{vin W_r}operatorname{st}_{U}(b({v})).
]

On the other hand, the zero-simplex ([b(e)]) belongs to (N_r) if and only if its least face (e) belongs to (Gamma_r). This is false because (z
otin W_r). Thus (b(e)
otin N_r), proving the inequality. (square)

This gives a witness for **each of the 303 internal prefixes**, not merely one counterexample.

## 3. What the obstruction means

The simultaneous derived-neighbourhood construction remains valid:
[
N_rsearrow_{mathrm{PL}}Gamma_r,qquad
N_rsubseteq N_squad(rle s).
]
Its exact owner-block decomposition also remains valid:
[
N_r=igcup_{vin W_r}mathsf B_v.
]
But in this fixed triangulation the owner blocks cannot simply be renamed as the ordinary closed stars of the original tabula vertices. The crossing-edge witness disproves that identification.

The obstruction is local and explicit: a closed star of an earlier vertex contains the barycentre of every incident crossing edge, while the derived neighbourhood of the induced prefix excludes that barycentre.

## 4. Scope and repair target

This lemma rules out the **naïve identification in the present (operatorname{sd}M) model**. It does not prove that no relative subdivision or different codimension-zero triangulation can realize Adiprasito's literal star-union identity.

A valid repair must therefore do more than refine notation. It must construct a new common relative triangulation (T) and a codimension-zero (U_T) such that, simultaneously for all prefixes,
[
N^{T}_{W_r}U_T
=igcup_{vin W_r}operatorname{st}_{U_T}(v),
]
while preserving the prescribed induced tabula and proving the required SDR onto (U_T[W_r]). If this cannot be achieved, the owner-block system remains useful exact geometry but does not close Condition (1).

The boundary-trace condition (2), terminal-link/complement condition (3), and actual (H_0+H_1) inclusion gates (5′)–(6′) remain separate obligations.

## 5. Status

- **PROVED:** the current barycentric derived-neighbourhood system fails the literal-star identity at every proper nonempty prefix.
- **EXACT_CERTIFICATE (existing PR #1283):** nested derived neighbourhoods, their SDRs, and owner-block identities.
- **OPEN:** existence or nonexistence of a different common relative triangulation satisfying the literal railway star identities; Conditions (2), (3), (5′), (6′); global Theorem 9.2 application.

No impossibility claim is made beyond the fixed derived-neighbourhood model.
