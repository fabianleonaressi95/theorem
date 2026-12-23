# T350 — Smith obstruction certificate for the D12-equivariant section

T349 proves non-membership by comparing exact column-Hermite-normal forms.
T350 refines that decision into a short algebraic witness obtained from a
Smith decomposition
\[
U M V = D,\qquad U,V\text{ unimodular}.
\]

If a nonzero Smith diagonal entry \(d_i>1\) has transformed right-hand-side
coordinate \((Ub)_i\not\equiv0\pmod{d_i}\), row \(i\) of \(U\) gives an
explicit congruence obstruction:
\[
yM\equiv0\pmod{d_i},\qquad yb\not\equiv0\pmod{d_i}.
\]
If the coefficient matrix is rank deficient, a row of \(U\) in its exact
left nullspace with nonzero pairing against \(b\) is an alternative exact
obstruction.

The witness is emitted as integer data, so it can be checked independently
using only integer matrix multiplication and a modular residue calculation.
T350 does not infer nonexistence from rational rank or the Reynolds
denominator.

Labels: **EXACT_CERTIFICATE** if the Smith witness and its verification pass.
No Lean changes. No merge.
