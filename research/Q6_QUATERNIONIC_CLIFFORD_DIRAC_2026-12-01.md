# Q6 quaternionic fibres and a cubical Clifford–Dirac operator

**Date:** 2026-12-01  
**Status:** exact finite-dimensional algebraic construction; continuum and physical interpretation OPEN  
**Scope:** the six-cube graph \(Q_6\), its 64-vertex function space, and a finite-dimensional spinor extension.

## 1. Executive result

This note records two constructions on the same six-cube:

1. a real representation of the quaternion algebra on \(\mathbb R^{64}\cong\mathbb H^{16}\);
2. a complex Clifford–Dirac operator on \(\mathbb C^{64}\otimes\mathbb C^8\) whose square is exactly twice the scalar graph Laplacian.

The two constructions coexist on the same graph, but **no intertwiner or compatibility between the quaternionic generators and the Clifford–Dirac operator is established here**.

## 2. The six-cube and the quaternionic fibre

Let
\[
V(Q_6)=\{0,1\}^6,\qquad
\mathcal H_{\mathbb R}=\mathbb R^{V(Q_6)}.
\]
There are 64 vertices and 192 edges. Write a vertex as
\((x_1,x_2,y)\), where \(y\in\{0,1\}^4\). For each fixed \(y\), the four vertices form a 2-face.

On each such face choose the ordered basis
\[
e_{00}\leftrightarrow 1,\quad
e_{01}\leftrightarrow i,\quad
e_{11}\leftrightarrow j,\quad
e_{10}\leftrightarrow k.
\]
This gives a real vector-space identification
\[
\mathbb R^{64}\cong\mathbb H^{16}.
\]
It is a chosen block decomposition, not a canonical identification selected by the unmarked graph.

Define \(J_1,J_2,J_3\) blockwise by left multiplication by \(i,j,k\):
\[
\begin{array}{c|rrrr}
 &1&i&j&k\\\hline
J_1&i&-1&k&-j\\
J_2&j&-k&-1&i\\
J_3&k&j&-i&-1
\end{array}
\]
and extend the same four-dimensional action to all 16 blocks. Direct multiplication gives
\[
J_a^2=-I,\qquad
J_1J_2=J_3,\quad J_2J_3=J_1,\quad J_3J_1=J_2,
\]
with reversed products carrying a minus sign. Equivalently,
\[
J_aJ_b=-\delta_{ab}I+\varepsilon_{abc}J_c.
\]
Thus this is an exact real representation of \(\mathbb H\).

The unsigned support permutations of these signed permutation matrices are: flip \(x_2\), flip both \(x_1,x_2\), and flip \(x_1\), respectively. Each is an automorphism of the 2-cube and hence preserves adjacency on its face. The signs are additional fibre data; they are not ordinary unsigned graph automorphisms.

## 3. Compatibility audit with the scalar graph Laplacian

Let \(X_r\) flip bit \(r\), and define
\[
L_6=\sum_{r=1}^6(I-X_r).
\]
On each 2-face,
\[
L_6=L_2\otimes I_{16}+I_4\otimes L_4,
\qquad L_2=2I_4-X_1-X_2.
\]
Since \(J_a=J_a^{(4)}\otimes I_{16}\), the commutator ranks on the full 64-dimensional space are 16 times the corresponding 4-dimensional ranks.

The exact integer-matrix audit gives:

| Generator | \(\operatorname{rank}[J_a,L_6]\) | \(\operatorname{rank}\{J_a,L_6\}\) |
|---|---:|---:|
| \(J_1\) | 32 | 64 |
| \(J_2\) | 64 | 64 |
| \(J_3\) | 64 | 64 |

In particular, none of the three generators commutes or anticommutes with the scalar graph Laplacian. This corrects the preliminary, unaudited commutator/anticommutator claims made in the preceding discussion. The quaternion relations themselves are unaffected.

## 4. A six-dimensional complex Clifford representation

Let \(\sigma_1,\sigma_2,\sigma_3\) be the Pauli matrices and \(I_2\) the \(2\times2\) identity. Define
\[
\begin{aligned}
\gamma_1&=\sigma_1\otimes I_2\otimes I_2,&
\gamma_2&=\sigma_2\otimes I_2\otimes I_2,\\
\gamma_3&=\sigma_3\otimes\sigma_1\otimes I_2,&
\gamma_4&=\sigma_3\otimes\sigma_2\otimes I_2,\\
\gamma_5&=\sigma_3\otimes\sigma_3\otimes\sigma_1,&
\gamma_6&=\sigma_3\otimes\sigma_3\otimes\sigma_2.
\end{aligned}
\]
These are Hermitian \(8\times8\) matrices satisfying
\[
\gamma_r\gamma_s+\gamma_s\gamma_r=2\delta_{rs}I_8.
\]

