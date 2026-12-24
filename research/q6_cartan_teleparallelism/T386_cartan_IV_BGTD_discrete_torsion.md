# T386 — Cartan type-IV geometry, CR boundary, and discrete torsion (BGTD central framework)

**Status:** RESEARCH SPECIFICATION. Smooth identities below are standard structural formulas; the proposed transfer to Q6 is a program, not a proved equivalence.

## 0. Central reference: Braune–Gillespie–Tong–Desbrun (2025)

Theo Braune, Mark Gillespie, Yiying Tong, Mathieu Desbrun, *Discrete Torsion of Connection Forms on Simplicial Meshes*, ACM Transactions on Graphics 44(4), Article 67 (2025), DOI [10.1145/3731197](https://doi.org/10.1145/3731197).

This paper is the methodological center of the discrete-torsion part of the Q6 programme. Its key move is not to identify torsion naively with a coboundary: it fixes a discrete Levi-Civita reference connection and defines discrete torsion as the dual 1-form measuring the deviation of a discrete metric connection from that reference. In the surface notation of the paper,
\[
\omega=J\alpha,\qquad \omega^{LC}=J\alpha^{LC},\qquad
\tau:=\alpha-\alpha^{LC}.
\]
The continuous counterpart is
\[
\widetilde\nabla=\nabla^{LC}+J\alpha,\qquad
\Theta^{\widetilde\nabla}=-\alpha^\sharp\,dA,\qquad
\Omega^{\widetilde\nabla}=J(d\alpha-K\,dA).
\]
Thus, on an oriented Riemannian surface, the change in curvature and the torsion are linked by the curl of the connection offset. The paper also gives a new reference discrete Levi-Civita connection by distributing vertex curvature over dual faces, rather than concentrating all curvature at hinges.

**Q6 translation to be tested:** choose a metric and a discrete reference connection \(\omega^{LC}_{Q6}\) on the relevant primal/dual complex; represent a candidate connection by \(\omega=\omega^{LC}_{Q6}+a\); define the BGTD-style torsion datum as the dual 1-cochain \(a\), with its Hodge/curl/divergence/harmonic decomposition. Separately compute the Cartan torsion 2-cochain \(D^\omega e\). These are related by a metric/Hodge identification in the smooth surface theory, but are not literally the same type of cochain in arbitrary dimension or on Q6. Never silently identify them.

## 1. Cartan type-IV domain and future tube

For \(n\geq 3\), the Lie ball in its Harish-Chandra realization is
\[
D^{IV}_n=\left\{z\in\mathbb C^n:
1-2\,z\bar z^{\,T}+|zz^T|^2>0,\quad |zz^T|<1\right\}.
\]
Its symmetric-space realization is
\[
D^{IV}_n\simeq SO_0(2,n)/(SO(2)\times SO(n)),
\qquad \dim_{\mathbb C}D^{IV}_n=n,\quad
\dim_{\mathbb R}D^{IV}_n=2n.
\]
The future tube is the tube over the Lorentz cone
\[
T^+=\{x+iy\in\mathbb C^{n}:
y_0>\sqrt{y_1^2+\cdots+y_{n-1}^2}\}.
\]
The Lie ball and this tube are biholomorphic (with the indexing convention above). A generalized Cayley map can be written, after choosing the distinguished last coordinate, as
\[
w_k=\frac{-2i z_k}{\sum_{j=1}^{n-1}z_j^2+(z_n-i)^2}
\quad(1\leq k<n),\qquad
w_n=\frac{2(z_n-i)}{\sum_{j=1}^{n-1}z_j^2+(z_n-i)^2}-i.
\]
This maps \(D^{IV}_n\) to \(T^+\) with the convention in which the tube has \(n\) complex coordinates and Lorentz cone signature \((1,n-1)\). Check indexing before specializing to a different notation for \(D^{IV}\).

## 2. The Lie algebra and Cartan decomposition

Fix
\[
H=\operatorname{diag}(-I_2,I_n).
\]
Then
\[
\mathfrak{so}(2,n)=\{X\in M_{n+2}(\mathbb R):X^TH+HX=0\}.
\]
Every such matrix has the block form
\[
X=\begin{pmatrix}A&B\\B^T&D\end{pmatrix},
\quad A\in\mathfrak{so}(2),\quad D\in\mathfrak{so}(n),\quad
B\in\mathbb R^{2\times n}.
\]
The Cartan involution is
\[
\vartheta(X)=-X^T=HXH.
\]
Consequently
\[
\mathfrak k=\left\{\begin{pmatrix}A&0\\0&D\end{pmatrix}\right\}
\simeq\mathfrak{so}(2)\oplus\mathfrak{so}(n),\qquad
\mathfrak p=\left\{\begin{pmatrix}0&B\\B^T&0\end{pmatrix}\right\}.
\]
For \(X\in\mathfrak g\),
\[
\operatorname{pr}_{\mathfrak k}X=\tfrac12(X+\vartheta X),\qquad
\operatorname{pr}_{\mathfrak p}X=\tfrac12(X-\vartheta X).
\]
In particular \(\dim_{\mathbb R}\mathfrak p=2n\). The symmetric-pair relations are
\[
[\mathfrak k,\mathfrak k]\subseteq\mathfrak k,\quad
[\mathfrak k,\mathfrak p]\subseteq\mathfrak p,\quad
[\mathfrak p,\mathfrak p]\subseteq\mathfrak k.
\]
For \(K=(A,D)\in\mathfrak k\) and \(P(B)\in\mathfrak p\),
\[
[K,P(B)]=P(AB-BD).
\]
For \(P(B),P(C)\in\mathfrak p\),
\[
[P(B),P(C)]=
\begin{pmatrix}
BC^T-CB^T&0\\0&B^TC-C^TB
\end{pmatrix}.
\]
The \(\mathfrak{so}(2)\) factor acts on the first row-index of \(B\) by the standard complex structure \(J_2=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\).

## 3. Cartan connection, solder form, torsion and curvature

A Cartan geometry of type \((G,K)\), with \(G=SO_0(2,n)\) and \(K=SO(2)\times SO(n)\), consists of a principal \(K\)-bundle \(\pi:P\to M\) and a Cartan connection
\[
\mathcal A\in\Omega^1(P,\mathfrak g)
\]
which is a pointwise linear isomorphism \(T_uP\to\mathfrak g\), is \(K\)-equivariant, and reproduces fundamental vertical fields. In a local gauge write
\[
\mathcal A=
\begin{pmatrix}
\alpha&\theta\\
\theta^T&\gamma
\end{pmatrix},
\quad
\alpha\in\Omega^1(\mathfrak{so}(2)),\
\gamma\in\Omega^1(\mathfrak{so}(n)),\
\theta\in\Omega^1(\mathbb R^{2\times n}).
\]
The curvature is
\[
\mathcal F=d\mathcal A+\mathcal A\wedge\mathcal A
=\begin{pmatrix}
F_\alpha+\theta\wedge\theta^T&T\\
T^T&F_\gamma+\theta^T\wedge\theta
\end{pmatrix},
\]
where
\[
F_\alpha=d\alpha+\alpha\wedge\alpha,\qquad
F_\gamma=d\gamma+\gamma\wedge\gamma,\qquad
T=d\theta+\alpha\wedge\theta+\theta\wedge\gamma.
\]
Thus \(T\) is the \(\mathfrak p\)-component (torsion) and the diagonal blocks are the \(\mathfrak k\)-component (curvature). The displayed block formula uses matrix-valued wedge products and the indicated block sizes.

For an ordinary linear connection in a local coframe \(\{\theta^i\}\), with connection 1-forms \(\omega^i{}_j\),
\[
\Theta^i=d\theta^i+\omega^i{}_j\wedge\theta^j
=\frac12T^i{}_{jk}\,\theta^j\wedge\theta^k.
\]
There is one equality sign between the structure equation and its component expansion; no duplicated equals sign. The torsion operator is
\[
\operatorname{Tor}^{\nabla}(X,Y)
=\nabla_XY-\nabla_YX-[X,Y],
\]
and \(\Theta(X,Y)=\operatorname{Tor}^{\nabla}(X,Y)\) in coframe components.

For the canonical torsion-free symmetric-space connection, \(T=0\). A different affine connection may have \(T\ne0\); this is additional geometric data, not a consequence of type IV alone. The Cartan Bianchi identities are
\[
D^{\mathcal A}\mathcal F=0,
\]
whose \(\mathfrak p\)- and \(\mathfrak k\)-components give the torsion/curvature identities (with the chosen reductive splitting).

## 4. CR and pseudohermitian boundary data

On a smooth real hypersurface \(M=\partial D\) where the induced CR structure is Levi-nondegenerate, let \(H=\ker\eta\subset TM\) be the contact distribution, \(J:H\to H\) its CR complex structure, and \(\eta\) a contact form. The Reeb field \(\xi\) is defined by
\[
\eta(\xi)=1,\qquad \iota_\xi d\eta=0.
\]
The Levi form is, up to convention,
\[
L_\eta(Z,\bar W)=-i\,d\eta(Z,\bar W),\qquad Z,W\in T^{1,0}M.
\]
A pseudohermitian coframe \((\eta,\theta^\alpha,\theta^{\bar\alpha})\) and Tanaka–Webster connection satisfy
\[
d\eta=i\,h_{\alpha\bar\beta}\,
\theta^\alpha\wedge\theta^{\bar\beta}
\]
(up to the sign convention for \(J\) and \(d\eta\)), and
\[
d\theta^\alpha
=\theta^\beta\wedge\omega_\beta{}^\alpha
+\eta\wedge A^\alpha{}_{\bar\beta}\theta^{\bar\beta}.
\]
The coefficients \(A_{\alpha\beta}=A_{\beta\alpha}\) encode the pseudohermitian/Tanaka–Webster torsion; this is not the same object as the full affine Cartan torsion \(T^i{}_{jk}\). The precise signs depend on the coframe and Levi-form conventions and must be fixed consistently.

**Boundary caution:** do not call the Shilov boundary automatically a contact hypersurface. The Shilov boundary of a type-IV domain is a distinguished boundary orbit and is generally not the same as the smooth real hypersurface boundary on which a CR contact form and Tanaka–Webster connection are defined. First specify the smooth CR hypersurface, prove Levi nondegeneracy (and strict pseudoconvexity if that is required), and only then introduce \(\eta,\xi\), and the Tanaka–Webster connection.

## 5. Torsion displacement: smooth and discrete

For two affine connections on the same bundle, their difference is a tensorial 1-form \(K\in\Omega^1(\operatorname{End}TM)\):
\[
\widetilde\nabla=\nabla+K,\qquad
\widetilde T(X,Y)=T(X,Y)+K_XY-K_YX.
\]
Relative to a torsion-free reference connection, the torsion displacement is therefore the alternation
\[
\Delta T(X,Y)=K_XY-K_YX.
\]
In Cartan coframe notation this is the change in \(D^\omega\theta\), not simply \(dK\).

For BGTD's oriented surface setting, the metric connection is encoded by \(\omega=J\alpha\), and the discrete torsion variable is the dual 1-form
\[
\tau=\alpha-\alpha^{LC}.
\]
Its Hodge decomposition separates exact, coexact and harmonic components. In that two-dimensional setting the Hodge/area-form identification turns the torsion vector-valued 2-form into a 1-form, making the above definition natural and computationally linear.

For Q6 and higher-dimensional cell complexes, retain two named objects:
- **BGTD deviation datum** \(\tau_{BGTD}=\omega-\omega^{LC}\) (a dual bundle-valued 1-cochain, after choosing the discrete transport representation);
- **Cartan torsion cochain** \(T_h=D^{\omega_h}e_h\) (a primal/bundle-valued 2-cochain).

Specify the primal/dual complex, local frames, transport convention, Hodge star and coefficient bundle before defining the comparison map. The map \(\mathcal H_h(\tau_{BGTD})\to T_h\) is a target to derive, not an identity to assume.

## 6. Q6 research protocol

1. Fix the cell complex: Q6 is the 2-skeleton of the 6-cube; its 160 three-cells belong to the full cube, not to Q6 itself.
2. Choose a discrete metric and a reference discrete Levi-Civita connection on the selected primal/dual complex.
3. Store connection transports and coframe data with explicit orientations and gauge transformations.
4. Compute BGTD deviation \(\tau_{BGTD}\), its Hodge decomposition, and the induced connection curvature/holonomy.
5. Independently compute Cartan torsion \(T_h=D^{\omega_h}e_h\); test the discrete Bianchi identities only on a complex with the required 3-cells.
6. Compare the two torsion encodings through an explicitly defined Hodge/duality map; test convergence under mesh refinement before claiming a continuum limit.
7. Keep the \(D^{IV}\) symmetric-space connection, any teleparallel/Weitzenböck connection, and the boundary Tanaka–Webster connection as separate connections with separate bundles and domains.

### Epistemic status

- **PROVED (standard differential geometry):** Cartan structure equations, symmetric-pair decomposition, block curvature formula, torsion operator, Bianchi identity.
- **PUBLISHED (BGTD 2025):** discrete surface connection framework and \(\tau=\alpha-\alpha^{LC}\), with prescribed torsion/curvature controls.
- **EXACT_COMBINATORIAL (to certify in repository):** Q6 incidence/coboundary identities once matrices and orientations are fixed.
- **OPEN:** a canonical BGTD reference connection on Q6; a natural map from BGTD deviation cochains to Cartan torsion 2-cochains in dimension six; a CR/Tanaka–Webster realization tied to the relevant type-IV boundary; convergence and any physical/Jessen–Jitterbug interpretation.

## References

- Braune, T., Gillespie, M., Tong, Y., Desbrun, M. (2025), *Discrete Torsion of Connection Forms on Simplicial Meshes*, ACM Trans. Graph. 44(4), Article 67, DOI: 10.1145/3731197.
- Braune, T., Tong, Y., Gay-Balmaz, F., Desbrun, M. (2024), *A Discrete Exterior Calculus of Bundle-valued Forms*, arXiv:2406.05383.
- Khudayberganov, G. & Abdullayev, J. Sh., *The Boundary Morera Theorem for Domain \(\tau^+(n-1)\)*, for an explicit generalized Cayley realization of the Lie ball and future tube.
