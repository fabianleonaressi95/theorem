# T334 — Hesse geometric vanishing-cycle marking

## Result

This audit uses the four primitive homology classes explicitly reported for
the Hesse pencil in Jeffrey Hicks, *Tropical Lagrangians in toric del-Pezzo
surfaces*, Remark 5.2.2 (Selecta Mathematica 27, article 3, 2021):

\[
v_1=(0,1),\quad v_2=(1,0),\quad
v_3=(1,1),\quad v_4=(1,-1).
\]

For each listed slope choose P_i in SL(2,Z) with first column v_i, and set

\[
T^3=\begin{pmatrix}1&3\\0&1\end{pmatrix},\qquad
M_i=P_iT^3P_i^{-1}.
\]

The chosen matrices P_i are

\[
P_1=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
P_2=I,\quad
P_3=\begin{pmatrix}1&0\\1&1\end{pmatrix},\quad
P_4=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\]

This gives

\[
M_1=\begin{pmatrix}1&0\\-3&1\end{pmatrix},\quad
M_2=\begin{pmatrix}1&3\\0&1\end{pmatrix},\quad
M_3=\begin{pmatrix}-2&3\\-3&4\end{pmatrix},\quad
M_4=\begin{pmatrix}4&3\\-3&-2\end{pmatrix}.
\]

Each matrix has determinant one, trace two, is congruent to I modulo three,
and is conjugate in SL(2,Z) to T^3. The four primitive slopes give the four
distinct points of P^1(F_3). In the indicated order,

\[
\boxed{M_1M_3M_2M_4=I.}
\]

This is an exact integer identity.

## Epistemic boundary

- **EXACT_SOURCE_SLOPE_MODEL:** the four primitive slope classes are those
  explicitly stated by Hicks for a chosen base point and path system.
- **EXACT_GAMMA3_MONODROMY:** the four integral parabolic matrices and their
  identity product are verified symbolically over the integers.
- **NOT YET CERTIFIED:** Hicks specifies the cycle classes and path choices,
  but this repository has not reconstructed the precise based-loop ordering,
  orientations, and transport convention identifying this displayed product
  with the geometric fundamental-group relation. The order (1,3,2,4) is the
  order for which this matrix convention gives identity; it is not claimed to
  be quoted from Hicks.
- **OPEN:** path-level Gauss–Manin identification of this ordered factorization,
  and an equivariant comparison with the Adiprasito paired subquotient.

The result is a source-based geometric slope marking, not yet the complete
path-level monodromy theorem.

## Reproduction

Run:
- python scripts/audits/t334_hesse_geometric_vanishing_cycle_marking.py
- python -m unittest discover -s tests -p 'test_t334_*.py'

Source: Jeffrey Hicks, *Tropical Lagrangians in toric del-Pezzo surfaces*,
Remark 5.2.2, https://doi.org/10.1007/s00029-020-00614-1.
