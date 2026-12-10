# Q6 Track B — executable anisotropic RGS prefix audit

**Status: executable diagnostic interface added; actual métro data and run remain OPEN.**

The archive-defined input sectors remain the fixed frames
\[
J_A,J_B\in\mathbb R^{188\times3},\qquad
Y_A=Q_{\rm tangent}J_A,\quad Y_B=Q_{\rm tangent}J_B.
\]
The prefix audit must consume their actual transported/restricted images on
one common relative triangulation. It must not synthesize new three-planes or
identify the sectors with selected eigenvectors.

## Input contract

The script scripts/audit_q6_track_b_anisotropic_prefixes.py accepts an NPZ exported
from the completed relative métro, with these arrays:

- prefix_ids: 305 unique ordered prefix identifiers;
- edge_counts: active degree-one cochain dimension at each prefix;
- Y_A, Y_B: arrays of shape (305, max_edges, 3), with active rows
  stored first;
- M1, A1: arrays of shape (305, max_edges, max_edges), where M1
  is positive definite and A1 is the symmetric Hodge stiffness on each
  active prefix;
- optional cochain_commutator_norms: shape (305, 2), containing the
  measured degree-zero and degree-one restriction/transfer commutator norms.

The padded portions beyond edge_counts[r] are ignored. The exporter is
responsible for using the same ordered edge basis for both frames and both
matrices at each prefix.

## Quantities computed

For each sector and prefix the audit computes
\[
G_{s,r}=Y_{s,r}^{T}M_{1,r}Y_{s,r},\qquad
Z_{s,r}=Y_{s,r}G_{s,r}^{-1/2},
\]
then
\[
H_{s,r}=Z_{s,r}^{T}A_{1,r}Z_{s,r},\qquad
D_{s,r}=H_{s,r}-\tfrac13\operatorname{tr}(H_{s,r})I_3.
\]
It reports rank, Gram eigenvalues, tr(D^2), det(D), relative
anisotropy, the A/B cross-energy block and its singular values, and the
eigenvalues of the joint 6x6 Hodge block. Rank loss is explicitly reported
as an inactive/degenerate sector. The first prefix with joint rank six is
reported; sectors are never silently dropped.

If commutator norms are supplied, they are checked against the declared
tolerance. If they are absent, the output explicitly says that no cochain-map
commutation claim is available.

## Limits

This script is a numerical consumer, not a constructor of the common
relative triangulation. It does not prove that the 305 neighborhoods are
literal unions of ordinary vertex stars, recognize PL balls/spheres, or
compute induced maps on H^0 and H^1. Those must be supplied and certified
by the relative-métro construction itself. Ambient link connectivity
screens are not valid substitutes for the prefix cochain data.

The unit tests use controlled finite-dimensional fixtures to test the
calculation and degeneracy reporting. They are not evidence that the actual
305-prefix data have been produced or that the anisotropic sectors survive
on the actual métro.
