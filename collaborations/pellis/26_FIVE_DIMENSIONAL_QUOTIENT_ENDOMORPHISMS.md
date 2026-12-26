# Endomorphism and isomorphism audit of the two 5D quotients

**Status:** EXACT_CERTIFICATE for the finite-field commutant calculations below; H¹ remains OPEN.

The candidates are
\[
E_1=\operatorname{Sym}_2(\mathbb F_4)/\langle j\rangle,\qquad
E_2=\operatorname{Sym}_2(\mathbb F_4)^*/\langle j^*\rangle,
\]
where (j) is the invariant off-diagonal vector. The construction is made from the explicit six-dimensional matrices in note 20.

## Exact results

The new script `scripts/audits/q6_a5_5d_endomorphism_audit.py` constructs a generating ((2,3,5))-pair in (SL(2,4)\cong A_5), descends both six-dimensional actions, and solves the intertwining equations over (mathbb F_2).

For each candidate:
\[
\dim_{\mathbb F_2}\operatorname{End}_{\mathbb F_2[A_5]}(E_i)=1,
\qquad
\operatorname{End}_{A_5}(E_i)=\{0,I\}.
\]
Thus neither module admits a nontrivial idempotent, so both are indecomposable.

For the cross-Hom space:
\[
\dim_{\mathbb F_2}\operatorname{Hom}_{A_5}(E_1,E_2)=2.
\]
Its four elements have ranks (0,4,4,4). In particular there is no invertible intertwiner, and (E_1\not\cong E_2).

The script also checks the presentation relators and generated group order 60. These computations establish two distinct indecomposable five-dimensional quotient modules. Their identification with the two AOV indecomposables follows only after matching the precise hypotheses and conventions of AOV; the present audit supplies the explicit candidates and their distinguishing certificates.

## Still OPEN

- Compute (H^1(A_5,E_1^*)) and (H^1(A_5,E_2^*)).
- Enumerate the resulting six-dimensional extensions.
- Audit their antipodal odd-sector fixed-point characters.

No CI pass is claimed by this note; the script must be run in the repository environment.
