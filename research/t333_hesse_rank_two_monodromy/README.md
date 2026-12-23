# T333 — Rank-two integral monodromy model for the Hesse pencil

## Purpose

T326 already has a rank-one Artinian paired subquotient and a rank-two
elliptic Gauss–Manin local system. This task adds an explicit integral
rank-two matrix model in one common basis, rather than merely listing four
separate conjugacy classes.

## Exact construction

Use the unimodular symplectic lattice
\[
H_1(E,\mathbb Z)\cong\mathbb Z^2,
\qquad
T^3=\begin{pmatrix}1&3\\0&1\end{pmatrix}.
\]
For a primitive vector \(v=(p,q)^T\), choose \(P\in SL_2(\mathbb Z)\)
whose first column is \(v\), and set \(M_v=PT^3P^{-1}\).
The four chosen vectors are
\[
(0,1),\quad(1,-2),\quad(1,-3),\quad(1,-4).
\]
Modulo 3 they represent the four distinct points of \(\mathbb P^1(\mathbb F_3)\).
The corresponding conjugators and matrices are computed exactly by SymPy;
the audit checks integrality, determinant one, trace two, congruence to the
identity modulo 3, and the ordered product relation.

The resulting common-basis tuple is
\[
M_1=\begin{pmatrix}1&0\\-3&1\end{pmatrix},\quad
M_2=\begin{pmatrix}7&3\\-12&-5\end{pmatrix},\quad
M_3=\begin{pmatrix}10&3\\-27&-8\end{pmatrix},\quad
M_4=\begin{pmatrix}13&3\\-48&-11\end{pmatrix},
\]
and direct multiplication gives \(M_1M_2M_3M_4=I\).

## What this does and does not establish

- **EXACT_CERTIFICATE:** a tuple of four integral parabolics in \(\Gamma(3)\),
  each conjugate in \(SL_2(\mathbb Z)\) to \(T^3\), with the four distinct
  cusp classes modulo 3 and the ordered product relation.
- **STRUCTURAL_MATCH:** this is compatible with the Hesse pencil's four
  \(I_3\) fibers and its level-three modular structure.
- **OPEN:** identify the selected primitive vectors and ordering with the
  actual vanishing cycles obtained from a specified base point, distinguished
  paths, and orientation convention in the Hesse parameter line. The audit
  does not infer that identification from the product relation alone.
- **OPEN:** construct a Gauss–Manin-equivariant map from the rank-one
  Artinian line/dual pair to the full rank-two lattice. A rank-one object
  cannot itself be the full \(H_1\) local system; an extension or a
  rank-two Artinian carrier must be constructed.

## Reproduction

Run:
- `python scripts/audits/t333_hesse_rank_two_monodromy.py`
- `python -m unittest discover -s tests -p 'test_t333_hesse_rank_two_monodromy.py'`

The workflow runs both checks. No Lean is involved.

## References

- Hesse pencil as the modular family for \(\Gamma(3)\), with four \(I_3\)
  fibers: Buchstaber–Gaiur–Rubtsov, 2026, Remark 5.6:
  https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=9691&wshow=paper
- Hesse pencil and its four singular triangle fibers:
  Dolgachev, *Classical Algebraic Geometry*, §3.1.3.
- T326: `research/T326_ADIPRASITO_GIESLER_ELLIPTIC_TORUS_BRIDGE.md`.

