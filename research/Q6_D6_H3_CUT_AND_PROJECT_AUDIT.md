# Q6–D6–H3: exact finite cut-and-project precursor audit

**Status:** `EXACT_CERTIFICATE` for the finite 64-vertex projection and projected cell geometry; **OPEN** for a complete cut-and-project model set, acceptance window, and transport of the (1+7+7+49) decomposition.

## Research question

Can the 64 vertices of the six-dimensional hypercube, already contained in the root lattice (D_6), be decomposed by the icosahedral (H_3) splitting into physical and internal 3-spaces in a way that explains golden geometry intrinsically, before any spherical normalization?

## Literature and an important distinction

Al-Siyabi, Koca & Koca, *Icosahedral Polyhedra from (D_6) Lattice and Danzer’s ABCK Tiling*, **Symmetry** 12 (2020), 1983, DOI: [10.3390/sym12121983](https://doi.org/10.3390/sym12121983), gives:
- the (H_3) subgroup generators inside (W(D_6)), equations (1)–(7);
- the orthogonal (3+3) decomposition and the explicit (6\times6) matrix, equation (5);
- the algebraic conjugation (\tau\mapsto\sigma=-1/\tau) between physical and internal spaces;
- icosahedral and dodecahedral orbits, including the rhombic triacontahedron.

**Terminological guardrail:** the authors explicitly distinguish their direct projection/restriction construction from a full cut-and-project scheme (their Introduction, around the discussion of the ((m_1,m_2)) subset). They note that Voronoi cells can be used as windows, but do not use that as their principal construction. Therefore this audit calls itself a *finite cut-and-project precursor / (D_6\to H_3) star-map audit*, not a completed model-set construction.

## Exact setup

Let
\[
D_6=\{n\in\mathbb Z^6:\sum_i n_i\equiv0\pmod2\},\qquad
Q_6=\{(\pm1,\ldots,\pm1)\}.
\]
Then (Q_6\subset D_6), since every sum of six odd integers is even.

Set
\[
\tau=\frac{1+\sqrt5}{2},\qquad
\sigma=\frac{1-\sqrt5}{2}=-\tau^{-1},\qquad
c=\sqrt{2(2+\tau)}.
\]
The matrix (M) is the equation (5) matrix in the cited paper:
\[
M=\begin{pmatrix}
1&\tau&0&\tau&-1&0\\
-1&\tau&0&-\tau&-1&0\\
0&1&\tau&0&\tau&-1\\
0&1&-\tau&0&\tau&1\\
\tau&0&1&-1&0&\tau\\
-\tau&0&1&1&0&\tau
\end{pmatrix}.
\]
It satisfies
\[
MM^T=2(2+\tau)I_6.
\]
Thus (Q=M/c) is orthogonal. Splitting its first and last three columns defines
\[
\pi_\parallel(x)=xQ_{[:,1:3]},\qquad
\pi_\perp(x)=xQ_{[:,4:6]}.
\]
Both projections are exact over (\mathbb Q(\sqrt5)) up to the common metric normalization.

## Exact finite results

The script `scripts/audit_q6_d6_h3_cut_project.py` checks all assertions symbolically with SymPy.

1. **Lattice inclusion.** All 64 hypercube vertices are elements of (D_6), all have squared norm 6.
2. **No collisions.** The 64 vertices have 64 distinct projections in each of (E_\parallel) and (E_\perp).
   Their radial normalizations are also 64 distinct directions on each corresponding S²; this is a finite-set statement, not yet a continuous map of the whole complex.
3. **Edges.** All 192 Q6 edges project to squared length 2 in each 3-space.
4. **Square faces.** For every pair of coordinate directions, the two projected edge vectors have squared lengths 2 and absolute inner product (2/\sqrt5). Each of the 240 square faces therefore projects to a rhombus with diagonal ratio
\[
\sqrt{\frac{4+4/\sqrt5}{4-4/\sqrt5}}=\tau.
\]
So all 240 square faces project to **golden rhombi** in both the physical and internal spaces.
5. **3-cells.** The 160 cubic cells project to rhombohedra with golden-rhombus faces. Their squared volumes have two exact classes, each occurring 80 times:
\[
V_\pm^2=\frac{16}{25}(5\pm\sqrt5),
\]
and their volume ratio is (\tau).
6. **Icosahedral symmetry.** The embedded (H_3) subgroup generated as in the paper has order 120 and splits the 64 Q6 vertices into four orbits:
\[
64=12+12+20+20.
\]
The two 12-point projected orbits have the normalized icosahedral inner-product pattern (1,-1,\pm1/\sqrt5), with multiplicities (1,1,5,5). The two 20-point orbits have the normalized dodecahedral pattern (\pm1) (multiplicity 1 each), (\pm1/3) (6 each), and (\pm\sqrt5/3) (3 each).
7. **Radial scales.** The two icosahedral orbit radii have ratio (\tau^2); the two dodecahedral orbit radii have ratio (\tau).
8. **Antipodes.** (x\mapsto-x) is respected by both projections.

## Interpretation for Q6

This gives a much more specific bridge than “64 points can be projected to a sphere”:

- the 240 Q6 square faces become golden rhombi;
- the 160 Q6 cubic cells become two classes of golden-faced rhombohedra;
- the 64 vertices split into two icosahedral and two dodecahedral (H_3)-orbits;
- the golden ratio is forced by the exact Gram matrix of the (3+3) splitting, not fitted numerically after projection.

This is a finite geometric certificate. It is not yet a proof that the golden ratio observed in a circle or a celestial sphere has been explained physically, nor does it establish a continuous spherical map preserving all Q6 data.

## Open obligations (do not promote to proved)

- **Window:** construct and specify an acceptance window (W\subset E_\perp) for a genuine model set (\{\pi_\parallel(x):x\in D_6,\ \pi_\perp(x)\in W\}\). The cited paper notes Voronoi cells as possible windows, but its main construction is not itself the full cut-and-project scheme.
- **Q6 sectors:** identify the reference-dependent (1+7+7+49) decomposition on the 64-point set and determine whether the (H_3) orbit decomposition (12+12+20+20) is compatible, transverse, or genuinely different. Do not identify these decompositions without a proof.
- **Sphere:** specify a continuous or piecewise-continuous map from the projected 3D geometry to (S^2), including treatment of the origin and radial information.
- **Superaurea:** (1+\sqrt2) is not established by this audit. Search for it in further invariants (cell diagonals, inter-orbit distances, or a different Q6 construction), with combinatorially prescribed selections.
- **Operators:** build incidence maps and compare discrete Hodge Laplacians with the induced geometric structures only after the projected cell complex and its identifications are explicit.

## Reproduction

\`\`\`bash
python3 scripts/audit_q6_d6_h3_cut_project.py
\`\`\`

Expected terminal marker:
\`Q6_D6_H3_CUT_PROJECT_AUDIT: PASS\`

The script requires SymPy. All reported identities are exact symbolic assertions, not floating-point fits.
