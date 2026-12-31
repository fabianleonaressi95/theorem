# FROLOV_KERR_PSU_ANTITWIN_MASTER — Rotating Black Holes, Möbius Monodromy & Sign Reversal

**Central Question:** Can the PSU–Anti-Twin sheet exchange ($\ell < 0 \leftrightarrow \ell > 0$) be realized as a coherent geometric transformation of a rotating Frolov/Kerr solution, and what survives on the spinor lift?

**Derived Answer (`PROVED` / `CONDITIONAL` / `OPEN`):**
1. **Model distinction (`EXACT_IDENTITY`):**
   - `GEOM-BB-10` uses Frolov's **2016 static charged regular black hole** ($A(r) = 1 - \frac{(2Mr-q^2)r^2}{r^4+(2Mr+q^2)\ell^2}$), which is **strictly even** in $\ell \mapsto -\ell$.
   - `KERR_FROLOV_PSU_ANTI_TWIN_BRIDGE_2026-12-13.md` uses the **Frolov–Pinedo Soto (FPS)** nonlocal Kerr–Schild metric ($g_{\mu\nu} = \eta_{\mu\nu} + \Phi l_\mu l_\nu$), which is **not** a solution of full nonlinear nonlocal gravity and is **not** a two-ended wormhole.
   - Standard **Kerr** ($a = J/M$) is the exact vacuum rotating benchmark. A unique rotating charged Frolov metric remains **`OPEN`**.
2. **Sign-reversal transformation (`EXACT_IDENTITY`):** In Boyer–Lindquist Kerr, $a \mapsto -a$ alone reverses $g_{t\phi}$ and $\Omega_H$ (changing physical $J$), whereas $(a, \phi) \mapsto (-a, -\phi)$ and $(t, \phi) \mapsto (-t, -\phi)$ are exact metric isometries. Thus PSU sheet swap $\ell \mapsto -\ell$ is **not** automatically $a \mapsto -a$.
3. **Möbius double cover (`EXACT_IDENTITY`):** Realizing the two-sheet swap via $\mathcal{M}_{\mathrm{PSU}} = ([0,1]\times F)/((1,x)\sim(0,\mathcal{A}x))$ requires both $\mathcal{A}^2 = I$ and **transverse coordinate reversal** ($\ell \mapsto -\ell$, $\det = -1$); otherwise it is merely two discrete swapped sectors, not a Möbius bundle.
4. **Spinor survival (`EXACT_IDENTITY`):** On the spinor lift, if $\widetilde{\mathcal{A}} \in SU(2)$ is a nontrivial central lift ($\widetilde{\mathcal{A}}^2 = -I$, order 4), **2 geometric loops return to the initial sheet ($\ell, s$) while the spinor acquires $-I$**, requiring **4 loops ($4\pi$)** for full spinorial return.

**Certificates:** `scripts/audits/BLACK_HOLE_PARITY_INVARIANTS.py`, `scripts/audits/KERR_FROLOV_SYMBOLIC_CERTIFICATE.py`, `scripts/audits/MOBIUS_KERR_SPINOR_CERTIFICATE.py`.  
**Companion Dossiers:** `KERR_SIGN_REVERSAL_AUDIT.md`, `FROLOV_KERR_TETRAD_CONNECTION_AUDIT.md`, `PSU_ANTITWIN_BLACK_HOLE_MATCHING.md`, `ROTATING_BLACK_HOLE_SPINOR_LIFT.md`, `MOBIUS_PSU_ANTITWIN_MONODROMY.md`, `MOBIUS_DOUBLE_COVER_SPINOR_LIFT.md`, `MOBIUS_KERR_FROLOV_MATCHING.md`.
