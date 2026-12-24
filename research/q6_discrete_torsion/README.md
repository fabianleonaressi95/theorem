# Q6 discrete torsion: exact global square-face audit

**Status: EXACT_CERTIFICATE** for the finite integer calculation below.
**Status: OPEN** for a geometric Cartan interpretation, a sheaf-curvature
calculation, and any physical interpretation.

## 1. Cellulation and orientations

Let the vertices of the 6-cube be (x\in\{0,1\}^6), encoded by integers
(0\le x<64). The 2-skeleton has 64 vertices, 192 positive-coordinate
oriented edges, and 240 square faces. An edge ((x,i)) is present when
(x_i=0), and is oriented from (x) to (x+e_i).

A square is indexed by (x) and (i<j), with (x_i=x_j=0). Its boundary
orientation is
[
e_i(x)+e_j(x+e_i)-e_i(x+e_j)-e_j(x).
]

## 2. Explicit global cochain

For each pair (i<j), set
[
A_{ij}=(i+1,j+1)\in\mathbb Z^2.
]
Define an edge cochain \(\theta\in C^1(Q_6;\mathbb Z^2)\) by
[
\theta_i(x)=\sum_{j>i}x_j A_{ij}.
]
This definition assigns a vector to each of the 192 oriented edges.

For the square ((x;i,j)), the cellular coboundary is
[
\begin{aligned}
(d\theta)(x;i,j)
 &=\theta_i(x)+\theta_j(x+e_i)
   -\theta_i(x+e_j)-\theta_j(x)\\
 &=-A_{ij}=(-i-1,-j-1).
\end{aligned}
]
Thus every one of the 240 square faces has nonzero Burgers vector. There
are 16 faces for each of the 15 coordinate pairs, and exactly 15 distinct
Burgers vectors. In particular, this is a global construction, not merely
a single-face example.

## 3. Positive test weights (kept separate)

For a transparent positive weighting of the 64 cube vertices, the audit uses
[
q(x)=F_{\operatorname{wt}(x)+2},
]
where (F_k) is the Fibonacci sequence and \(\operatorname{wt}(x)\) is
Hamming weight. For each square, let (q_f) be the sum of its four vertex
weights. The exact weighted Burgers energy is
[
E_q=\sum_{f}q_f\,\lVert(d\theta)(f)\rVert^2>0.
]

**Important:** this is a newly defined Q6 test weight. It is not the
seven-entry vector ((1,6,11,8,11,6,1)) from the bipyramid sheaf example,
and this audit does not claim to transfer Example 5.3's sheaf or its
positive sheaf-Ricci curvature to Q6.

## 4. Exact checks performed

Run:
```sh
python3 scripts/audits/q6_discrete_torsion_global_audit.py
```

The dependency-free script checks:
- 64 vertices, 192 oriented edges, and 240 oriented squares;
- the formula (d\theta(f)=-A_{ij}) on every square;
- nonzero Burgers vector on all 240 faces;
- 16 faces for each coordinate pair and 15 distinct Burgers vectors;
- positivity of every vertex/face weight and of (E_q);
- the chain identity (D_1D_0=0) on every square boundary.

The calculation is exact over integers; no floating-point arithmetic is used.\n\nFor the stated Fibonacci weight and coframe, the script pins the exact values\n\\(\\sum_f q_f=5655\\) and \\(E_q=777368\\).

## 5. Mathematical interpretation and limits

The cochain is deliberately **not closed**: (d\theta\ne0). This is
consistent with (H^1(Q_6)=0), which says that every *closed* 1-cochain is
exact; it does not say that every 1-cochain is closed. The construction
therefore does not introduce torsion in homology.

Here “Burgers vector” means the oriented closure defect of this
(ℚ^2)-valued discrete coframe. To identify it with Cartan torsion for a
nontrivial discrete connection, one must specify the coefficient bundle,
parallel transports, gauge transformations, and the covariant coboundary
(d_\nabla). The present audit uses the trivial flat connection, so
(d_\nabla=d).

The positive weights do not by themselves imply positive sheaf-Ricci
curvature. No sheaf restriction maps, sheaf Laplacian, or Bochner curvature
operator are defined here. Those must be constructed and audited separately.

## 6. Next mathematical obligations

1. Define a sheaf on the Q6 cell poset, including restriction maps and inner
   products weighted by (q(x)).
2. Define a discrete connection on its coefficient bundle and prove gauge
   covariance of the torsion.
3. Compute the sheaf Bochner curvature independently of (d_\nabla\theta).
4. Test whether the cochain/connection can be made equivariant under a
   stated subgroup of \(\operatorname{Aut}(Q_6)\), or classify the symmetry
   breaking if not.

No claim of a completed sheaf-curvature or physical model is made here.


## 7. Nontrivial connection and gauge covariance

The second audit equips every vertex with a fiber \(\mathbb Z^2\) and every
positive-coordinate edge \(x\to x+e_i\) with a transport
\(U_i(x)\in SL(2,\mathbb Z)\). The face torsion, based at \(x\), is
\[
T_{ij}(x)=\theta_i(x)+U_i(x)^{-1}\theta_j(x+e_i)
-\theta_j(x)-U_j(x)^{-1}\theta_i(x+e_j).
\]

For arbitrary vertex frames \(g_x\in SL(2,\mathbb Z)\), transform
\[
\theta'_i(x)=g_x\theta_i(x),\qquad
U'_i(x)=g_{x+e_i}U_i(x)g_x^{-1}.
\]
Direct substitution gives the exact covariance identity
\[
\boxed{T'_{ij}(x)=g_xT_{ij}(x).}
\]
Consequently, vanishing/nonvanishing of each face torsion is independent
of the local frame. The script uses explicit integral elementary shears
for all link transports and vertex gauges, then checks this identity on
all 240 faces using integer arithmetic.

Run:
```sh
python3 scripts/audits/q6_discrete_gauge_covariance_audit.py
```

This certifies covariance for the stated discrete convention and chosen
SL(2,Z) test connection. It does not yet prove equivariance under the
hyperoctahedral automorphism group of the cube, nor positivity of a sheaf
Bochner curvature.
