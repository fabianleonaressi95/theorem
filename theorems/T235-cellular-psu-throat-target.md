# T235 — Integral cellular PSU–Anti-Twin throat collar

**Status:** EXACT_CERTIFICATE for the finite cellular model; physical geometry and Q6 comparison remain OPEN.  
**Dependencies:** [T234](T234-integral-psu-comparison-criterion.md); [T233](T233-integral-orthogonal-splitting.md). The geometric construction contract is cross-referenced to the WQ6-01–08 specification.  
**Audit:** \`audits/q6_t235_cellular_psu_throat_target.py\`.  
**Tests:** \`tests/test_q6_t235_cellular_psu_throat_target.py\`.

## 1. Construction

We define a finite four-dimensional CW complex
\[
K=T^2\times L\times I_t,
\]
where:

- \(T^2\) is the standard one-vertex CW torus with one 0-cell \(v_T\), two oriented 1-cells \(a,b\), and one 2-cell \(f_T\), with cellular boundaries zero;
- \(L=[-1,1]\) is the radial interval subdivided at the throat \(l=0\), with vertices \(v_-,v_0,v_+\) and oriented edges \(e_-:v_-\to v_0\), \(e_+:v_0\to v_+\);
- \(I_t=[0,1]\) is the finite time collar with vertices \(t_0,t_1\) and edge \(d_t:t_0\to t_1\).

The two sheet subcomplexes are
\[
K_-=T^2\times L_-\times I_t,\qquad
K_+=T^2\times L_+\times I_t,
\]
where \(L_-=[-1,0]\) and \(L_+=[0,1]\). Their intersection is the shared throat worldtube
\[
\Sigma=T^2\times\{0\}\times I_t.
\]
Thus \(K=K_-\cup_\Sigma K_+\), with the interface included once, not duplicated.

This is a finite cellular collar model for the toroidal PSU throat. It is not yet a full asymptotically completed spacetime, and no Lorentzian metric, coframe, connection, action or field equation is imposed by the topology alone.

## 2. Integral cellular chain complex

Use the tensor-product differential
\[
\partial(x\otimes y\otimes z)
=\partial_Tx\otimes y\otimes z
+(-1)^{|x|}x\otimes\partial_Ly\otimes z
+(-1)^{|x|+|y|}x\otimes y\otimes\partial_tz.
\]
The only nonzero factor boundaries are
\[
\partial_L e_-=v_0-v_-,\quad
\partial_L e_+=v_+-v_0,\quad
\partial_t d_t=t_1-t_0.
\]
The torus factor has zero cellular differentials because its 2-cell is attached by the commutator \(aba^{-1}b^{-1}\), whose cellular abelianized boundary is zero.

The exact chain-group dimensions are
\[
(\operatorname{rank}C_0,\ldots,\operatorname{rank}C_4)
=(6,19,22,11,2).
\]
The interface chain-group dimensions are
\[
(\operatorname{rank}C_0(\Sigma),\ldots,\operatorname{rank}C_3(\Sigma))
=(2,5,4,1).
\]
All boundary matrices are integral by construction, and the audit checks \(\partial_{n-1}\partial_n=0\) exactly in every degree.

## 3. Anti-Twin sheet involution

Define the radial reflection \(J_{AT}\) by
\[
v_-\leftrightarrow v_+,\quad v_0\mapsto v_0,\quad
e_-\mapsto-e_+,\quad e_+\mapsto-e_-,
\]
and let it act trivially on the torus and time factors. Then
\[
J_{AT}^2=1,\qquad \partial J_{AT}=J_{AT}\partial.
\]
It fixes the throat worldtube pointwise and exchanges \(K_-\) with \(K_+\). The signs on the oriented radial edges are necessary for the chain-map identity.

## 4. Homology and throat generator

The radial-time square \(L\times I_t\) is contractible, so \(K\) deformation retracts to \(T^2\). Hence
\[
H_k(K;\mathbb Z)\cong
\begin{cases}
\mathbb Z,&k=0,2,\\
\mathbb Z^2,&k=1,\\
0,&\text{otherwise}.
\end{cases}
\]
The throat cross-section has canonical cellular 2-cycle
\[
z_T=f_T\otimes v_0\otimes t_0,\qquad \partial z_T=0,
\]
which represents the generator of \(H_2(K;\mathbb Z)\cong\mathbb Z\). The interface inclusion \(\Sigma\hookrightarrow K\) is a homotopy equivalence (the radial-time square retracts onto \(\{0\}\times I_t\)); consequently \(H_*(K,\Sigma;\mathbb Z)=0\). This is the expected collar property: the torus class is carried by the shared throat interface.

The exact rank audit gives Betti numbers \((1,2,1,0,0)\), Euler characteristic \(0\), and verifies the Anti-Twin chain involution.

## 5. Relation to the Q6 input and the index-30 datum

T233 supplies a rank-91 Q6 relative lattice \(L\), a primitive wall functional \(\alpha_W\), and a primitive class \(y\) with \(\alpha_W(y)=-30\). T234 proves that any integral comparison chain map inducing \(f:L\to H_2(K;\mathbb Z)\) and a target functional \(\beta\) with \(f^\vee\beta=\alpha_W\) must carry period \(-30\).

T235 now supplies an actual finite target chain complex and a distinguished primitive throat class \(z_T\). It does **not** yet supply the comparison map from the Q6 relative chain complex. In particular, because \(H_2(K;\mathbb Z)\cong\mathbb Z\), a map satisfying the pullback condition would force the Q6 wall functional to factor through a rank-one quotient. This is a strong, falsifiable constraint, not an asserted result.

The next exact task is to lift the T233 wall functional to an integral cellular cocycle on the T225 source complex and test whether it defines a chain map into this target. If the required chain-level cocycle or interface compatibility fails, the target must be enlarged; no arbitrary projection of the 91 Q6 coordinates is permitted.

## 6. Classification

- **EXACT_CERTIFICATE:** finite cellular chain groups, integral boundary operators, \(\partial^2=0\), sheet involution, shared interface and torus throat cycle.
- **PROVED:** \(H_*(K;\mathbb Z)\cong H_*(T^2;\mathbb Z)\), with \(H_2\cong\mathbb Z\); the interface inclusion is a homotopy equivalence.
- **OPEN:** chain-level Q6-to-PSU map, induced Smith normal form, target coframe/Cartan connection, Lorentzian dynamics, asymptotic completion and physical interpretation.
- **Not claimed:** the rank-one target already captures all PSU degrees of freedom, the period \(-30\) has been realized, or a traversable wormhole solution exists.
