# Q6–Minkowski–cut-and-project: audit C5 / six-coordinate lattice

**Date:** 2026-12-15  
**Status:** exact algebraic identities + numerical regression checks.  
**Scope:** recover and make reproducible the icosahedral \(6D\to3D+3D\) construction; distinguish it from the separate cyclotomic field \(\mathbb Q(\zeta_{15})\).

## 1. The correct common framework

Let
\[
\varphi=\frac{1+\sqrt5}{2},\qquad
\varphi'=\frac{1-\sqrt5}{2}=-\varphi^{-1}.
\]
The two real embeddings of the quadratic field \(\mathbb Q(\sqrt5)\) are
\[
\sigma_+(a+b\varphi)=a+b\varphi,\qquad
\sigma_-(a+b\varphi)=a+b\varphi'.
\]
Applying the two embeddings coordinatewise to a rank-six module over \(\mathbb Z[\varphi]\) gives the physical/internal pair of three-dimensional spaces. Equivalently, the standard icosahedral projection is represented by two orthogonal three-dimensional row spaces in \(\mathbb R^6\), one using \(\varphi\), the other its algebraic conjugate \(\varphi'\).

This is the relevant Minkowski/cut-and-project mechanism for the golden/icosahedral construction. It is not necessary to identify \(C_5\) as a subgroup of a sixfold cyclic group. The six in \(Q_6=\{-1,+1\}^6\) is the number of lattice coordinates; it must not be silently identified with a cyclic group \(C_6\).

The field \(\mathbb Q(\zeta_{15})\), of degree eight, is a different cyclotomic construction. It can encode primitive 3rd- and 5th-root rotations together, but it is not the same as the standard icosahedral \(\mathbb Z^6\to\mathbb R^3+\mathbb R^3\) projection. The two constructions must not be conflated.

## 2. Exact projection matrices

Set
\[
A(\alpha)=
\begin{pmatrix}
1&-1&0&0&\alpha&\alpha\\
\alpha&\alpha&1&-1&0&0\\
0&0&\alpha&\alpha&1&-1
\end{pmatrix}.
\]
Define
\[
P_\parallel=\frac{A(\varphi)}{\sqrt{2(\varphi+2)}},
\qquad
P_\perp=\frac{A(\varphi')}{\sqrt{2(\varphi'+2)}}.
\]
Using \(\varphi\varphi'=-1\), \(\varphi^2=\varphi+1\), and \((\varphi')^2=\varphi'+1\), one obtains
\[
A(\varphi)A(\varphi)^T=2(\varphi+2)I_3,
\]
\[
A(\varphi')A(\varphi')^T=2(\varphi'+2)I_3,
\]
\[
A(\varphi)A(\varphi')^T=0.
\]
Consequently,
\[
P_\parallel P_\parallel^T=I_3,\quad
P_\perp P_\perp^T=I_3,\quad
P_\parallel P_\perp^T=0.
\]
The stacked matrix
\[
U=\begin{pmatrix}P_\parallel\\P_\perp\end{pmatrix}
\]
is orthogonal, so for every \(x\in\mathbb R^6\)
\[
x=P_\parallel^T(P_\parallel x)+P_\perp^T(P_\perp x).
\]
This is an exact \(3+3\) orthogonal decomposition.

## 3. Q6 vertex and edge audit

For \(h\in\{-1,+1\}^6\), define
\[
x_\parallel=P_\parallel h,\qquad x_\perp=P_\perp h.
\]
There are exactly 64 vertices. An edge changes one coordinate, so its difference is \(\Delta h=\pm2e_j\). Every column of either projection matrix has squared norm \(1/2\); hence
\[
\|P_\parallel\Delta h\|^2
=4\|P_\parallel e_j\|^2=2,
\quad
\|P_\perp\Delta h\|^2=2.
\]
Thus every Q6 edge has projected length exactly \(\sqrt2\) in both three-dimensional sectors. There are \(6\cdot2^5=192\) unoriented edges.

This reproduces the previous numerical result, now as an exact identity following from the matrix normalization.

## 4. Cut-and-project selection

For a lattice/module point \(n\), the standard model-set selection has the form
\[
\mathcal M(W)=
\{P_\parallel n:n\in\mathbb Z^6,\ P_\perp n\in W\},
\]
where \(W\subset E_\perp\cong\mathbb R^3\) is a bounded acceptance window with suitable boundary regularity. The spherical-window experiment previously recorded used radius \(1.5\), with 531,441 tested points and 19,347 accepted points. Those counts are a numerical result for that specific finite sampling box and window, not a universal density theorem.

For a valid cut-and-project scheme, check separately: (i) the projected lattice is dense in physical space; (ii) the internal projection has the required injectivity/non-degeneracy; (iii) the window is relatively compact with boundary of measure zero for regular model-set conclusions. The finite Q6 vertex set alone is not the infinite model set.

## 5. Relation to C5, C6, and the 49 modes

The golden conjugation is the algebraic mechanism behind the icosahedral fivefold geometry: \(\varphi\) and \(\varphi'\) are the two real embeddings of the same quadratic field. The six-coordinate Boolean cube supplies the six-dimensional lattice directions used by the projection.

This reconciles the golden/fivefold arithmetic with a six-dimensional lattice without claiming a group embedding \(C_5\hookrightarrow C_6\). If “group 6” is intended to mean the cyclic group \(C_6\) rather than the six-coordinate lattice/cubic structure, its action must be specified and audited separately; the projection above does not by itself prove a common \(C_5\times C_6\) symmetry action.

The Q6 decomposition
\[
64=1+7+7+49
\]
is retained as a separate structural decomposition. The internal space has dimension three, not dimension 49. Therefore the 49 modes cannot be identified with internal coordinates. A valid claim would require a representation-theoretic map from the 49-dimensional mode space to functions/data on the internal window, together with rank, equivariance, and kernel/image audits. This remains **OPEN**.

## 6. Time and Lorentzian lift

The prior construction treated the \(3+3\) split as physical and internal Euclidean spaces. A formal spacetime lift \(\mathbb R_\tau\times E_\parallel\) gives \(1+3\) dimensions, but time \(\tau\) is not the internal space \(E_\perp\). A Lorentzian metric such as \(\eta=\mathrm{diag}(1,-1,-1,-1)\) is an additional structure and is not induced merely by the Euclidean Minkowski embedding.

## 7. Status

- **EXACT:** quadratic conjugation \(\varphi\leftrightarrow\varphi'\); orthonormality and mutual orthogonality of the projection row spaces; exact \(3+3\) reconstruction; \(\sqrt2\) projected Q6 edge lengths; 64 vertices and 192 edges.
- **NUMERIC:** finite-window sample counts and floating-point regression output.
- **OPEN:** exact specification of a cyclic \(C_6\) action if that is what “group 6” denotes; mapping/preservation of the 49-dimensional sector; convergence of the projected Q6 complexes and FEEC operators; relation to the separate \(\mathbb Q(\zeta_{15})\) representation; spacetime dynamics.

## 8. Reproducibility

Run:
\`\`\`bash
python experiments/q6_minkowski_cut_project_c5_c6_audit.py
\`\`\`
The script checks the exact matrix identities numerically to floating-point tolerance and enumerates all Q6 vertices and edges.
