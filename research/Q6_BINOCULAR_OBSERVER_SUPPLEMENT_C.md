# Dossier 23 — Supplement C: binocular observer, paired Majorana triplets, and relative geometry

## C.1 Scope and epistemic boundary

This supplement corrects the observer model before any Rindler/boost extension. The observer is first represented by two oriented spatial frames and two eye origins. The six-dimensional Q6 Majorana generator space already splits as two ordered triples,
\[
V_M=V_L\oplus V_R\cong\mathbb R^3\oplus\mathbb R^3,
\quad
(\gamma_1,\gamma_2,\gamma_3)\ ;\
(\gamma_4,\gamma_5,\gamma_6).
\]
The existing observer action is the **diagonal** spatial rotation on these two triples. Calling them left-eye and right-eye degrees of freedom is a proposed geometric interpretation, not a consequence of the Clifford algebra alone.

## C.2 Two frames and the common spatial gauge

Let \(R_L,R_R\in SO(3)\) map the left and right eye-local oriented orthonormal bases into one common spatial frame. Let their origins be \(r_L,r_R\in\mathbb R^3\), and define the baseline
\[
b=r_R-r_L.
\]
A common change of spatial frame \((S,t)\in SE(3)\) acts by
\[
R_A\mapsto SR_A,\qquad r_A\mapsto Sr_A+t,
\qquad A\in\{L,R\}.
\]
The relative orientation
\[
\boxed{Q_{\rm bin}=R_L^{-1}R_R\in SO(3)}
\]
and the baseline expressed in the left-eye frame
\[
\boxed{b_L=R_L^{-1}b}
\]
are invariant under this common change of frame. Thus \(Q_{\rm bin}\) is a relative rotational degree of freedom (three parameters), while \(b_L\) is the relative translational degree of freedom (three parameters). The full relative pose is an element of \(SE(3)\), not just \(SO(3)\).

This is a gauge statement: it removes the arbitrary common world frame. It does not say that the two eyes have independent physical gauge symmetries.

## C.3 Image bearings and triangulation

Let \(n_L,n_R\in S^2\) be unit viewing bearings expressed in the respective eye-local frames. Their world directions are
\[
d_L=R_Ln_L,\qquad d_R=R_Rn_R.
\]
In the left-eye frame, the two viewing rays are
\[
\ell_L(\lambda)=\lambda n_L,\qquad
\ell_R(\mu)=b_L+\mu Q_{\rm bin}n_R.
\]
For nonparallel rays, put \(a=n_L\), \(c=Q_{\rm bin}n_R\), \(p=a\cdot b_L\), \(q=c\cdot b_L\), and \(d=a\cdot c\). The closest-ray parameters are
\[
\lambda=\frac{p-dq}{1-d^2},\qquad
\mu=\frac{dp-q}{1-d^2},
\qquad (1-d^2)>0.
\]
Exact intersection occurs when \(\lambda a=b_L+\mu c\); in measured data the residual between the closest points quantifies inconsistency/noise. The formulas show explicitly where relative orientation, baseline, and binocular disparity enter. They do not by themselves specify a biological inference algorithm.

## C.4 The representation already present on six Majoranas

For Euclidean Clifford generators \(\{\gamma_a,\gamma_b\}=2\delta_{ab}I\), define separate infinitesimal rotations
\[
J_x^L=-\tfrac12\gamma_2\gamma_3,\quad
J_y^L=-\tfrac12\gamma_3\gamma_1,\quad
J_z^L=-\tfrac12\gamma_1\gamma_2,
\]
\[
J_x^R=-\tfrac12\gamma_5\gamma_6,\quad
J_y^R=-\tfrac12\gamma_6\gamma_4,\quad
J_z^R=-\tfrac12\gamma_4\gamma_5.
\]
They satisfy
\[
[J_i^L,J_j^L]=\epsilon_{ijk}J_k^L,\quad
[J_i^R,J_j^R]=\epsilon_{ijk}J_k^R,\quad
[J_i^L,J_j^R]=0.
\]
The already constructed generators are precisely
\[
\boxed{L_i=J_i^L+J_i^R,}
\]
so the known \(SO(3)_{\rm diag}\) is the diagonal subgroup of the larger infinitesimal \(\mathfrak{so}(3)_L\oplus\mathfrak{so}(3)_R\) action on the six-dimensional Majorana vector space.

