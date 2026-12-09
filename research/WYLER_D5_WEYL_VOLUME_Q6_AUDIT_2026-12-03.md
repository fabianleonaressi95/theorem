# Wyler's \(2^4 5!\) factor: D5 Weyl-group audit (2026-12-03)

## Status and question

This note tests a concrete structural observation:

\[
2^4 5! = 16\cdot120 = 1920 = |W(D_5)|.
\]

The order of the Weyl group of the root system \(D_5\) is exactly the denominator appearing in the quoted Euclideanized volume
\[
V(D^5)=\frac{\pi^5}{2^4 5!}.
\]

This is an exact group-theoretic identity. It is **not yet** a derivation of Wyler's volume from RGS--Q6, nor a derivation of the fine-structure constant. The open task is to construct and verify the relevant D5 action, invariant measure, and quotient/fundamental-domain statement from the model, without inserting the factor by hand.

## 1. Three different statements that must not be conflated

### 1.1 Complex Euclidean ball

For the unit ball in \(\mathbb C^5\), with ordinary Lebesgue measure on \(\mathbb R^{10}\),
\[
B^5_{\mathbb C}=\{z\in\mathbb C^5:\|z\|<1\},\qquad
\operatorname{Vol}(B^5_{\mathbb C})=\frac{\pi^5}{\Gamma(6)}
=\frac{\pi^5}{5!}.
\]
This follows from the standard \(2n\)-dimensional ball volume formula. It explains a factorial in a five-complex-dimensional ball volume, but it does not identify that ball with the type-IV Lie ball used in the Wyler construction.

### 1.2 Wyler's quoted Lie-ball volume

The expression commonly quoted in the Wyler formula is
\[
V(D^5)=\frac{\pi^5}{2^4 5!}.
\]
Here \(D^5\) is described in the literature as a five-dimensional Lie ball / bounded symmetric domain, and the volume is an Euclideanized or regularized volume in the cited construction. The extra \(2^4\) must be tied to the domain and measure convention; it must not be silently inferred from the ordinary complex ball formula.

### 1.3 D5 Weyl group

The root system
\[
D_5=\{\pm e_i\pm e_j:1\le i<j\le5\}
\]
has Weyl group consisting of permutations of five coordinates together with an even number of sign changes:
\[
W(D_5)\cong (\mathbb Z_2)^4\rtimes S_5,
\qquad |W(D_5)|=2^4\,5!=1920.
\]
Thus the numerical denominator is exactly the order of \(W(D_5)\). This makes a Weyl-chamber/orbit-volume explanation a concrete candidate, not an established explanation.

## 2. What would make the Weyl-group explanation valid?

A factor \(1/|W(D_5)|\) appears in a quotient-volume calculation only if all required hypotheses are met. At minimum:

1. There is a specified five-dimensional real Cartan space (or a precisely defined rank-five slice) in the Q6-derived construction.
2. The model carries an actual action of \(W(D_5)\) preserving the relevant domain and measure.
3. The action is generically free, or stabilizers are explicitly accounted for.
4. The integration region is a full orbit or a union of Weyl chambers with the correct boundary identifications.
5. The measure is invariant and its normalization is fixed independently of the target value of \(\alpha\).
6. The factor \(2^4 5!\) arises from the quotient or chamber decomposition, not from defining the volume to contain that denominator.

A group order by itself does not prove a volume formula. Fixed points, non-free orbits, noncompactness, boundary terms, and the distinction between Euclidean and invariant (Bergman/Lebesgue) measures can all change the result.

## 3. Q6 checks and the precise gap

The six coordinate directions of Q6 naturally carry coordinate permutations by \(S_6\). A distinguished-coordinate stabilizer is isomorphic to \(S_5\), so its order is \(5!=120\). But this alone does not produce \(W(D_5)\): the D5 Weyl group additionally requires the even signed-permutation subgroup \((\mathbb Z_2)^4\), acting on a rank-five space.

