# T345 — Integral orthogonal complement and residual discriminant

## Question

T344 found primitive integral classes (u\in\mathbb Z^9) and
\(\beta_\ast\in\mathbb Z^{15}\) with
\(u^T P\beta_\ast=1\). T345 asks whether their rank-two plane
splits off as an actual integral orthogonal direct summand.

## Exact construction

On (M=\mathbb Z^9\oplus\mathbb Z^{15}\), use the alternating form
\[
\Omega((x,y),(x',y'))=x^T P y'-x'^T P y.
\]
For (a=(u,0)), (b=(0,\beta_\ast)), the pairing is one. The map
\[
R(z)=z-\Omega(z,b)a+\Omega(z,a)b
\]
is an integral idempotent whose image is (H^\perp), where
(H=\mathbb Za\oplus\mathbb Zb). Column Hermite normal form supplies
an integral basis of the image. The combined matrix ([a\ b\ C])
is tested to have determinant (\pm1), certifying
\[
M=H\oplus H^\perp
\]
as an integral orthogonal direct sum.

## Interpretation

- **EXACT_CERTIFICATE:** integral projection, rank-22 complement basis,
  unimodular combined basis and block-diagonal orthogonality.
- The restricted complement form has rank 16 and a 6-dimensional
  radical. Its nonzero Smith invariants are the eight nontrivial
  invariant factors of T342, each repeated twice.
- Its discriminant/cokernel order is the square of the T342 pairing
  cokernel order. The finite obstruction is not erased; it is carried
  entirely by the orthogonal complement.
- **Not proved:** a nondegenerate full symplectic structure on the
  complement or a global perfect pairing. The six-dimensional radical
  and finite discriminant remain.

The audit uses exact integer/rational arithmetic and no lattice
rescaling.
