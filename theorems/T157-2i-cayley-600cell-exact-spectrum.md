# T157 — Exact (2I)-isotypic spectrum of the 600-cell vertex graph

**Status:** exact finite-group spectral theorem, certified by the companion standard-library audit.  
**Dependencies:** [T034 — Exact 2I character table](T034-exact-2i-character-table.md) and [T034 — Explicit 2I representations](T034-explicit-2i-representations.md), T035 (exact 600-cell/(2I) vertex model), [T144 — 2I Molien cumulative Hilbert odd-degree correspondence](T144-2i-molien-cumulative-hilbert-odd-degree-correspondence.md) (Molien cumulative quasipolynomial), [T156 — 600-cell Molien–Green comparison](T156-h4-600cell-molien-green-comparison.md) (Molien–Green graph-distance test).

## 1. Main result

Identify the 120 vertices of the 600-cell with the unit quaternions (2I). Let
[
S=C_{10A}={sin2I:operatorname{Re}(s)=arphi/2},
qquad arphi=(1+sqrt5)/2.
]
The class (C_{10A}) has 12 elements. The 600-cell vertex graph is the Cayley graph
[
Gamma=operatorname{Cay}(2I,S),qquad
(Af)(g)=sum_{sin S}f(gs).
]
Since (S=S^{-1}), this is an undirected 12-regular graph. It has 120 vertices and 720 edges.

The key point is that (S) is a full conjugacy class. Therefore its class sum is central in (mathbb C[2I]), and Schur's lemma diagonalizes the adjacency operator without numerically diagonalizing a 120-by-120 matrix.

For every irreducible representation (ho) of dimension (d_ho),
[
sum_{sin S}ho(s)
=rac{|S|chi_ho(C_{10A})}{d_ho}I_{d_ho}
=rac{12chi_ho(C_{10A})}{d_ho}I_{d_ho}.
]
In the regular representation, (ho) occurs with multiplicity (d_ho). Hence the corresponding adjacency eigenvalue has multiplicity (d_ho^2):
[
oxed{mu_ho=rac{12chi_ho(C_{10A})}{d_ho},
qquad operatorname{mult}(mu_ho)=d_ho^2.}
]
For (L=12I-A), (lambda_ho=12-mu_ho), with the trivial representation giving the unique zero mode.

## 2. Exact spectrum

The character values are the (10A) column of the exact T034 table. All entries and eigenvalues lie in (mathbb Q(sqrt5)).

| Irrep | (d_ho) | (chi_ho(10A)) | Adjacency eigenvalue (mu_ho) | Laplacian eigenvalue (lambda_ho) | Multiplicity (d_ho^2) |
|---|---:|---:|---:|---:|---:|
| (mathbf1) | 1 | (1) | (12) | (0) | 1 |
| (mathbf2) | 2 | (arphi) | (3+3sqrt5) | (9-3sqrt5) | 4 |
| (mathbf2') | 2 | (1-arphi) | (3-3sqrt5) | (9+3sqrt5) | 4 |
| (mathbf3) | 3 | (arphi) | (2+2sqrt5) | (10-2sqrt5) | 9 |
| (mathbf3') | 3 | (1-arphi) | (2-2sqrt5) | (10+2sqrt5) | 9 |
| (mathbf4) | 4 | (-1) | (-3) | (15) | 16 |
| (mathbf4') | 4 | (1) | (3) | (9) | 16 |
| (mathbf5) | 5 | (0) | (0) | (12) | 25 |
| (mathbf6) | 6 | (-1) | (-2) | (14) | 36 |

The multiplicities sum to
[
1+4+4+9+9+16+16+25+36=120.
]
The exact moment checks are
[
operatorname{tr}A=0,qquad
operatorname{tr}(A^2)=1440=120cdot12,
]
as required for a simple 12-regular graph. The spectrum has exactly one zero Laplacian eigenvalue, so the graph is connected.

## 3. Green operator

The zero-mean Green operator is the Moore–Penrose inverse
[
G=L^+=sum_{ho
emathbf1}lambda_ho^{-1}P_ho,
]
where (P_ho) is the central isotypic projector in the regular representation. Its trace and constant diagonal are therefore exactly
[
operatorname{tr}G=sum_{ho
emathbf1}rac{d_ho^2}{lambda_ho},
qquad
G_{g,g}=rac1{120}operatorname{tr}G.
]
The companion script evaluates these expressions exactly and obtains **tr(L^+) = 3701/315** and **(L^+)_{g,g} = 3701/37800** at every vertex, by vertex-transitivity. This is a genuine spectral Green calculation; it is distinct from the rejected scalar graph-distance ansatz in T156.

## 4. Comparison with T144 — what is and is not established

T144's odd-degree Molien comparison has quadratic coefficient
[
[m^2]B_ho(m)=rac{d_ho}{240}
]
for the tested cumulative covariant multiplicities (with the stated conjectural status for the general nine-irrep law). T157 independently gives the graph-spectral multiplicity (d_ho^2).

These are different representation-theoretic quantities:
- (d_ho/240) is a coefficient in a degree-counting quasipolynomial;
- (d_ho^2) is the dimension of the (ho)-isotypic block in the regular representation;
- (lambda_ho) is the Laplacian eigenvalue attached to the central (10A) class sum.

The shared irrep label (ho) gives a canonical comparison table, but no equality between these quantities follows. In particular, T157 does **not** identify Molien degree (m) with graph distance and does not rehabilitate (f(m)) as a Green function. It supplies the exact spectral bridge on which a more refined Molien-to-spectrum correspondence can now be formulated.

## 5. Reproducibility and acceptance

Run:
```bash
python audits/t157_2i_cayley_spectrum.py
```

The script uses only the Python standard library and exact (mathbb Q(sqrt5)) arithmetic. It checks:
1. the 120 exact unit-quaternion elements and group closure;
2. the 12-element (10A) nearest-neighbour class and inverse closure;
3. 120 vertices, degree 12, 720 edges, symmetry and connectedness;
4. all nine exact character eigenvalues and (d_ho^2) multiplicities;
5. total multiplicity, (operatorname{tr}A=0), and (operatorname{tr}(A^2)=1440);
6. the exact Green pseudoinverse trace and diagonal.

**Classification:** exact finite-group spectral theorem. No continuum limit, physical law, or Molien–Green identity is asserted.
