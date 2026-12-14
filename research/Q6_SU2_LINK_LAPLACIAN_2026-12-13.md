# Q6 Spin(3) edge connection, square holonomy, and covariant Laplacian

**Status: NUMERIC for the explicitly defined discrete SU(2) link model and its 128-dimensional covariant Laplacian. EXACT by construction for link unitarity and reverse-edge inversion. OPEN for deriving these links from the continuous FPS Kerr spin connection and for a physical Dirac operator.**

## 1. Graph and spinor fibre

The Q6 configuration graph is the 6-cube (T\times T): 64 vertices, 192 edges, and 240 square faces. Each vertex carries a two-component complex spinor, so the kinematic section space has dimension (64\cdot2=128).

A vertex is a pair of signed trigrams. For each trigram (s\in\{\pm1\}^3), define its unit radial representative
[
u_s=\frac{1}{\sqrt3}(s_x,s_y,s_z).
]
The two trigram factors are identified with a common oriented (\mathbb R^3) frame for this first discrete model. This identification is a modeling convention, not a result of the Kerr metric.

## 2. Link transporter

An edge flips one sign in one trigram. Its SO(3) transporter is the shortest rotation taking the source radial representative (u) to the target (v). For adjacent cube octants, (u\cdot v=1/3), so the rotation angle is
[
\theta=\arccos(1/3).
]
With (n=(u\times v)/|u\times v|), the SU(2) lift is
[
U_{vw}=\cos(\theta/2)I
-i\sin(\theta/2)\,n\cdot\boldsymbol\sigma.
]
It is unitary and the reverse link is (U_{wv}=U_{vw}^{\dagger}). The code constructs all 192 oriented links.

## 3. Square holonomy

For each of the 240 square faces, the ordered product
[
H_f=U_{01}U_{12}U_{23}U_{30}
]
is computed. It is not assumed to be (+I) or (-I). A nontrivial result measures the curvature/holonomy of this chosen discrete connection. The familiar (2\pi\mapsto-I), (4\pi\mapsto+I) spinorial periodicity remains a separate representation-theoretic fact; a generic elementary Q6 square is not automatically a (2\pi) loop.

## 4. Covariant graph Laplacian

For a spinor section \(\psi_v\in\mathbb C^2\), use the edge energy
[
Q[\psi]=\sum_{(v,w)}\|\psi_v-U_{vw}\psi_w\|^2.
]
Its Hermitian positive-semidefinite matrix (L_{\rm cov}\) is (128\times128). Each edge contributes
[
(L_{vv},L_{ww},L_{vw},L_{wv})
\mapsto(I_2,I_2,-U_{vw},-U_{vw}^{\dagger}).
]
This is a covariant graph Laplacian, **not** a Dirac operator. A genuine discrete Dirac operator requires a specified Clifford module, edge-direction gamma matrices, and a compatible spin connection; in six dimensions the irreducible complex spin module is 8-dimensional, so it cannot be silently identified with the present two-component Spin(3) fibre.

## 5. Relation to Kerr–Frolov–PSU

This calculation gives a concrete testbed for spinorial transport on all Q6 edges and all Q6 squares. The next geometric step is to derive the link (U_{vw}) by path-ordered integration of the FPS Kerr–Schild spin connection along explicitly embedded edge paths. Until the embedding, paths, and cap transition functions are fixed, the present links must not be described as FPS-derived or as a physical PSU–Anti-Twin connection.

## 6. Reproduction

```bash
python scripts/audit_q6_su2_link_laplacian.py
python -m unittest tests.test_q6_su2_link_laplacian -v
```
The audit writes `research/data/Q6_SU2_LINK_LAPLACIAN_2026-12-13.json`.
