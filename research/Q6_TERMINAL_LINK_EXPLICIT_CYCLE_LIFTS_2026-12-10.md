# Q6 terminal link: explicit chain-level lifts of the ten link cycles

**Status:** implementation and exact CI audit pending on this branch. The intended certificate is an explicit rational chain-level realization of the rank-10 map, not a new global railway construction.

## 1. Chain model

Let v=32 and L=lk_Gamma(v)=sd(K6). The six vertices of K6 are the six coordinate directions. Its 15 edges correspond to the 15 cubical squares through v, each subdivided in L by the square-centre.

Choose the spanning tree of K6 consisting of the five edges (0,i), 1<=i<=5. The ten non-tree edges (i,j), 1<=i<j<=5, give the fundamental cycle basis

z_ij = [0,i] + [i,j] - [0,j].

After subdividing every edge once, these give a basis of H1(L;Q) = Q^10.

## 2. Exact extension to global 2-cycles

The cubical 2-skeleton has 240 square faces and 192 edges. Let D2^square: Q^240 -> Q^192 be its oriented square-boundary matrix.

For each z_ij, prescribe the corresponding signed coefficients on the 15 squares incident to v. For a square with free directions a<b, the coefficient is multiplied by (-1)^(v_b). This is the orientation conversion between the link-edge orientation and the cubical square-boundary orientation. It makes the boundary coefficient on every cube edge incident to v equal, up to a common sign, to the graph boundary of z_ij, hence zero.

The remaining boundary is supported away from v. Solve the exact rational system

D2_noninc y_ij = -D2_inc c_ij.

The script uses exact rational Gauss-Jordan elimination and sets free parameters to zero. It verifies D2 x_ij=0, where x_ij=c_ij+y_ij. Thus each x_ij is an explicit cubical 2-cycle with the prescribed terminal-link projection.

Replace each cubical square by its four-triangle face-centre fan. The oriented fan boundary is the original square boundary, so each x_ij gives a simplicial 2-cycle xhat_ij in Z2(Gamma;Q). Its image in the relative chain complex C_*(Gamma,Gamma-v) is exactly the chosen subdivided link cycle.

Therefore the ten cycles xhat_ij explicitly lift a basis of the target:

H2(Gamma;Q) -> H2(Gamma,Gamma-v;Q) ~= reduced H1(L;Q).

This is a chain-level witness for surjectivity and rank 10, not merely a dimension argument.

## 3. Reproducibility

- Script: scripts/audits/q6_terminal_link_explicit_cycle_lifts.py
- Workflow: .github/workflows/q6-terminal-link-explicit-cycle-lifts.yml
- JSON artifact: q6_terminal_link_explicit_cycle_lifts.json

The artifact records, for each of the ten basis cycles, the nonzero cubical-square coefficients and their corresponding square-centre fan coefficients. Every boundary is checked exactly over Q.

## 4. Scope

This supplies explicit global 2-cycle representatives for the ten terminal relative classes. It does not yet construct one codimension-zero U subset S6 whose 304 ordinary-star unions satisfy Adiprasito Condition (1), nor does it prove Conditions (2), (3), (5'), (6'), hereditary compatibility, or the envelope identity. The global relative railway remains OPEN.
