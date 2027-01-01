# GEOM-BB-34 — Exact Fano S4 projectors and binocular eye-swap spectrum

## 1. Purpose

GEOM-BB-33 constructed the unique Fano intertwiner Phi=N/168 from W to Lambda^2(V6), with image V8, and established V8 restricted to S4 is 2+3+3'. This dossier replaces the character-only statement by exact rational isotypic projectors and computes the double-transposition action.

## 2. Invariant metrics and orthogonal projectors

In the point-augmentation basis e1-e7,...,e6-e7 use G6=I6+11^T. On each Fano line, in basis (ea-ec,eb-ec), use GL=[[2,1],[1,2]], and let GW be the direct sum of these seven blocks. Let T3=3T* be the integer inclusion matrix already defined in GEOM-BB-33. The exact Gram identity is T3^T GW T3=21 G6.

Thus the GW-orthogonal projectors onto V6 and V8 are
P6=T3(21G6)^(-1)T3^T GW,  P8=I14-P6.

For the order-24 point stabilizer H=S4, the central idempotents are
P_lambda=(d_lambda/24) sum_{h in H} chi_lambda(h) rho_W(h) P8,
for lambda=2,3,3', with dimensions 2,3,3. The audit expands these as exact rational 14x14 matrices and verifies idempotence, pairwise zero products, completeness, and GW-self-adjointness. Their ranks are exactly 2,3,3'.

The physical bivector subspaces are the column spaces of N P2, N P3, N P3'. Their ranks are 2,3,3. The induced exterior-square Gram matrix G2 is used to verify the exact conformality identity
N^T G2 N = c GW P8
for a positive rational scalar c. Hence the three subspaces are mutually orthogonal also in the physical bivector image.

## 3. Eye exchange on the three summands

Order the four lines not containing Fano point 1 as in the audit. Select the double transposition (13)(24), represented on these four lines by permutation (2,3,0,1). Its unique preimage r in H has r^2=1.

Exact ranks of P_lambda +/- rho_W(r)P_lambda give:

| Fano summand | dimension | +1 eigenspace | -1 eigenspace |
|---|---:|---:|---:|
| 2 | 2 | 2 | 0 |
| 3 | 3 | 1 | 2 |
| 3' | 3 | 1 | 2 |

The residual two-dimensional module is fixed pointwise by the binocular double transposition. It cannot itself be the GEOM-BB-31 compensator, whose defining action squares to -I2.

Each triplet has the ordinary order-two pi-rotation spectrum (+1,-1,-1). This is compatible with a pi-rotation in each channel, but is not the order-four exchange of channels E=[[0,M],[-M,0]], E^2=-I6. That off-diagonal map is a different operation and is not produced by this one S4 element.

## 4. Interpretation and limits

Established: canonical orthogonal isotypic projectors once a Fano point is selected; an orthogonal 2+3+3' decomposition of the physical bivector image; the residual plane is fixed by the double transposition; each triplet carries a pi-rotation.

Not established: identification of these triplets with the physical Majorana channels; the orientation-line twist needed to put both channel actions in SO(3); an off-diagonal order-four exchange intertwiner; derivation of binocular M or the GEOM-BB-32 conjugate-channel transport; BBGN/Dirac coupling or CSS preservation.

In particular, Schur's lemma forbids a nonzero full-S4 intertwiner between the inequivalent 3 and 3' representations. Any candidate off-diagonal exchange must therefore use a smaller subgroup, a cocycle-twisted bundle map, or additional orientation data. It cannot be asserted as an S4-equivariant map between the two inequivalent irreducibles.

## 5. Epistemic status

- PROVED: exact rational central idempotents and orthogonal decomposition 2+3+3'.
- EXACT_CERTIFICATE: projector identities, ranks, metric self-adjointness, conformal metric identity, and eye-swap eigenspace dimensions.
- PROVED: the residual 2D module is fixed by the eye-swap double transposition and is not the order-four compensator.
- OPEN: Majorana-channel identification, orientation twist, off-diagonal exchange, Q6 connection derivation, BBGN coupling, CSS preservation, and continuum/Lorentz extension.

## Reproducibility

Run scripts/audit_geom_bb_34_fano_s4_orthogonal_projectors.py
Run python -m unittest discover -s tests -p 'test_geom_bb_34_fano_s4_orthogonal_projectors.py' -v