The full Q6 automorphism group is the hyperoctahedral group
\[
\operatorname{Aut}(Q_6)\cong (\mathbb Z_2)^6\rtimes S_6,
\]
which is larger than \(W(D_5)\). The earlier coordinate-stabilizer observation alone did not produce the even signed-permutation subgroup. **Section 8 now closes this representation gap:** the five explicit simple reflections act on the first five coordinates, fix the sixth, satisfy the D5 Coxeter relations, generate exactly 1920 matrices, and preserve all Q6 vertices and edges.

This is an exact graph-action result. It does not by itself establish a quotient of the Wyler Lie ball or its volume normalization. In particular, the facts \(|V(Q_6)|=64\), \(|E(Q_6)|=192\), and degree six do not by themselves imply the Wyler volume formula.

## 4. Falsifiable acceptance tests for an RGS--Q6 derivation

A future implementation or proof must supply all of the following:

- An explicit rank-five lattice/vector space \(L_5\) and a basis.
- Explicit generator matrices for five simple reflections of \(D_5\), satisfying \(s_i^2=I\) and the Coxeter relations:
  - \((s_i s_j)^3=I\) for adjacent nodes of the D5 Dynkin diagram;
  - \((s_i s_j)^2=I\) for non-adjacent nodes.
- [x] A proof or exact computation that the generated group has 1920 elements and acts on Q6 (Section 8).
- [ ] An action on the specific complex domain and its invariant measure; the Q6 graph action alone is insufficient.
- An invariant volume form and a domain decomposition into 1920 equal-measure chambers (or an explicit orbit-stabilizer correction).
- A derivation of the \(2^4\) and \(5!\) factors separately from the even sign subgroup and coordinate permutations.
- A normalization fixed without reference to the measured \(\alpha_{\rm fs}\).

A numerical match to \(\alpha\), or merely finding 1920 among graph counts, is not an acceptance test.

## 5. Relation to the scale objection and the running coupling

Robertson's 1971 objection is specific: the agreement of Wyler's expression with experiment requires setting the radii of the relevant Euclidean spaces to one, and he states that no reason for this choice was known. Gilmore's 1972 response argues that this choice makes all elements of the bounded domain coset representatives and hence group operations. This is a proposed geometric response to the scaling objection; it does not by itself establish that the construction describes QED or derives the renormalized coupling at arbitrary energy.

The fine-structure constant is scale-dependent in QED. Any proposed geometric result must therefore state which renormalization scheme and reference scale it targets. A static geometric number cannot be compared indiscriminately with \(\alpha(q^2)\) at every scale.

## 6. Numerical reference

Using the quoted expression,
\[
\alpha_W=\frac{9}{8\pi^4}
\left(\frac{\pi^5}{2^4 5!}\right)^{1/4},
\qquad
\alpha_W^{-1}\approx137.0360824481643.
\]
For comparison, the commonly quoted low-energy reference \(\alpha^{-1}\approx137.035999084\) differs by about
\[
\Delta(\alpha^{-1})\approx 8.3364\times10^{-5}.
\]
This numerical discrepancy is descriptive only; it is not used to fit any geometric parameter.

## 7. Epistemic classification

| Claim | Status |
|---|---|
| \(|W(D_5)|=2^4 5!=1920\) | **PROVED** (finite group/root-system identity) |
| \(\operatorname{Vol}(B^5_{\mathbb C})=\pi^5/5!\) for standard Lebesgue measure | **PROVED** |
| The quoted Wyler volume contains \(2^4 5!\) | **DOCUMENTED FORMULA** |
| The \(2^4 5!\) in Wyler's volume is caused by a D5 Weyl quotient | **HYPOTHESIS** |
| A faithful W(D5) action is realized inside Aut(Q6) | **EXACT_CERTIFICATE** |
| The W(D5) action identifies the Wyler Lie ball as a quotient with the quoted volume | **OPEN** |
| The normalized volume yields the physical \(\alpha_{\rm fs}\) | **OPEN** |
| A derivation of the running coupling follows | **OPEN** |

