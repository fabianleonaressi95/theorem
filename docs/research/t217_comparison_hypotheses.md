# T217 — Hypotheses for comparing throat class and V6
# without forcing invariance

Status: proposal document.  T216 proved V6 has zero
multiplicity in ordinary H*(T^6) under the implemented
G0 action.  The orthogonality is a theorem about TRIVIAL
coefficients; it does not exclude the channel in richer
structures.  Four hypotheses, ordered by mathematical
precision.

## H1 — Orbifold / twisted-sector cohomology (PRIMARY)

Replace T^6 by the quotient orbifold [T^6 / G0] or, on the
ball side, [I^6 / G0].  Orbifold cohomology decomposes as

    H*_orb = H*(X)^G  (+)  direct sum over nontrivial
    conjugacy classes [g] of twisted sectors
    H*(X^{h}, C_{Z(h)})^{Z(h)}.

The untwisted sector reproduces ordinary invariants --
where V6 is absent by T216.  But TWISTED sectors are
supported on fixed-point sets X^h (subtori of T^6) with
coefficients in centralizer reps.  V6 can appear there
even though it is absent globally: its isotypic content
is tested against chi restricted to Z(h), not against
chi_{Lambda*R^6}.

Concrete next computation: for each conjugacy class of
G0, compute dim X^h (fixed subtorus dimension from the
signed-permutation matrix), restrict chi_V6 to Z(h), and
evaluate twisted-sector multiplicities.  All ingredients
exist (vertex_perm_of, chi_v6 machinery of T216).

Why this is the right frame: it does not force G0
invariance of omega_all (which has index-32 stabilizer)
or of V6; it asks where each lives in the orbifold
decomposition.  It is also the natural habitat for a
"channel" -- discrete torsion / twisted sectors are where
representation labels attach to geometry.

## H2 — Local coefficients / Borel construction

H*(T^6; L_rho) for rho = V6 as a local system on the
quotient: cohomology with coefficients in the rep defines
a flat bundle; its cohomology is H*(T^6) tensor-invariants
-- expected zero by the same character argument, BUT the
equivariant/Borel version H*_G0(T^6; V6) =
H*(EG0 x_G0 T^6) has an E2 page
H^p(BG0; H^q(T^6) tensor V6) where the LOCAL system on BG0
can pair V6 with classes through characteristic classes.
Cheaper than H1, weaker: certifies or kills the simplest
version.

## H3 — Fiber-bundle / spectral sequence (uses T209)

The cut-and-project split R^6 = E_par (+) E_perp suggests
Q6 as a (discrete) bundle: physical base carrying the
throat class, internal fiber carrying V6.  In a product
or fibration, classes meet in the Leray-Serre spectral
sequence WITHOUT equivariance:

    E2^{p,q} = H^p(base; H^q(fiber))  =>  H^{p+q}(total)

Hypothesis: there is a subcomplex/quotient of Q6
realizing base=T^6-ish (throat class) and fiber carrying
the 64-vertex function rep (V6).  Test: find a
subcomplex F of K whose cohomology contains the V6
isotypic piece, then compute the E2 page of the pair.
The vertex rep itself (64-dim) is the natural fiber
candidate -- V6 already lives there by definition.

## H4 — Non-equivariant metric bridge (standing)

The PSU spatial metric g = gc +/- gr is the only
structure known to break G0 while preserving the throat.
If a DEC star or codifferential exists compatible with
that metric (the obstruction of T207-T208 was
Whitney-star incompatibility on the BALL; on T^6 the
flat metric may suffice), the channel could couple
through Hodge-theoretic rather than symmetry-theoretic
maps.  Least developed, least committal.

## Recommendation

Compute H1 first: it is finite (conjugacy classes of a
4608-element group with explicit matrices), uses only
verified machinery, and either produces the first
non-equivariant-free comparison or certifies that orbifold
cohomology also separates the two structures -- itself a
publishable structural statement.
