# Q6: exact antipodal deck-parity homology and integral Smith audit

## Scope

This audit splits the cellular chain complex of the 2-skeleton of the
6-cube under the geometrically reconstructed antipodal involution. The
antipode is obtained from the archived immersion by minimizing
\(\|X_v+X_w\|\); it is not assumed to be the binary complement
\(v\mapsto63-v\).

The cellular complex has dimensions
\[
(C_0,C_1,C_2)=(64,192,240).
\]
The deck involution acts freely on vertices, edges, and square faces, and
commutes with both cellular boundary maps. Over \(\mathbb Q\), because
2 is invertible, the chain complex splits into its two parity sectors:
\[
C_*(Q_6;\mathbb Q)=C_*^+\oplus C_*^-.
\]
Each sector has chain dimensions \((32,96,120)\).

## Rational parity decomposition

The exact rational ranks and Betti numbers are:

| Sector | rank \(\partial_1\) | rank \(\partial_2\) | \((b_0,b_1,b_2)\) |
|---|---:|---:|---:|
| Deck-even \(+\) | 31 | 65 | \((1,0,55)\) |
| Deck-odd \(-\) | 32 | 64 | \((0,0,56)\) |
| Sum | — | — | \((1,0,111)\) |

Thus
\[
H_2(Q_6;\mathbb Q)=H_2(Q_6;\mathbb Q)^+
\oplus H_2(Q_6;\mathbb Q)^-,
\qquad 111=55+56.
\]
The deck-even sector is invariant homology. The deck-odd sector is the
rank-one sign-local-system sector of the antipodal double cover.

## Integral Smith normal forms

The Smith normal forms were computed exactly over \(\mathbb Z\), not
inferred from rational ranks.

| Chain complex | \(\partial_1\) nonzero invariant factors | \(\partial_2\) nonzero invariant factors |
|---|---|---|
| Full integral complex | \(1^{63}\) | \(1^{129}\) |
| Deck-even eigenlattice | \(1^{31}\) | \(1^{64},2\) |
| Deck-odd eigenlattice | \(1^{31},2\) | \(1^{64}\) |

For the full cellular complex, the Smith data certify
\[
H_0(Q_6;\mathbb Z)\cong\mathbb Z,\qquad
H_1(Q_6;\mathbb Z)=0,\qquad
H_2(Q_6;\mathbb Z)\cong\mathbb Z^{111}.
\]
In particular, the full \(H_2\) is torsion-free.

The integral homology of the two parity eigenlattices separately is
different:
\[
H_0^+\cong\mathbb Z,\quad H_1^+\cong\mathbb Z/2,
\qquad
H_0^-\cong\mathbb Z/2,\quad H_1^-=0.
\]
The order-two class in \(H_1^+\) follows from the index-two saturation
of the image of \(\partial_2^+\) in \(\ker\partial_1^+\); the order-two
class in \(H_0^-\) is the cokernel torsion of \(\partial_1^-\).

**Crucial integral caveat.** The plus/minus eigenlattices split the
cellular chain complex over \(\mathbb Q\), but their sum is not the full
integral cellular lattice as a direct sum. The sum/difference basis on
each antipodal cell pair has determinant \(2\). Consequently, the
sectorial \(\mathbb Z/2\) terms are lattice-gluing effects and must not
be added as though they were torsion in the homology of the original
complex. The full integral Smith computation gives \(H_1=0\) and
\(H_2=\mathbb Z^{111}\), with no torsion.

## Reproduction

Set \`Q6_RGS_PSU_BUNDLE\` to the archived
\`A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip\` and run:

\`\`\`bash
python q6_antipodal_deck_parity_audit.py \\
  --bundle "$Q6_RGS_PSU_BUNDLE" \\
  --out q6_antipodal_deck_parity_report.json

pytest -q test_q6_antipodal_deck_parity_audit.py
\`\`\`

The test is deliberately skipped when the archive path is not supplied;
a skip is not a verification.

## Epistemic status

- **EXACT_INTEGER_CERTIFICATE:** full boundary Smith invariant factors,
  giving integral homology \((\mathbb Z,0,\mathbb Z^{111})\).
- **EXACT_INTEGER_CERTIFICATE:** sector Smith factors and the two
  sectorial \(\mathbb Z/2\) phenomena.
- **EXACT_RATIONAL_CERTIFICATE:** parity-sector ranks and Betti numbers.
- **EXACT_INTEGER_CERTIFICATE:** deck involution, free action on all
  cells, cellular equivariance, and \(\partial_1\partial_2=0\).
- **SEPARATE / NOT COMPUTED:** cohomology for the archived rank-two
  SU(2) connection. Its face holonomies are nontrivial, so the
  covariant derivative is not in general a cochain differential.


## Integral H2 lattice gluing: exact index

A separate exact computation compares the integral cycle lattices, not
only the rational eigenspaces. For each of the three complexes, a
saturated integral basis of ker(partial_2) is extracted from the
unimodular transformations in the Smith decomposition. The 55 even cycles
and 56 odd cycles are expressed in a saturated basis of the full
111-dimensional integral cycle lattice.

The resulting inclusion matrix has Smith invariant factors
56 copies of 1 and 55 copies of 2. Therefore

    [H2(Q6;Z) : H2_even,eig direct_sum H2_odd,eig] = 2^55

and the quotient is (Z/2Z)^55. Here the two eigenlattices mean the
images of the integral parity cycle lattices inside full integral H2.
The quotient measures the index of their sum; it is not torsion in full
H2, which remains Z^111.

Reduction of the inclusion matrix modulo 2 has rank 56, independently
matching the 55 elementary divisors equal to 2. This is an exact
integral lattice-gluing certificate.

Reproduce with q6_antipodal_h2_lattice_gluing.py and the archived A13
bundle. The dedicated test is
test_q6_antipodal_h2_lattice_gluing.py; it requires Q6_RGS_PSU_BUNDLE
and is skipped if the archive is not supplied.

