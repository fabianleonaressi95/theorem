# Dossier 23 — Quaternionic D_3, vesica, bosonic quadratures, Majorana and Q6

**Status:** exact finite-dimensional representation audit. This dossier establishes a common finite-group action; it does **not** identify the Clifford and canonical commutation-relation (CCR) algebras, nor does it identify optical spectra with Q6.

## 1. Quaternionic origin of the three-cycle

Let
\[
q_*=\frac{1+\mathbf i+\mathbf j+\mathbf k}{2}\in\mathbb H.
\]
Hamilton multiplication gives
\[
q_*^2=\frac{-1+\mathbf i+\mathbf j+\mathbf k}{2},\qquad
q_*^3=-1,\qquad q_*^6=1.
\]
Conjugation on imaginary quaternions cycles
\[
\mathbf i\mapsto\mathbf j\mapsto\mathbf k\mapsto\mathbf i.
\]
Thus the induced \(SO(3)\) rotation has order three, while its \(SU(2)\) lift has order six. The axis
\(s=(\mathbf i+\mathbf j+\mathbf k)/\sqrt3\) is fixed; its orthogonal plane is invariant and the projections of \(\mathbf i,\mathbf j,\mathbf k\) onto it form the balanced three-phase configuration at 120 degrees. This is the precise quaternionic origin of the trifase plane.

## 2. Two quaternionic triples and the dihedral action

Use the ordered real basis
\[
(\mathbf i_+,\mathbf j_+,\mathbf k_+,
 \mathbf i_-,\mathbf j_-,\mathbf k_-).
\]
Let
\[
P=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},
\quad
S=\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix},
\quad P^{-1}=P^T.
\]
Then
\[
P^3=S^2=I,\qquad SPS=P^{-1}.
\]
On the six-dimensional Majorana vector space define
\[
R_M=\begin{pmatrix}P&0\\0&P^{-1}\end{pmatrix},
\qquad
J_AT=\begin{pmatrix}0&I\\I&0\end{pmatrix}.
\]
Direct multiplication yields
\[
R_M^3=I,\quad J_AT^2=I,\quad J_ATR_MJ_AT=R_M^{-1}.
\]
These are the defining relations of the dihedral group of order six, conventionally denoted D_3 (isomorphic to \(S_3\)). Both matrices are orthogonal. Consequently they induce automorphisms of \(\mathrm{Cl}(6)\), preserving
\(\{\gamma_a,\gamma_b\}=2\delta_{ab}I\).

For
\[
a_j=\frac{\gamma_j+i\gamma_{j+3}}2
\]
the pair exchange gives
\[
J_AT(a_j)=\frac{\gamma_{j+3}+i\gamma_j}{2}
=i\,a_j^\dagger,
\qquad
J_AT n_j J_AT^{-1}=1-n_j.
\]
This is an exact particle-hole transformation on the three fermionic modes.

## 3. The same D_3 representation on bosonic quadratures

Let \(y=(q_1,q_2,q_3,p_1,p_2,p_3)^T\), with canonical symplectic matrix
\[
\Omega_0=\begin{pmatrix}0&I\\-I&0\end{pmatrix},
\qquad [y_\alpha,y_\beta]=i(\Omega_0)_{\alpha\beta}I.
\]
Set
\[
T=\begin{pmatrix}I&0\\0&S\end{pmatrix},
\quad
R_B=\begin{pmatrix}P&0\\0&P\end{pmatrix},
\quad
J_B=\begin{pmatrix}0&S\\S&0\end{pmatrix}.
\]
Then
\[
TR_M=R_BT,\qquad TJ_AT=J_BT,
\]
and
\[
R_B^T\Omega_0R_B=\Omega_0,\qquad
J_B^T\Omega_0J_B=-\Omega_0.
\]
Also \(R_B^3=J_B^2=I\) and \(J_BR_BJ_B=R_B^{-1}\).

Thus the **same abstract D_3 representation** is realized on the six Majorana directions and on three bosonic canonical modes. The cyclic generator is symplectic. The reflection/pair-exchange generator is anti-symplectic. On a bosonic Hilbert space, an anti-symplectic transformation is implemented antiunitarily (complex conjugation reverses \(i\)); it is not an ordinary unitary canonical transformation.

This is the key compatibility result. It does not map Majorana operators to bosonic operators and does not turn fermions into bosons: it identifies their finite-group representation after choosing the stated Darboux coordinates.

## 4. Q6 action

Reduce the signed permutation matrices modulo two. Since signs disappear over \(\mathbb F_2\), \(R_M\) and \(J_AT\) act as coordinate permutations on
\[
Q_6=(\mathbb Z_2)^6.
\]
They preserve Hamming weight and hence the cubical graph structure. The audit enumerates all 64 vertices and checks weight preservation.

