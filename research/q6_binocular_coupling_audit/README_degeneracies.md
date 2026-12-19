# Q6 binocular coupling: exact degeneracy audit

## Question

For
\[
H_\lambda=L_{\mathrm{hamming}}(Q_6)+\lambda P_{\mathrm{eq}},
\qquad \lambda\geq 0,
\]
classify eigenvalue multiplicities and collisions as the coupling parameter
varies. The existing nine-point sweep is only numerical sampling and cannot
settle this question.

## Exact symmetry reduction

The eye-swap involution \(S(l,r)=(r,l)\) commutes with both terms. Hence
\[
\mathbb R^{64}=V_+\oplus V_-,
\qquad \dim V_+=36,\quad \dim V_-=28.
\]
Every vector in \(V_-\) vanishes on the fixed-point set \(l=r\), so
\(P_{\mathrm{eq}}|_{V_-}=0\). Thus the entire odd-sector spectrum is
independent of \(\lambda\). All parameter-dependent degeneracies must be
studied in \(V_+\), including possible coincidences between even and odd
eigenvalues in the full 64-dimensional operator.

## Exact even-sector pencil

Let \(B\) be the 64-by-36 integer orbit-sum matrix for the swap action:
one column is \(e_x\) for a fixed point and \(e_x+e_{Sx}\) for a two-element
orbit. Its Gram matrix is \(G=B^TB\), positive definite. The restricted
eigenproblem is the exact generalized pencil
\[
M(\lambda)v=tGv,\qquad
M(\lambda)=B^T(L+\lambda P_{\mathrm{eq}})B.
\]
Therefore the characteristic polynomial is
\[
p(t,\lambda)=\det(tG-M(\lambda))\in\mathbb Z[t,\lambda].
\]
This avoids introducing square roots in a normalized basis.

## Discriminant method

`q6_binocular_degeneracy_audit.py` constructs this pencil over
exact integers, computes its square-free part over \(\mathbb Q(\lambda)\),
and forms the discriminant with respect to \(t\). Zeros of the numerator are
candidate parameter values where distinct even-sector spectral branches
collide. Generic repeated factors are retained in the factorization record,
rather than being mistaken for isolated crossings.

A complete classification still requires:
1. execute the exact symbolic calculation;
2. factor the discriminant over \(\mathbb Q[\lambda]\);
3. isolate all real roots in the requested domain \(\lambda\geq0\);
4. specialize the characteristic polynomial at each root and certify the
   algebraic multiplicity of each coincident eigenvalue;
5. compare the even-sector roots with the fixed odd-sector eigenvalues
   \(2,4,6,8,10\), whose multiplicities are \(3,6,10,6,3\).

The script also evaluates the even-sector characteristic polynomial at the
fixed odd-sector eigenvalues (2,4,6,8,10). The resulting exact polynomials in
(lambda) detect possible even/odd coincidences in the full 64-dimensional
spectrum. Their real roots and specialized multiplicities still require
certification.

The discriminant alone gives candidate parameter values; it does not by itself
distinguish a real crossing from a complex collision, nor does it supply the
multiplicity certificate at a specialized parameter.

## Epistemic status

**OPEN / SYMBOLIC_AUDIT_PENDING_EXECUTION.** No crossing locations, exact
multiplicities, or complete classification are claimed in this supplement.
The existing sampled spectra remain **NUMERIC**. The script requires SymPy
and has not been executed in the present workflow. Do not treat its output as
verified until it has been run and independently checked.
