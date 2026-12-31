# MOBIUS_PSU_ANTITWIN_MONODROMY — Mapping Torus & Transverse Reversal

**Certificate:** [`scripts/audits/MOBIUS_KERR_SPINOR_CERTIFICATE.py`](../../scripts/audits/MOBIUS_KERR_SPINOR_CERTIFICATE.py) (`EXACT_IDENTITY`)

1. **Mapping Torus Construction:**
   $$\mathcal{M}_{\mathrm{PSU}} = ([0,1]\times F) \big/ \big((1,x) \sim (0,\mathcal{A}x)\big),$$
   where $F$ is the geometric fibre with transverse coordinate $\ell\in\mathbb{R}$ and sheet label $s\in\{\pm 1\}$, and $\mathcal{A}(\ell, s) = (-\ell, -s)$.
2. **Why Transverse Reversal Is Essential:**
   - $\mathcal{A}^2 = I$: 1 loop around $[0,1]/\{0\sim 1\}$ swaps sheets ($s\mapsto -s$) and reverses the transverse coordinate ($\ell\mapsto -\ell$); 2 loops restore $(\ell, s)$.
   - Because $\det(\partial(\ell', x_\perp)/\partial(\ell, x_\perp)) = -1$, $\mathcal{M}_{\mathrm{PSU}}$ is genuinely **non-orientable** (a Möbius bundle), unlike a mere discrete swap $s\mapsto -s$ at fixed $\ell$.
3. **Compatibility with `GEOM-BB-12` & `Q6`:** Matches `GEOM-BB-12` coordinates $X=(x,y,\ell,\theta,s)$ with $M(\theta,s)=(\theta+2\pi,-s)$, while keeping the combinatorial $Q_6$ involution $J(v)=63-v$ distinct until a physical 4D bundle map is proved (`OPEN`).
