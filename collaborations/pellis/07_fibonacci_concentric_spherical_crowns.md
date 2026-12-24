# Fibonacci concentric spherical crowns: radial finite-volume operator

**Purpose:** a new discrete-radial comparison model for the Pellis GSR dossier.  
**Status:** exact finite geometry/operator definition; numerical finite spectrum; physical identification OPEN.  
**Relation:** complements, but does not replace, the geometric-ratio annuli in the existing GSR shell model and independent shell audit.

## 1. A separate finite geometry

The existing GSR annular model uses spherical radii \(R_n=R_0\varphi^{-n}\). Here we test a different construction: concentric boundaries whose radii are Fibonacci numbers. The finite radii are integer multiples of a common length scale; \(\varphi\) is not inserted into the construction.

Use the shifted Fibonacci sequence
\[
G_1=1,\quad G_2=2,\quad G_{n+1}=G_n+G_{n-1}.
\]
For \(N\) crowns and scale \(a>0\), set
\[
r_0=0,\qquad r_n=aG_n,\quad 1\le n\le N.
\]
Thus the boundaries begin
\[
0,\ a,\ 2a,\ 3a,\ 5a,\ 8a,\ 13a,\ 21a,\ldots
\]
and the thicknesses begin
\[
a,\ a,\ a,\ 2a,\ 3a,\ 5a,\ 8a,\ldots.
\]
Every nonzero boundary radius and every thickness belongs to the Fibonacci sequence under this shifted convention. The repeated unit thickness at the centre is intentional.

## 2. Exact spherical crown volumes

The \(n\)-th crown is \(r_{n-1}<r<r_n\). Its exact three-dimensional volume is
\[
V_n=\frac{4\pi}{3}(r_n^3-r_{n-1}^3)
=\frac{4\pi a^3}{3}(G_n^3-G_{n-1}^3),
\]
where \(G_0=0\). The volumes telescope:
\[
\sum_{n=1}^{N}V_n=\frac{4\pi}{3}r_N^3.
\]
This is a spherical-volume model, not a two-dimensional annular-area model.

## 3. Radial finite-volume conductance

Place one scalar degree of freedom \(u_n\) at the arithmetic midpoint
\[
\rho_n=\frac{r_{n-1}+r_n}{2}
\]
of each crown. For a spherically symmetric harmonic field in three dimensions, the radial resistance between midpoint spheres \(\rho_n<\rho_{n+1}\) is
\[
\mathcal R_n=\int_{\rho_n}^{\rho_{n+1}}\frac{dr}{4\pi r^2}
=\frac{1}{4\pi}\left(\frac1{\rho_n}-\frac1{\rho_{n+1}}\right).
\]
Consequently the exact radial conductance for this two-surface harmonic interpolation is
\[
\boxed{c_n=\mathcal R_n^{-1}
=\frac{4\pi}{1/\rho_n-1/\rho_{n+1}}.}
\]
This is the **3D spherical** conductance. It is not the \(2\pi/\log(\rho_{n+1}/\rho_n)\) conductance of a two-dimensional cylindrical radial problem.

## 4. Generalized self-adjoint eigenproblem

Define the discrete energy
\[
E_N(u)=\frac12\sum_{n=1}^{N-1}c_n(u_{n+1}-u_n)^2.
\]
Let \(K_N\) be its weighted path-graph stiffness matrix:
\[
(K_N)_{nn}=c_{n-1}+c_n,\quad
(K_N)_{n,n+1}=(K_N)_{n+1,n}=-c_n,
\]
with missing endpoint conductances set to zero. Let
\[
M_N=\operatorname{diag}(V_1,\ldots,V_N).
\]
The finite-volume generalized eigenproblem is
\[
\boxed{K_Nu=\lambda M_Nu.}
\]
It is self-adjoint in the \(M_N\)-inner product. Since
\[
u^TK_Nu=\sum_{n=1}^{N-1}c_n(u_{n+1}-u_n)^2\ge0,
\]
the spectrum is nonnegative. The constant vector is in the kernel, so for a connected chain with the declared zero-flux endpoint convention there is exactly one zero eigenvalue; all remaining eigenvalues are positive.

The mass-scaled symmetric matrix \(M_N^{-1/2}K_NM_N^{-1/2}\) has the same generalized eigenvalues. The accompanying script computes them using a small pure-Python Jacobi eigensolver; NumPy and SciPy are not required.

## 5. Fibonacci-to-golden limit

For the shifted sequence,
\[
\lim_{n\to\infty}\frac{G_{n+1}}{G_n}=\varphi.
\]
Therefore the radii become asymptotically golden in their successive ratios. The finite ratios are **not** all equal to \(\varphi\). Likewise, the finite crown volumes are cubic differences, not Fibonacci numbers.

The finite geometry is exactly Fibonacci; the golden ratio is an asymptotic statement. A geometric limit must not be reported as an exact finite identity.

## 6. Relation to Pellis GSR

The existing GSR annular model takes a geometric hierarchy \(R_n=R_0\varphi^{-n}\), with exact ratio at every level. The present construction instead takes finite Fibonacci radii and obtains the golden ratio only in the large-index limit. Reversing a finite Fibonacci list gives an inward hierarchy whose successive ratios approach \(\varphi^{-1}\) away from the central end, but do not equal it at every finite level.

This gives a controlled comparison question:

- Does the Fibonacci finite-volume spectrum, after a clearly specified normalization, approach the spectrum of the geometric-ratio GSR discretization?
- Which spectral features persist under this change of radial partition?
- Are apparent coincidences stable as \(N\) increases and under changes of boundary conditions?

A numerical match at one finite \(N\) is not evidence of a physical resonance.

## 7. Evidence ledger

| Statement | Status |
|---|---|
| Fibonacci boundary radii and thicknesses | **EXACT** |
| Spherical crown volumes and telescoping sum | **EXACT** |
| Radial harmonic conductances between midpoint spheres | **EXACT** for the declared 3D radial interpolation |
| Nonnegative generalized spectrum and one-dimensional zero mode | **PROVED** for the finite connected chain |
| Finite eigenvalues from the supplied program | **NUMERIC** |
| Golden limit of successive radii | **PROVED** |
| Spectral convergence to the Pellis geometric-shell model | **OPEN** |
| Physical identification with Pellis's GSR operator | **OPEN** |
| Complex resonance poles, electromagnetic coupling, PSU–Anti-Twin dynamics | **OPEN** |
| Derivation of the fine-structure constant | **OPEN** |

## 8. Reproduction

From the repository root, run:

    python -m research.fibonacci_radial_crowns.fibonacci_radial_operator --count 8
    python -m unittest tests.test_fibonacci_radial_operator -v

The audit prints exact radii, thicknesses, volumes and conductances, together with finite generalized eigenvalues and finite successive-radius ratios. The program uses only the Python standard library.
