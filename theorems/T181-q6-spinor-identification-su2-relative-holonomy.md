# T181 — Spinorial identification S_i and SU(2) relative holonomy on Q6

**Status:** NUMERICALLY VERIFIED under explicitly declared conventions. The vertex spinor identification S_i is constructed from the certified coframe field, but the coframe has exact axial degeneracy at 16 polar-cap vertices; a canonical SO(2) gauge is fixed there and the residual freedom is documented as OPEN.

**Scope:** First non-Abelian relative connection on the Q6 two-skeleton (64 vertices, 192 edges, 240 faces). Builds only on structures already in the repository: the SHA-256-certified RGS seed, the archived coframe prescription (`spatial_coframes`), the minimal-rotation SO(3) links (`minimal_rotation`), and the U(1) two-sheet link phases of the PSU/Anti-Twin model (PR #1114, T180).

## 1. Construction (conventions declared in `scripts/audit_q6_spinor_relative_holonomy.py`)

- Spinor space at each vertex: `C^2`, fundamental rep of SU(2).
- Vertex identification: `S_i` = principal SU(2) lift of `Q_i`, the orthonormal frame of eigenvectors of the coframe `E_i` (det forced to +1).
- Edge links: `U±_ij = D(±φ_ij) · L_ij` with `D(φ) = diag(e^{iφ}, e^{-iφ})` the conjugate U(1) sheet phase and `L_ij` the shared SU(2) lift of the SO(3) radial-rotation link.
- Relative vertex link: `W_ij = U+_ij S_j (U-_ij)† S_i†`.
- Face holonomy: `W_f = W_12 W_23 W_34 W_41` on each of the 240 coordinate squares.

## 2. Degeneracy finding — the polar caps again

The coframe eigenvalues at 16 vertices are exactly `[a, a, b]` (degenerate pair): vertices `{0..7} ∪ {56..63}` — the two polar caps of Q6, the same region carrying the T174/T-polar kernel `W* = span{e_v : |v|≥5}` (note: index conventions differ; both are the Hamming-neighborhoods of the two poles). At these sites the eigenframe `Q_i`, hence `S_i`, has an SO(2) stabilizer freedom. A canonical gauge is imposed (degenerate plane aligned with the radial projection); 132/240 faces touch at least one degenerate site, so this freedom is not peripheral.

**Status of S_i:** EXPLICIT but not unique — the construction is a section of a frame bundle over a base with structure-group degeneracies. Whether a different canonical choice changes `W_f` is OPEN (the computed numbers are stable under the implemented gauge, but no invariance proof exists).

## 3. Numerical results (`audits/Q6_SPINOR_RELATIVE_HOLONOMY.json`)

- All 240 face holonomies `W_f` are genuinely non-Abelian: mean rotation angle `alpha = arccos(Re Tr W_f / 2)` = **1.169 rad** (median 1.013), range [0.137, 3.003]; mean non-Abelian norm |Im vector part| = **0.696** (max ~1.0).
- Zero faces near identity, zero near `pi` — the relative curvature is spread through SU(2), not concentrated at special values.
- SU(2) unitarity/det defects ~1e-13 (principal-lift branch noise at `theta ~ pi` rotations); link unitarity ~1e-15.

## 4. Comparison with T180

T180's relative curvature lived entirely in the U(1) sector: `W_f = e^{2iΦ_f}`, angles ≤ 0.92 rad, pure phase. T181's SU(2) relative holonomy is a different object: it includes the geometric SO(3)→SU(2) transport and the vertex frame identification, producing full SU(2) curvature with a much wider angle distribution. The two are not directly comparable term-by-term; the abelian reduction `S_i = I`, `L_ij = I` recovers T180.

## 5. Open items

- **Gauge sensitivity:** recompute `W_f` under a different canonical choice at the 16 degenerate sites (or a random SO(2) stabilizer) to test whether the angle distribution is gauge-invariant.
- **Branch ambiguity:** the principal SU(2) lift is discontinuous at `theta = pi`; links near that locus may flip sign. A spin-structure (consistent sign choice around plaquettes) has not been constructed.
- **S_i alternatives:** eigenframe-of-coframe is one choice; radial-frame or parallel-transported frames are others. The relative holonomy's gauge covariance under vertex-frame changes is unverified.
- **Relation to `W*`:** whether the polar-cap concentration of frame degeneracy connects to the polar curvature kernel is conjectural only.

## References

- `scripts/audit_q6_spinor_relative_holonomy.py`, `audits/Q6_SPINOR_RELATIVE_HOLONOMY.json`
- `scripts/audit_q6_discrete_cartan.py` (seed, coframes, SO(3) links — SHA-256 certified)
- `scripts/audit_q6_structured_holonomy.py` (T180 U(1) phases)
- T179 (pi_1 = 1), T180 (abelian relative curvature)
