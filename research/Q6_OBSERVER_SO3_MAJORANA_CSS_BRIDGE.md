# Q6 observer SO(3), six Majoranas and the CSS lift

**Dossier 23 — Supplement B**  
**Branch:** \`research/q6-observer-so3-majorana-v01\`  
**Parent:** PR #2015, Dossier 23  
**Status:** exact finite-dimensional Lie-algebra and Pauli-intertwiner certificate; not a symmetry of the zero-syndrome CSS code.

## 1. The actual Q6 Majorana frame

Use source tensor order \`(x1,x2,x3,x4,x5,x0)\` and the six Jordan–Wigner generators already audited in PR #2011, supported on \`(x4,x5,x0)\):
\[
\begin{aligned}
\gamma_1&=X_4,&\gamma_2&=Y_4,\\
\gamma_3&=Z_4X_5,&\gamma_4&=Z_4Y_5,\\
\gamma_5&=Z_4Z_5X_0,&\gamma_6&=Z_4Z_5Y_0.
\end{aligned}
\]
They are Hermitian and obey
\[
\{\gamma_a,\gamma_b\}=2\delta_{ab}I.
\]
The complex structure used in Dossier 23 is
\[
J_M\gamma_j=\gamma_{j+3},\qquad
J_M\gamma_{j+3}=-\gamma_j,\qquad j=1,2,3,
\]
and the three annihilation operators are
\[
c_j=\frac{\gamma_j+i\gamma_{j+3}}2.
\]

## 2. Simultaneous vector rotations

Let \(R\in SO(3)\) act on both ordered triples by the same real matrix:
\[
\begin{pmatrix}\gamma_1'\\\gamma_2'\\\gamma_3'\end{pmatrix}
=R\begin{pmatrix}\gamma_1\\\gamma_2\\\gamma_3\end{pmatrix},
\qquad
\begin{pmatrix}\gamma_4'\\\gamma_5'\\\gamma_6'\end{pmatrix}
=R\begin{pmatrix}\gamma_4\\\gamma_5\\\gamma_6\end{pmatrix}.
\]
This preserves the Clifford relations and commutes with \(J_M\). In complex-mode coordinates it is simply
\[
c'=Rc.
\]
Since \(R\) is real orthogonal and \(\det R=1\), this is the real \(SO(3)\) subgroup of the existing \(SU(3)\) action on the three modes. It is not a new independent colour assignment.

With the anti-Hermitian convention that yields the standard cyclic brackets, the spin-lift generators are
\[
\boxed{
\begin{aligned}
L_x&=-\tfrac12(\gamma_2\gamma_3+\gamma_5\gamma_6),\\
L_y&=-\tfrac12(\gamma_3\gamma_1+\gamma_6\gamma_4),\\
L_z&=-\tfrac12(\gamma_1\gamma_2+\gamma_4\gamma_5).
\end{aligned}}
\]
The exact source-matrix audit gives
\[
[L_x,L_y]=L_z,\quad [L_y,L_z]=L_x,\quad [L_z,L_x]=L_y,
\]
with zero residual. Each \(L_i\) is anti-Hermitian, its induced real \(6\times6\) matrix is traceless and commutes with \(J_M\), and
\[
[L_i,c_j]=\sum_k (A_i)_{kj}c_k.
\]
Thus the action is number-conserving. It preserves the total Majorana parity
\[
P_f=i^3\gamma_1\cdots\gamma_6=-Z_4Z_5Z_0.
\]

### The exact \(3\oplus1\) decomposition

Define the quadratic Casimir
\[
C=-(L_x^2+L_y^2+L_z^2).
\]
The audit verifies \(C^2=2C\), so \(C/2\) is the projector onto the spin-one part. In each of the two four-dimensional total-parity eigenspaces, the triplet projector has rank three and its complementary singlet projector has rank one. Therefore
\[
\mathcal H_{P_f=+1}\simeq\mathbf3\oplus\mathbf1,\qquad
\mathcal H_{P_f=-1}\simeq\mathbf3\oplus\mathbf1
\]
as \(SO(3)\)-representations. This recovers, now for the concrete real \(SO(3)\subset SU(3)\), the \(3+1\) chiral-spinor decomposition of the six-Majorana/Spin(6) representation. The generator polynomial \(L_i^3=-L_i\) is also checked exactly; the representation has integer spin and a \(2\pi\) rotation acts trivially.

The vector action on the six-dimensional Majorana space is \(SO(3)\). Its unitary implementation on the finite Fock space is the corresponding lift; the adjoint action on the Majorana generators is the stated vector rotation.

## 3. Exact transport to the 192-edge CSS representation

PR #2011 supplies the source-to-CSS Pauli dictionary for all six \(\gamma_a\). Each \(L_i\) is a sum of two bivectors, and each bivector is the product of two already-transported 192-edge Pauli words. The new audit expands all six terms, including phases and complete physical \(X/Z\) supports.

It then multiplies the Pauli sums in the full 192-qubit symplectic algebra and checks the three \(\mathfrak{so}(3)\) commutators exactly: every residual dictionary is empty. Therefore this is not merely a source-space Lie algebra: it has an exact Pauli-operator lift to the full 192-qubit Hilbert space.

Every generator commutes with the transported total parity. Since the six transported Majorana words preserve the 64-dimensional isometry image, their even products and the \(L_i\) preserve that same image.

## 4. The decisive limitation: not a symmetry of the protected CSS code

The parity-fixed 32-dimensional subspace is the direct sum of sixteen rank-two fibers labelled by \((x_1,x_2,x_3,x_4)\). The \(SO(3)\) action commutes with the spectator observables \(Z_1,Z_2,Z_3\) and with \(P_f\), but it does not commute with the active sector observables \(Z_4,Z_5\).

The exact source audit finds:
- all three \(L_i\) commute with \(P_f\);
- \(L_x,L_y\) do not commute with \(Z_4\), and none of the three commute with \(Z_5\);
- the leakage operator \((I-P_{\rm code})L_iP_{\rm code}\), with \(P_{\rm code}=\frac14(I+Z_4)(I+Z_5)\) on the active coordinates, is nonzero for every generator;
- the generators do not all commute with the CSS logical pair \((X_L,Z_L)\);
- they do not preserve the individual Majorana fiber pair \((X_M,Z_M)\).

Consequently:
1. the full parity-fixed direct sum is invariant;
2. individual rank-two fibers are not invariant;
3. the zero-syndrome \([[192,1,6]]\) CSS code space is not invariant;
4. this is not a transversal, local, or stabilizer-preserving logical gate of the protected CSS code.

The action mixes syndrome and logical coordinates while preserving the larger 64-dimensional isometry image. This distinction is essential: a Pauli representation on the isometry image is not the same thing as a symmetry of the zero-syndrome code space.

## 5. Epistemic status

| Claim | Status |
|---|---|
| Six Q6 Jordan–Wigner Majoranas satisfy \(Cl(6)\) | EXACT_CERTIFICATE (PR #2011) |
| The simultaneous triplet action preserves \(J_M\) | EXACT |
| The \(L_i\) satisfy \(\mathfrak{so}(3)\) | EXACT, zero residual |
| The induced action is the real \(SO(3)\subset SU(3)\) on the three modes | EXACT |
| Each fixed-parity 4D spinor sector decomposes as \(3\oplus1\) | EXACT, Casimir projectors have ranks 3 and 1 |
| Total Majorana parity is preserved | EXACT |
| Each \(L_i\) has an explicit two-term 192-edge Pauli lift | EXACT |
| The lifted brackets hold in the full 192-qubit Pauli algebra | EXACT, zero residual |
| The 64D Q6-to-CSS isometry image is invariant | EXACT |
| The zero-syndrome CSS code space is invariant | FALSE |
| Each rank-two Majorana fiber is invariant | FALSE |
| Geometric locality / transversal implementation | OPEN |
| Connection compatibility for a varying observer field | OPEN |
| Identification with physical spatial rotations in a material | OPEN |

## 6. Reproducibility

\`\`\`bash
python scripts/audit_q6_observer_so3_majorana.py
python -m unittest tests.test_q6_observer_so3_majorana -v
\`\`\`

The dedicated GitHub Actions workflow runs both checks on pushes and pull requests. The current successful run is linked in PR #2017.


## 7. Spherical frame, polar singularity and the 2π holonomy ambiguity

This subsection records the observer-frame qualification needed before identifying the internal SO(3) action with spatial parallel transport.

### 7.1 The orthonormal frame is local, not global

On a round sphere of radius \(R\), the usual spherical orthonormal coframe is
\[
e^1=R\,d\theta,\qquad e^2=R\sin\theta\,d\phi.
\]
The azimuthal leg degenerates at the poles, where \(\sin\theta=0\). This is a frame singularity, not a curvature singularity. There is no globally smooth orthonormal frame on \(S^2\), consistently with the non-triviality of its tangent bundle (equivalently, the hairy-ball obstruction). One must use local frames and their transition rotations on overlaps.

### 7.2 Latitude holonomy and sign conventions

For the latitude \(\theta=\theta_0\), the oriented spherical-cap area is
\[
\mathcal A(\theta_0)=2\pi R^2(1-\cos\theta_0),
\qquad
\frac{\mathcal A}{R^2}=2\pi(1-\cos\theta_0).
\]
Gauss--Bonnet gives the Levi-Civita parallel-transport angle modulo \(2\pi\). In a chosen spherical frame, the connection integral is represented by an angle proportional to \(2\pi\cos\theta_0\), with its sign depending on the orientation of the loop, the ordering of the frame legs, and the convention for the connection one-form.

To make the full-turn comparison unambiguous, choose the paired signed conventions
\[
\Omega_{\rm frame}=2\pi\cos\theta_0,
\qquad
\Omega_{\rm geom}=-2\pi(1-\cos\theta_0).
\]
Then
\[
\Omega_{\rm frame}-\Omega_{\rm geom}=2\pi.
\]
Equivalently, reversing both orientations gives a difference of \(-2\pi\). The often-written positive cap angle \(2\pi(1-\cos\theta_0)\) and the positive frame expression \(2\pi\cos\theta_0\) must **not** be subtracted as if they used the same signed convention: their raw difference is not generally \(2\pi\). The invariant statement is equality of the corresponding holonomies modulo a full turn, after the orientation convention is fixed.

### 7.3 Why the Majorana representation gives the same operator

The generators \(L_i\) used in this dossier are anti-Hermitian. Thus the eigenvalues of \(L_z\) in a fixed-parity four-dimensional sector are
\[
\operatorname{spec}(L_z)=\{-i,0,+i,0\}.
\]
Equivalently, the Hermitian angular-momentum generator \(J_z=-iL_z\) has weights \(\{-1,0,+1,0\}\). This is the integer-spin \(\mathbf3\oplus\mathbf1\) representation certified by the Casimir.

Consequently,
\[
\exp(\pm2\pi L_z)=I
\]
on each fixed-parity sector, and hence on their direct sum. The two frame descriptions whose signed angles differ by one full turn therefore induce the same operator on the six-Majorana representation. A half-integer-spin representation would not have this property: a \(2\pi\) turn acts as \(-I\) there.

### 7.4 Scope of the robustness statement

This establishes robustness under the specific full-turn ambiguity between the local spherical-frame connection integral and the geometric parallel-transport angle. It does not say that the connection one-forms are identical, that the frame is globally regular, or that arbitrary changes of local frame leave a connection matrix unchanged. Under a general local frame rotation, the connection transforms by its gauge-transformation law and the parallel-transport operator is compared with the appropriate endpoint-frame transformations.

It also does not yet identify the internal SO(3) with the full spacetime spin connection, nor establish boost covariance, non-inertial compatibility, or preservation of the protected CSS code. Those remain separate open obligations.

**Epistemic status:** the frame obstruction and Gauss--Bonnet full-turn comparison are standard differential geometry; the identity \(\exp(\pm2\pi L_z)=I\) is an exact consequence of the already audited integer-spin Majorana representation. The identification with a physical observer connection remains **OPEN**.


## 8. Local observer covariance and the induced spatial connection

This is the next geometric step: make the already certified internal SO(3) action local, while keeping separate an observer-adapted spatial connection from a representation of the full Lorentz group.

### 8.1 The Q6 associated connection

Let \(L_i\) be the anti-Hermitian matrices/operators already fixed in Sections 1--3, with
\[
[L_i,L_j]=\epsilon_{ij}{}^kL_k.
\]
For an \(\mathfrak{so}(3)\)-valued one-form
\[
A=A^iL_i,
\]
define on a local Q6 state section \(\Psi\)
\[
\nabla^{Q6}\Psi=(d+A)\Psi.
\]
Its curvature is
\[
F=dA+A\wedge A=F^iL_i,
\qquad
F^i=dA^i+\frac12\epsilon^i{}_{jk}A^j\wedge A^k.
\]
In components,
\[
[\nabla_\mu^{Q6},\nabla_\nu^{Q6}]
=F_{\mu\nu}^iL_i.
\]
This is an exact associated-bundle construction once a genuine SO(3) connection \(A\) has been supplied. It does not by itself identify \(A\) with a gravitational connection.

### 8.2 Local SO(3) gauge covariance

For a local rotation \(g(x)\in SO(3)\), let \(U(x)=\rho(g(x))\) be its already constructed Q6 representation and transform \(\Psi'=U\Psi\). The connection must transform as
\[
A'=UAU^{-1}-(dU)U^{-1}.
\]
Then
\[
\nabla'^{Q6}\Psi'=U\nabla^{Q6}\Psi,
\qquad
F'=UFU^{-1}.
\]
Infinitesimally, for \(U=I+\lambda+O(\lambda^2)\),
\[
\delta A=[\lambda,A]-d\lambda,
\qquad
\delta F=[\lambda,F].
\]
These identities are the local covariance test. They show why simply replacing constant rotation parameters by functions of position while leaving \(A\) unchanged would be incorrect.

For a closed loop based at \(x_0\), the holonomy transforms by conjugation at \(x_0\). Its conjugacy class and traces in the Q6 representation are gauge invariant. A change of local frame is therefore not the same thing as changing the physical parallel-transport holonomy.

### 8.3 From a Lorentz vierbein to an observer's spatial SO(3)

Let the spacetime signature be \((-+++)\), let \(e^a{}_\mu\) be a vierbein, and let \(\omega_\mu{}^{ab}=-\omega_\mu{}^{ba}\) be its Lorentz spin connection. A unit future timelike observer field \(n^a(x)\) satisfies
\[
n^an_a=-1.
\]
It selects the rank-three spatial subbundle orthogonal to itself, with projector
\[
h^a{}_b=\delta^a{}_b+n^an_b.
\]
The Lorentz covariant derivative \(D^\omega\) induces a metric-compatible connection on this spatial subbundle by projection:
\[
D^{(n)}X^a=h^a{}_bD^\omega X^b,
\qquad n_aX^a=0.
\]
In a local tetrad adapted to the observer, \(e_0=n\), this induced connection is represented by the spatial rotation coefficients \(\omega_\mu{}^{ij}\). With the convention
\[
A_\mu^k=\frac12\epsilon^k{}_{ij}\omega_\mu{}^{ij},
\]
the candidate Q6 connection is
\[
\nabla_\mu^{Q6}=\partial_\mu+A_\mu^kL_k.
\]
The sign of this identification must be fixed against the chosen convention for \(D^\omega\), the Lorentz generators, and the orientation of the spatial triad; changing all three consistently leaves the geometry unchanged.

The observer field is essential. It reduces the local Lorentz frame freedom to the subgroup preserving \(n^a\), whose proper orthochronous part is SO(3). On overlaps of observer-adapted frames, the transition functions are local spatial rotations, exactly the gauge transformations covered in §8.2.

### 8.4 What this does not prove: boosts and full Lorentz covariance

The six components of the Lorentz connection split in an adapted frame into rotations \(\omega^{ij}\) and boosts \(\omega^{0i}\). The rotational subgroup is closed under commutators, but the boost generators are not represented by the present construction. In particular,
\[
[J_i,J_j]=\epsilon_{ij}{}^kJ_k,\qquad
[J_i,K_j]=\epsilon_{ij}{}^kK_k,\qquad
[K_i,K_j]=-\epsilon_{ij}{}^kJ_k
\]
(up to the fixed convention for Lorentz generators). Thus the \(L_i\) alone give no representation of \(\mathfrak{so}(3,1)\).

Under a general local Lorentz transformation mixing boosts and rotations, the six \(\omega^{ab}\) mix. The three coefficients \(\omega^{ij}\) cannot simply be treated as a stand-alone Lorentz-covariant connection unless the observer field and its induced spatial bundle are transformed as well. The projected connection \(D^{(n)}\) is the geometrically meaningful observer-dependent object; it is not the same as a demonstrated six-generator Lorentz action on Q6.

**Next exact target:** choose an explicit observer field \(n^a(x)\) and vierbein, compute \(\omega[e]\), form the projected spatial connection, and compare its Q6 curvature and loop holonomy with direct parallel transport. Only after this test should an extension to boosts be attempted.

### 8.5 Epistemic status

| Statement | Status |
|---|---|
| Local SO(3) transformation law for \(A\) | EXACT identity |
| Covariance of \(d+A\) and \(F\) | EXACT identity |
| Q6 representation \(\rho\) of SO(3) from the six Majoranas | EXACT (Sections 1--3) |
| Observer field reduces the Lorentz frame bundle to its spatial stabilizer | STANDARD GEOMETRY |
| Projected connection \(hD^\omega\) on \(n^\perp\) | STANDARD CONSTRUCTION |
| Identification of its coefficients with the Q6 \(A^iL_i\) | CONDITIONAL on conventions and explicit observer/vierbein |
| Full local SO(3,1) representation on these six Majoranas | OPEN; not implied by this dossier |
| Boost covariance, non-inertial and curved-spacetime Q6 transport | OPEN |
| Preservation of the zero-syndrome CSS code | FALSE for the current generators |

### 8.6 References for the vierbein and spin-connection step

- D. Samtleben, *Introduction to Geometry and Gravity* (lecture notes), discussion of the vielbein postulate, Lorentz spin connection and curvature: https://saalburg.aei.mpg.de/wp-content/uploads/sites/25/2017/03/samtleben.pdf
- *Teleparallel Gravity: From Theory to Cosmology*, section 2.2.3, for the simultaneous local Lorentz transformation of tetrad and spin connection: https://doi.org/10.1088/1361-6633/ac9cef
- *Loop Quantum Gravity: Quantum Space and New Coherent States from Twisted Geometries*, section on time gauge and the reduction from local Lorentz symmetry to the compact spatial subgroup: https://amslaurea.unibo.it/id/eprint/20474/1/Loop%20Quantum%20Gravity%EF%BC%9A%20Quantum%20Space%20and%20New%20Coherent%20States%20from%20Twisted%20Geometries.pdf


## 9. Exact round-sphere test in north/south frame patches

The spherical-frame statement can be checked directly from Cartan's first structure equation, without relying only on a verbal comparison of solid angles.

Take the round two-sphere of radius \(R\), away from the poles, with
\[
e^1=R\,d\theta,\qquad e^2=R\sin\theta\,d\phi.
\]
The torsion-free Cartan equations
\[
de^a+\omega^a{}_b\wedge e^b=0
\]
give, with the convention \(\omega^2{}_1=\omega\),
\[
\omega=\cos\theta\,d\phi,\qquad \omega^1{}_2=-\omega^2{}_1.
\]
Its curvature is
\[
d\omega=-\sin\theta\,d\theta\wedge d\phi
=-\frac{1}{R^2}e^1\wedge e^2.
\]
The sign is tied to the displayed index and orientation convention; the Gaussian-curvature magnitude is \(1/R^2\).

For the latitude \(\theta=\theta_0\), \(0\leq\phi\leq2\pi\), the connection integral in this singular spherical frame is
\[
\oint\omega=2\pi\cos\theta_0.
\]
A north-pole-regular gauge is obtained by the local frame rotation with angle \(+\phi\):
\[
\omega_N=(\cos\theta-1)d\phi.
\]
It is regular at \(\theta=0\), since \(\cos\theta-1=O(\theta^2)\), and has the same curvature. Its latitude integral is
\[
\oint\omega_N=-2\pi(1-\cos\theta_0),
\]
the signed cap-area expression in the convention used here. The two potentials differ by
\[
\omega-\omega_N=d\phi,\qquad
\oint(\omega-\omega_N)=2\pi.
\]
A south-pole-regular choice is
\[
\omega_S=(\cos\theta+1)d\phi,
\]
regular at \(\theta=\pi\). On the overlap,
\[
\omega_S-\omega_N=2\,d\phi.
\]
The corresponding north/south frame transition winds twice around SO(2); this is the local-frame manifestation of the Euler number \(\chi(S^2)=2\), and is another way to see why no single smooth orthonormal frame covers the sphere.

Now restrict the Q6 connection to this rotation axis:
\[
A_{\rm frame}=\omega L_z,\qquad A_N=\omega_N L_z.
\]
Along the latitude the two parallel-transport operators are
\[
H_{\rm frame}=\exp(2\pi\cos\theta_0L_z),\qquad
H_N=\exp[-2\pi(1-\cos\theta_0)L_z].
\]
Since both exponents are multiples of the same \(L_z\),
\[
H_{\rm frame}=\exp(2\pi L_z)H_N=H_N.
\]
The last equality is exact for the already audited Q6 representation, because \(\exp(2\pi L_z)=I\). It is not a statement that the two connection one-forms are equal: they differ by a nontrivial local frame gauge term.

**Status of this test:** exact Cartan calculation for the round \(S^2\), plus exact representation-theoretic equality of the two Q6 transport operators. It checks the spherical \(SO(2)\subset SO(3)\) subgroup only; it does not yet test a general four-dimensional vierbein, a varying observer field, or Lorentz boosts.


## 10. Explicit four-dimensional product-vierbein test

Embed the round-sphere calculation into a four-dimensional Lorentzian spacetime:
\[
M=\mathbb R_t\times\mathbb R_r\times S^2_R,\qquad
ds^2=-dt^2+dr^2+R^2d\theta^2+R^2\sin^2\theta\,d\phi^2.
\]
Choose the local orthonormal coframe
\[
e^0=dt,\quad e^1=dr,\quad e^2=R\,d\theta,\quad
e^3=R\sin\theta\,d\phi.
\]
The static observer is \(n=e_0\) (dual vector \(\partial_t\)). It is unit timelike, and the spatial projector selects the span of the three legs \(e_1,e_2,e_3\).

The torsion-free Cartan equations give the only nonzero independent spatial rotation coefficient
\[
\omega^3{}_2=\cos\theta\,d\phi,
\qquad
\omega^2{}_3=-\cos\theta\,d\phi.
\]
There are no boost coefficients \(\omega^{0i}\) in this product tetrad. With
\[
A^k=\frac12\epsilon^k{}_{ij}\omega^{ij},
\]
the induced spatial connection is
\[
A^1=-\cos\theta\,d\phi,\qquad A^2=A^3=0.
\]
The corresponding Q6 connection is therefore
\[
\nabla^{Q6}=d-\cos\theta\,d\phi\,L_1.
\]
For a latitude at \(\theta_0\), its holonomy in this frame is
\[
H_{\rm frame}=\exp(-2\pi\cos\theta_0L_1).
\]
On a north-pole patch, rotate the spatial \((e_2,e_3)\) frame by the compensating azimuthal angle so that
\[
A_N^1=(1-\cos\theta)d\phi.
\]
Then
\[
H_N=\exp(2\pi(1-\cos\theta_0)L_1),\qquad
H_{\rm frame}=\exp(-2\pi L_1)H_N=H_N.
\]
The equality follows from the integer-spin Q6 representation, \(\exp(-2\pi L_1)=I\). The precise signs reverse if the orientation of the loop or the spatial frame is reversed; the full-turn difference and the equality of represented holonomies are unchanged.

This is an explicit four-dimensional vierbein example in which the observer-induced spatial connection is fed into the already existing Q6 representation. It verifies the rotational sector in a static product geometry. It does **not** test a general curved four-manifold, nonzero \(\omega^{0i}\), a non-inertial observer, or a full Lorentz representation. In particular, the absence of boost coefficients here is a property of this special product tetrad, not evidence that boosts can be discarded in general.


## 11. Binocular decomposition: two spatial frames and the diagonal Majorana action

The observer model is refined here by distinguishing the two eye-associated spatial frames from the common spatial frame of the observer. Each eye is associated with a local three-dimensional orientation frame; this is a geometric frame model, not the claim that the retina itself is three-dimensional (the retinal sensor surface is two-dimensional).

### 11.1 Two triples already present in Q6

The six existing Majoranas are ordered as two real triples,
[
V_L=\operatorname{span}_{\mathbb R}(\gamma_1,\gamma_2,\gamma_3),
\qquad
V_R=\operatorname{span}_{\mathbb R}(\gamma_4,\gamma_5,\gamma_6).
]
This gives the candidate binocular decomposition
[
V_M=V_L\oplus V_R\simeq\mathbb R^3\oplus\mathbb R^3.
]
The labels (L,R) are geometric bookkeeping labels for the proposed left/right frame interpretation. Their identification with anatomical eye degrees of freedom is **CONDITIONAL**, not a consequence of the Clifford algebra alone.

The fixed Majorana complex structure is
[
J_M=\begin{pmatrix}0&-I_3\\ I_3&0\end{pmatrix},
\qquad J_M^2=-I_6,
]
in the ordered basis ((\gamma_1,\gamma_2,\gamma_3,\gamma_4,\gamma_5,\gamma_6)). It pairs corresponding axes of the two triples.

### 11.2 Exact obstruction to independent left/right rotations

An infinitesimal independent rotation of the two triples has block form
[
G=\begin{pmatrix}A_L&0\\0&A_R\end{pmatrix},
\qquad A_L,A_R\in\mathfrak{so}(3).
]
Direct block multiplication gives
[
[G,J_M]
=\begin{pmatrix}
0&A_R-A_L\\
A_R-A_L&0
\end{pmatrix}.
]
Therefore
[
[G,J_M]=0\quad\Longleftrightarrow\quad A_L=A_R.
]
At the group level, for (R_L,R_R\in SO(3)),
[
\operatorname{diag}(R_L,R_R)J_M
=J_M\operatorname{diag}(R_L,R_R)
\quad\Longleftrightarrow\quad R_L=R_R.
]
Thus the subgroup of (SO(3)_L\times SO(3)_R) compatible with the **fixed** (J_M) is precisely the diagonal subgroup
[
SO(3)_{\rm diag}=\{(R,R):R\in SO(3)\}.
]
This is exactly the common rotation already represented by the audited generators (L_x,L_y,L_z). It preserves the three complex modes (c_j=(\gamma_j+i\gamma_{j+3})/2) and acts on them by the same real three-vector rotation.

The full product Lie algebra has dimension six, while its (J_M)-compatible diagonal subalgebra has dimension three. The other three infinitesimal directions change the fixed pairing/complex structure. They are not additional number-conserving symmetries of the existing three-mode realization.

### 11.3 Relative orientation is a configuration, not an extra symmetry

If (R_L) and (R_R) describe the two eye-associated frames relative to a common external frame, define
[
Q_{\rm bin}=R_L^{-1}R_R\in SO(3).
]
Under a common change of external frame (R_L\mapsto SR_L), (R_R\mapsto SR_R), this relative matrix is unchanged:
[
(SR_L)^{-1}(SR_R)=R_L^{-1}R_R.
]
The space of relative configurations is correspondingly
[
(SO(3)_L\times SO(3)_R)/SO(3)_{\rm diag}\simeq SO(3),
]
where the diagonal subgroup removes common-frame orientation. This quotient describes a relative configuration space; it does **not** mean that Q6's present fixed-(J_M) representation implements independent left and right rotations.

A physical binocular model would also need eye positions/baseline and two sight directions. For eye positions (r_L,r_R\in\mathbb R^3) and a target (p\in\mathbb R^3),
[
b=r_R-r_L,\qquad
u_L=\frac{p-r_L}{\lVert p-r_L\rVert},\qquad
u_R=\frac{p-r_R}{\lVert p-r_R\rVert}.
]
These data encode vergence and disparity. They are not determined by the six Majoranas or by (Q_{\rm bin}) alone.

### 11.4 Exact audit and epistemic status

The source audit now constructs the three standard generators of each (\mathfrak{so}(3)) factor and evaluates the commutator with the actual (J_M) used by the Q6 Jordan--Wigner construction. It checks that equal left/right generators commute with (J_M), whereas unequal-axis left/right generator pairs do not. This is a finite-dimensional matrix identity and does not rely on an anatomical analogy.

| Claim | Status |
|---|---|
| Q6 Majorana space splits as two ordered real triples | EXACT, by the chosen six-generator basis |
| The fixed complex structure pairs corresponding axes of the triples | EXACT |
| The (J_M)-compatible infinitesimal rotations are exactly diagonal (\mathfrak{so}(3)) | EXACT, block commutator identity |
| The existing (L_i) implement this diagonal action | EXACT, Sections 1--3 |
| Relative frame space modulo common orientation is (SO(3)) | STANDARD GROUP GEOMETRY |
| The relative frame is an independent symmetry of the fixed three-mode structure | FALSE |
| The two triples represent anatomical left/right eye frames | CONDITIONAL; requires a physical identification map |
| Binocular depth/vergence follows from Q6 alone | OPEN; eye baseline, projection and calibration data are still needed |
| A larger model with dynamical (J_M) or additional coupling realizes independent eye rotations | OPEN; not part of the present Q6 representation |

**Conclusion.** The binocular observation does not require inventing another six-dimensional space: Q6 already has two three-dimensional Majorana sectors. The exact algebraic result is subtler: the common observer rotation is the diagonal (SO(3)) already certified, while the relative binocular orientation belongs to a three-dimensional configuration space that the fixed complex structure does not currently promote to an independent symmetry.


## 12. Relative binocular frame as a transported complex structure

Section 11 established that independent rotations of the two triples do not preserve the *fixed* pairing (J_M). This does not force the relative orientation to be discarded. The natural refinement is to transport the pairing itself with the relative frame.

### 12.1 A family of compatible complex structures

For (Q\in SO(3)), define
[
J_Q=
\begin{pmatrix}
0&-Q^T\\
Q&0
\end{pmatrix}.
]
Since (Q^TQ=QQ^T=I_3),
[
J_Q^2=
\begin{pmatrix}
-Q^TQ&0\\
0&-QQ^T
\end{pmatrix}
=-I_6,
\qquad J_Q^T J_Q=I_6.
]
Thus every relative orientation determines an orthogonal complex structure on the same real six-dimensional Majorana space. At (Q=I_3), this is exactly the original (J_M).

Equivalently, with
[
G_Q=\operatorname{diag}(I_3,Q),
]
one has
[
J_Q=G_QJ_MG_Q^{-1}.
]
The relative frame therefore changes which axes in the second triple are paired with the first triple; it does not require adding another six-dimensional vector space.

### 12.2 The associated cross-bivector and fermionic modes

Let (e_{L,i}) and (e_{R,a}) denote the ordered orthonormal basis vectors of the two triples. The fundamental two-form associated with (J_Q) is
[
\Omega_Q(u,v)=\langle J_Qu,v\rangle.
]
In this basis it is the cross-bivector
[
\Omega_Q=\sum_{i,a}Q_{ai}\,e_{L,i}\wedge e_{R,a},
]
up to the conventional overall sign used to identify two-forms and bivectors. No within-left or within-right terms occur.

At the operator level define the rotated right Majoranas
[
\widetilde\gamma_{R,i}=\sum_{a=1}^3Q_{ai}\gamma_{a+3}.
]
Then
[
J_Q\gamma_i=\widetilde\gamma_{R,i},
\qquad
J_Q\widetilde\gamma_{R,i}=-\gamma_i,
]
and the corresponding modes are
[
c_i(Q)=\frac12\left(\gamma_i+i\widetilde\gamma_{R,i}\right).
]
Because (Q) is orthogonal, the (widetilde\gamma_{R,i}) satisfy the same right-triple Clifford relations. Hence the six operators remain a valid Majorana frame and the (c_i(Q)) remain canonical fermionic modes. This is a change of pairing, not a claim that the original fixed modes are invariant under arbitrary independent rotations.

### 12.3 The twisted diagonal stabilizer

For infinitesimal rotations
[
G=\operatorname{diag}(A_L,A_R),
\qquad A_L,A_R\in\mathfrak{so}(3),
]
the condition ([G,J_Q]=0) is
[
A_RQ=QA_L
\quad\Longleftrightarrow\quad
A_R=QA_LQ^{-1}.
]
At group level the stabilizer is
[
\{(R_L,R_R):R_R=QR_LQ^{-1}\}.
]
It is a conjugate (twisted) diagonal copy of SO(3). Thus the relative frame is retained while a common, appropriately transported rotation remains number-conserving with respect to the (Q)-dependent modes.

This distinction is important:
- with (J_M) fixed, the stabilizer is the ordinary diagonal subgroup (R_R=R_L);
- with (J_Q) transported, the stabilizer is the twisted diagonal subgroup (R_R=QR_LQ^{-1});
- neither statement says that the full product (SO(3)_L\times SO(3)_R) commutes with one fixed complex structure.

### 12.4 Exact finite audit

The Python audit now tests a nontrivial exact signed-permutation rotation,
[
Q=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix},
]
a quarter-turn about the third axis. It checks:
1. (J_Q^2=-I_6);
2. orthogonality of (J_Q);
3. (J_Q=G_QJ_MG_Q^{-1});
4. zero commutator for the twisted diagonal generators (A_R=QA_LQ^T);
5. nonzero commutator for the untwisted diagonal and left-only test generators.

This is an exact finite-matrix certificate for this signed-permutation (Q), with entries represented exactly as (0,\pm1) in the audit. The displayed general identities for arbitrary (Q\in SO(3)) follow algebraically from (Q^TQ=I); they are not inferred from that single numerical example.

| Claim | Status |
|---|---|
| (J_Q^2=-I) and (J_Q) is orthogonal for every (Q\in SO(3)) | PROVED, direct block identity |
| (J_Q=G_QJ_MG_Q^{-1}) | PROVED, direct conjugation |
| Cross-bivector (Omega_Q) encodes the rotated pairing | PROVED, definition from (J_Q) |
| The (Q)-dependent modes obey the Majorana/fermionic relations | PROVED, orthogonality of (Q) |
| Stabilizer condition (A_R=QA_LQ^{-1}) | PROVED, commutator identity |
| Exact code audit for the displayed quarter-turn (Q) | EXACT_CERTIFICATE, CI audit |
| Physical interpretation of (Q) as measured ocular vergence/disparity | OPEN; requires eye calibration, baseline and projection model |
| A dynamical field (Q(x)) with its own connection/action | OPEN; not yet constructed |

**Conclusion.** The relative binocular orientation can be encoded without destroying the complex structure: one must transport the complex structure along with the relative frame. The resulting object is a (Q)-dependent cross-bivector pairing the two Majorana triples. This gives a precise algebraic candidate for the binocular bridge, while leaving its optical/physiological interpretation and dynamics as separate tests.