## References

- B. Robertson, “Wyler's Expression for the Fine-Structure Constant \(\alpha\),” *Physical Review Letters* **27**, 1545 (1971), DOI: 10.1103/PhysRevLett.27.1545. Robertson's abstract explicitly identifies the unit-radius issue.
- R. Gilmore, “Scaling of Wyler's Expression for \(\alpha\),” *Physical Review Letters* **28**, 462 (1972), DOI: 10.1103/PhysRevLett.28.462. Gilmore argues for the unit-radius choice through the coset-representative/group-operation property.
- The volume formula \(V(D^5)=\pi^5/(2^4 5!)\) is reproduced in later literature discussing the Wyler construction; the precise domain and volume convention must be checked against the original Hua/Wyler definitions before using it as a model-independent geometric identity.

## Next mathematical step

The exact D5 simple-reflection representation on Q6 is now constructed in Section 8. The next step is no longer to find the group action: it is to identify the relevant complex Lie-ball domain, prove invariance of the precise volume measure used in Wyler's construction, and establish whether the quotient/fundamental-domain factor is actually 1920. Until those steps are completed, the D5/Wyler denominator remains a structural candidate, not a derivation.


## 8. Explicit D5 action on Q6: exact construction

The five simple roots are chosen in the standard orthonormal basis of \(\mathbb R^5\):
\[
\alpha_1=e_1-e_2,\quad
\alpha_2=e_2-e_3,\quad
\alpha_3=e_3-e_4,\quad
\alpha_4=e_4-e_5,\quad
\alpha_5=e_4+e_5.
\]
For a root \(\alpha\) of squared length 2, the reflection is
\[
s_\alpha(x)=x-(x\cdot\alpha)\alpha.
\]
In coordinate form, the generators are:
- \(s_1,s_2,s_3,s_4\): adjacent coordinate swaps \((x_i,x_{i+1})\mapsto(x_{i+1},x_i)\);
- \(s_5\): \((x_4,x_5)\mapsto(-x_5,-x_4)\), leaving the first three coordinates unchanged.

Embed each generator into \(\mathbb R^6\) as \(\widetilde s_i=s_i\oplus[1]\): the sixth coordinate is fixed. Under the standard sign encoding of the binary hypercube, \(\{0,1\}^6\leftrightarrow\{-1,+1\}^6\), these signed coordinate permutations are exact automorphisms of the Q6 graph. They preserve all 64 vertices and all 192 edges.

The Coxeter relations were checked exactly:
\[
s_i^2=I_5,
\]
\[
(s_i s_j)^3=I_5\quad
\text{for }(i,j)\in\{(1,2),(2,3),(3,4),(3,5)\},
\]
and
\[
(s_i s_j)^2=I_5
\quad\text{for all other }i<j.
\]
For the four adjacent pairs of order 3, the products have exact order 3 (their first and second powers are not the identity). Breadth-first enumeration using integer matrices gives exactly 1920 distinct elements. This verifies the faithful D5 Weyl action generated by these matrices, not merely the abstract group-order formula.

### Reproducible implementation

- `scripts/audit_wyler_d5_q6_embedding.py`: exact integer-matrix generators, group enumeration, and Q6 vertex/edge preservation audit.
- `tests/test_wyler_d5_q6_embedding.py`: involution, Coxeter-relation, group-order, and graph-action regression tests.

### Scope of this new result

This closes one specific gap: **there is an explicit faithful copy of \(W(D_5)\) inside the Q6 graph automorphism group**, fixing the sixth coordinate. It does not show that the Wyler Lie ball is the quotient of a Q6-derived domain by this action. In particular, the required complex domain, invariant measure, radial/angular decomposition, and radius normalization remain to be identified independently. Therefore the denominator's D5 interpretation remains a **CANDIDATE**, while the matrix representation and graph action are **EXACT_CERTIFICATE**.
