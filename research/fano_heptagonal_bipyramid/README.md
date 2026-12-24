# Fano plane and heptagonal bipyramid: exact finite audit

**Status: combinatorial and sheaf-compatibility audit. Not a curvature proof.**

This note constructs the seven nonzero vectors of \\(\\mathbb F_2^3\\), the Fano
plane incidence structure, a Singer 7-cycle, the combinatorial heptagonal
bipyramid, and a rank-one scalar cellular sheaf on its face poset.

## 1. Fano points and lines

Encode \\( (a,b,c)\\in\\mathbb F_2^3\\setminus\\{0\\}\\) by the integer
\\(4a+2b+c\\in\\{1,\\ldots,7\\}\\). For distinct points (x,y), the
Fano line through them is \\(\\{x,y,x\\oplus y\\}\\).

The linear map
\\[
T(a,b,c)=(c,a+c,b)
\\]
has one orbit on the seven nonzero vectors. This is the Singer cycle used
to order the equatorial vertices. The Fano lines in this order are
\\(\\{p_i,p_{i+1},p_{i+3}\\}\\), with indices modulo 7.

**Important distinction:** the seven Fano lines are not the fourteen
triangular faces of the bipyramid. The Fano incidence structure and the
bipyramid triangulation coexist on the same seven labels; they are not
identified.

## 2. Bipyramid

Take two apices (N,S) and a 7-cycle (p_0,\\ldots,p_6). Its faces are
\\[
(N,p_i,p_{i+1}),\\qquad(S,p_i,p_{i+1}),
\\]
with indices modulo 7. The exact f-vector is \\( (9,21,14)\\), and
\\(\\chi=9-21+14=2\\).

## 3. Scalar cellular sheaf

Assign the stalk \\(\\mathbb R\\) to every cell. Let the positive vertex
weights be (q_N=q_S=3) and, in Singer order,
\\[
(q_{p_0},\\ldots,q_{p_6})=(1,6,11,8,11,6,1).
\\]
For a vertex (u) contained in an edge (e=\\{u,v\\}), define
\\(\\rho_{u,e}=q_v\\). For an edge (e=\\{u,v\\}\subset t=\\{u,v,w\\}),
define \\(\\rho_{e,t}=q_w\\). The composite from a vertex (u) to
a face (t=\\{u,v,w\\}) is \\(q_vq_w\\), independent of the chosen
two-step path because scalar multiplication commutes. The implementation
checks this equality for every vertex-face flag.

## 4. What is and is not established

The tests establish:
- seven Fano points and seven lines, with every pair on exactly one line;
- a Singer orbit of length seven;
- the bipyramid f-vector and Euler characteristic;
- exactly two triangular faces incident to each edge;
- positivity of the assigned scalar restriction maps;
- path-independence of the sheaf restrictions.

They **do not** establish the Bochner--Weitzenböck curvature inequalities of
Example 5.3. To claim that result, the paper's precise curvature operator,
normalizations, and edge-neighbor relation must be transcribed and evaluated
independently. The numerical curvature table must not be inferred from the
weight list alone.

They also do not establish that the construction is induced from all 64
states of Q6. That requires an explicit map from the Q6 state set to the
seven Fano points (or a quotient/action) and proofs of its properties.

## Reproduction

From the repository root:

```bash
python -m unittest discover -s research/fano_heptagonal_bipyramid -v
python research/fano_heptagonal_bipyramid/fano_bipyramid_sheaf.py
```