This is a concrete six-coordinate Q6 action. It is not yet a proof that this \(D_3\) subgroup is the previously studied Fano/Singer action or that it preserves every additional BBGN structure.

## 5. Relation to Maxwell duality and the optical programme

The quaternionic/D_3 construction supplies an internal symmetry candidate. Maxwell duality is a separate transformation on electromagnetic fields. In vacuum, with a consistent normalization, it rotates \(E\) and \(cB\); in a material, a general dispersive tensor \(\varepsilon_{ij}(\omega)\) (and permeability/magnetoelectric response where present) need not preserve that duality.

The optical chain remains
\[
\text{geometry}\to\varepsilon_{ij}(\omega)\to
\text{propagating/reflected spectrum}\to\text{CIE measurement}.
\]
CIE tristimulus values are integrals of the measured spectral radiance or appropriately illuminant-weighted reflectance against the standard colour-matching functions. RGB complements are not themselves a universal three-axis decomposition of physical frequency. A measured, declared opponent transform and stability tests across illuminants, orientations and polarization are still required.

## 6. Fourth moment of photon momentum

With signature \((-+++)\), a photon has \(p_ap^a=0\). For a nonnegative distribution \(f(x,p)\), define
\[
M^{abcd}(x)=\int p^ap^bp^cp^d f(x,p)\,d\Pi.
\]
It is symmetric and trace-free:
\[
\eta_{ab}M^{abcd}=0.
\]
For an observer with \(u_au^a=-c^2\), the contraction
\[
M^{abcd}u_au_bu_cu_d
=\int (-p_au^a)^4 f\,d\Pi
\]
is the fourth energy moment in that observer's frame. It is an integrated spectral/angular statistic, not the full spectrum. This provides a relativistically covariant observable for comparing radiation anisotropy with material response, without identifying it prematurely with a Q6 coordinate.

## 7. Exact audit and limitations

Run:
\`\`\`bash
python tests/q6_quaternion_d6_boson_majorana.py
\`\`\`
The script uses only the Python standard library and checks:
- \(q_*^3=-1\) and the cyclic quaternion conjugation;
- the D_3 relations on the Majorana six-vector;
- orthogonality and the induced Clifford/CAR preservation;
- \(a_j\mapsto ia_j^\dagger\);
- the intertwiner \(T\) to bosonic quadratures;
- symplecticity of \(R_B\) and anti-symplecticity of \(J_B\);
- Hamming-weight preservation on all 64 Q6 vertices.

**Epistemic status**
- **PROVED / EXACT CERTIFICATE:** the finite-dimensional matrix identities above, including the bosonic anti-symplectic reflection and the Q6 vertex action.
- **PROVED:** the fourth photon momentum moment is symmetric and trace-free under the stated assumptions.
- **OPEN:** identification of this D_3 subgroup with the Fano/Singer action and compatibility with the full BBGN construction.
- **OPEN:** an intertwiner between Maxwell duality and the Majorana particle-hole operation.
- **OPEN:** extraction of stable opponent pairs from measured CIE spectra and dispersive dielectric tensors.
- **NOT CLAIMED:** a boson-fermion algebra isomorphism, a physical RGB–Majorana identification, or a derivation of QCD.

## References and data entry points

- CIE, *Colorimetry*, CIE 15:2018, and official CIE colour-matching-function datasets.
- CIE standard illuminants (including D_35): official CIE datasets.
- Standard quaternionic double cover \(SU(2)\to SO(3)\), and the Clifford/Spin representation theory.
- Canonical commutation relations and the symplectic/metaplectic representation; anti-symplectic maps are implemented antiunitarily.


## Notation reconciliation with the Hodge supplement (PR #2015)

The operator called \(J_{\rm AT}\) here is the **anti-twin involution**
\[
J_{\rm AT}\gamma_i=\gamma_{i+3},\qquad
J_{\rm AT}\gamma_{i+3}=\gamma_i,\qquad J_{\rm AT}^2=+I.
\]
It induces \(a_i\mapsto i a_i^\dagger\) and is orientation-reversing on the six-dimensional real Majorana vector space.

It is not the Lorentzian Hodge complex structure \(J_H\) in PR #2015:
\[
J_H\gamma_i=\gamma_{i+3},\qquad
J_H\gamma_{i+3}=-\gamma_i,\qquad J_H^2=-I.
\]
The latter induces the number-conserving phase \(c_i\mapsto -i c_i\) at duality angle \(\theta=\pi/2\), and has a Spin(6) lift. The former is a Pin-type reflection and particle-hole operation. They share the first half of their action on the basis but differ on the second half and have different squares, so they must remain distinct.
