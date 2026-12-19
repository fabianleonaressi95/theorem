# T253 — Equivariant transport of the Q6 Möbius meridian family

**Classification:** **EXACT_CERTIFICATE** for the finite permutation-group stabilizers, orbits, and all twelve boundary incidences. **TOPOLOGICAL_TRANSPORT** for the induced transport of local normal spheres and sign characters. A fixed globally invariant defect or an equivariant filling/curvature family remains **OPEN**.

**Depends on:** T117, T247, T249, T251, T252.

**Audit:** `scripts/audits/q6_mobius_equivariant_meridian_t253.py`  
**Tests:** `tests/test_q6_mobius_equivariant_meridian_t253.py`

## 1. Question

T252 certifies one local normal meridian at the edge
\[
e=({0})\subset({0,1}).
\]
T253 asks whether the defect is fixed by symmetry, or whether the symmetry acts by transporting it through a family of defects. These are different statements.

The ambient group (S_6) acts on the proper-part Boolean order complex by permuting the six atoms. It need not preserve one selected cycle, filling, or normal sphere.

## 2. Exact finite-group calculation

The audit enumerates all (6!=720) coordinate permutations.

For the T117 subdivided six-cycle (Z_{12}):
- its stabilizer in (S_6) has order (12), identified with the dihedral group (D_{12});
- its (S_6)-orbit has size (720/12=60);
- this (D_{12}) acts transitively on the twelve rank-preserving subdivided edges of (Z_{12}).

For the selected rank-preserving edge (e=({0})subset({0,1})):
- its stabilizer in (S_6) has order (24), fixing the two distinguished atoms and permuting the other four;
- its (S_6)-orbit has size (30), consisting of all incidences (({i})subset({i,j})), (i\ne j);
- its stabilizer inside the cycle stabilizer (D_{12}) is trivial. Thus the (D_{12})-orbit of (e) consists of all twelve subdivided edges of (Z_{12}).

The audit also recomputes the incidence of every one of the twelve boundary edges in the chosen (C_{24}). Each coefficient is odd, so every corresponding local normal-slice meridian has odd mod-2 linking with (Z_{12}).

## 3. What is equivariant

The correct object is a **transported family**, not a single invariant defect:
- (S_6) transports the selected local normal-link sphere to the normal sphere at each of the 30 rank-preserving incidences in its orbit.
- The subgroup (D_{12}) preserving (Z_{12}) transports the meridian through all twelve local positions on that cycle.
- Under this transport, the meridian sign character remains (mu\mapsto-1).

The normal-link construction is natural under coordinate permutations: the image of the link of an edge is the link of the image edge. Its (S^2) PL type and local meridian character are therefore transported, not fixed pointwise.

## 4. What is not equivariant

T249 gives the chosen filling (C_{24}) stabilizer order (2), whereas the cycle stabilizer has order (12). Hence the fixed (C_{24}) is not (D_{12})-invariant. T253 does not claim that a single filling or curvature representative is preserved by the cycle symmetry.

In particular:
- no single normal sphere is invariant under all (S_6);
- no single complement (S^4\setminus D) is asserted to be (S_6)-invariant;
- no (D_{12})-equivariant family of fillings or curvature representatives has yet been constructed;
- no physical or continuum realization is claimed.

## 5. Reproduction

```bash
python -m pytest -q tests/test_q6_mobius_equivariant_meridian_t253.py
python scripts/audits/q6_mobius_equivariant_meridian_t253.py
```

**Conclusion:** the obstruction is to a fixed invariant representative, not to equivariant transport. T253 certifies the finite (S_6/D_{12}) orbit structure and the odd incidence at all twelve local meridians. The equivariant chain/curvature lift remains OPEN.
