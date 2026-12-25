# Universal characterization test: does the B4 -> B7 transfer determine the C7 carrier?

**Status:** EXACT_CERTIFICATE for the orbit-saturation and augmentation-kernel statements below. The conclusion is conditional on the cyclic rotation of the B7 target; the transfer alone does not determine a C7 representation.

## 1. The transfer image is not C7-invariant

In the chosen subdivision, the four old equatorial vertices of B4 land at cyclic positions 0,2,4,6 of the seven-vertex equator of B7. The target rotation P sends position 0 to position 1, which is not in the old-vertex subset. Hence
\[
P(T_0(C_0(B_4)))\not\subseteq T_0(C_0(B_4)).
\]
So the transfer is not C7-equivariant, and its image quotient cannot inherit the target C7 action by passage to a quotient. This agrees with the independent obstruction \(7\nmid |\operatorname{Aut}(B_4)|=48\).

## 2. But the transfer plus target rotation canonically recovers the regular carrier

The transferred equatorial vertex module contains one standard basis vector \(e_0\). Its C7 orbit is
\[
e_0,Pe_0,\ldots,P^6e_0=e_0,e_1,\ldots,e_6.
\]
These seven vectors form a unimodular basis of the full equatorial lattice \(\mathbb Z^7\). Thus the smallest P-stable sublattice containing the transferred equatorial vertex image is exactly
\[
\operatorname{Sat}_{C_7}(T_0(C_0^{eq}(B_4)))=\mathbb Z[C_7].
\]
The same conclusion holds for equatorial edges: the old closing edge is not subdivided and transfers to a single equatorial edge; its cyclic orbit is the full integral edge lattice.

This gives a precise universal property: the regular C7 lattice is the *smallest C7-stable lattice containing the transferred equatorial cells*. No arbitrary rank-6 module needs to be selected.

## 3. The rank-6 module is then canonical

The augmentation map
\[
\varepsilon:\mathbb Z[C_7]\to\mathbb Z,\qquad
\sum n_j e_j\mapsto\sum n_j
\]
is canonical. Its kernel
\[
I=\ker\varepsilon
\]
is therefore recovered functorially from the saturated carrier. It has rank 6, is P-stable, and is the integral cyclotomic lattice whose rationalization is the irreducible \(\Phi_7\)-module. In the basis \(f_j=e_j-e_6\), j=0,...,5, the audit verifies P-stability and
\[
\left|\det((P-I)|_I)\right|=7.
\]

A useful integral subtlety: the augmentation exact sequence
\[
0\to I\to\mathbb Z[C_7]\xrightarrow{\varepsilon}\mathbb Z\to0
\]
does **not** split as a sequence of \(\mathbb Z[C_7]\)-modules. A P-fixed integral vector is a multiple of \(e_0+\cdots+e_6\), whose augmentation is divisible by 7. Over \(\mathbb Q\), it does split. So I is canonical as a kernel, not as an integral direct summand.

## 4. What this does and does not prove

The precise answer is intermediate between the two earlier alternatives:

- **Not determined by the transfer alone:** the map \(B_4\to B_7\) has no intrinsic C7-equivariance.
- **Canonically recovered relative to the target action:** once the regular cyclic rotation of the B7 equator is specified, the transfer image generates the regular lattice under C7-saturation, and its augmentation kernel is forced.
- **No new B4 symmetry:** the C7 action lives on B7 and is not pulled back to B4.
- **No automatic DH7 homology class:** I is a chain-level representation carrier; the determinant 7 of P-I shows the differential is invertible over Q, not that it contributes rational homology.
- **The sqrt(14) result:** the DH7/Fano Fourier norm is evaluated on this canonical target carrier. It is now connected to the transfer by a universal saturation property, but it is still not an intrinsic spectral invariant of B4.

## 5. Reproducibility

Run:

    python3 scripts/audits/b4_b7_c7_universal_carrier.py

The standard-library audit verifies non-invariance of the unsaturated transfer image, unimodular cyclic orbit generation in vertices and edges, rank and stability of the augmentation kernel, non-splitting over Z, and determinant 7 of the restricted boundary.

## Epistemic ledger

- **EXACT_CERTIFICATE:** cyclic orbit matrices are unimodular; saturation is the full regular lattice; augmentation kernel has rank 6 and is stable; determinant of P-I on I is 7.
- **THEOREM:** the augmentation sequence is non-split over Z as a \(\mathbb Z[C_7]\)-module.
- **CONDITIONAL STRUCTURE:** the canonical recovery uses the target B7 cyclic rotation as part of the input.
- **OPEN:** any construction deriving that target cyclic rotation from the B4 source without additional target structure; any canonical spectral intertwiner from B4's own adjacency/Laplacian to the DH7/Fano operator.
