# GEOM-NARESSI-06P — Central phase extension of the Spin^c reflection–holonomy pair

**Parent:** PR #2028, GEOM-NARESSI-06.  
**Cross-references:** 06E, 06N, 06O; PR #2030 GEOM-NARESSI-29/30.  
**Question:** does the order-two Spin^c lift of the Q6 defect character obey the same *linear* reflection relation as the order-four Spin lift?

## 1. Freeze one logical convention

Use the PR #2013 ordered logical basis \((|010\rangle,|001\rangle)\):
\[
X_M=-\sigma_x=
\begin{pmatrix}0&-1\\-1&0\end{pmatrix},
\qquad
Z_M=\operatorname{diag}(-1,1).
\]
The Spin loop element \(g=\gamma_3\gamma_4\) restricts to
\[
U=iZ_M=\operatorname{diag}(-i,i),\qquad U^2=-I.
\]
The order-two Spin^c class \(\widehat g=[g,i]\) acts as
\[
V=iU=-Z_M=\operatorname{diag}(1,-1),\qquad V^2=I.
\]
The logical reflection lift is \(X=X_M\), with \(X^2=I\).

## 2. Exact linear relations

Direct multiplication gives
\[
XUX^{-1}=U^{-1}=-U,
\]
so the Spin lift gives the strict infinite-dihedral representation.

For the phase-adjusted Spin^c action,
\[
XVX^{-1}=-V,\qquad V^{-1}=V.
\]
Thus the same reflection does not give the strict relation \(XVX^{-1}=V^{-1}\). The discrepancy is exactly the central scalar
\[
z=-I_2:
\qquad
\boxed{XVX^{-1}=zV^{-1}.}
\]
It is not a numerical error or an inconsistency between 06E and 06N. It is the central phase retained when the order-four Spin lift is changed to the order-two Spin^c representative.

## 3. The lifted symmetry group

Introduce the central extension
\[
\widetilde D_\infty^{\,c}
=\langle \widetilde\gamma,r,z\mid
z^2=1,\ [z,\widetilde\gamma]=[z,r]=1,\ r^2=1,\
r\widetilde\gamma r^{-1}=z\widetilde\gamma^{-1}
\rangle.
\]
There is a central quotient map to the ordinary infinite-dihedral group:
\[
\widetilde D_\infty^{\,c}\longrightarrow D_\infty,
\qquad z\longmapsto1.
\]
The exact logical representation is
\[
\widetilde\gamma\longmapsto V,\qquad
r\longmapsto X,\qquad
z\longmapsto-I_2.
\]
It obeys every displayed relation. Since \(V^2=I\), this particular two-dimensional representation factors through a finite image; that does not impose \(\widetilde\gamma^2=1\) in the abstract extension.

The projectivized matrices \([X]\) and \([V]\) commute in \(PU(2)\), so the ordinary dihedral relation is recovered projectively. The linear lift remembers the central sign.

## 4. Spin versus Spin^c in the same frame

The Spin representatives satisfy
\[
g^2=-1,\qquad x^2=-1,\qquad xgx^{-1}=g^{-1},
\]
where \(x=\gamma_4\gamma_5\) is the Spin lift of the logical reflection's induced Majorana-frame rotation. Their Spin^c representatives
\[
\widehat g=[g,i],\qquad \widehat x=[x,i]
\]
both have order two, because \([-1,-1]=[1,1]\) in Spin^c. On the logical doublet they act as \(V\) and \(X\), respectively. Their conjugation relation is
\[
\widehat x\,\widehat g\,\widehat x^{-1}
=z\,\widehat g^{-1},
\qquad z=[-1,1]=[1,-1].
\]
The central element \(z\) acts as \(-I\) on spinors and has trivial Spin^c determinant character:
\[
\det_{\mathrm{Spin}^c}(z)=1.
\]
Thus the Wilson determinant sign and the extra spinorial central sign are distinct pieces of data.

This is why the Spin and Spin^c models must not be interchanged just because they induce the same projective Pauli axis.

## 5. Exact finite-dimensional certificate

The companion audit uses Gaussian-integer pairs and verifies:
- \(X^2=V^2=I\), \(U^2=-I\);
- \(XUX^{-1}=U^{-1}\);
- \(XVX^{-1}=-V=zV^{-1}\);
- \(z=-I\), \(z^2=I\), and \(z\) commutes with both \(X,V\);
- \((XV)^2=z\);
- \(U=iV\), so \(U\) and \(V\) have the same projective class but different linear squares;
- the determinant character of the Spin^c central element \(z=[-1,1]\) is \(+1\).

The audit is exact over Gaussian integers; it uses no floating-point tolerance.

## 6. Epistemic register

- **EXACT_CERTIFICATE:** strict \(D_\infty\) representation for the order-four Spin lift \(U\); central-extension representation for the order-two Spin^c lift \(V\); exact central phase \(z=-I\).
- **PROVED (group algebra):** the Spin^c reflection–loop pair is equivariant for the central extension \(\widetilde D_\infty^{\,c}\), and projectively equivariant for \(D_\infty\).
- **OPEN:** derive the reflection Spin^c lift from the physical cube/quadric geometry; determine whether the physical transport carries this central 2-cocycle; construct a geometric connection whose loop transport is the selected Spin or Spin^c representative; relate the central extension to the Fano/Q6 defect orbit and BB-31 exchange.

## 7. Consequence for GEOM-NARESSI-06O

06O proves the base-space identity \(F\circ\sigma=\rho\circ F\). Its abstract product-bundle extension using the Spin lift is a strict \(D_\infty\) model. If the order-two Spin^c defect lift from 06E is substituted, the correct linear symmetry is instead \(\widetilde D_\infty^{\,c}\), with central phase \(z=-I\). The base homeomorphism remains unchanged; only the lift of the symmetry group to the spinor fibre changes.

Do not erase \(z\) by passing to projective matrices when the question concerns fermionic phases, parity sectors, or interference.
