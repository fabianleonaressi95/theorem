# T316 — Q6 product subcomplex inside the 6-cube boundary

## Geometric statement

Write the 6-cube as I^6 = I^3_L × I^3_R. The product
\[
\partial I^3_L \times \partial I^3_R
\]
is a 4-dimensional cubical subcomplex of
\[
\partial I^6 = \partial(I^3_L \times I^3_R).
\]
It is the intersection of the two natural boundary pieces
\[
(\partial I^3_L\times I^3_R)\cap(I^3_L\times\partial I^3_R).
\]
Its topology is S² × S², embedded as a 4D subcomplex of S⁵.

A 6-cube face belongs to this product subcomplex exactly when at least one coordinate in {1,2,3} and at least one coordinate in {4,5,6} are fixed to ±1. Every 6-cube vertex satisfies this condition, so all 64 vertices occur exactly once.

## Exact cell counts

The ambient 6-cube boundary has cell counts by dimension
\[
(64,192,240,160,60,12).
\]
The product subcomplex has
\[
(64,192,240,144,36).
\]
Thus it contains all vertices, edges and squares, but only 144 of the 160 ambient 3-cells, 36 of the 60 ambient 4-cells, and none of the 12 ambient facets.

## Signed chain inclusion

Cells are oriented by increasing free-coordinate order. The script constructs:
1. the ordinary ambient cubical boundary restricted to product cells;
2. the factorized product boundary
\[
\partial(a^p\times b^q)=\partial a\times b+(-1)^p a\times\partial b.
\]
It compares the resulting integer matrices entry by entry in dimensions 1 through 4. Equality proves that the inclusion is a cellular chain map with the stated product orientation and Koszul convention.

## Classification and limits

**EXACT_CERTIFICATE:** the subcomplex criterion, cell counts, inclusion of all 64 vertices, and equality of the factorized and ambient signed boundary matrices.

This identifies the 64 product vertices with the 64 vertices of the 6-cube, and the product complex with a specific subcomplex of its boundary. It does **not** identify the product complex with all of \(\partial I^6\), nor does it assert that its chain complex is the full Q6 cubical complex. The earlier product duality audit supplies the S² × S² duality statement; this audit supplies its precise placement inside the 6-cube boundary.

## Reproduction

\`\`\`bash
python scripts/audits/t316_q6_product_subcomplex_in_cube_boundary.py
python -m unittest tests.test_t316_q6_product_subcomplex_in_cube_boundary -v
\`\`\`

Python standard library only.
