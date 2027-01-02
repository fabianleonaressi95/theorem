# GEOM-NARESSI-06R — Q6 defect loop, torus-cylinder core, and Spin^c seam

**Parent:** PR #2028. **Cross-links:** GEOM-NARESSI-06M/06N/06O/06P/06Q; GEOM-NARESSI-06E; GEOM-NARESSI-34; PR #2013/#2014.

## 1. Result

The six-edge generator of the certified Q6 defect complement can be identified explicitly, equivariantly under a reflection, with the core circle of the cut-quadric cylinder. Its discrete Z2 Wilson sign is the determinant character of the Spin^c seam lift already used in 06P.

This closes a **loop-level** bridge:
\[
\boxed{C_{Q6}\simeq S^1_{\rm cylinder}\simeq\mathbb{RP}^1_{\rm BB31}}
\]
and
\[
\boxed{W_{Q6}(C)=-1=\det_{Spin^c}([\gamma_3\gamma_4,i]).}
\]
It does not yet identify the full Q6 defect complement with the whole cylinder, nor derive the Spin^c connection uniquely from a microscopic Hamiltonian.

## 2. The Q6 six-cycle and its reflection

Use the Q6 coordinates \((x_0,x_1,x_2,x_3,x_4,x_5)\), with the first three entries varying on the displayed cycle:
\[
\begin{aligned}
v_0&=000000,&v_1&=100000,&v_2&=110000,\\
v_3&=111000,&v_4&=011000,&v_5&=001000,
\end{aligned}
\]
and \(v_6=v_0\). This is the exact six-edge cycle certified in the independent Q6 defect audit. The defect edge is \(e_*=v_0v_1\), in coordinate direction 0.

Let \(\tau\) swap coordinates 0 and 2. Directly,
\[
\tau(v_i)=v_{-i\pmod 6}.
\]
Thus \(\tau\) is a cubical graph automorphism restricting to the orientation-reversing reflection of this six-cycle. It sends the selected defect edge \(e_*=v_0v_1\) to \(e_2=v_0v_5\), the coordinate-2 edge.

The original defect cochain \(a_0\) has value 1 on \(e_*\) and 0 elsewhere. Its reflected cochain \(a_2=\tau^*a_0\) has value 1 on \(e_2\). Both evaluate to 1 on the six-cycle:
\[
\langle a_0,C\rangle=\langle a_2,C\rangle=1.
\]
Consequently the Wilson character is reflection-invariant:
\[
W_{a_0}(C)=W_{a_2}(C)=-1=W_{a_0}(C^{-1}).
\]

**Important boundary:** the five-face defect complement for \(a_0\) is not fixed as a cell complex by \(\tau\); it is sent to the five-face defect complement for \(a_2\). The result here is equivariance of the generator loop and its Wilson character, not an automorphism of one chosen punctured 2-complex.

## 3. Explicit map to the torus-cylinder core

Let \(p:\mathbb R/4\mathbb Z\to\partial[0,1]^2\) be the perimeter map from 06O:
\[
p(q)=
\begin{cases}
(q,0),&0\le q\le1,\\
(1,q-1),&1\le q\le2,\\
(3-q,1),&2\le q\le3,\\
(0,4-q),&3\le q\le4.
\end{cases}
\]
It obeys \(p(-q)=\operatorname{swap}(p(q))\).

Give the geometric Q6 cycle the usual PL realization as a six-gon, with its vertices at parameters \(r_i=i/6\in\mathbb R/\mathbb Z\). Define
\[
\boxed{\Theta(v_i)=\bigl(p(4r_i),1/2\bigr)
=\bigl(p(2i/3),1/2\bigr).}
\]
Extend linearly on each cycle edge using the corresponding perimeter arc from \(q=2i/3\) to \(q=2(i+1)/3\) modulo 4. These six arcs have disjoint interiors and cover the square perimeter once, so \(\Theta\) is a PL homeomorphism from the Q6 cycle onto the core \(\{1/2\}\times\partial[0,1]^2\) of the cube-belt cylinder. Composing with 06O's map \(F^{-1}\), it identifies the Q6 generator with the core of the cut quadric torus.

Because \(r(\tau v_i)=-r(v_i)\) and \(p(-q)=\operatorname{swap}(p(q))\),
\[
\boxed{\Theta\circ\tau=\rho\circ\Theta,}
\]
where \(\rho(x_1,x_2,x_3)=(x_2,x_1,x_3)\) is the cube-belt reflection. This is an explicit reflection-equivariant identification of the two loop geometries.

## 4. Transport and the Spin^c seam

On the Q6 defect complement, assign to each edge
\[
\mathcal U_e=\widehat R^{a_0(e)},\qquad
\widehat R=[g,i],\quad g=\gamma_3\gamma_4.
\]
The Spin element satisfies \(g^2=-1\), while the Spin^c class satisfies
\[
\widehat R^2=[-1,-1]=1.
\]
The six-edge Wilson transport is therefore
\[
\prod_{e\in C}\mathcal U_e
=\widehat R^{\langle a_0,C\rangle}
=\widehat R.
\]
Its determinant character is
\[
\det_{Spin^c}(\widehat R)=i^2=-1
=W_{Q6}(C).
\]

On the active PR #2013 logical doublet (the \(x_4=0\), \(P_4=-1\) sector), the spinor action is
\[
\rho_{Spin^c}(\widehat R)=i\gamma_3\gamma_4
=-Z_M=V.
\]
This is exactly the Spin^c seam matrix of 06P. With the reflection operator \(X_M=i\gamma_4\gamma_5\), the exact relation is
\[
\boxed{X_M V X_M^{-1}=zV^{-1},\qquad z=-I.}
\]
Thus the Q6 defect Wilson sign, the Spin^c determinant character, and the cylinder seam transport are represented by one and the same order-two Spin^c element on the selected logical sector.

The sign is sector-sensitive: on the other block-parity sector the same operator is \(+Z_M\). The statement above is specifically for the active \(x_4=0\) doublet and the convention fixed in PR #2013/06E.

## 5. What this closes and what it does not

- **PROVED / EXACT_CERTIFICATE:** the Q6 six-cycle is a generator of the certified one-dimensional \(H_1(K_{\rm flat};\mathbb F_2)\); its Wilson sign is -1; coordinate swap \(0\leftrightarrow2\) reverses the cycle and preserves the Wilson character.
- **PROVED:** the explicit PL map \(\Theta\) identifies this six-cycle with the cylinder core and intertwines the two reflections.
- **EXACT_CERTIFICATE:** the Spin^c lift \([\gamma_3\gamma_4,i]\) has order two, determinant character -1, and restricts to \(V=-Z_M\) on the active logical doublet; the reflection relation retains the central phase \(z=-I\).
- **CONDITIONAL:** interpreting this as the physical Q6/Majorana transport requires the selected defect and logical sector to be the physical ones.
- **OPEN:** a canonical/Fano-invariant choice of defect orbit; a reflection-invariant single punctured 2-complex (the present reflection exchanges the two defect complements); derivation of the Spin^c connection from BBGN/Q6 dynamics; a microscopic gap/protection proof.

The explicit cycle map is a homeomorphism of loops, not a homeomorphism of the entire 2-dimensional defect complement to a cylinder. The full-complex and physical-connection questions remain separate.

## 6. Reproduction

Run:
- `python scripts/audit_geom_naressi_06r_q6_cylinder_spinc_loop.py`
- `python -m unittest tests.test_geom_naressi_06r_q6_cylinder_spinc_loop -v`

The audit uses rational perimeter coordinates and exact Gaussian-integer matrix arithmetic.
