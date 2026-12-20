# T254 — Möbius antipodal lift and the Anti-Twin double cover

**Classification:** **EXACT_CERTIFICATE** for the finite signed double cover of the subdivided cycle, its dihedral lifts, and the antipodal-lift relation. The equivariant filling-chain lift, an ambient Boolean-lattice antipodal map, a smooth throat, and a Kerr realization remain **OPEN**.

**Depends on:** T117, T247, T251, T252, T253.

**Audit:** `scripts/audits/q6_mobius_antitwin_antipodal_t254.py`  
**Tests:** `tests/test_q6_mobius_antitwin_antipodal_t254.py`

## 1. Question

T253 showed that the local meridian is transported around all twelve subdivided edges of (Z_{12}), while the fixed filling (C_{24}) is not preserved by the cycle stabilizer. T254 asks whether the sign transport itself can be represented as a two-sheeted object in which the antipodal operation exchanges the sheets.

The construction below is intrinsic to the embedded cycle (Z_{12}). It does **not** assert that Boolean complementation is an automorphism of the full proper-part Boolean order complex.

## 2. Exact signed double cover

Take the connected double cover
[
p:mathbb Z_{24}longrightarrowmathbb Z_{12},qquad p(j)=jpmod{12}.
]
The deck involution is
[
	au(j)=j+12pmod{24}.
]
A traversal of the base cycle once lifts from (j) to (j+12), hence ends on the opposite sheet. A second traversal returns to (j). In sign notation the monodromy is therefore
[
ho([Z_{12}])=-1.
]
This is the discrete Möbius sign local system already detected by T117/T248/T252, now represented explicitly as a connected two-sheeted cover.

## 3. Antipodal lift

The intrinsic antipodal involution of the six-cycle sends each of its six vertices to the opposite vertex. On its barycentric subdivision (Z_{12}), this is the half-turn
[
A(j)=j+6pmod{12},qquad A^2=1.
]
Choose the corresponding half-turn lift
[
widetilde A(j)=j+6pmod{24}.
]
Then the key identity is
[
oxed{widetilde A^2(j)=j+12=	au(j).}
]
Thus the lifted antipodal operation is order four, and its square is precisely the exchange of the two sheets. This is the exact finite statement behind the proposed Anti-Twin interpretation: antipodal transport is not an independent involution on the lifted object; applying it twice performs the twin exchange.

The statement concerns the intrinsic antipode of (Z_{12}), not yet an antipodal map on all 62 vertices of the order complex or on a continuum horizon.

## 4. Dihedral equivariance

The order-12 dihedral stabilizer (D_{12}) of the six-cycle acts on (Z_{12}) by
[
jlongmapsto pm j+2kpmod{12},quad k=0,ldots,5.
]
Every such symmetry has exactly two lifts to (Z_{24}), differing by (	au). The audit enumerates all 12 base symmetries and all 24 lifts, checks that the lifts preserve adjacency and commute with the deck exchange, and verifies that the kernel is exactly ({1,	au}). The lifted symmetry group therefore gives the exact sequence
[
1longrightarrow C_2langle	auangle
longrightarrow widetilde D
longrightarrow D_{12}
longrightarrow 1,
qquad |widetilde D|=24.
]
This is a finite equivariant lift of the sign cover; it is not a construction of the missing (D_{12})-equivariant filling chains.

## 5. Relation to the T253 meridians

The audit imports the T253 certificate and rechecks that all twelve local meridian incidences in the chosen (C_{24}) are odd modulo two. The sign-cover monodromy is an independent multiplicative datum: the twelve odd incidences are not multiplied together as twelve separate sign reversals. The sign (-1) belongs to one complete traversal of (Z_{12}).

This distinction prevents the erroneous inference ((-1)^{12}=+1) from a list of twelve local incidence parities.

## 6. Anti-Twin interpretation and limits

At the discrete cycle level, the two sheets are exchanged by (	au), and the lifted antipodal operation squares to that exchange. This supplies a precise combinatorial model for the proposed Anti-Twin throat mechanism: the two sectors are coupled by a nontrivial sign transport rather than being independent copies.

It does **not** yet prove:
- a smooth or Lorentzian throat geometry;
- a (D_{12})-equivariant family of the (C_{24}) filling chains or curvature representatives;
- an antipodal involution of the entire Boolean order complex;
- an identification with the antipodal horizon construction in Schwarzschild or Kerr;
- a derivation from the Kerr metric, its analytic extension, or its rotating horizon.

Those are separate extensions and remain **OPEN**.

## 7. Reproduction

```bash
python -m pytest -q tests/test_q6_mobius_antitwin_antipodal_t254.py
python scripts/audits/q6_mobius_antitwin_antipodal_t254.py
```

**Conclusion:** T254 certifies a connected (2)-fold cover of (Z_{12}), nontrivial sign monodromy, a 24-element lifted dihedral symmetry group, and the relation (widetilde A^2=	au). The Anti-Twin interpretation is exact at this discrete cover level; the continuum throat and Kerr correspondence remain open.

## 8. Literature context

Antipodal identifications and sign changes at black-hole horizons have been proposed in the literature, notably:
- G. 't Hooft, “Black Hole Unitarity and Antipodal Entanglement,” *Foundations of Physics* 46 (2016), DOI: 10.1007/s10701-016-0014-y.
- G. 't Hooft, “Virtual Black Holes and Space-Time Structure,” *Foundations of Physics* 48 (2018), 1134–1149, DOI: 10.1007/s10701-017-0133-0. This work discusses a timelike Möbius-strip construction and sign reversal under antipodal identification.
- G. 't Hooft, “Black hole microstates” (2018), which discusses extending antipodal identification ideas to Kerr and Kerr–Newman backgrounds.

These works motivate the comparison but do not identify the finite (Z_{24}\to Z_{12}) cover constructed here with a Kerr horizon. T254 establishes only the discrete covering and lift identities; the geometric and dynamical correspondence remains OPEN.
