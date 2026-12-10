# Track B: one global derived-neighbourhood construction gives all prefix SDRs

**Date:** 2026-12-10  
**Status:** exact PL construction for Condition (1), conditional only on the already documented ambient-fullness input; Conditions (2)–(3), (5′)–(6′), and Theorem 9.2 remain OPEN.

## 1. Fixed input

Let (M) be the combinatorial (6)-sphere triangulation used for Track B, and let (Gammasubset M) be the 304-vertex face-centred republic. The existing ambient construction/audit records that (Gamma) is a **full (induced) subcomplex** of (M): every ambient simplex whose vertices all lie in (V(Gamma)) is a simplex of (Gamma). The global order
[
v_1,ldots,v_{304}
]
is the face-centre order already fixed in `scripts/audits/q6_face_centre_hereditary_republic.py`.

For (0le rle304), put
[
W_r={v_1,ldots,v_r},qquad
Gamma_r=M[W_r]=Gamma[W_r].
]
The equality is exactly where fullness of (Gammasubset M) is used. It prevents extra ambient simplices on (W_r) from appearing in the target.

## 2. Simultaneous construction in one subdivision

Take the barycentric subdivision (operatorname{sd}M). A vertex of (operatorname{sd}M) is denoted (b_sigma), where (arnothing
esigmain M) is an original simplex.

For each prefix define
[
N_r=igcup_{win W_r}overline{operatorname{st}}_{operatorname{sd}M}(b_{{w}}).
	ag{2.1}
]
Set
[
U=N_{304}.
]
Thus every (N_r) is a subcomplex of the **same** (U), in the **same** triangulation; and (N_rsubseteq N_{r+1}). No separate regular-neighbourhood choices are made at different prefixes.

A simplex of (operatorname{sd}M) is a chain
[
sigma_0subsetneqsigma_1subsetneqcdotssubsetneqsigma_q
]
of nonempty simplices of (M). Such a chain belongs to (N_r) exactly when its smallest face meets (W_r):
[
sigma_0cap W_r
earnothing.
	ag{2.2}
]
Indeed, if (winsigma_0cap W_r), the chain can be augmented by the singleton face ({w}), so it lies in the closed star of (b_{{w}}). The converse follows from the definition of a closed star.

Equivalently, (2.1) is the closed derived neighbourhood of the full subcomplex (Gamma_r). To see this, a chain in the closed star of the barycentric vertex (b_	au), for (	auinGamma_r), is comparable with (	au); its smallest face is either a nonempty subface of (	au) or contains (	au), and hence meets (W_r). Conversely, (2.2) puts the chain in the star of (b_{{w}}) for some (winsigma_0cap W_r).

The standard PL derived-neighbourhood theorem therefore gives that every (N_r) is a codimension-zero PL regular neighbourhood of (|Gamma_r|) in (M). Since (N_rsubset U), this supplies the required nested prefix neighbourhoods inside one (U).

## 3. Explicit strong deformation retraction

Let (P_r) be the face poset
[
P_r={sigmain M: sigma
earnothing, sigmacap W_r
earnothing}.
]
By (2.2), (N_r) is exactly the order complex (Delta(P_r)).

Define
[
ho_r:P_rlongrightarrow F(Gamma_r),qquad
ho_r(sigma)=sigmacap W_r,
	ag{3.1}
]
where (F(Gamma_r)) is the poset of nonempty faces of (Gamma_r), ordered by inclusion.

This is well-defined: (sigmacap W_r
earnothing), and fullness gives
[
sigmacap W_rinGamma_r.
]
It is order-preserving, since (sigmasubseteq	au) implies
(sigmacap W_rsubseteq	aucap W_r). It is a retraction because
[
ho_r(	au)=	auquad	ext{for every }	auin F(Gamma_r).
]
Finally,
[
ho_r(sigma)subseteqsigma
]
for every (sigmain P_r). Thus the two order maps
[
operatorname{id}_{P_r},qquad
iota_rcircho_r
]
are related by the order homotopy (iota_rho_rleoperatorname{id}_{P_r}). The induced simplicial homotopy on order complexes is relative to (Delta(F(Gamma_r))=operatorname{sd}Gamma_r), because the two maps agree on that subposet. Consequently it is a **strong deformation retraction**
[
oxed{quad N_rsearrowoperatorname{sd}Gamma_r.quad}
	ag{3.2}
]
Identifying (|operatorname{sd}Gamma_r|=|Gamma_r|), this is the required SDR onto the prescribed induced prefix subcomplex. Formula (3.1) is the finite combinatorial retraction map; the order homotopy gives its canonical relative PL homotopy.

The construction is natural in (r): if (rle s), the inclusions (P_rsubseteq P_s) and the maps (ho_r,ho_s) commute on every face in (P_r):
[
ho_s(sigma)cap W_r
=sigmacap W_scap W_r
=sigmacap W_r
=ho_r(sigma).
]
So the prefix retractions are compatible under restriction, not merely independently existent.

## 4. What this closes

For the Track B 304-vertex order, the argument applies to **every** prefix, not only the 303 proper nonempty cuts. It establishes, in one common subdivision:

1. the star-union identity (2.1);
2. the nestedness (N_rsubseteq U);
3. regular-neighbourhood status of every (N_r);
4. an explicit order-poset retraction (3.1);
5. a strong deformation retraction (3.2), fixed on the target;
6. naturality of the retractions under prefix inclusions.

This is a proof of the global SDR part of Condition (1), provided the ambient fullness assertion is admitted from the ambient facet audit cited below. The new finite audit checks the actual 304-vertex order and all 303 proper prefix subcomplexes; the universal poset proof handles all ambient simplices without enumerating the very large (S^6) triangulation.

## 5. Exact limits — not silently promoted

This construction does **not** by itself certify:

- Condition (2): that (N_rcappartial U) is the required regular neighbourhood in (partial U);
- Condition (3): terminal link pieces, their complements, and hereditary compatibility;
- Conditions (5′)–(6′): the actual (H_0) and (H_1) maps of these exact (N_r) and complementary manifold pieces;
- the degree-three envelope identity (mathcal A^3(U)=mathcal A^3(Gamma));
- the Artinian/socle algebra, Lefschetz maps, biased Poincaré pairings, or Theorem 9.2.

In particular, the core (H_1) calculation is not substituted for (H_1(N_r)) or for the complement. The six-dimensional ambient target still requires the degree-one injections.

## 6. Reproducibility

- Input/order: `scripts/audits/q6_face_centre_hereditary_republic.py`.
- New finite prefix audit: `scripts/audits/q6_track_b_global_sdr.py`.
- Regression test: `tests/test_q6_track_b_global_sdr.py`.
- Ambient fullness premise: `research/Q6_CODIM_ZERO_METRO_FILTERED_NEIGHBOURHOODS_2026-12-09.md`, §1 (ambient facet audit: every 6-simplex meets the republic vertices in exactly one republic triangle, and every republic triangle occurs).
- This note proves the SDR theorem; the test checks the actual prefix filtration and its finite combinatorial hypotheses. CI status and mathematical status are recorded separately.
