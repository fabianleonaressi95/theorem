# Fano and Desargues: exact finite model and proof boundaries

**Purpose.** This note consolidates the finite Fano model, the Desargues property in that model, and the separate general Hessenberg theorem. It is deliberately independent of Lean. The accompanying standard-library Python audit is reproducible with:

    python scripts/audit_fano_desargues.py

## 1. The Fano plane as \(PG(2,\mathbb F_2)\)

Let \(V=\mathbb F_2^3\). A projective point is a one-dimensional subspace of \(V\). Since \(\mathbb F_2^\times=\{1\}\), each point has a unique nonzero vector representative, so the point set is

\[
P=V\setminus\{0\},\qquad |P|=2^3-1=7.
\]

A projective line is a two-dimensional subspace of \(V\). Each such subspace has exactly three nonzero vectors. If \(u,v\in P\) are distinct, they are linearly independent over \(\mathbb F_2\), and their unique line is

\[
L(u,v)=\{u,v,u+v\}.
\]

Thus the seven lines, with vectors written as three-bit strings, are:

| Line | Its three points |
|---|---|
| \(L_1\) | 001, 010, 011 |
| \(L_2\) | 001, 100, 101 |
| \(L_3\) | 001, 110, 111 |
| \(L_4\) | 010, 100, 110 |
| \(L_5\) | 010, 101, 111 |
| \(L_6\) | 011, 100, 111 |
| \(L_7\) | 011, 101, 110 |

Equivalently, lines are kernels of nonzero covectors \(n\in V^*\), with incidence \(n\cdot x=0\). There are seven nonzero covectors, and every two-dimensional subspace is the kernel of exactly one of them.

### Incidence axioms

- **Seven points and seven lines:** there are seven nonzero vectors and seven nonzero covectors.
- **Unique join:** distinct nonzero \(u,v\) span the unique two-dimensional subspace \(\langle u,v\rangle\).
- **Unique meet:** two distinct two-dimensional subspaces of a three-dimensional vector space intersect in a one-dimensional subspace, hence in exactly one projective point.
- **Three points per line:** a two-dimensional \(\mathbb F_2\)-space has \(2^2-1=3\) nonzero vectors.
- **Three lines per point:** the covectors annihilating a fixed nonzero vector form a two-dimensional subspace of \(V^*\), with three nonzero elements.
- **Nondegeneracy:** 001, 010, 100, 111 form a quadrangle; no three of these four points lie on one line.

Consequently the incidence structure has exactly \(7\) points, \(7\) lines, and \(21\) flags (incidences), with three flags at every point and every line. This is the projective plane \(PG(2,2)\), i.e. the Fano plane.

## 2. Desargues in the Fano plane

