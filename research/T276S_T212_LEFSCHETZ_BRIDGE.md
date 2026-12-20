# T276-S / T212: exact Lefschetz bridge, with carrier separation

## Recovered prior result

T212 already identifies the opposite-face quotient
\[
T^6=I^6/(x_i=0\sim x_i=1)
\]
as the compact complex 3-torus. Its cohomology is
\[
H^*(T^6;\mathbb Z)\cong\Lambda^*(a_0,\ldots,a_5),
\qquad b_k=\binom6k.
\]
For \(\omega=a_0a_1+a_2a_3+a_4a_5\), classical Hard Lefschetz gives
\[
L^{3-k}:H^k(T^6)\longrightarrow H^{6-k}(T^6),
\quad k=0,1,2,3.
\]
The old T212 script checked ranks using floating-point linear algebra. The
new companion script replaces that part with integer exterior-algebra
matrices and fraction-free Bareiss determinants.

## New exact artifact

Run:
    python -m unittest tests.test_t212_exact_torus_lefschetz -v
    python scripts/audits/t212_exact_torus_lefschetz.py

It constructs each matrix of \(L^{3-k}\) directly in the exterior basis,
computes its determinant with Bareiss elimination, and asserts nonzero
determinant. No NumPy, floating point, or numerical tolerance is involved.

## The essential distinction from T225

T225's relative pair has
\[
H_2(D,A_0;\mathbb Z)\cong\mathbb Z^{91}.
\]
The torus quotient has
\[
H^2(T^6;\mathbb Z)\cong\mathbb Z^{15}.
\]
These are not the same carrier, not the same grading convention, and not
isomorphic groups. T211 additionally showed that the full throat-relative
pair it studied is acyclic. Therefore neither the torus Kähler class nor its
Hard Lefschetz maps can simply be assigned to T225's 91-dimensional
relative group.

The next legitimate bridge is a chain-level map induced by the opposite-face
quotient, together with a precise choice of subcomplex/pair on the target.
Only after proving that map respects the relative subcomplex can one ask
which part of T225's relative class survives. This map is not supplied or
claimed by the current script.

## Relation to Adiprasito

Keep three objects separate:
1. Classical cohomology of the compact torus \(T^6\): Hard Lefschetz is
   established by the symplectic/Kähler class.
2. Boolean-matroid/permutohedral Chow ring: AHK Hard Lefschetz applies to
   its ample class; this is a distinct ring.
3. Artinian reduction of the Q6-derived simplicial sphere: generic
   Lefschetz remains a separate problem unless its own hypotheses and
   multiplication maps are certified.

## Epistemic status

- T212 classical torus Hard Lefschetz: PROVED by the classical theorem;
  the new integer determinants are an independent exact matrix certificate
  once the new tests run.
- T225 relative \(H_2\): existing EXACT_CERTIFICATE, rank 91.
- A map transferring the T225 relative class to torus cohomology: OPEN.
- AHK permutohedral ring: theorem application; explicit lower-degree
  multiplication matrices remain OPEN.
- Q6-derived Artinian sphere Lefschetz: OPEN.
