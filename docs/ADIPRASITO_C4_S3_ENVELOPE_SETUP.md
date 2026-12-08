# C4 degree-two envelope: explicit 3-sphere and disk construction

**Status:** explicit PL envelope constructed; exact rational stress audit passed in GitHub Actions. The octavian/hereditary railway remains open.

## 1. Ambient 3-sphere

For degree k=2, the relevant ambient dimension is 2k-1=3. Set

    M3 = C4 * C3

where * is the simplicial join. This is the standard combinatorial 3-sphere, realized as the boundary of the free sum of a square and a triangle in R^4.

The exact ambient audit verifies:
- f-vector (7,19,24,12), Euler characteristic 0;
- 12 tetrahedra, with every triangle incident to exactly two tetrahedra;
- every edge link is a cycle;
- every vertex link is a closed triangulated 2-sphere;
- C4 is the induced subcomplex on vertices 0,1,2,3;
- all 12 maximal tetrahedra have nonzero exact determinants in the rational free-sum realization.

## 2. Explicit envelope disk

Choose a vertex a in the C3 factor and define

    E_C4 = C4 * {a}.

Its four triangles are

    [a,v0,v1], [a,v1,v2], [a,v2,v3], [a,v3,v0].

The disk has f-vector (5,8,4) and Euler characteristic 1. Its boundary is exactly C4. The link of a is C4; the links of the four boundary vertices are intervals; boundary-edge links are single vertices; radial-edge links are two-point 0-spheres. Thus E_C4 is a PL 2-disk embedded as a codimension-one subcomplex of M3.

## 3. Exact geometric-stress certificate

The script `scripts/audits/adiprasipto_c4_cone_disk_envelope.py` uses the the first three coordinates of the ambient free-sum realization; E_C4 lies in the w=0 hyperplane, so this is a proper realization in Q^3. Every disk triangle has coordinate rank 3.

For E_C4, the degree-two relation matrix has shape 15 x 13 and rank 12. Therefore the degree-two quotient and its Weil-dual geometric stress space each have dimension 1.

For C4, the restricted two-coordinate relation matrix has shape 8 x 8 and rank 7. Its degree-two quotient and geometric stress space each have dimension 1.

In the ordered monomial bases (five squares, four C4 edges, four radial edges), the unique disk stress is

    (0,0,0,0,0, 1,1,1,1, 0,0,0,0).

For C4, in the basis (four squares, four cycle edges), the unique stress is

    (0,0,0,0, 1,1,1,1).

Thus the disk stress is exactly the extension by zero of the C4 stress. Restriction to the boundary identifies the two one-dimensional stress spaces. The exact degree-two geometric-stress map is an isomorphism.

The audit log reports:
- boundary(E_C4)=C4: PASS;
- PL 2-manifold-with-boundary link checks: PASS;
- all four triangle rank tests: PASS;
- rank(E relation matrix)=12 and dim A^2(E_C4)=1;
- rank(C4 relation matrix)=7 and dim A^2(C4)=1;
- extension/restriction stress identification: PASS.

## 4. GitHub Actions certificate

The workflow `.github/workflows/adiprasipto-c4-s3-envelope-setup.yml` runs both the ambient 3-sphere audit and the cone-disk envelope audit, then uploads:
- `adiprasipto-c4-s3-envelope-setup-certificate`;
- `adiprasipto-c4-cone-disk-envelope-certificate`.

The successful run and artifact IDs are linked from the PR discussion / Actions run.

## 5. Scope boundary

This constructs the degree-two envelope E_C4 explicitly for the stated rational realization. It does **not** construct an octavian/hereditary railway, nor certify the separate hypotheses needed to apply Theorem 9.2 to a larger complex. Those are the next independent tasks.

Reference: Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, §5.6, Proposition 5.8 and Corollary 5.9.