Define \(B_r=I_{64}-X_r\) and
\[
D_6=\sum_{r=1}^6\gamma_r\otimes B_r
\quad\text{on}\quad
\mathcal H_{\mathbb C}=\mathbb C^8_{\rm spin}\otimes\mathbb C^{64}_{\rm graph}.
\]
The \(B_r\) commute with one another and \(B_r^2=2B_r\). Pairing the \(r,s\) and \(s,r\) terms, the Clifford anticommutation relations cancel every cross term:
\[
\begin{aligned}
D_6^2
&=\sum_r I_8\otimes B_r^2\\
&=2I_8\otimes\sum_r B_r\\
&=\boxed{2I_8\otimes L_6}.
\end{aligned}
\]
The operator \(D_6\) is Hermitian.

## 5. Chiral symmetry and exact spectrum

Set
\[
\Gamma_7=i\gamma_1\gamma_2\gamma_3\gamma_4\gamma_5\gamma_6.
\]
Then
\[
\Gamma_7^2=I_8,\qquad
\Gamma_7^\ast=\Gamma_7,\qquad
\{\Gamma_7,D_6\}=0.
\]

The scalar \(Q_6\) Laplacian has eigenvalues \(2k\), with multiplicity \(\binom6k\), for \(k=0,\ldots,6\). Therefore \(D_6^2\) has eigenvalues \(4k\), with multiplicity \(8\binom6k\). For \(k>0\), chirality pairs the positive and negative eigenvalues, giving
\[
\operatorname{Spec}(D_6)=
\begin{cases}
0 & \text{with multiplicity }8,\\
+2\sqrt{k},\ -2\sqrt{k}
& \text{each with multiplicity }4\binom6k,\quad k=1,\ldots,6.
\end{cases}
\]
The total dimension check is
\[
8+2\sum_{k=1}^6 4\binom6k=512.
\]
The zero eigenspace is the constant vertex mode tensored with \(\mathbb C^8\); it splits into four positive- and four negative-chirality zero modes.

## 6. What this does not establish

The construction is finite and algebraic. It does **not** yet prove:

- that the chosen \(\mathbb H^{16}\) block structure is canonical or selected by the full \(Q_6\) symmetry;
- that the original vertex-mixing \(J_a\) commute with the scalar graph Laplacian;
- a graph-factor quaternionic triple commuting with \(D_6\); Section 9 proves an exact obstruction;
- an intertwiner identifying the original vertex-mixing quaternionic action with the separate internal-fibre action introduced in Section 9;
- a nontrivial gauge-covariant Dirac operator, holonomy, curvature, or torsion;
- a cut-and-project map \(Q_6\to\mathbb R^{3,1}\), a Lorentzian signature, or a vierbein;
- convergence under graph refinement to a continuum Dirac operator;
- a physical spinor, gauge, gravitational, or RGS–PRISM model.

The formal decomposition \(\mathbb C^8\cong\mathbb C^4\otimes\mathbb C^2\) is only a vector-space dimension factorization. It is not by itself a four-dimensional spin-geometric reduction.

## 7. Next mathematical gates

1. Construct a nontrivial edge connection on the internal quaternionic fibre and compute its holonomy.
2. Test covariant constancy of the quaternionic generators and classify the allowed connection subgroup.
3. Determine whether the original vertex-mixing module can be related to the internal-fibre module by a map preserving additional graph data; no such map is currently claimed.
4. Define a refinement family and prove a resolvent/strong-resolvent or other suitable convergence theorem.
5. Only after these steps, investigate a 3+1 cut-and-project construction and its Lorentzian spin geometry.

## 8. Reproducibility

