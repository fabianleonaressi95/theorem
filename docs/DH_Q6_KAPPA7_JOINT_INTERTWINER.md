# Joint comparison: q=5 DH phase operator and q=7 Eisenstein/C6 multiplication

**Status:** exact representation equivalence; exact obstruction to identifying the two weighted operators in the six-direction sector. No alpha derivation is claimed.

## 1. The representation-level bridge exists

The q=5 construction on Q6 compresses to the six direction classes with
\[
A_{\rm dir}=\frac15 I_6+\frac{2}{15}\mathbf1\mathbf1^T.
\]
This operator commutes with the cyclic shift \(P\) of the six coordinate directions.

The q=7 field \(K=\mathbb Q(\kappa_7)\) carries the regular representation of
\(C_6=\langle\sigma\rangle\), where \(\sigma\) is the order-six Galois
automorphism from the exact Eisenstein/C6 audit. A cyclic vector \(v\) gives
the exact normal-basis intertwiner
\[
X=(v,\sigma v,\ldots,\sigma^5v),\qquad XP=\sigma X.
\]
The audit finds \(v\) by a deterministic finite search over vectors with
coordinates in \(\{-1,0,1\}\), and checks the determinant and intertwining
identity exactly over \(\mathbb Q\). Thus the six direction-label module and
the q=7 Galois carrier are isomorphic as rational \(C_6\)-modules.

This is a representation equivalence, not an identification of their
distinguished arithmetic operators.

## 2. The weighted operators are not intertwined

On the q=5 side, the direction compression has characteristic polynomial
\[
\chi_5(x)=(x-1)(x-\tfrac15)^5.
\]
Its two eigenspaces are the trivial direction and the five-dimensional
standard direction sector. The operator is \(C_6\)-central.

On the q=7 side, multiplication by \(\kappa_7\) has
\[
\chi_7(x)=x^6-249x^4+171x^2-27.
\]
It is self-adjoint in the trace metric, but it is not invariant under the
Galois generator:
\[
[\sigma,M_{\kappa_7}]\ne0.
\]
Instead it transforms covariantly:
\[
\sigma M_{\kappa_7}\sigma^{-1}=M_{\sigma(\kappa_7)}.
\]
It is also odd under the antipodal involution \(S=\sigma^3\):
\[
S M_{\kappa_7}S=-M_{\kappa_7}.
\]

The characteristic polynomials differ, so no similarity can identify
\(A_{\rm dir}\) and \(M_{\kappa_7}\). More strongly, no intertwiner can
simultaneously identify the direction cycle with \(\sigma\) and identify
the two weighted operators: the first operator commutes with the cycle,
whereas the second does not. This is an exact obstruction, not a numerical
mismatch.

## 3. Correct interpretation

The two constructions share the same six-dimensional regular \(C_6\)
carrier. Their distinguished operators have different covariance:

- q=5: a central class-average operator, with a two-eigenvalue direction
  compression; its Cayley transform carries the DH root phase on the
  constant mode.
- q=7: multiplication by an arithmetic field element, self-adjoint in
  the trace metric and odd under the antipodal \(\mathbb Z_2\) grading;
  it exchanges the two parity sectors.

Therefore the correct bridge is not a direct equality or similarity.
A viable next construction would need an *intertwining family* or a
bigraded block operator that retains both the q=5 central action and the
q=7 antipodal-odd multiplication. It must be derived from a declared
bilinear pairing/action, not fitted to the desired spectrum.

## 4. Consequences for the broader alpha programme

This comparison sharpens the open problem:
1. derive a common action whose q=5 sector yields the central class average;
2. derive its q=7 sector as an antipodal-odd multiplication/coupling operator;
3. prove compatibility with the Q6 coboundary/Hodge structure;
4. only then test whether the resulting invariant or determinant enters the
   sphere-closure coefficient and De Aquino's dimensionless coupling.

No substitution \(\kappa_5\leftrightarrow\kappa_7\), no common scalar
normalization, and no value of \(\alpha\) is inferred by this audit.

## 5. Reproducibility

Run:
\`python -m audits.dh_q6_kappa7_joint_intertwiner\`
and
\`python -m unittest discover -s tests -p 'test_dh_q6_kappa7_joint_intertwiner.py' -v\`.

The test imports the exact q=7 field audit and uses SymPy rational arithmetic.
