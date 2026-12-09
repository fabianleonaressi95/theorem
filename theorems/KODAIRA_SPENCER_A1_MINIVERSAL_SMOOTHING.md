# Kodaira–Spencer theorem for the \(A_1\) smoothing family

**Status:** exact local analytic-algebraic result. This theorem concerns the local deformation of an \(A_1\) surface singularity. It does not assert compactness, a global Kähler class, projectivity, or a Bergman–AHK identification.

## 1. Family and discriminant

Let
\[
F_{a,b}(x,y,z)=x^2+yz-ax-b
\]
and let \(X_{a,b}\subset\mathbb C^3\) be the hypersurface \(F_{a,b}=0\). The critical-point equations are
\[
2x-a=0,\qquad z=0,\qquad y=0.
\]
Their unique solution is \(p_a=(a/2,0,0)\). Substitution gives
\[
F_{a,b}(p_a)=-\frac{a^2}{4}-b.
\]
Consequently the fiber is singular exactly on
\[
\Delta(a,b)=a^2+4b=0.
\]
For \(\Delta\ne0\), the fiber is smooth.

## 2. Analytic normal form

Set \(X=x-a/2\) and \(\mu=b+a^2/4=\Delta/4\). Then
\[
F_{a,b}=X^2+yz-\mu.
\]
Thus the family is analytically equivalent, by a parameter-dependent translation in the ambient coordinate, to the one-parameter smoothing
\[
X^2+yz=\mu.
\]
The parameter \(a\) is a redundant coordinate direction in this presentation; the effective smoothing parameter is \(\mu\).

## 3. Infinitesimal deformation space

At the central fiber \(X_0=\{x^2+yz=0\}\), the Jacobian ideal is
\[
J(F_{0,0})=(2x,z,y)=(x,y,z).
\]
The Tjurina algebra is
\[
T^1_{X_0}\cong
\frac{\mathbb C\{x,y,z\}}{(F_{0,0},\partial_xF_{0,0},
\partial_yF_{0,0},\partial_zF_{0,0})}
\cong\mathbb C.
\]
In particular, \(\dim_\mathbb C T^1=1\), so the central hypersurface singularity is \(A_1\) and has Milnor/Tjurina number one.

## 4. Kodaira–Spencer map

For a first-order base tangent vector \((\dot a,\dot b)\), the derivative of the defining equation at \((a,b)=(0,0)\) is
\[
\dot F=-\dot a\,x-\dot b.
\]
The hypersurface Kodaira–Spencer class is its image in \(T^1\). Since \(x=0\) in the Tjurina algebra,
\[
\boxed{KS_0(\dot a,\dot b)=-\dot b[1].}
\]
If the deformation parameter is defined with the opposite sign in the defining equation, the displayed class is \(+\dot b[1]\); the rank and all conclusions are unchanged. The map has rank one and is surjective. Its kernel is the \(a\)-direction.

Equivalently, in the normal-form coordinate \(\mu=b+a^2/4\), one has \(d\mu|_{(0,0)}=db\), so the Kodaira–Spencer map is the identity from the effective one-dimensional smoothing direction onto \(T^1\), up to the conventional sign.

## 5. Versality and miniversality

The one-parameter family \(X_\mu=\{x^2+yz-\mu=0\}\) has Kodaira–Spencer map
\[
T_0\mathbb C_\mu\longrightarrow T^1_{X_0},\qquad
\dot\mu\longmapsto-\dot\mu[1],
\]
which is an isomorphism. Hence it is a miniversal (indeed, for this hypersurface \(A_1\) germ, semiuniversal) deformation. The two-parameter \((a,b)\)-presentation is a pullback of this miniversal smoothing after the coordinate change \(\mu=b+a^2/4\); it is not a two-dimensional miniversal base.

## 6. What this theorem does not prove

1. The fibers \(X_\mu\) are affine complex surfaces. The local calculation does not produce a compact complex manifold.
2. It therefore does not supply a global Kähler class or the hypotheses of Kodaira's projective-embedding theorem.
3. It does not prove that a compactification or resolution of a fiber is Kähler; that requires a separately specified global construction and positivity calculation.
4. It does not identify a Bergman kernel residue with the signed AHK degree current on the type-\(A_5\) braid fan.

## 7. Precise next bridge

A legitimate global Kodaira step must start with a specified proper holomorphic family \(\mathcal X\to S\) whose central germ is the \(A_1\) model above, together with a compact smooth fiber (or a specified resolution) \(Y\). One must then construct a real \((1,1)\)-class \([\omega]\in H^2(Y,\mathbb R)\), prove \(d\omega=0\), positivity, and—if invoking Kodaira embedding—integrality of \([\omega]/2\pi\) (up to the chosen curvature convention). Only then does a positive line bundle and projective embedding follow. A further theorem would be needed to relate the resulting Bergman kernel asymptotics to the AHK functional.

## 8. Proof summary

The singular-locus and discriminant statements follow by solving the three first-derivative equations and evaluating \(F\) at their unique solution. Completing the square gives the normal form. The Tjurina algebra is obtained by quotienting by the Jacobian ideal, which is the maximal ideal at the origin. The Kodaira–Spencer formula is the class of the parameter derivative in that quotient. Its one-dimensional image proves versality of the \(\mu\)-family and identifies the redundant direction in the original two-parameter presentation.
