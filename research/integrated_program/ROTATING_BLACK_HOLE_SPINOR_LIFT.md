# ROTATING_BLACK_HOLE_SPINOR_LIFT — $\mathrm{Spin}(1,3) / SU(2)$ Lift of Sheet Exchange

**Certificates:** `scripts/audits/KERR_FROLOV_SYMBOLIC_CERTIFICATE.py`, `scripts/audits/MOBIUS_KERR_SPINOR_CERTIFICATE.py` (`EXACT_IDENTITY`)

1. **Spinor Periodicity vs Sheet Swap:** $U(\theta) = \exp(-i\frac{\theta}{2}\mathbf{n}\cdot\boldsymbol{\sigma})$ satisfies $U(2\pi)=-I, U(4\pi)=I$. By contrast, a geometric sheet swap $\tau(\ell, s) = (-\ell, -s)$ satisfies $\tau^2 = I$.
2. **Coherent Spinor Lift Dichotomy (`EXACT_IDENTITY`):**
   - If the fibre lift $\widetilde{\mathcal{A}}$ is a $\mathrm{Pin}(1,3)/U(2)$ reflection ($\widetilde{\mathcal{A}}^2 = +I$, $\det = -1$), 2 geometric loops return both the sheet and the spinor.
   - If the fibre lift $\widetilde{\mathcal{A}} \in SU(2)$ is a nontrivial central lift ($\widetilde{\mathcal{A}}^2 = -I$, order 4), **2 geometric loops return to the initial sheet while multiplying the spinor by $-I$**; **4 geometric loops ($4\pi$)** are required for full spinorial return.
   - Thus, sheet exchange is **not** automatically a $2\pi$ rotation; it is a $\mathbb{Z}_2$ base/transverse deck map whose spinorial lift can be order 2 ($\mathrm{Pin}$) or order 4 ($SU(2)$).
