# MOBIUS_DOUBLE_COVER_SPINOR_LIFT — Double Cover & Order-4 Spinor Holonomy

**Certificate:** [`scripts/audits/MOBIUS_KERR_SPINOR_CERTIFICATE.py`](../../scripts/audits/MOBIUS_KERR_SPINOR_CERTIFICATE.py) (`EXACT_IDENTITY`)

1. **Double-Cover Structure:** The projection $\pi: \mathcal{M}_{\mathrm{PSU}} \to S^1$ has a double cover $\widetilde{\mathcal{M}} \to \mathcal{M}_{\mathrm{PSU}}$ trivializing the transverse reversal $\ell \mapsto -\ell$.
2. **Spinor Bundle over $\mathcal{M}_{\mathrm{PSU}}$ (`EXACT_IDENTITY` / `CONDITIONAL`):**
   - A spin structure on a non-orientable Möbius-type bundle requires a **$\mathrm{Pin}^\pm$** structure (since transition functions lie in $O(n)\setminus SO(n)$ with $\det = -1$).
   - Under $\mathrm{Pin}^+$ ($\widetilde{\mathcal{A}}^2 = +I$), the spinor returns after 2 base loops.
   - Under $\mathrm{Pin}^-$ or an $SU(2)$ central lift ($\widetilde{\mathcal{A}}^2 = -I$), 2 base loops return to the initial sheet with spinor sign $-1$, and 4 base loops ($4\pi$) restore the spinor.
3. **Link to Pellis $SU(2)$ & Rizzo Transport:** Reproduces the exact $[R^2, A_e]=0$ compatibility condition (`GEOM-BB-12`), where $R^2 = -I$ is an order-4 central lift (`OPEN` on real RGS–PRISM and Lorentzian cap-0/cap-7 data).