A Desargues configuration consists of two noncollinear ordered triangles \((A,B,C)\) and \((A',B',C')\), with the corresponding connector lines \(AA'\), \(BB'\), \(CC'\) concurrent at \(O\). If the corresponding side lines are distinct, define

\[
X=AB\cap A'B',\quad
Y=BC\cap B'C',\quad
Z=CA\cap C'A'.
\]

Desargues' conclusion is that \(X,Y,Z\) are collinear.

### Generic coordinate calculation

The standard coordinate calculation works over any field \(K\) in the generic case. Choose projective coordinates with

\[
A=(1,0,0),\quad B=(0,1,0),\quad C=(0,0,1).
\]

If the center \(O\) is on none of the three side lines of \(ABC\), a diagonal rescaling makes \(O=(1,1,1)\). Since \(A'\in AO\), \(B'\in BO\), and \(C'\in CO\), write

\[
\begin{aligned}
A'&=(\alpha+\lambda,\lambda,\lambda),\\
B'&=(\mu,\beta+\mu,\mu),\\
C'&=(\nu,\nu,\gamma+\nu),
\end{aligned}
\]

where the six parameters are nonzero when the corresponding vertices and center are distinct. Directly taking the intersections gives representatives

\[
X=(\mu\alpha,-\lambda\beta,0),\quad
Y=(0,\nu\beta,-\mu\gamma),\quad
Z=(-\nu\alpha,0,\lambda\gamma).
\]

Their coordinate determinant is

\[
\det\begin{pmatrix}
\mu\alpha&-\lambda\beta&0\\
0&\nu\beta&-\mu\gamma\\
-\nu\alpha&0&\lambda\gamma
\end{pmatrix}
=\mu\alpha\nu\beta\lambda\gamma
-\lambda\beta\mu\gamma\nu\alpha=0.
\]

Therefore \(X,Y,Z\) are linearly dependent and hence collinear. This calculation proves the generic coordinate case; it is not, by itself, a treatment of every degenerate incidence case in an arbitrary projective plane.

### What changes over \(\mathbb F_2\)

In \(\mathbb F_2\), every nonzero scalar equals \(1\). In the generic normalization above,

\[
A'=B+C,\qquad B'=A+C,\qquad C'=A+B.
\]

These three points are collinear, since their vector sum is zero. Thus the generic center-off-all-sides setup cannot produce a second noncollinear triangle in \(PG(2,2)\). This is an important small-field degeneracy, not a counterexample to Desargues.

To avoid hiding such cases, the accompanying audit exhaustively checks the finite incidence structure directly. Its admissibility conditions are explicit:

1. both ordered triangles are noncollinear;
2. each corresponding vertex pair is distinct, so each connector line is defined;
3. each pair of corresponding side lines is distinct, so each axis intersection is unique;
4. one point \(O\) lies on all three connector lines.

The exact enumeration returns:

- 168 ordered noncollinear triangles;
- 3,024 admissible perspective-triangle configurations;
- zero failures of axis collinearity;
- three distinct axis points in every enumerated configuration;
- in all 3,024 configurations, the center coincides with one of the six triangle vertices;
- zero configurations whose center is distinct from all six vertices.

The last two facts matter: the Fano plane has no fully proper seven-distinct-point Desargues configuration under these conditions. The finite audit nevertheless checks every configuration allowed by the stated incidence definition, including these small-plane coincidences. Its conclusion is an **EXACT_CERTIFICATE** for this finite model, not a substitute for a general proof.

## 3. Why Fano does not prove Hessenberg's theorem

Hessenberg's theorem is the general implication

\[
\text{Pappus property}\ \Longrightarrow\ \text{Desargues property}
\]

for projective planes. The repository's literature audit, formalization/Geometry/HESSENBERG_LITERATURE_AUDIT.md, records the complete proof sources: Cronheim's classical proof, the Bezem–Hendriks Coq mechanization, and Anthony Bordg's Isabelle/HOL AFP formalization.

The Fano plane is too small to supply a nontrivial standard Pappus configuration: two distinct Fano lines each have three points and meet in one point, so their union has only \(3+3-1=5\) points. One cannot choose six distinct points, three on each carrier line. Consequently, a Pappus formulation requiring six distinct points has no nondegenerate instance in \(PG(2,2)\). Fano is therefore not a finite test case that can establish the general Pappus-to-Desargues implication.

**Repository status:** the general Hessenberg implication remains **OPEN in this repository** until a complete incidence proof, including the exceptional/degenerate cases, is transferred and checked. The fact that the theorem is established in the cited literature must not be confused with a proof already present in this repository.

## 4. Relation to the existing Q6/Fano audits

The following distinctions are preserved:

- docs/Q6_MIXED_FANO_STRUCTURE.md studies the 49 mixed states \(P\times P\), with the exact split \(49=7+42\), and the equivariant completion of an ordered pair of distinct Fano points to its unique Fano line. This does **not** make the 49 states a second Fano plane and does not by itself identify them with a cubical homology basis.
- research/vesica_spacetime_audit/07_test_incidenza_fano.md records that the binocular/vesica construction has four canonical points, not seven. A Fano labeling is imported algebraically; it is not generated by the optical geometry.
- research/vesica_spacetime_audit/08_tetraktys_fano.md records the exhaustive failure of the proposed Tetraktys-to-Fano construction.
- \(GL(3,2)\) preserves Fano incidence, whereas the cube isometries preserve Hamming distance. Their common subgroup in the recorded comparison is \(S_3\) of order six. These are distinct structures on the same seven labels, not interchangeable symmetries.

## 5. Status ledger

| Claim | Status | What is actually established |
|---|---|---|
| \(PG(2,2)\) has 7 points, 7 lines, 21 incidences | **PROVED** | Direct vector-space construction and incidence axioms |
| Fano has the Desargues property under the audit's explicit conditions | **EXACT_CERTIFICATE** | Exhaustive enumeration of all 3,024 admissible configurations |
| Generic coordinate Desargues calculation over a field | **PROVED** | Determinant identity above, under the stated generic hypotheses |
| All degenerate cases of Desargues in arbitrary projective planes | **OPEN here** | Must be covered by the complete incidence proof |
| Pappus implies Desargues in arbitrary projective planes | **OPEN here** | Established in the literature; not yet proved in this repository |
| Vesica or Tetraktys canonically generates Fano | **EXCLUDED by existing audits** | The required seven-point incidence is not generated by those constructions |

No Lean build, external proof-assistant import, optical inference, or Q6-to-homology identification is claimed by this document.
