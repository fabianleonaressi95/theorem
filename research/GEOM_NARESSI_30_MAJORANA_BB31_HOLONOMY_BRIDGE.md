# GEOM-NARESSI-30 — Majorana spin holonomy and the GEOM-BB-31 bridge audit

## 1. Question

GEOM-NARESSI-29 constructed a reflection-twisted flat logical holonomy
\[
U(\gamma)=iZ_M,
\qquad X_MUX_M^{-1}=U^{-1}.
\]
The PR #2013 Majorana fibre already supplies explicit operators
\[
X_M=i\gamma_4\gamma_5,
\qquad Z_M=i\gamma_5\gamma_6
\]
in its fixed coordinate convention. We now ask whether the holonomy
can be written as a parity-preserving Spin element, and whether the
binocular exchange and invariant four-form of GEOM-BB-31 generate
that same transport/reflection.

The result is mixed: the Majorana bilinear gives an exact candidate
for the holonomy, but the current GEOM-BB-31 exchange and four-form do
**not** yet derive the required logical reflection or preserve the
logical fibre.

## 2. Freeze the PR #2013 convention

Use the active occupation order \((x_4,x_5,x_0)\) and the Jordan–Wigner
Majoranas
\[
\gamma_1=X\otimes I\otimes I,\quad
\gamma_2=Y\otimes I\otimes I,
\]
\[
\gamma_3=Z\otimes X\otimes I,\quad
\gamma_4=Z\otimes Y\otimes I,
\]
\[
\gamma_5=Z\otimes Z\otimes X,\quad
\gamma_6=Z\otimes Z\otimes Y.
\]
They satisfy \(\{\gamma_i,\gamma_j\}=2\delta_{ij}I\). In this
convention
\[
P_f=i^3\gamma_1\cdots\gamma_6=-Z\otimes Z\otimes Z.
\]
The logical subspace is
\[
\mathcal H_{\rm log}
=\{P_f=+1,\ x_4=0\}
=\operatorname{span}\{|010\rangle,|001\rangle\}.
\]
PR #2013 fixes
\[
X_M=i\gamma_4\gamma_5,
\qquad Z_M=i\gamma_5\gamma_6.
\]
In the ordered basis \((|010\rangle,|001\rangle)\), these matrices
are respectively \(-\sigma_x\) and \(\operatorname{diag}(-1,1)\).
The minus sign in the first matrix is a basis convention and does not
change its conjugation action.

## 3. Exact Majorana realization of the GEOM-NARESSI-29 holonomy

Define
\[
\boxed{U_\gamma=\gamma_3\gamma_4.}
\]
Because the generators are distinct,
\[
U_\gamma^2=-I.
\]
It is even in the Clifford algebra, so it commutes with total fermion
parity. It also commutes with the occupation projector for \(x_4=0\);
hence it preserves the selected logical fibre.

On that fibre, exact matrix restriction gives
\[
\boxed{
U_\gamma|_{\mathcal H_{\rm log}}
=iZ_M
=\begin{pmatrix}-i&0\\0&i\end{pmatrix}.
}
\]
Thus the geometrical-cylinder holonomy from GEOM-NARESSI-29 has an
exact Majorana Spin candidate. In the Euclidean Spin convention,
\[
U_\gamma
=\exp\!\left(\frac{\pi}{2}\gamma_3\gamma_4\right),
\]
the lift of a half-turn in the Majorana 3–4 plane. This is a genuine
Spin element, not merely a scalar Wilson sign.

The matrix identity is exact on the logical fibre, but there is a
geometric distinction to retain: the base reflection in GEOM-NARESSI-29
was defined by swapping the spectator coordinates \((x_1,x_2)\) of
the punctured cube. The PR #2013 operator \(X_M\) acts on the active
logical occupations. We have not constructed the bundle map over that
spectator reflection whose fibre action is \(X_M\). Thus the operator
relation below is an exact candidate equivariance law, while its
identification with the geometric base reflection remains **OPEN**.

The PR #2013 logical reflection also gives the dihedral relation:
\[
X_MU_\gamma X_M^{-1}
=-U_\gamma
=U_\gamma^{-1}.
\]
Its induced vector action on the six Majorana generators is
\[
R_X=\operatorname{diag}(1,1,1,-1,-1,1),
\]
which reverses the oriented 3–4 bivector:
\[
R_XJ_{34}R_X^{-1}=-J_{34}.
\]
Consequently the algebraic Majorana representation of the
GEOM-NARESSI-29 reflection-twisted holonomy is exact and parity
preserving.

## 4. The GEOM-BB-31 exchange is not this reflection