At the vector level, independent rotations act by
\[
\rho(R_L,R_R)=\begin{pmatrix}R_L&0\\0&R_R\end{pmatrix}\in SO(6).
\]
The relative configuration \(Q_{\rm bin}\) is unchanged by the diagonal subgroup, as required for an observer-independent relative orientation.

## C.5 Spin-lift subtlety: diagonal rotations versus independent eye rotations

The two commuting Lie-algebra actions do **not** imply that the full group \(SO(3)_L\times SO(3)_R\) acts linearly on the Q6 Fock spinors. In the spin representation, a \(2\pi\) rotation in either single triple lifts to \(-I\):
\[
\exp(2\pi J_i^L)=-I,\qquad
\exp(2\pi J_i^R)=-I.
\]
A simultaneous \(2\pi\) rotation in both triples gives
\[
\exp(2\pi(J_i^L+J_i^R))=(-I)(-I)=+I.
\]
Consequently the diagonal action descends to an honest \(SO(3)_{\rm diag}\) representation on the Fock module, matching the previously audited observer action. The independent action is naturally represented by the double cover
\[
\widehat G=
\big(SU(2)_L\times SU(2)_R\big)/
\langle(-1,-1)\rangle
\longrightarrow SO(3)_L\times SO(3)_R,
\]
whose remaining kernel is \(\mathbb Z_2\). Thus a \(2\pi\) rotation of only one eye-triple changes the sign of a spinor. The relative \(SO(3)\) coordinate is therefore not automatically an ordinary, single-valued action on Fock states; its spinorial lift must retain this sign/cover information.

This is not a contradiction: the Majorana **vector** transforms under \(SO(3)_L\times SO(3)_R\), while Fock spinors transform under its appropriate spin cover. The common diagonal subgroup is special because the two central signs cancel.

## C.6 Observer geometry versus spacetime Lorentz geometry

The binocular observer data are
\[
(R_L,R_R,r_L,r_R)\quad\text{modulo common }SE(3),
\]
or equivalently the relative pose \((Q_{\rm bin},b_L)\in SE(3)\), together with image bearings \(n_L,n_R\). This is still spatial Euclidean geometry.

Only after this structure is defined should one introduce a spacetime observer field \(u\), a tetrad \(e^a{}_\mu\), and a Lorentz spin connection \(\omega_\mu{}^{ab}\). The spatial triads of the two eyes may be embedded in the local rest space \(u^\perp\), but their relative orientation and baseline are additional observer configuration data; they are not supplied by a single vierbein automatically.

A local Lorentz transformation acts on the common spacetime tetrad and observer field. If both eye frames are carried by that same local frame change, the relative \(Q_{\rm bin}\) is unchanged. Boosts alter the observer rest space and require a specified transport law for both eye frames (for example, Fermi–Walker transport or a model of eye-frame dynamics). No boost law is assumed here. Rindler coordinates and accelerated observers are deliberately deferred until this binocular spatial layer is fixed.

## C.7 Exact proof obligations and status

| Claim | Status |
|---|---|
| \(Q_{\rm bin}=R_L^{-1}R_R\) and \(b_L=R_L^{-1}(r_R-r_L)\) are invariant under common \(SE(3)\) frame changes | **PROVED** |
| Ray triangulation formulas for nonparallel bearings | **PROVED** |
| The six Majoranas carry commuting \(\mathfrak{so}(3)_L\) and \(\mathfrak{so}(3)_R\) actions on the generator space | **EXACT_CERTIFICATE** |
| The previously constructed generators are their diagonal sums | **EXACT_CERTIFICATE** |
| A \(2\pi\) spin rotation in one triple acts by \(-I\); simultaneous diagonal \(2\pi\) acts by \(+I\) | **EXACT_CERTIFICATE** |
| Independent \(SO(3)_L\times SO(3)_R\) acts honestly on Fock spinors | **FALSE**; only the indicated double cover acts |
| The two triples physically represent left/right eyes | **CONDITIONAL / OPEN** |
| Biological stereopsis is implemented by Q6 | **OPEN** |
| Coupling this relative pose to a spacetime vierbein/boost connection | **OPEN** |

## C.8 Next mathematical step

Construct the six-dimensional relative sector explicitly at the Lie-algebra and Clifford levels, compare the diagonal Casimir with the two separate Casimirs, and determine whether any Fano-incidence intertwiner from the full 14-dimensional module selects the relative generators without arbitrary choices. Only after that should one introduce observer acceleration and Rindler boosts.
