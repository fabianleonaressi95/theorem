# Kerr frame-dragging projected onto the eight Q6 octants

**Status: EXACT_CERTIFICATE for the finite octant sign kernel; OPEN for embedding this kernel into the full Frolov–Pinedo Soto nonlocal Kerr geometry and PSU–Anti-Twin dynamics.**

## 1. Kerr input

In Boyer–Lindquist coordinates,
\[
\Delta=r^2-2Mr+a^2,\quad
\Sigma=r^2+a^2\cos^2\theta,\quad
A=(r^2+a^2)^2-a^2\Delta\sin^2\theta.
\]
The ZAMO/frame-dragging angular velocity is
\[
\omega_K=-\frac{g_{t\phi}}{g_{\phi\phi}}=\frac{2Mar}{A}.
\]
In the exterior with M>0 and r>0, A>0, so its sign is the sign of a. The scalar Kerr parameter does not alternate sign from one octant to another.

## 2. Local octant signs

Fix the global spin axis as +z. Represent the eight octants by
\[
n_s=\frac{1}{\sqrt3}(s_x,s_y,s_z),\quad s_i\in\{-1,+1\}.
\]
The local rotational vector is
\[
\mathbf v_s=\boldsymbol\omega_K\times n_s
=\frac{\omega_K}{\sqrt3}(-s_y,s_x,0).
\]
Thus its Cartesian components have both signs as the octant changes. This is the precise meaning of the negative sectors: the components reverse with the orientation of the position vector, while the global Kerr spin parameter remains fixed.

## 3. Signed 8 by 8 kernel

For two octants s,t define
\[
C_{st}=\frac{\mathbf v_s\cdot\mathbf v_t}{\omega_K^2}
=\frac{s_xt_x+s_yt_y}{3}.
\]
The script stores B=3C, with integer entries in {-2,-1,0,1,2}. Across all 64 ordered pairs there are 16 negative, 16 positive and 32 zero entries. The matrix has rank 2. Every row sum and every column sum is exactly zero.

## 4. Exact 1+7+7+49 split

Write R^8=<1> direct-sum V7, where V7 is the zero-sum subspace. Then
\[
R^{8\times8}=(1\otimes1)\oplus(V_7\otimes1)
\oplus(1\otimes V_7)\oplus(V_7\otimes V_7),
\]
with dimensions 1+7+7+49=64. Since both margins of C vanish, C lies entirely in V7 tensor V7, the 49-dimensional mixed sector. Its matrix rank is only 2: belonging to the 49-dimensional sector does not mean that 49 independent modes are excited.

## 5. PSU / Anti-Twin spin reversal

Set a_+=a and a_-=-a. At corresponding points with the same global axial orientation,
\[
\omega_-=-\omega_+,\quad \mathbf v^-_s=-\mathbf v^+_s.
\]
Therefore C++=C--=C, while C+-=C-+=-C. If the gluing map also reverses phi, its pullback must be applied before interpreting this sign; coordinate-component signs alone are not invariant.

## 6. Frolov–Pinedo Soto scope gate

Frolov and Pinedo Soto construct a nonlocal Kerr–Schild metric by modifying the Kerr potential with a nonlocal operator. This audit uses the Kerr ZAMO angular velocity as the input. It has not yet inserted their nonlocal potential into g_tphi, solved the horizon-shift problem on both caps, or solved the full nonlocal field equations. The next extension must compute omega_FPS=-g_tphi^FPS/g_phiphi^FPS from the actual nonlocal metric, then repeat the tetrad projection and cap pullback. It must not replace this with an arbitrary Omega(l).

## 7. Reproduction

Run:
python scripts/audit_kerr_octant_rotation.py --output research/data/KERR_OCTANT_ROTATION_2026-12-13.json
python -m unittest tests.test_kerr_octant_rotation -v

The script uses only the Python standard library. Tests cover octant count, positive and negative sectors, zero row/column sums, the 1+7+7+49 decomposition, rank 2, and spin reversal between caps.

## References

1. V. P. Frolov and J. Pinedo Soto, “Nonlocal Modification of the Kerr Metric,” Symmetry 15 (2023), 1771, DOI 10.3390/sym15091771, arXiv:2308.00114.
2. D. B. Papadopoulos and I. Contopoulos, “Rigidly rotating ZAMO surfaces in the Kerr spacetime,” arXiv:1408.6316, for the ZAMO angular velocity.
