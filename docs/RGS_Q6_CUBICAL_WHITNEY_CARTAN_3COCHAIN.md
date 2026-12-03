# Cubical Whitney product and covariant Cartan 3-cochain on Q6

**Status:** implementation and regression tests added; CI result pending. This note defines a gauge-covariant 3-cochain \(D_A(E\wedge_h E)\). It does not identify it with the connection Euler–Lagrange derivative of the existing logarithmic Palatini action.

## 1. Cells and field conventions

Q6 has 64 vertices, 192 canonical edges, 240 coordinate square faces and
\[
\binom 63 2^3=160
\]
coordinate 3-cells. A 3-cell is \((v;i,j,k)\), with \(i<j<k\) and all three free bits of \(v\) zero.

The connection \(U_{uv}\in SL(2,\mathbb C)\) transports the frame at \(v\) to the frame at \(u\). Canonical edge coframes \(E_{uv}\) are independent vector-valued 1-cochain data based at \(u\). Under vertex gauge transformations,
\[
U_{uv}'=g_uU_{uv}g_v^{-1},\qquad
E_{uv}'=\operatorname{Ad}_{g_u}E_{uv}.
\]

## 2. Face product \(E\wedge_h E\)

On an oriented square \(f=(v;i,j)\), \(i<j\), let
\[
v_i=v+e_i,\qquad v_j=v+e_j.
\]
Transport the upper parallel edges to the frame at \(v\):
\[
A_0=E_i(v),\quad A_1=\operatorname{Ad}_{U_{v v_j}}E_i(v_j),
\]
\[
B_0=E_j(v),\quad B_1=\operatorname{Ad}_{U_{v v_i}}E_j(v_i).
\]

These are the endpoint values of the tensor-product cubical Whitney interpolants
\[
E_i(x_j)=(1-x_j)A_0+x_jA_1,\qquad
E_j(x_i)=(1-x_i)B_0+x_iB_1.
\]
The exact unit-square integral is
\[
\boxed{
(E\wedge_h E)^{ab}_{v;ij}
=\int_0^1\!\!\int_0^1
\left(E_i^a(x_j)E_j^b(x_i)
-E_j^a(x_i)E_i^b(x_j)\right)\,dx_i\,dx_j
=\frac14\sum_{s,t=0}^1
(A_s^aB_t^b-B_t^aA_s^b).
}
\]
This is an antisymmetric Lorentz bivector 2-cochain based at \(v\). The formula is an exact integral of the specified local Whitney interpolant, not a generic assertion that all discrete wedge products satisfy a Leibniz rule.

## 3. Covariant incidence from faces to 3-cells

For \(c=(v;i,j,k)\), define its oriented boundary using the standard cubical incidence:
\[
\partial c=
(f_{i=1}-f_{i=0})
-(f_{j=1}-f_{j=0})
+(f_{k=1}-f_{k=0}).
\]
The lower faces are already based at \(v\). For an upper face based at \(v+e_r\), use the edge transport \(P=U_{v,v+e_r}\) to express its bivector in the frame at \(v\). If \(\Lambda(P)\) is the induced vector representation,
\[
(\operatorname{Ad}^{(2)}_P B)^{ab}
=\Lambda(P)^a{}_c\Lambda(P)^b{}_d B^{cd}.
\]
Then
\[
\boxed{
(D_A B)_c=
\operatorname{Ad}^{(2)}_{U_{v,v+e_i}}B_{f_{i=1}}-B_{f_{i=0}}
-\operatorname{Ad}^{(2)}_{U_{v,v+e_j}}B_{f_{j=1}}+B_{f_{j=0}}
+\operatorname{Ad}^{(2)}_{U_{v,v+e_k}}B_{f_{k=1}}-B_{f_{k=0}}.
}
\]
This is a gauge-covariant 3-cochain based at \(v\). The implementation uses the same canonical edge convention as the existing link geometry and the finite \(SL(2,\mathbb C)\to SO^+(1,3)\) representation induced by \(X\mapsto GXG^\dagger\).

## 4. Implemented code and tests

- \`audits/rgs_q6_cubical_cartan_3cochain.py\`
  - enumerates all 240 square faces and 160 coordinate 3-cells;
  - computes the face-integrated cubical Whitney product;
  - transports upper-face bivectors to the 3-cell base;
  - computes \(D_A(E\wedge_h E)\);
  - provides a local-gauge covariance residual.
- \`tests/test_rgs_q6_cubical_cartan_3cochain.py\`
  - cell counts and bivector antisymmetry;
  - vanishing \(D(E\wedge_h E)\) for the exact coordinate-potential coframe with flat links;
  - face-product gauge covariance;
  - 3-cochain gauge covariance;
  - cubical boundary-sign check.

## 5. Mathematical interpretation and limits

The object constructed is the torsion-side Cartan residual of degree three. It is the correct cochain degree for the continuum structure \(D_A(E\wedge E)\), unlike the earlier face closure diagnostic, which is a vector-valued 2-cochain.

The construction does **not** yet prove:
1. a discrete graded Leibniz identity for this particular product and covariant derivative;
2. equivalence between \(D_A(E\wedge_h E)=0\) and vanishing face torsion for nondegenerate coframes;
3. equality between the discrete 3-cochain and the edge-valued derivative of the current one-point, \(\log H_f\)-based Palatini action;
4. an exact discrete integration-by-parts theorem with a declared dual pairing and boundary term;
5. a refinement/continuum convergence theorem.

In particular, the link Euler–Lagrange covector and this 3-cochain have different native degrees. A dual-cell/Hodge pairing or an adjoint covariant incidence is still required to compare them in the same edge variation space. The present code supplies the missing geometric 3-cochain, not the missing variational equivalence theorem.

## 6. Reproduction

\`\`\`bash
python -m pytest -q tests/test_rgs_q6_cubical_cartan_3cochain.py
python audits/rgs_q6_cubical_cartan_3cochain.py
\`\`\`
