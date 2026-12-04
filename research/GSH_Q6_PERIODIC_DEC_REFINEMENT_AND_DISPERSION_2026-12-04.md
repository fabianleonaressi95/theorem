# GSH-04 — Periodic cubical DEC refinement and the Maxwell dispersion test

**Status:** exact finite-complex gauge identities, positive geometric DEC Hodge weights, and a derived Bloch dispersion relation on a periodic cubic 3-torus. This is a Q6-informed 3D candidate realization, not yet a derivation of physical spacetime from Q6.

## 1. Why the finite Q6 graph cannot answer the dispersion question

The 6-cube has no translation group. Its finite transverse normal-mode spectrum has no canonical wave vector and therefore cannot be plotted as `omega(k)`. GSH-04 introduces a separate controlled periodic comparison geometry: select three orthogonal coordinate directions from the six Q6 axes and form an (N\times N\times N) periodic cubical complex. This tests the DEC Maxwell mechanism under refinement; it does not assert that this periodic torus is uniquely selected by Q6 or is the physical vacuum.

Let the physical side length be (L), the cell count per direction (N), and
[
h=L/N.
]
The three selected Q6 coordinate labels are retained as metadata. Periodic boundary conditions identify opposite faces.

## 2. Periodic cochain complex

The complex has:
[
N_0=N^3,qquad N_1=3N^3,qquad N_2=3N^3,qquad N_3=N^3.
]
The code constructs oriented vertex-edge and edge-face incidence matrices:
[
D_0:C^0\to C^1,qquad D_1:C^1\to C^2.
]
Every oriented plaquette boundary is assembled from four oriented edges. Periodic wraparound is explicit. The chain identity is checked exactly:
[
oxed{D_1D_0=0.}
]
The construction uses sparse matrices; no dense incidence matrix is formed.

For the 3-torus, the expected Betti numbers are ((b_0,b_1,b_2,b_3)=(1,3,3,1)). In particular, three harmonic 1-cochains exist. These are global torus holonomies, not propagating photon polarizations. The two local transverse polarizations appear in each nonzero Bloch mode.

## 3. Geometric Hodge weights

For a uniform orthogonal cubic mesh, the circumcentric dual cells give:
[
(*_1)_e=\frac{|\star e|}{|e|}=\frac{h^2}{h}=h,
\qquad
(*_2)_f=\frac{|\star f|}{|f|}=\frac{h}{h^2}=\frac1h.
]
The electric and magnetic quadratic forms therefore scale consistently:
[
\sum_e h E_e^2\sim\int |E|^2d^3x,
\qquad
\sum_f \frac1h B_f^2\sim\int |B|^2d^3x,
]
because edge electric integrals scale as (h) and face magnetic fluxes as (h^2). The implementation uses unit permittivity and permeability; material constants and physical units are not calibrated.

The discrete Lagrangian's Maxwell part is:
[
L_{EM}=\frac12 E^T *_1 E-\frac12 B^T *_2 B,
\quad E=\dot A-D_0\varphi,\quad B=D_1A.
]
Time-dependent vertex gauge transformations preserve both fields. The Gauss constraint is:
[
D_0^T *_1 E=0.
]

## 4. Bloch symbol derived from incidence

On the periodic cubic mesh, use a link-cochain plane wave with wave vector
[
k_i=\frac{2\pi n_i}{L},\qquad n_i\in\mathbb Z.
]
The forward difference symbol in direction (i) is:
[
d_i=e^{ik_i h}-1.
]
The curl symbol maps the three link amplitudes to the three oriented face amplitudes. Its positive Hermitian normal operator has one longitudinal zero eigenvalue and two equal transverse eigenvalues:
[
\lambda_T=\sum_i|d_i|^2
=4\sum_i\sin^2\left(\frac{k_i h}{2}\right).
]
Since (*_1=hI) and (*_2=h^{-1}I), the generalized eigenproblem gives:
[
\boxed{
\omega_T^2(k)=\frac4{h^2}\sum_{i=1}^3
\sin^2\left(\frac{k_i h}{2}\right).
}
]
This relation is not fitted to a desired (c); it follows from the incidence symbol and the chosen geometric Hodge weights.

At small (kh):
[
\omega_T^2=|k|^2+O(h^2|k|^4),
\qquad
\lim_{|k|\to0}\frac{\omega_T}{|k|}=1.
]
Thus the model has an isotropic continuum wave speed of one in its declared geometric units ((\epsilon=\mu=1)). Restoring units or material response would require independent calibration. The finite mesh is anisotropic at nonzero (kh).

## 5. Directional anisotropy audit

The audit compares two integer modes on the same (|n|^2=9) shell:
[
n^{(a)}=(3,0,0),\qquad n^{(b)}=(2,2,1).
]
Their physical wave-number magnitudes are equal at fixed (L), while their orientations differ. The report evaluates their phase speeds at (N=12,24,48). The relative spread must decrease under refinement, and the mean phase speed must approach one. This is a quantitative isotropy test, not a proof of Lorentz invariance.

A separate test constructs a complex plane wave on the actual sparse incidence matrices and checks the generalized eigen-equation directly against the analytic Bloch eigenvalue.

## 6. Verification and reproducibility

Run:
```bash
python -m pytest -q tests/test_q6_periodic_refinement.py
python -m src.q6_periodic_refinement
```
The tests check:
- exact (D_1D_0=0) on a periodic complex;
- positive ( *_1,*_2 ) and the correct (h,1/h) scaling;
- time-dependent gauge invariance of (E,B);
- Gauss' law on a projected transverse field;
- agreement between the sparse incidence operator and the Bloch dispersion formula;
- decreasing directional spread and convergence of the phase speed under refinement.

## 7. Interpretation and remaining gap

**Established within this candidate model:** a periodic 3D cubical DEC Maxwell system has two transverse Bloch branches and a low-(k), direction-independent speed in the chosen units. The finite-difference dispersion and its anisotropic corrections are explicit.

**Not established:** that this periodic 3D geometry is derived from the full six-dimensional Q6/RGS construction; that the Q6 substrate selects these three axes or their Hodge weights; that the continuum limit is Lorentz invariant; that the speed equals the measured physical speed of light; or that a physical luminiferous aether exists.

The next mathematical bridge is a canonical, symmetry-controlled map from the full Q6/RGS complex to this 3D periodic family (or a justified alternative periodic approximant), including compatible cochain maps and induced Hodge operators. A Lorentzian temporal scaling and independent preferred-frame tests would then be needed.