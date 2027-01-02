# GEOM-NARESSI-33 — Binocular baseline: exact channel transport and residual soldering obstruction

## 1. Question and conclusion

GEOM-NARESSI-32 showed that a nonzero equivariant map between the Fano/A orientation line and the B-cube determinant line cannot exist under the independent product symmetry \(S_3^A\times S_3^B\). The proposed escape was to derive a diagonal \(S_3\) from the binocular baseline rather than impose it by hand.

The existing BBGN data do provide an exact relation between the two **Majorana channels**. They do not, on their own, identify the independent coordinate-permutation groups of the two Q6 blocks. The distinction is essential:

- Majorana channel transport is an exact matrix intertwiner.
- A Q6 A-axis to B-axis soldering is a separate representation-level identification.
- The baseline plane has a proper stabilizer smaller than the full \(S_3\).

Thus GEOM-NARESSI-33 does not close the Fano-to-B-cube soldering. It pinpoints what the binocular construction supplies and what it does not.

## 2. Exact BBGN exchange and baseline plane

Use the rational symmetric matrix
\[
M=\frac19\begin{pmatrix}
-1&-4&8\\
-4&-7&-4\\
8&-4&-1
\end{pmatrix},
\qquad M^T=M,\quad M^2=I_3.
\]
The exchange operator on the two three-dimensional Majorana channels is
\[
E=\begin{pmatrix}0&M\\-M&0\end{pmatrix}.
\]
It satisfies
\[
E^T=-E,\qquad E^2=-I_6,\qquad E^TE=I_6.
\]
For a unit vector \(u=e_0\) in the first channel, set
\[
c_1=(u,0),\qquad c_2=Ec_1=(0,-Mu).
\]
Then \(c_1,c_2\) are orthonormal and
\[
Ec_1=c_2,\qquad Ec_2=-c_1.
\]
The baseline plane
\[
\Pi_u=\operatorname{span}_{\mathbb R}\{c_1,Ec_1\}
\]
is therefore an oriented Euclidean 2-plane with complex structure \(E|_{\Pi_u}\). Its oriented frame is \((c_1,c_2)\).

This is a genuine exact order-four structure on the baseline plane. It is not yet a three-axis frame.

## 3. The compatible \(S_3\) action on the two Majorana channels

For a permutation matrix \(P_\sigma\) of \(S_3\), define the proper representation
\[
R(\sigma)=\operatorname{sgn}(\sigma)P_\sigma\in SO(3).
\]
The BBGN-compatible action is
\[
D(\sigma)=\operatorname{diag}\big(R(\sigma),\,MR(\sigma)M\big).
\]
Since \(M^2=I\), direct multiplication gives
\[
D(\sigma)E=ED(\sigma).
\]
Moreover \(M\) is an exact intertwiner between the two channel representations:
\[
M R(\sigma)=(MR(\sigma)M)M.
\]
Thus the two Majorana channels carry equivalent proper \(S_3\)-representations, with a specified orthogonal channel soldering \(M\). This is stronger than an abstract equivalence: the matrix is fixed by the BBGN exchange data.

However, this statement concerns the two Majorana channels. It must not be silently relabelled as an identification of the independent \(Q_3^A\) and \(Q_3^B\) coordinate-permutation actions.

## 4. Stabilizer of the chosen binocular baseline

The action on the first baseline vector is
\[
D(\sigma)c_1=(R(\sigma)u,0).
\]
Because \(D\) commutes with \(E\), the plane \(\Pi_u\) is invariant precisely when
\[
R(\sigma)u\in\mathbb R u.
\]
For \(u=e_0\) and the signed permutation representation \(R(\sigma)=\operatorname{sgn}(\sigma)P_\sigma\), this occurs exactly when the permutation fixes the coordinate axis \(0\). There are two such permutations: the identity and the transposition of axes \(1,2\).

Therefore
\[
\operatorname{Stab}_{S_3}(\Pi_{e_0})\cong C_2,
\]
not \(S_3\). On the oriented vector \(c_1\), only the identity fixes it; the nontrivial stabilizer element reverses both \(c_1\) and \(c_2\), acting as \(-I\) on the plane.

