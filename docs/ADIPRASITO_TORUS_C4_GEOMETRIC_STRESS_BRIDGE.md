# Adiprasito C4 torus: exact Artinian–geometric stress bridge

**Status:** exact finite-dimensional audit over \(\mathbb Q\); envelope construction remains open.

## 1. Purpose and conventions

This note separates three objects that must not be conflated:

1. the Artinian face-ring reduction \(\mathcal A^*(M)\);
2. the geometric stress spaces \(\mathcal A_*(M)\), Weil-dual to the Artinian reduction;
3. the socle-reduced algebra \(\mathcal B^*(M)\), whose degree-two component is the quotient by the interior socle.

The computation uses the 4-by-3 toroidal triangulation \(M=\Sigma'\), its induced \(C_4\) on \(W=\{v_0,v_1,v_2,v_3\}\), and the same three coordinate forms \(\Theta\) as the previous exact audits. All linear algebra is over \(\mathbb Q\).

The coordinate columns define a proper coordinatization: the previous audit checks all 24 maximal-face determinants are nonzero. Since every edge lies in a triangle, this also ensures every edge spans a two-dimensional linear subspace.

## 2. Adiprasito's definitions and the correct duality

In §3.1 of Adiprasito, the stress space is the inverse-system kernel of the nonface ideal and of the coordinate linear forms acting as partial derivatives. In §3.3, the pair \((\Delta;\Theta)\) is identified with a geometric simplicial complex, and the canonical stress space and Artinian face ring are denoted \(\mathcal A_*(\Delta)\) and \(\mathcal A^*(\Delta)\). They are naturally dual under Weil duality.

For degree two, use the 48 face monomials \(x_px_q\) (including squares) and their divided-power dual basis. Let \(M_2\) be the \(36\times48\) matrix whose rows are \(x_p\theta_r\). Then:
\[
\mathcal A^2(M)=\mathbb Q^{48}/\operatorname{row}(M_2),
\qquad
\mathcal A_2(M)=\ker(M_2).
\]
The second equality is the inverse-system stress condition in divided-power coordinates. The exact audit verifies
\[
\operatorname{rank}M_2=33,\quad
\dim\mathcal A^2(M)=\dim\mathcal A_2(M)=15.
\]
In the RREF quotient basis (free columns \(23,34,\ldots,47\)) and the corresponding normalized nullspace basis, the Weil pairing matrix is exactly \(I_{15}\). This is the perfect duality in §3.1—not the multiplication pairing \(A^1\times A^2\to A^3\).

## 3. The induced \(C_4\) and its stress injection

On \(W\), the third coordinate form vanishes and the first two restricted forms are
\[
\theta_1=x_{v_0}-x_{v_2},\qquad
\theta_2=x_{v_1}-x_{v_3}.
\]
The degree-two \(C_4\) relation matrix has shape \(8\times8\), rank \(7\), hence
\[
\dim\mathcal A^2(C_4)=\dim\mathcal A_2(C_4)=1.
\]

The audit computes its unique stress and extends its divided-power coefficient vector by zero to the 48 torus face-monomial coordinates. It verifies exactly that this extension lies in \(\ker M_2=\mathcal A_2(M)\). In the squarefree edge coordinates, this normalized stress assigns weight (1) to each of the four cycle edges and (0) to the remaining edges. After normalization, its Weil-dual functional on the 15-dimensional quotient basis is
\[
\rho^*=(1,0,\ldots,0).
\]
Equivalently, the restriction map
\[
\rho:\mathcal A^2(M)\longrightarrow\mathcal A^2(C_4)
\]
has rank one, sends \([v_2v_3]\) to the chosen generator, and kills the 14 auxiliary basis classes. Thus \(K=\ker\rho\) has dimension 14. This is the precise Artinian/stress bridge: restriction on face rings is dual to extension by zero on stresses.

## 4. The multiplication radical is the interior socle

The previous degree-three audit constructs
\[
B:\mathcal A^1(M)\times\mathcal A^2(M)\longrightarrow
\mathcal A^3(M)\cong\mathbb Q
\]
with matrix shape \(9\times15\) and exact rank 9. Therefore
\[
\operatorname{Rad}(B)=\operatorname{Soc}^2(M),\qquad
\dim\operatorname{Soc}^2(M)=15-9=6.
\]
Here the equality with the degree-two socle follows directly from the definition: an element of degree two is in the socle exactly when multiplication by every degree-one generator vanishes in degree three; it is enough to test a basis of \(\mathcal A^1(M)\).

Adiprasito §3.8 defines the interior socle and proves that \(\mathcal A^*(M)/\operatorname{Soc}^{\circ}(M)\) is a Poincaré-duality algebra for a closed orientable rational manifold. Section 3.9 denotes this reduction by \(\mathcal B^*(M)\). Hence, in this degree,
\[
\dim\mathcal B^2(M)
=\dim\bigl(\mathcal A^2(M)/\operatorname{Soc}^2(M)\bigr)=9.
\]

The restriction of \(B\) to \(K\) has shape \(9\times14\), rank 9, and nullity 5. The five exact nullspace vectors are asserted and checked against the actual \(B_K\) matrix, not merely copied as a claimed basis. Consequently
\[
\dim(K\cap\operatorname{Soc}^2(M))=5,
\qquad
\dim\frac{K}{K\cap\operatorname{Soc}^2(M)}=9.
\]
Moreover,
\[
\dim(K+\operatorname{Soc}^2(M))=14+6-5=15,
\]
so
\[
K+\operatorname{Soc}^2(M)=\mathcal A^2(M).
\]
Thus the image of \(K\) in \(\mathcal B^2(M)\) is all of \(\mathcal B^2(M)\), not merely a 9-dimensional proper subspace.

**Terminology correction:** the 9-dimensional object is \(\mathcal B^2(M)\), the socle-reduced Artinian algebra (equivalently its Weil-dual reduced stress subspace). It is not the full stress space \(\mathcal A_2(M)\), which has dimension 15, and it is not \(\mathcal A^2(C_4)\), which has dimension 1.

## 5. What this says—and does not say—about envelopes

The dimensions now give three different, verified spaces:
\[
\dim\mathcal A_2(M)=15,\qquad
\dim\mathcal A_2(C_4)=1,\qquad
\dim\mathcal B^2(M)=9.
\]
The torus \(M\) itself is therefore **not** an envelope of \(C_4\) in degree two, since an envelope \(E\) of \(C_4\) must satisfy \(\mathcal A^2(E)\cong\mathcal A^2(C_4)\), whereas \(\mathcal A^2(M)\) has dimension 15.

This does **not** disprove the existence of a different envelope \(E\) after an appropriate refinement or in a suitable ambient manifold. The paper's envelope construction in §5.6 uses a \((k-1)\)-complex inside a \((2k-1)\)-dimensional ambient manifold; our present \(C_4\subset M\) sits in a 2-manifold, not in such a 3-manifold for \(k=2\). No 3-dimensional ambient manifold, hypersurface \(E\), railway, or corresponding stress map has been constructed in this audit.

Also, Theorem 9.2 is not a degree-two theorem for this \(M\): with \(\dim M=2=d-1\), one has \(d=3\), and its range \(k\le d/2\) includes only \(k=1\), not \(k=2\). The degree-two statements above are direct exact computations using the definitions and the socle reduction of §§3.1–3.9; they do not invoke Theorem 9.2 outside its range.

## 6. Reproduction

Run:
\`\`\`bash
python -m pip install sympy
python scripts/audits/adiprasito_torus_c4_geometric_stress_bridge.py
\`\`\`

The script imports the previously audited exact face-ring and degree-three constructors, checks the Weil pairing matrix, computes the \(C_4\) stress and its extension, rebuilds \(B\) and \(B_K\), checks the five rational kernel vectors, and prints the dimension and image identities.

**Verdict:** the Artinian–geometric stress identification is now explicit and exact. The nine-dimensional result belongs to \(\mathcal B^2(M)\). The full geometric stress spaces and the dual restriction map have also been computed. The construction or obstruction of a distinct degree-two envelope/railway for \(C_4\) remains open.
