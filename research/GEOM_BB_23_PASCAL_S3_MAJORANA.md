# GEOM-BB-23 — The Pascal S3 action on the two Q6 Majorana channels

## 1. Question and inherited data

GEOM-BB-22 identifies the ordered Pascal-derived collinear triple with a chosen labelled Fano line. Its permutation group is S3, represented by six explicit F2-linear maps preserving that line. GEOM-BB-18/19/22 also provide local S4/orientation data, but do not canonically identify the Fano-line stabilizer with T306's point-stabilizer S4.

The present dossier asks a narrower question: after choosing an abstract embedding S3 -> S4 (fixing a fourth label), can the resulting S3 act as proper rotations on both Q6 Majorana triplets, and how does it transport their relative complex structure?

## 2. Proper 3D rotation representation

Let P_sigma be the 3x3 permutation matrix of sigma in S3, and let epsilon(sigma)=sgn(sigma). Define
R(sigma)=epsilon(sigma) P_sigma.

Since det(P_sigma)=epsilon(sigma),
det R(sigma)=epsilon(sigma)^3 det(P_sigma)=+1.
Also R(sigma)R(tau)=R(sigma tau), and R(sigma)^T R(sigma)=I. Thus
R:S3 -> SO(3)
is an exact proper-rotation representation. It is the restriction, up to the chosen S3<S4 identification, of the orientation-twisted standard tetrahedral representation used in T306: the S4 standard module restricts to 1 plus the 2D standard S3 module, and twisting by sign gives sign plus the same 2D module.

This is an abstract representation-level compatibility. It does not assert that the concrete T306 matrices are literally equal to the matrices R(sigma); a basis/intertwiner and a specific identification of the two S4 stabilizers are still needed.

## 3. Simultaneous action on the two Majorana triplets

Write the six real Majorana generators as two ordered triples
gamma_L=(gamma_1,gamma_2,gamma_3), gamma_R=(gamma_4,gamma_5,gamma_6).
For sigma_L,sigma_R in S3, set
D(sigma_L,sigma_R)=diag(R(sigma_L),R(sigma_R)).
This belongs to SO(3)xSO(3) acting on the two channels.

For the relative orthogonal complex structure
J_Q = [[0,-Q^T],[Q,0]],  Q in O(3),
direct block multiplication gives
D J_Q D^{-1}=J_{Q'},
Q'=R(sigma_R) Q R(sigma_L)^{-1}.
Therefore the pair of channel actions is covariant on the family of relative structures. For the diagonal subgroup sigma_L=sigma_R=sigma, this reduces to conjugation
Q'=R(sigma) Q R(sigma)^{-1}.
The reference structure Q=I is fixed by the diagonal subgroup, but not generally by independent left/right actions.

The result is a bundle/family covariance law, not a claim that every fixed Q is invariant under S3xS3.

## 4. Group law and cocycle interpretation

For g=(sigma_L,sigma_R), define its action on Q by g·Q=R(sigma_R) Q R(sigma_L)^{-1}. The representation property of R implies
(g_1 g_2)·Q = g_1·(g_2·Q).
Thus this is an exact action on the space of relative frames. If local frames vary over a base, transition elements g_ij induce the corresponding transition Q_j=R(sigma_R,ij) Q_i R(sigma_L,ij)^{-1}; a genuine bundle construction additionally requires specified overlaps and cocycle data. GEOM-BB-23 does not invent such a base or its transition functions.

## 5. Exact finite audit

The companion audit uses rational/integer matrices and checks:
1. all six R(sigma) are distinct, orthogonal, and determinant +1;
2. all 36 products obey the S3 representation law;
3. the action on Q obeys the group law for every pair in S3xS3 and every tested Q in the exact finite rotation set;
4. the block identity D J_Q D^{-1}=J_{R_R Q R_L^{-1}} holds exactly;
5. the diagonal action fixes Q=I;
6. independent left/right actions do not falsely get reported as preserving Q=I in general.

This is an exact finite certificate for the selected representation and tested frame set, not a proof of canonical geometric identification with T306 or of a continuous connection.

## 6. Consequences and boundaries

- The Pascal-derived triple supplies an S3 permutation datum after an ordering choice.
- Its sign-twisted permutation representation gives proper 3D rotations on each Majorana channel.
- Two channels transform covariantly, with Q carrying the relative-frame information.
- The diagonal S3 preserves Q=I; independent channel rotations generally move it.
- A concrete T306 intertwiner, canonical orientation from binocular geometry, spacetime spin connection coupling for this subgroup, CSS-code preservation, and BBGN torsion compatibility remain separate problems.

No full GL(3,2) -> SO(3) representation is claimed. No full Lorentz/boost action, observer dynamics, physical law, or CSS logical symmetry is asserted.

## 7. Epistemic status

- **PROVED:** R(sigma)=sgn(sigma)P_sigma is a homomorphism S3 -> SO(3); the two-channel covariance formula follows by block multiplication; the diagonal action fixes Q=I.
- **EXACT_CERTIFICATE:** exhaustive exact matrix/group checks in the companion audit.
- **CONDITIONAL:** interpreting the chosen S3<S4 embedding as the geometric restriction of the T306 local frame; this requires a specified identification/intertwiner.
- **OPEN:** canonical Pascal-to-binocular orientation, explicit intertwiner with T306 matrices, bundle cocycle over a geometric base, coupling to the continuous spin connection, CSS preservation, and BBGN torsion compatibility.

## 8. Reproducibility

```sh
python scripts/audit_geom_bb_23_pascal_s3_majorana.py
python -m unittest discover -s tests -p 'test_geom_bb_23_pascal_s3_majorana.py' -v
```
