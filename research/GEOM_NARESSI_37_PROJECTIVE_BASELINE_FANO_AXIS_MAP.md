# GEOM-NARESSI-37 — Projective baseline action and the missing Fano-to-B-axis map

## 1. Objective

Continue GEOM-NARESSI-36 using the concrete Fano flag and BBGN exchange data of GEOM-NARESSI-19, -20, and -33. The question is whether they determine a canonical group isomorphism
\[
\Psi:S_3^{\rm BBGN}\longrightarrow S_3^B
\]
and hence a canonical matching of the three baseline planes with the three B-cube coordinate axes.

## 2. What is already canonical: the projective baseline action

The BBGN proper representation is
\[
R(\sigma)=\operatorname{sgn}(\sigma)P_\sigma.
\]
The baseline planes are indexed by the coordinate lines \(\mathbb R e_i\) in the first Majorana channel and their exchange images under \(E\). On unoriented lines the scalar factor \(\operatorname{sgn}(\sigma)\) disappears:
\[
[R(\sigma)e_i]=[P_\sigma e_i]=[e_{\sigma(i)}].
\]
Therefore the three baseline planes form the natural projective permutation set. Their stabilizer at index 0 is
\[
H_0=\{1,(12)\}\cong C_2.
\]
The natural action on the three B-coordinate axes has the same point stabilizer. Once the acting groups are identified, the two transitive S3-sets are equivariantly isomorphic.

## 3. What the marked Fano flag supplies

GEOM-NARESSI-20 fixes a Fano point, marks one of its four nonincident lines, and obtains the residual S3 stabilizer acting on the other three lines. The three Fano lines are then matched with the three A-coframe axes. This supplies a concrete, labelled S3 action on the Fano/A side and the Fano-to-A coframe map.

It does not by itself identify that action with the independent permutation action on the Q6 B-coordinate labels. The Fano flag is on the A/Fano side. The fact that the same abstract group S3 acts on the BBGN baseline orbit is not yet a geometric map to the B-axis action.

## 4. Why M is not a discrete axis relabelling

The exact BBGN matrix is
\[
M=\frac19\begin{pmatrix}-1&-4&8\\-4&-7&-4\\8&-4&-1\end{pmatrix},
\qquad M^T=M,\quad M^2=I.
\]
It is an exact orthogonal channel intertwiner. But all nine entries are nonzero. A signed permutation matrix has exactly three nonzero entries. Hence M sends each coordinate basis vector to a linear combination of all three basis vectors; it transports an orthonormal frame, but does not relabel the three coordinate axes.

Consequently, M can define a continuous/linear channel soldering, but it cannot be identified with a bijection of the three discrete Q6 B-axis labels. Declaring the transported frame \(M e_i\) to be the B-cube coordinate frame would change the cubical coordinate structure and requires an additional geometric construction.

Linearly, \(R=\operatorname{sgn}\otimes P\); projectively, the sign is invisible. This explains why the three baseline planes have the natural permutation action even though the oriented Majorana triplet is sign-twisted. It does not by itself trivialize the determinant line needed for an oriented edge-cochain soldering.

## 5. Exact equivariant-map count

Let \(X\) be the baseline-plane orbit and \(Y\) the B-axis set. For a fixed group isomorphism \(\Psi\), an equivariant bijection \(f:X\to Y\) is unique once the image of one basepoint is fixed by the corresponding stabilizer.

If the group isomorphism itself is not specified, the six inner automorphisms of S3 give six compatible pairs \((\Psi,f)\). The exact audit enumerates all six. If the identity identification of the labelled permutation actions is fixed, the unique equivariant map is the identity matching.

Thus:
- EXACT_CERTIFICATE: the projective baseline orbit is the natural three-point S3-set;
- EXACT_CERTIFICATE: the baseline and B-axis point stabilizers are both C2;
- EXACT_CERTIFICATE: six candidate matchings remain when the group identification is unspecified;
- EXACT_CERTIFICATE: fixing the identity group identification leaves one matching;
- OPEN: whether the Fano flag plus BBGN transport canonically supplies that group identification.

## 6. Cochain compatibility

The GEOM-NARESSI-19 edge cochains are
\[
c_i((a,b),(a,b+e_j))=\chi_i(a),\qquad i,j\in\{0,1,2\}.
\]
They are independent of the B-edge index \(j\). A permutation of B directions therefore leaves the channel values unchanged and cannot be recovered from this cochain family. The Fano-to-A map and the cochain-to-edge Laplacian identity determine the A-channel observables exactly, but they do not supply the missing map from A labels to B edge directions.

A possible extension is a genuinely two-index edge tensor \(c_{ij}\), or a transport operator on the B-edge bundle, whose transformation law couples the Fano channel index \(i\) to the B-direction index \(j\). Such an object must be derived from BBGN transport and preserve cubical incidence; it cannot be inserted as an arbitrary Kronecker delta or by declaring the labels equal.

## 7. Exact audit

Run command: python scripts/audit_naressi_37_projective_baseline_fano_axis_map.py

The audit checks the projective signed-permutation action, the exact C2 stabilizers, all six group identifications and equivariant bijections, uniqueness after fixing the identity identification, and exact rational symmetry/orthogonality/density of M.

## 8. Epistemic status and next step

- PROVED / EXACT_CERTIFICATE: projective baseline action is the natural three-point S3 action.
- PROVED / EXACT_CERTIFICATE: baseline and B-axis stabilizers agree after a fixed group identification.
- EXACT_CERTIFICATE: M is an orthogonal channel intertwiner but not a discrete coordinate-axis permutation.
- OPEN: canonical derivation of \(\Psi:S_3^{\rm BBGN}\to S_3^B\) from the marked Fano flag and physical Q6 transport.
- OPEN: a cochain-compatible two-index soldering tensor and its orientation-line transformation.
- NOT CLAIMED: M alone supplies a canonical bijection of Q6 B-coordinate axes.

The decisive next construction is to derive a two-index transport tensor \(T_{ij}\) from BBGN edge transport, with a proved covariance law under the marked Fano S3 and independent B-axis S3. If this tensor reduces to a unique monomial (signed permutation) frame map, it will select \(\Psi\); if it remains dense, the correct output is a frame-level soldering rather than an axis permutation.