GEOM-BB-31 uses the channel exchange
\[
E=\begin{pmatrix}0&M\\-M&0\end{pmatrix},
\quad
M=\frac19
\begin{pmatrix}
-1&-4&8\\-4&-7&-4\\8&-4&-1
\end{pmatrix}.
\]
It satisfies \(E^2=-I_6\). By contrast, the vector action induced by
the logical reflection has \(R_X^2=I_6\). More decisively, exact
conjugation gives
\[
EJ_{34}E^{-1}\ne J_{34},
\qquad
EJ_{34}E^{-1}\ne-J_{34}.
\]
The two differences each have exact rank four. The transformed
bivector is a mixed-channel bivector, not the original logical
3–4 plane.

Therefore the GEOM-BB-31 channel exchange cannot simply be identified
with the reflection \(X_M\) in the dihedral relation. A further
intertwiner, reduction, or composed symmetry must be constructed; it
cannot be silently assumed.

## 5. The invariant four-form does not yet act within the logical fibre

GEOM-BB-31 supplies the invariant real four-form
\[
\Xi_{\rm bino}
=\frac19e_{0123}+\frac49e_{0124}
-\frac89e_{0125}-e_{0345}.
\]
There are two distinct operators to keep separate:

- \(K(\Xi)=\varepsilon(\Xi)+\varepsilon(\Xi)^*\) on the
  64-dimensional regular exterior module;
- Clifford multiplication \(c(\Xi)\) on the 8-dimensional
  irreducible spinor/Fock module.

They are not the same representation. To test the latter, use the
standard Clifford map sending an ordered basis four-form to the
corresponding antisymmetrized product of four Majoranas. Exact
compression gives
\[
P_{\rm log}c(\Xi_{\rm bino})P_{\rm log}
=
\begin{pmatrix}
1/9&-8/9+4i/9\\
-8/9-4i/9&-1/9
\end{pmatrix}.
\]
This compressed matrix is Hermitian, squares to \(I_2\), and has
determinant \(-1\): algebraically it is a Pauli direction.

But compression is not enough. The leakage operator
\[
(I-P_{\rm log})c(\Xi_{\rm bino})P_{\rm log}
\]
has exact rank two and is nonzero. The four-form Clifford action
preserves total parity but mixes the \(x_4=0\) logical doublet with
the other \(P_f=+1\) fibre. Therefore it is not yet a logical
endomorphism, a holonomy, or a protected gate. Projecting it by hand
would be an additional operation requiring its own physical
justification.

## 6. Exact audit and epistemic status

The companion script uses exact SymPy matrices and verifies:

1. all 36 Majorana anticommutator identities;
2. the PR #2013 parity and logical projectors;
3. \(U_\gamma=\gamma_3\gamma_4\), \(U_\gamma^2=-I\), parity
   preservation, and preservation of the \(x_4=0\) fibre;
4. the exact restriction \(U_\gamma=iZ_M\);
5. the reflection identity \(X_MU_\gamma X_M^{-1}=U_\gamma^{-1}\);
6. the induced vector reflection and its action on \(J_{34}\);
7. the failure of the GEOM-BB-31 exchange \(E\) to preserve or reverse
   \(J_{34}\);
8. the exact rank-two leakage of \(c(\Xi_{\rm bino})\) from the
   logical fibre.

**EXACT_CERTIFICATE:**
- The Majorana bilinear \(\gamma_3\gamma_4\) restricts to
  \(iZ_M\) on the PR #2013 logical doublet.
- It preserves total parity and the selected logical fibre.
- The PR #2013 logical reflection conjugates it to its inverse.
- The current GEOM-BB-31 exchange is not that logical reflection.
- Clifford multiplication by the GEOM-BB-31 four-form has rank-two
  leakage out of the selected logical fibre.

**CONDITIONAL:** if the puncture-loop parallel transport is generated
by a connection whose integrated generator is
\(\frac{\pi}{2}\gamma_3\gamma_4\), its holonomy is the desired
\(iZ_M\) on the logical fibre.

**OPEN:**
- derive the local edge-by-edge Q6 connection from the BB-31 baseline
  and compensator, with integrated transport \(\gamma_3\gamma_4\);
- derive the logical reflection from binocular geometry rather than
  inserting the PR #2013 operator by hand;
- find an equivariant reduction/intertwiner relating the BB-31
  exchange to the logical reflection;
- establish a physical defect Hamiltonian, spectral gap, parity
  protection, localized zero modes, and a braid protocol.

No physical Majorana braid, protected DQI gate, or automatic
BBGN-to-holonomy derivation is claimed.

## Reproduction

Run:
- `python scripts/audit_geom_naressi_30_majorana_bb31_holonomy_bridge.py`
- `python -m unittest tests.test_geom_naressi_30_majorana_bb31_holonomy_bridge -v`

The CI workflow installs SymPy and executes both commands.
