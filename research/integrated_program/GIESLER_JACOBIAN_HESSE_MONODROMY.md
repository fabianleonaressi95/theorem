# GIESLER_JACOBIAN_HESSE_MONODROMY — Elliptic Torus & Hesse Pencil

**Certificate:** [`scripts/audits/giesler_hesse_elliptic_certificate.py`](../../scripts/audits/giesler_hesse_elliptic_certificate.py) (`EXACT_IDENTITY / PROVED`)  
**Reconciled PRs (all `MERGED`):** #1788 (`T326`), #1816 (`T335`), #1824 (`T336`), #1826 (`T337`), #1829 (`T338`), #1831 (`T339`).

## 1. Toroidal Carrier $M_{4,3}$ vs Fermat Cubic $1 + x^3 + y^3 = 0$
- $M_{4,3}$: $(f_0, f_1, f_2) = (12, 36, 24)$, $\chi = 0$, $d=3$. $\dim \mathcal{B}^1 = \dim \mathcal{B}^2 = 9$, with $9\times 9$ rational Lefschetz determinant witness (`EXACT_CERTIFICATE`).
- Giesler side ($n=2$): $Z_f = \{1+x^3+y^3=0\} \subset (\mathbb{C}^*)^2$, compactification $E: X^3+Y^3+Z^3=0$ of genus $g=1$, $h^{1,0}=h^{0,1}=1$, residue $\omega = \frac{dx}{3y^2}$.
- **Dimension obstruction (`PROVED`):** $\dim \mathcal{B}^1(M_{4,3}) = 9 \neq 1 = \dim R^1_{\mathrm{Int}, f}$. No degree-preserving vector-space isomorphism exists.

## 2. Hesse Family $E_\lambda: X^3 + Y^3 + Z^3 - 3\lambda XYZ = 0$
- **Smooth locus (`EXACT_IDENTITY`):** $\lambda^3 \neq 1$.
- **Non-isotriviality:** $j(E_\lambda) = 27\frac{\lambda^3(\lambda^3+8)^3}{(\lambda^3-1)^3}$ ($j(0)=0$, $j(1/2) = -7414875/2744$).
- **Singular locus & Monodromy:** Projective discriminant $\Delta(s,t) = s^3(s^3-t^3)^3$ gives four $I_3$ fibers ($I_3^4$), with local $\mathrm{SL}_2(\mathbb{Z})$ monodromies conjugate to $T^3 = \begin{pmatrix}1 & 3 \\ 0 & 1\end{pmatrix}$.
- **Scope note:** Giesler's Infinitesimal Torelli Theorem 1.4 is for $n \ge 4$ and is **not** invoked for $n=2$.