The full \(S_3\) moves \(\Pi_{e_0}\) through three distinct baseline planes, one for each coordinate axis. The orbit is a three-element family of planes, not a single \(S_3\)-invariant baseline plane. An additional rule would be needed to turn that orbit into a marked identification with the three B-cube directions.

## 5. Why this does not yet solve GEOM-NARESSI-32

There are three different representations in play:

1. The natural Q6 coframe triplet \(P=\mathbf1\oplus\mathbf2\).
2. The proper Majorana triplet \(R=\mathbf{sgn}\oplus\mathbf2\).
3. The second Majorana channel \(MRM\), equivalent to \(R\) by \(M\).

The orientation-line twist is required to pass from the natural triplet to the proper triplet:
\[
\det(\mathbb R^3_{\rm cof})\otimes\mathbb R^3_{\rm cof}
\cong \mathbf{sgn}\oplus\mathbf2.
\]
The standard two-dimensional sectors can be intertwined, but the scalar line \(\mathbf1\) and the sign line \(\mathbf{sgn}\) differ. The BBGN channel map \(M:R\to MRM\) does not remove this mismatch between \(P\) and \(R\).

Likewise, the fact that \(D(\sigma)\) acts simultaneously on both Majorana channels does not prove that the independent cube symmetries \(S_3^A\) and \(S_3^B\) have been reduced to their diagonal subgroup. That reduction requires an explicit representation map from the Q6 coordinate actions to the two Majorana channel actions, together with a proof that it is compatible with the Q6 edge cochains \(c_i\).

The existing GEOM-NARESSI-19 edge construction assigns each A-channel character \(\chi_i(a)\) to every B-edge direction \(j\). It defines the exact \(V_i\), but it does not pair the index \(i\) with a distinguished B direction \(j\). The baseline plane does not supply that missing three-axis pairing.

## 6. Exact finite audit

Run:
    python scripts/audit_naressi_33_binocular_baseline_stabilizer.py

The rational audit checks:
- \(M^T=M\), \(M^2=I\);
- \(E^T=-E\), \(E^2=-I\), and \(E^TE=I\);
- all six \(R(\sigma)\) and \(D(\sigma)\);
- exact commutation \(D(\sigma)E=ED(\sigma)\);
- the channel intertwiner identity \(MR=(MRM)M\);
- invariance of the baseline plane exactly for the two permutations fixing axis \(0\);
- the three-element orbit of baseline planes.

The audit is a finite exact certificate for the stated matrices and group action. It is not a proof that no other geometric construction can define an A-to-B soldering.

## 7. Epistemic status

- **EXACT_CERTIFICATE:** the BBGN exchange defines an orthogonal complex structure on the selected baseline plane.
- **EXACT_CERTIFICATE:** \(M\) intertwines the two proper Majorana channel representations \(R\) and \(MRM\).
- **EXACT_CERTIFICATE:** the selected baseline plane has stabilizer \(C_2\) under this \(S_3\), and its orbit has three planes.
- **PROVED obstruction for this baseline choice:** the single selected plane is not invariant under the full \(S_3\); it cannot itself supply an \(S_3\)-invariant diagonal marking.
- **OPEN:** whether the full three-plane orbit, together with the Fano flag and Q6 transport, induces a canonical bijection between A and B coordinate axes.
- **OPEN:** whether the resulting map respects the Q6 cochain assignment and trivializes the required orientation line.
- **NOT CLAIMED:** that the baseline plane alone produces \(S_3^{\rm diag}\), a Fano-to-B-cube determinant-line map, or a global cup-product class.

## 8. Next decisive test

The next step is to construct, or rule out, an equivariant map from the three-element orbit
\[
S_3/\operatorname{Stab}(\Pi_{e_0})\longrightarrow
\{\text{three B-cube coordinate axes}\}
\]
using only the marked Fano incidence and BBGN transport. It must be checked against the actual Q6 edge cochains, not merely against abstract \(S_3\)-characters. If the Fano/BBGN data do not select such a map uniquely, the correct result remains a three-plane orbit with an unresolved axis soldering.
