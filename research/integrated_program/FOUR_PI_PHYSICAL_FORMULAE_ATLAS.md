# FOUR_PI_PHYSICAL_FORMULAE_ATLAS — Taxonomy of $4\pi$ Factors

**Epistemic Rule:** Not all $4\pi$ factors share a single origin. Geometric ($S^2$ solid angle), conventional (SI/Gaussian unit choices), and spinorial ($4\pi = 720^\circ$ periodicity) occurrences are strictly separated.

| Category | Representative Formula | Origin of $4\pi$ | Geometric vs Conventional | Spinor $4\pi$ Link? |
|---|---|---|---|---|
| **1. Unit sphere area** | $\int_{S^2} d\Omega = 4\pi$ | Solid angle of $S^2$ in $\mathbb{R}^3$ | **Geometric** (intrinsic $S^2$ volume) | None (spatial $S^2$) |
| **2. Angular integration** | $\int_0^{2\pi}d\phi\int_0^\pi \sin\theta\,d\theta = 4\pi$ | Isotropic 3D averaging | **Geometric** | None |
| **3. Gauss's Law (SI vs Heaviside–Lorentz)** | $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$, $F = \frac{q_1 q_2}{4\pi\varepsilon_0 r^2}$ | $S^2$ flux area $4\pi r^2$ pushed into $1/(4\pi\varepsilon_0)$ | **Geometric + Conventional** (absent in Gaussian $4\pi\rho$) | None |
| **4. Electromagnetism ($\mu_0$)** | $B = \frac{\mu_0 I}{2\pi r}$, $\varepsilon_0\mu_0 = c^{-2}$ | Rationalization of $S^2$ area | **Conventional** | None |
| **5. 3D Green's function** | $-\Delta\left(\frac{1}{4\pi r}\right) = \delta^{(3)}(\mathbf{x})$ | $S^2$ flux normalization in $\mathbb{R}^3$ | **Geometric** ($\operatorname{Vol}(S^{n-1})$) | None |
| **6. Propagators / Fourier norm** | $\frac{1}{(2\pi)^3}\int \frac{e^{i\mathbf{k}\cdot\mathbf{x}}}{k^2}d^3k = \frac{1}{4\pi r}$ | $(2\pi)^3$ Fourier convention + $\int d\Omega = 4\pi$ | **Conventional + Geometric** | None |
| **7. Quantum Mechanics ($Y_{\ell m}$)** | $\int |Y_{\ell m}|^2 d\Omega = 1$, $Y_{00} = \frac{1}{\sqrt{4\pi}}$ | $L^2(S^2, d\Omega)$ normalization | **Geometric** | None |
| **8. Spinor $720^\circ$ periodicity** | $U(\theta) = \exp(-i\frac{\theta}{2}\mathbf{n}\cdot\boldsymbol{\sigma})$, $U(4\pi)=+I$ | Double cover $\mathrm{Spin}(3)=SU(2)\to SO(3)$ ($\pi_1(SO(3))=\mathbb{Z}_2$) | **Topological / Spinorial** | **YES** (exact $4\pi$ period) |
| **9. DOS & Spectra (Weyl / Blackbody)** | $g(\omega) \propto \frac{4\pi \omega^2}{(2\pi c)^3}$ | $4\pi k^2 dk$ spherical shell in $\mathbf{k}$-space | **Geometric + Conventional** | None |

**Conclusion (`PROVED`):** Only category 8 (double-cover spinorial periodicity $U(4\pi)=I$) is topological/spinorial; categories 1–7 and 9 arise from $\operatorname{Vol}(S^2)=4\pi$ and/or SI rationalization. Any claim equating $4\pi$ solid angle with $4\pi$ spinor period is **analogical only**, not a proved identity.
