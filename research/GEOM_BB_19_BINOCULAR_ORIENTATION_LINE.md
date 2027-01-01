# GEOM-BB-19 — Binocular orientation line and the missing S4 completion

## 1. Conclusion

GEOM-BB-18 identified the T306 local proper-rotation representation as
\[
\rho=\varepsilon\otimes U_3,\qquad \varepsilon=\operatorname{sgn}:S_4\to\{\pm1\},
\]
where \(U_3\) is the tetrahedral standard representation. The question is whether binocular geometry canonically supplies \(\varepsilon\).

The answer has two parts:

- **Exact:** for a fixed \(S_4\)-action on four tetrahedral labels, its determinant/orientation character is uniquely \(\varepsilon\).
- **Open:** the ordinary Vesica/Vieth–Müller data has two typed eye centres, not four interchangeable tetrahedral labels. It supplies an eye-exchange \(C_2\), but does not by itself specify the full T306 \(S_4\)-action.

Thus the orientation line is intrinsic to the completed tetrahedral representation, but the completion from binocular data is additional structure.

## 2. Determinant line of the tetrahedral action

Let \(S_4\) permute four abstract vertices. Its permutation module is \(P_4=\mathbb R^4\), with invariant decomposition
\[
P_4=\mathbf1\oplus U_3,\qquad
U_3=\{x\in\mathbb R^4:\sum_i x_i=0\}.
\]
The trivial summand has determinant one, so
\[
\det(U_3(\sigma))=\det(P_4(\sigma))
=\operatorname{sgn}(\sigma).
\]
Consequently the determinant line \(\Lambda^3U_3\) is precisely the sign representation \(\varepsilon\). The T306 twist is therefore
\[
\rho(\sigma)=\varepsilon(\sigma)U_3(\sigma),\qquad
\det\rho(\sigma)=\varepsilon(\sigma)^3\det U_3(\sigma)=1.
\]
It is the orientation twist of the tetrahedral standard module, not an arbitrary sign convention.

## 3. What binocular exchange determines

For an ordered pair of eye centres \(O_L,O_R\), label exchange
\[
\tau_{\rm eye}:(O_L,O_R)\mapsto(O_R,O_L)
\]
generates \(C_2\). If it is identified with a transposition in a four-label set, then \(\varepsilon(\tau_{\rm eye})=-1\). This fixes the restriction of the orientation line to that \(C_2\).

But the eye centres, fixation point, sight lines, and Vieth–Müller intersections are geometrically typed objects. They are not four interchangeable vertices. Treating them as a homogeneous S4-set would add an unproved symmetry. The two-eye geometry alone therefore does not construct the full S4 action or select a canonical identification with a transposition in the T306 affine four-point model.

## 4. Minimal completion datum

To recover the full sign line geometrically, supply:
1. a four-element set of local frame labels;
2. an identification of the T306 stabilizer \(H\cong AGL(2,2)\) with permutations of those labels;
3. a distinguished transposition corresponding to eye exchange;
4. an orientation of \(\Lambda^3U_3\), equivalently an oriented tetrahedral volume element.

Then the determinant line is exactly \(\varepsilon\), and the proper-rotation representation is exactly \(\varepsilon\otimes U_3\). The oriented volume element chooses a trivialization; odd permutations reverse it.

The other two labels might eventually be selected by a justified completion of the binocular frame (for example, two oriented transverse frame states). They must not be silently identified with the Vieth–Müller intersections.

## 5. Relation to the six Majoranas

The two local T306 channels produce \(R_L,R_R\in SO(3)\), acting on the six Majoranas by \(D=\operatorname{diag}(R_L,R_R)\). GEOM-BB-18 has already certified the covariant complex structure
\[
J_Q=\begin{pmatrix}0&-Q^T\\Q&0\end{pmatrix},\qquad
Q'=R_RQR_L^{-1},\qquad
DJ_QD^{-1}=J_{Q'}.
\]
GEOM-BB-19 interprets the twist in \(\rho\) as the determinant line of a completed local tetrahedral frame. It is not a new sign inserted into the Majorana algebra.

The geometric eye exchange can be lifted to the oriented Majorana module only after its action on the completed frame and on the relative complex structure is specified. No claim is made that the anatomical eye swap alone determines the oriented Majorana lift.

## 6. Exact finite audit

The companion audit enumerates all 24 permutations and verifies:
- determinant of the permutation representation equals permutation sign;
- determinant of the standard three-dimensional subspace equals permutation sign;
- the sign-twisted standard representation has determinant +1;
- all six transpositions restrict the sign line to the nontrivial character of their C2;
- the determinant character is multiplicative.

This certifies the representation-theoretic orientation line, not a geometric identification of the other two tetrahedral labels.

## 7. Epistemic status

- **PROVED / EXACT_CERTIFICATE:** \(\det(U_3)=\varepsilon\) for the four-point S4 permutation action.
- **PROVED / EXACT_CERTIFICATE:** \(\rho=\varepsilon\otimes U_3\) has image in SO(3).
- **PROVED / EXACT_CERTIFICATE:** an identified eye-swap transposition restricts \(\varepsilon\) to the nontrivial C2 character.
- **OPEN:** canonical completion of binocular/Vesica data to the four labels of the T306 S4-set.
- **OPEN:** canonical identification of eye exchange with a selected transposition in that completed set.
- **OPEN:** deriving the oriented Majorana channel-exchange lift from completed binocular geometry; CSS code-space and BBGN torsion compatibility.

## References

- T306, Fano point-stabilizer cocycle and local SO(3) frames.
- GEOM-BB-17, Fano / Vesica / Vieth–Müller binocular reduction.
- GEOM-BB-18, Fano local S4 cocycle and Q6 Majorana bundle.
- J.-P. Serre, Linear Representations of Finite Groups, Springer GTM 42.