- Audit: \`audits/q6_quaternionic_clifford_dirac.py\`
- Tests: \`tests/test_q6_quaternionic_clifford_dirac.py\`
- Workflow: \`.github/workflows/q6-quaternionic-clifford-dirac.yml\`

The audit uses exact integer arithmetic for the quaternion relations, commutator ranks and support permutations, and exact finite combinatorics for the spectrum. Complex entries in the Clifford matrices are Gaussian integers, so the Clifford identities are checked without floating-point tolerances.


## 9. Intertwiner obstruction and commuting internal-fibre extension

### 9.1 Tensor-order convention

The operator is
\[
D_6=\sum_{r=1}^6\gamma_r\otimes B_r,
\qquad B_r=I_{64}-X_r,
\]
so its Hilbert space is ordered as
\[
\mathbb C^8_{\rm spin}\otimes\mathbb C^{64}_{\rm graph}.
\]
This ordering is used consistently below.

### 9.2 No quaternionic triple acting only on the graph factor can commute with \(D_6\)

Suppose \(K\) is a complex-linear operator on the graph factor and
\[
[I_8\otimes K,D_6]=0.
\]
Then
\[
\sum_{r=1}^6\gamma_r\otimes[K,B_r]=0.
\]
The six Clifford generators are trace-orthogonal:
\[
\operatorname{tr}(\gamma_s\gamma_r)=8\delta_{sr}.
\]
Multiplying by \(\gamma_s\) and taking the partial trace over the spin factor yields
\[
[K,B_s]=0,\qquad s=1,\ldots,6.
\]
Thus \(K\) commutes with every bit flip \(X_s=I-B_s\).

The six bit flips have the Walsh characters as a joint eigenbasis. The joint eigenvalue tuple associated with a label \(a\in\{0,1\}^6\) is
\[
\big((-1)^{a_1},\ldots,(-1)^{a_6}\big),
\]
and all 64 tuples are distinct. Consequently, every operator commuting with all six bit flips is diagonal in the Walsh basis. Their common commutant is therefore abelian.

An abelian algebra cannot contain two operators \(K_1,K_2\) satisfying
\[
K_1K_2=-K_2K_1
\]
with \(K_1K_2\) invertible. Hence:

\[
\boxed{\text{No quaternionic triple acting only on the graph factor can commute with }D_6.}
\]

This is an exact obstruction, not a numerical failure of the particular blockwise \(J_a\).

### 9.3 Exact commuting extension on an internal quaternionic fibre

There is a direct product extension. Add a four-dimensional real quaternionic fibre, complexified as \(\mathbb C^4\):
\[
\widehat{\mathcal H}
=\mathbb C^8_{\rm spin}\otimes
 \mathbb C^{64}_{\rm graph}\otimes\mathbb C^4_{\mathbb H}.
\]
Define
\[
\widehat D_6
=\sum_{r=1}^6\gamma_r\otimes B_r\otimes I_4
\]
and let \(L_i,L_j,L_k\) be left multiplication by the quaternion units on the last factor:
\[
\widehat J_a=I_8\otimes I_{64}\otimes L_a.
\]
Then, by the tensor-factor placement,
\[
[\widehat D_6,\widehat J_a]=0
\]
and
\[
\widehat J_a\widehat J_b
=-\delta_{ab}I+\varepsilon_{abc}\widehat J_c.
\]
Also,
\[
\boxed{\widehat D_6^{\,2}
=2I_8\otimes L_6\otimes I_4.}
\]
The extended complex dimension is \(8\cdot64\cdot4=2048\), and every eigenvalue multiplicity of \(D_6\) is multiplied by four.

This is an exact commuting quaternionic internal-fibre extension. It is **not** an intertwiner identifying the original vertex-mixing \(J_a\) with the new fibre action, and it is a trivial product connection: no nontrivial gauge field, holonomy, curvature, or torsion has been introduced.

### 9.4 Reproducibility and next gate

- Obstruction and fibre-extension audit: \`audits/q6_quaternionic_dirac_intertwiner.py\`
- Tests: \`tests/test_q6_quaternionic_dirac_intertwiner.py\`
- The existing workflow now runs both Q6 audits and both focused test modules.

The next nontrivial problem is to introduce edge parallel transports \(U_{xy}\) acting on the quaternionic fibre and define a covariant graph Dirac operator. One must then test whether the fibre quaternionic structure is parallel,
\[
U_{xy}L_a=L_aU_{xy},
\]
and compute its holonomy. A nontrivial connection satisfying this condition has structure group contained in the centralizer of the chosen quaternionic action. No such nontrivial connection is claimed in this note.


## 10. Exact nontrivial Sp(1) edge connection and Q6 plaquette holonomy

### 10.1 Link variables and parallel quaternionic structure

On every positively oriented edge in coordinate direction r, assign the unit quaternion

\[
q_1=i,\qquad q_2=j,\qquad q_3=q_4=q_5=q_6=1.
\]

The reverse edge carries q_r^{-1}. Let the fibre transport be right multiplication U_r=R_{q_r}: v maps to v q_r on H ≅ R^4. Since left and right multiplication commute by associativity, [R_{q_r},L_a]=0 for a=i,j,k. Thus the previously chosen left quaternionic structure is exactly parallel for this connection. The link matrices are signed permutation matrices with integer entries; all identities below are exact.

### 10.2 Curvature on the 240 square faces

For the oriented elementary square in coordinate directions r<s, based at a vertex whose r- and s-bits are zero, the path is x → x+e_r → x+e_r+e_s → x+e_s → x. Its fibre holonomy is the quaternionic commutator

\[
\mathcal W_{rs}=q_rq_sq_r^{-1}q_s^{-1}.
\]

For the selected links, W_12 = i j i^{-1} j^{-1} = -1, while W_rs=1 for every other coordinate pair. There are 2^(6-2)=16 square faces in each coordinate plane and binom(6,2)=15 coordinate planes. Hence all 240 faces are enumerated:

\[
\boxed{16\text{ faces have holonomy }-I_4,\quad 224\text{ faces have holonomy }I_4.}
\]

The nontrivial holonomy is central in Sp(1), so it commutes with the entire left quaternionic action as required.

This is a non-flat, exactly specified lattice connection with a central Z_2 plaquette flux. It is not yet a dynamical gauge field: no action, field equation, continuum scaling limit, or coupling to a nontrivial covariant Dirac operator has been established. In particular, the present audit certifies the link holonomy and parallel left structure; it does not by itself prove a continuum curvature tensor or gravitational torsion.

### 10.3 Reproducibility

- Audit: audits/q6_quaternionic_sp1_connection.py
- Tests: tests/test_q6_quaternionic_sp1_connection.py
- CI runs this audit and test module alongside the earlier Q6 Clifford and intertwiner checks.
