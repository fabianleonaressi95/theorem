# GEOM-NARESSI-01H-FORMAL — Exact formalization of the Pappus defect

**Parent dossier:** GEOM-NARESSI-01G/01H  
**Status:** exact symbolic certificate over the free associative algebra; quaternion specialization is a separate exact witness.  
**Repository:** `fabianleonaressi95/theorem`

## 1. Algebraic setting

Let
\[
\mathbb Z\langle a,b\rangle
\]
be the free associative unital algebra on two noncommuting generators. Its monomial basis consists of words in \(a,b\), so \(ab\) and \(ba\) are distinct basis elements. The symbolic audit implements this algebra using finite integer coefficient maps on words. It has addition, additive inverse and associative concatenation product; it has **no commutativity rewrite rule**.

For a division ring \(K\), evaluation \(a\mapsto a_K, b\mapsto b_K\) is a unital algebra homomorphism from the free associative algebra to \(K\). Thus an identity proved symbolically is valid under every such evaluation.

## 2. Incidence convention and Pappus configuration

Points are right homogeneous columns and lines are left rows. Incidence is
\[
[\ell_1,\ell_2,\ell_3]
\begin{pmatrix}x\y\z\end{pmatrix}
=\ell_1x+\ell_2y+\ell_3z=0.
\]
The order of multiplication is part of the convention.

Take
\[
\begin{aligned}
&A_1=(1,0,0),\quad A_2=(0,1,0),\quad A_3=(0,0,1),\quad B_3=(1,1,1),\\
&C_2=(a,1,1),\quad C_1=(1,b,1).
\end{aligned}
\]
The initial collinear triples are \(A_1,B_3,C_2\) and \(A_2,B_3,C_1\). Their carrier lines, and the auxiliary lines, are
\[
\begin{array}{lll}
A_1B_3=[0,1,-1],&A_2B_3=[1,0,-1],&A_3B_3=[1,-1,0],\\
A_3C_2=[1,-a,0],&A_3C_1=[b,-1,0],&A_1C_1=[0,1,-b],\\
&&A_2C_2=[1,0,-a].
\end{array}
\]

The cross-intersections are represented by
\[
B_1=(ab,b,1),\qquad B_2=(a,ba,1),
\]
and their joining lines with the opposite base points are
\[
A_1B_2=[0,1,-ba],\qquad A_2B_1=[1,0,-ab].
\]
Their intersection is represented by
\[
C_3=(ab,ba,1).
\]

## 3. Exact residual of the displayed incidence construction (degenerate setup)

**Proposition (exact residual of this incidence construction; not a nondegenerate Pappus theorem).** With the preceding sided-coordinate convention, all intermediate incidences defining \(B_1,B_2,C_3\) hold as identities in \(\mathbb Z\langle a,b\rangle\), and the residual of the final Pappus incidence is
\[
\boxed{\operatorname{Def}_{\mathrm P}(a,b)
=[1,-1,0]\,(ab,ba,1)^T=ab-ba.}
\]
Consequently, this configuration closes if and only if \(ab=ba\).

**Proof.** Each intermediate incidence is a direct substitution into its displayed row. For example,
\[
[1,-a,0](ab,b,1)^T=ab-ab=0,
\]
\[
[b,-1,0](a,ba,1)^T=ba-ba=0,
\]
\[
[0,1,-ba](ab,ba,1)^T=ba-ba=0,
\]
\[
[1,0,-ab](ab,ba,1)^T=ab-ab=0.
\]
The remaining incidences are the same substitutions and are all checked individually by the executable audit. The final row gives
\[
[1,-1,0](ab,ba,1)^T=ab-ba.
\]
Since \(ab\) and \(ba\) are distinct free-monoid words, \(ab-ba\ne0\) in the free associative algebra. Under evaluation in a division ring, its vanishing is exactly the commutation relation for the selected pair. No factor reordering is used. \(\square\)

## 4. Quaternion specialization

In \(\mathbb H\), set \(a=i\), \(b=j\). Then
\[
ab=ij=k,\qquad ba=ji=-k,
\]
so
\[
\operatorname{Def}_{\mathrm P}(i,j)=2k\ne0.
\]
This is an **EXACT_CERTIFICATE** of non-closure for this quaternionic instance, not a floating-point test.

## 5. Executable verification

- `scripts/audit_pappus_noncommutative_symbolic.py`: exact arithmetic in \(\mathbb Z\langle a,b\rangle\), preserving word order and checking every listed intermediate incidence.
- `tests/test_pappus_noncommutative_symbolic.py`: regression tests that explicitly distinguish \(ab\) from \(ba\).
- `scripts/audit_pappus_quaternion_witness.py`: exact integer-quaternion specialization.
- Workflow `geom-naressi-01g-01h-harmonic-trigrams.yml`: runs the symbolic certificate, quaternion witness and regression tests.

## 6. Epistemic boundary

- **PROVED (symbolic coordinate identity):** the final incidence residual is exactly \(ab-ba\) under the stated left-line/right-point convention.
- **EXACT_CERTIFICATE:** \(a=i,b=j\) gives residual \(2k\ne0\).
- **CLASSICAL THEOREM:** for a Desarguesian projective plane coordinatized by a division ring, the plane is Pappian exactly when the coordinate division ring is commutative.
- **NOT CLAIMED:** the Python audit is not a Lean/Coq proof assistant kernel proof, nor does it independently formalize the coordinatization theorem or every projective-plane axiom. It is an executable exact symbolic certificate of this coordinate derivation.


## 7. Critical correction — the displayed setup is degenerate as a Pappus configuration

The two initial carrier triples used above are
\[
(A_1,B_3,C_2)\subset A_1B_3,\qquad
(A_2,B_3,C_1)\subset A_2B_3.
\]
Both carrier lines contain \(B_3\), and their intersection is \(B_3\). Hence the two triples are not disjoint: the displayed setup has five distinct points, not six.

The exact substitutions and the final evaluation \(ab-ba\) remain valid for this incidence construction. However, this construction is **not** a nondegenerate six-point Pappus configuration. Its quaternion specialization \(2k\ne0\) is therefore not, by itself, a counterexample to the Pappus theorem or a proof of the classical equivalence between Pappianity and commutativity.

Correct status:
- **PROVED:** all displayed intermediate incidences and final residual \(ab-ba\) for the stated construction.
- **EXACT_CERTIFICATE:** \(a=i,b=j\) gives \(2k\ne0\) for that construction.
- **NOT ESTABLISHED:** that this residual is the defect of a valid six-point Pappus configuration.
- **OPEN:** rebuild the coordinate calculation from two distinct carrier lines carrying six distinct points, with all intersections nondegenerate.

See GEOM-NARESSI-02C for the structural degeneracy audit. The classical theorem “Desarguesian plane over a division ring is Pappian iff the division ring is commutative” remains a separate classical result and is not proved by the present degenerate coordinate setup.
