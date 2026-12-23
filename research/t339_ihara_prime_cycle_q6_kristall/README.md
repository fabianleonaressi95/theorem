# T339 — Ihara prime cycles on Q6 and Kristall

## Objective

Build a new, exact finite bridge between the Euler-product language of
Riemann's zeta function and the Möbius/dilation work already present in PR
#1041, without repeating the Ramanujan spectral audit.

The graph-theoretic analogue uses primitive closed non-backtracking cycles
as its prime objects. For a finite graph (G), let (N_n(G)) be the number
of closed non-backtracking walks of length (n), counted with a marked
starting directed edge. Let (P_n(G)) be the number of primitive cycle
classes of length (n), modulo cyclic rotation but with orientation retained.
Then the exact repetition identity is

\[
N_n(G)=\sum_{d\mid n}dP_d(G),
\qquad
P_n(G)=\frac1n\sum_{d\mid n}\mu(d)N_{n/d}(G).
\]

Consequently the Ihara Euler product and logarithmic expansion are

\[
Z_G(u)=\prod_{[C]\,\mathrm{primitive}}(1-u^{\ell(C)})^{-1}
=\exp\left(\sum_{n\ge1}\frac{N_n(G)}n u^n\right).
\]

This is the graph-cycle analogue of the Euler product for the classical
Riemann zeta function. The Möbius function removes repetitions of primitive
cycles; it does not identify those cycles with rational primes.

## Exact finite models audited

### Q6

The ordinary 1-skeleton of the six-cube:
- 64 vertices;
- 192 undirected edges;
- 384 directed edges;
- degree histogram: 64 vertices of degree 6.

The graph is bipartite, so every odd-length closed non-backtracking count
vanishes.

### Kristall

The audited graph is explicitly the **full 14-site, 48-edge graph**:
- 8 cube vertices and their 12 cube edges;
- 6 octahedron vertices and their 12 octahedron edges;
- 24 mixed incidences (u\sim s e_i\) when the (i)-th sign of cube
  vertex (u\in\{\pm1\}^3\) equals (s\).

Its degree histogram is 8 vertices of degree 6 (cube sites) and 6 vertices
of degree 8 (octahedral sites). This is not the 36-edge triangulated surface
subgraph obtained by omitting the 12 octahedral edges. The distinction is
intentional and recorded to prevent graph-model conflation.

## Computation

The script constructs the directed Hashimoto transition relation and computes
\(\operatorname{tr}(B^n)\) exactly for \(1\le n\le12\). It then applies
integer Möbius inversion to recover \(P_n\), reconstructs all \(N_n\)
from the primitive counts, and computes the first 12 coefficients of

\[
Z_G(u)=\exp\left(\sum_{n=1}^{12}\frac{N_n(G)}n u^n+O(u^{13})\right).
\]

No floating-point arithmetic, third-party packages, or high-memory matrix
factorization is used.

## Exact results

For Q6, the first nonzero primitive cycle class occurs at length 4:
\[
N_4(Q_6)=1920,\qquad P_4(Q_6)=480.
\]
This is consistent with the 240 unoriented square faces: each has two
orientations, and a primitive class is counted modulo rotation.

For the full Kristall graph:
\[
N_3(K)=336,\qquad P_3(K)=112.
\]
Thus its first primitive cycle classes occur already at length 3. The graph
contains more triangles than the 24 surface triangles, because this audit
uses all 48 edges, including the octahedron edges.

The full coefficient tables through length 12 are emitted by the script as
JSON. The test suite checks the exact graph sizes and degree profiles,
bipartite parity for Q6, the Kristall triangle count, integrality, and both
directions of the Möbius/repetition identity.

## Relation to the earlier Riemann/Möbius work

PR #1040 audited Ramanujan's prime-counting reconstruction, including the
exact prime-power identity and finite Möbius inversion. PR #1041 developed
the multiplicative-scale Möbius operator and its Q6 Hodge/heat interface.

T339 adds a different, graph-theoretic divisibility poset: a primitive cycle
of length (d) can be repeated (n/d) times. This makes the formal
Euler-product and Möbius-inversion analogy exact at the level of cycle
counts. It does **not** yet identify:
- a rational prime (p) with a primitive Q6 or Kristall cycle;
- the graph zeta with the classical Riemann zeta;
- the nontrivial graph-zeta poles with the nontrivial zeros of \(\zeta(s)\);
- the scale action from PR #1041 with the cycle-repetition action.

The classical Ihara–Bass determinant formula gives a rational expression
for the full graph zeta function. T339 currently certifies its first 12
power-series coefficients by exact Hashimoto traces; it does not yet publish
a complete determinant factorization or a spectral correspondence to
Riemann's zeros.

## Epistemic status

- **EXACT_CERTIFICATE:** graph definitions, vertex/edge counts and degree
  histograms.
- **EXACT_CERTIFICATE:** Hashimoto traces \(N_n\), primitive counts \(P_n\),
  and Möbius reconstruction for \(n\le12\).
- **EXACT_CERTIFICATE:** first 12 integral Ihara-zeta power-series
  coefficients for both finite graphs.
- **STANDARD_THEOREM:** the Ihara Euler product and Bass determinant formula
  for finite graphs.
- **OPEN:** a canonical arithmetic assignment of rational primes to graph
  prime cycles, a comparison map between the classical and graph zeta
  functions, and any implication for the classical Riemann hypothesis.

## Reproduction

\`\`\`bash
python scripts/audits/t339_ihara_prime_cycle_q6_kristall.py
python -m unittest discover -s tests -p 'test_t339_*.py'
\`\`\`

## References

- Ihara-zeta Euler product and graph Riemann-hypothesis analogy:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC6939229/
- Hashimoto/Bass determinant formula for general finite graphs:
  https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2120-10.pdf
- Repository prior work: PR #1040 (Ramanujan prime-counting audit) and
  PR #1041 (Möbius dilation and zeta–heat operators).
