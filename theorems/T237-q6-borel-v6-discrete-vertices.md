# T237 — Borel equivariant cohomology of the discrete Q6 vertex set with V6 coefficients

**Status: EXACT_CERTIFICATE for the discrete 64-vertex G-set.**  
**Related:** H1 issue #1231, H2 issue #1232, T201, T216, T236.  
**Audit:** `scripts/audits/audit_q6_h2_borel_v6.py`  
**Certificate:** `audits/Q6_H2_BOREL_V6.json`

## 1. Object and coefficient system

Let
\[
G=(B_3\times B_3)\rtimes C_2,\qquad |G|=4608,
\]
act on the discrete set
\[
X=V(Q_6)=\{0,1\}^6.
\]
Let (V_6) be the rational six-dimensional representation fixed in T236/H1. We use the local coefficient system on the action groupoid (X//G) whose fiber is (V_6) and whose transport along (g) is (ho_{V_6}(g)). The Borel space is
\[
X_G=EG\times_G X.
\]

The action on (X) is transitive. For (x_0=0), its stabilizer (H=G_{x_0}) has order 72. The standard equivalence of action groupoids gives
\[
X//G\simeq BH,\qquad
H_G^*(X;V_6)\cong H^*(H;\operatorname{Res}_H^G V_6).
\]
The audit verifies the orbit has 64 vertices, the stabilizer has 72 elements, and (64\cdot72=4608).

## 2. Exact degree-zero calculation

For a finite group (H), the rational averaging operator
\[
P_H=\frac1{|H|}\sum_{h\in H}\rho_{V_6}(h)
\]
is the projection onto (V_6^H). The H1 representation matrices are integral, so this is an exact rational computation. The audit gives
\[
\operatorname{rank}_{\mathbb Q}P_H=1,
\qquad \operatorname{tr}P_H=1.
\]
Thus
\[
H_G^0(X;V_6)=V_6^H\cong\mathbb Q.
\]

The numerator of the averaging projector and its denominator 72 are stored in the JSON certificate; idempotence and rank are checked exactly.

## 3. Positive-degree vanishing and spectral sequence

Because (H) is finite and the coefficient field is (mathbb Q), the invariants functor on (mathbb Q[H])-modules is exact: the averaging operator (|H|^{-1}\sum_h h) splits the invariants functor. Equivalently, the standard transfer/averaging contraction kills positive-degree group cohomology. Hence
\[
H^p(H;\operatorname{Res}_H V_6)=0\quad(p>0).
\]
Consequently the rational Borel groups are
\[
H_G^p(X;V_6)=
\begin{cases}
\mathbb Q,&p=0,\\
0,&p>0.
\end{cases}
\]

For this discrete transitive model, the group-cohomology/Leray–Serre page has only the term ((p,q)=(0,0)). There are no nonzero differentials and no extension problem. This is a genuine collapse result, not an assertion that an uncomputed class survives.

## 4. Boundary of the result

This closes H2 **only for the Borel construction of the finite vertex set** with the specified (V_6) local system. It does not compute:
- (H_G^*(T^6;V_6)) or a Borel construction of the torus;
- age-graded fixed-subtorus orbifold cohomology from T217;
- the Borel cohomology of either manifold target used for Adiprasito 9.2;
- the Artinian face-ring quotient or any PSU operator coupling.

The vanishing in positive degree is specific to finite stabilizers with rational coefficients. Integral coefficients, torsion coefficients, a positive-dimensional (G)-space, or a different coefficient system require a new calculation.

**Conclusion:** for the discrete Q6 vertex Borel model, H2 is **EXACT_CERTIFICATE** with one degree-zero class and no positive-degree classes. Its relevance to the geometric hypotheses of Adiprasito 9.2 remains **OPEN**.
