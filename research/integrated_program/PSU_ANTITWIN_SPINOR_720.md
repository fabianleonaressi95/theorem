# PSU_ANTITWIN_SPINOR_720 — 720° Spinor Periodicity, Order-4 Lifts & $[R^2, A_e]=0$

**Certificates:**  
- [`scripts/audits/spinor_720_and_supergolden_audit.py`](../../scripts/audits/spinor_720_and_supergolden_audit.py) (`EXACT_IDENTITY`)  
- `BBGN-Research/certificates/geom_bb_12_su2_deck_covariance.py` (`EXACT_CERTIFICATE` + `NUMERIC`)

## 1. Fundamental Spinor Identity (`EXACT_IDENTITY`)
For $U(\theta) = \exp\!\left(-\frac{i\theta}{2}\mathbf{n}\cdot\boldsymbol{\sigma}\right) = \cos(\theta/2)I - i\sin(\theta/2)(\mathbf{n}\cdot\boldsymbol{\sigma})$ ($\|\mathbf{n}\|=1$):
$$U(2\pi) = -I_2 \in Z(SU(2)), \qquad U(4\pi) = +I_2.$$
Via the double cover $SU(2) \to SO(3) \cong SU(2)/\{\pm I\}$, a $2\pi$ spatial rotation acts as $+I$ on vectors but $-I$ on spinors.

## 2. Strict Distinction: $R^2 = +I$ vs $R^2 = -I$
In the PSU–Anti-Twin framework ($\ell < 0$ PSU sheet, $\ell > 0$ Anti-Twin sheet, $\ell = 0$ matching locus), five operations must never be conflated:
1. Geometric sheet swap $\tau(x,y,\ell,\theta,s) = (x,y,\ell,\theta,-s)$ ($\tau^2 = I$).
2. Q6 vertex antipode $J(v) = 63 - v$ ($J^2 = I$).
3. Local gauge transformation $g_v \in G$.
4. Spinorial lift $\widetilde{\mathcal{A}} \in \mathrm{Spin}(1,3)$ or $SU(2)$.
5. **Fibre involution ($R^2 = +I$) vs order-4 central lift ($R^2 = -I$):**
   - When $(J_R\psi)(v) = R\psi(J(v))$ commutes with the $SU(2)$ covariant Laplacian $\Delta_A$, both forward ($A_{Je} = R^{-1}A_e^\dagger R$) and reverse ($A_{Je} = R A_e^\dagger R^{-1}$) edge conditions hold iff **$[R^2, A_e] = 0$** for all edges $e$.
   - If $R^2 = +I$ (e.g. $R = \sigma_x \in U(2)\setminus SU(2)$), $J_R^2 = +I$ is a genuine involution.
   - If $R^2 = -I$ (e.g. $R = i\sigma_3 \in SU(2)$), $J_R^2 = -I$ is a **central lift of order 4**, **not** an involution! Two applications return the geometric sheet but multiply the spinor by $-1$.
