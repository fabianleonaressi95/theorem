# GEOM-NARESSI-34 — Equivariant baseline-orbit / B-axis matching

## 1. Question and conclusion

GEOM-NARESSI-33 produced three BBGN baseline planes as the orbit of one plane under the proper signed-permutation representation R(sigma)=sgn(sigma)P_sigma. Projectively the sign disappears, so this is the natural three-point permutation set. The B-cube coordinate axes of Q6 also form a natural three-point S3-set.

The two sets are isomorphic as abstract S3-sets, but this does not by itself provide a canonical matching: the acting copy of S3 on the baseline orbit must first be identified with the acting copy on the B-axis labels.

## 2. Exact finite-group calculation

Let X={Pi_0,Pi_1,Pi_2} and Y={B_0,B_1,B_2}. Both are transitive natural S3-sets, with point stabilizer C2. An equivariant bijection requires a group isomorphism phi:S3(BBGN)->S3(B) and a bijection f:X->Y such that

    f(sigma x)=phi(sigma)f(x).

Every automorphism of S3 is inner. Hence there are six possible group identifications phi_q(sigma)=q sigma q^{-1}, q in S3. For each fixed phi_q, the unique equivariant map is f_q(Pi_i)=B_{q(i)}.

The exact audit enumerates all six automorphisms and all six bijections:
- with a fixed group identification (in particular, the identity identification of the labelled actions), there is exactly one equivariant bijection;
- without a specified group identification, there are exactly six compatible pairs (phi,f), hence six candidate matchings.

The missing datum is therefore a canonical homomorphism identifying the BBGN orbit symmetry with the B-axis permutation symmetry.

## 3. Orientation does not finish the selection

With orientations of the source and target three-axis frames fixed, the six candidate bijections split into three orientation-preserving and three orientation-reversing maps. Requiring orientation preservation still leaves three candidates. Orientation parity alone does not select one matching.

This is consistent with GEOM-NARESSI-32: independent S3^A x S3^B symmetry has no nonzero intertwiner between the A-orientation and B-determinant lines. Restricting to a diagonal action can identify the lines, but the diagonal identification must be supplied rather than inferred from equal orbit cardinalities.

## 4. Compatibility with BBGN exchange M,E

The exact identities from GEOM-NARESSI-33, including M^T=M, M^2=I, E^T=-E, E^2=-I, D(sigma)E=ED(sigma), and MR(sigma)=(MR(sigma)M)M, identify the two Majorana channel representations and preserve the BBGN complex exchange structure.

They do not define an action of S3^B on B-cube coordinate labels, nor a homomorphism from the baseline-orbit symmetry to that action. M is a channel intertwiner, not an axis-label map. No entry of M has been shown to encode the required Fano-to-B-axis bijection.

## 5. Compatibility with Q6 cochains

The GEOM-NARESSI-19 cochains are

    c_i((a,b),(a,b+e_j)) = chi_i(a),  i,j in {0,1,2}.

For each fixed A-channel index i, the same value is assigned to every B-edge direction j. Thus the construction is B-direction-independent and contains no distinguished pairing i -> j.

Any of the six bijections can be imposed as an extra relabelling, but the cochain formula neither selects nor distinguishes one. A geometric soldering condition must make the cochain/transport data transform with the selected bijection, and must be derived from marked Fano incidence and BBGN transport rather than added as an arbitrary convention.

## 6. Exact audit

Run: python scripts/audit_naressi_34_baseline_orbit_axis_matching.py

The script verifies all six automorphisms of S3, exactly one equivariant bijection for each fixed automorphism, six candidate matchings when the group identification is unspecified, uniqueness after fixing the identity group identification, the 3/3 orientation-parity split, and the absence of a distinguished B-edge index in the stated cochain formula.

## 7. Epistemic status

- EXACT_CERTIFICATE: both sets are transitive three-point S3-sets with point stabilizer C2.
- EXACT_CERTIFICATE: six equivariant bijections occur when the group identification varies; one occurs after the identity identification is fixed.
- EXACT_CERTIFICATE: orientation parity alone leaves three candidates.
- EXACT_CERTIFICATE: the stated cochains do not distinguish a B-axis for any A-channel.
- OPEN: whether the marked Fano flag and a geometrically specified BBGN-to-Q6 representation map canonically fix the group identification.
- OPEN: whether such a map is compatible with Q6 edge transport and the orientation line.
- NOT CLAIMED: M, E, or the three-plane orbit already supplies a canonical Fano-to-B-cube soldering.

## 8. Next decisive construction

Construct an explicit map Psi:S3(BBGN)->S3(B) from marked Fano incidence and Q6 transport/cochain data, then test whether the induced matching is forced. If no such canonical Psi follows from the existing structures, the missing soldering remains an additional axiom or an OPEN geometric problem.
