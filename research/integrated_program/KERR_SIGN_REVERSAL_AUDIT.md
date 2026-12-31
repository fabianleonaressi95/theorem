# KERR_SIGN_REVERSAL_AUDIT — Boyer–Lindquist Symmetries & Parity Table

**Certificate:** [`scripts/audits/BLACK_HOLE_PARITY_INVARIANTS.py`](../../scripts/audits/BLACK_HOLE_PARITY_INVARIANTS.py) (`EXACT_IDENTITY`)

## 1. Transformations of $(t, r, \theta, \phi, a, J)$
For $\Sigma = r^2 + a^2\cos^2\theta$, $\Delta = r^2 - 2Mr + a^2$, $a = J/M$:
- $a \mapsto -a$ (alone): flips $g_{t\phi} \mapsto -g_{t\phi}$ and $\Omega_H \mapsto -\Omega_H$ (changes physical angular momentum $J \mapsto -J$; **not** an isometry of the same spacetime unless paired with $\phi \mapsto -\phi$).
- $(a, \phi) \mapsto (-a, -\phi)$: exact metric isometry ($g_{t\phi}\,dt\,d\phi$ invariant).
- $(t, \phi) \mapsto (-t, -\phi)$ (at fixed $a$): exact metric isometry preserving orientation of $dt\wedge d\phi$ ($T$-$\Phi$ symmetry).
- $t \mapsto -t$ (alone): reverses $g_{t\phi}\,dt\,d\phi$ (equivalent to $a \mapsto -a$ in static/stationary sense).

## 2. Parity Table under $(\ell, a) \mapsto (-\ell, -a)$ vs $(\ell, a) \mapsto (-\ell, +a)$

| Quantity | Formula | Under $a \mapsto -a$ | Under $(t,\phi)\mapsto(-t,-\phi)$ | Status |
|---|---|---|---|---|
| Horizons $r_\pm$ | $M \pm \sqrt{M^2-a^2}$ | **EVEN** | **EVEN** | `EXACT_IDENTITY` |
| Surface gravity $\kappa_+$ | $(r_+-r_-)/(2(r_+^2+a^2))$ | **EVEN** | **EVEN** | `EXACT_IDENTITY` |
| Hawking temp $T_H$ | $\kappa_+/(2\pi)$ | **EVEN** | **EVEN** | `EXACT_IDENTITY` |
| Horizon area / Entropy | $4\pi(r_+^2+a^2)$ | **EVEN** | **EVEN** | `EXACT_IDENTITY` |
| Horizon angular vel. $\Omega_H$ | $a/(2Mr_+)$ | **ODD** | **ODD** (coordinate sense) | `EXACT_IDENTITY` |
| Kretschmann scalar $K$ | $48M^2(r^2-a^2c^2)(r^4-14a^2r^2c^2+a^4c^4)/\Sigma^6$ | **EVEN** | **EVEN** | `EXACT_IDENTITY` |
| Pontryagin density ${}^*RR$ | $\propto a\cos\theta (\dots)$ | **ODD** | **EVEN** (if $\theta$ fixed) | `EXACT_IDENTITY` |
| Static Frolov 2016 $A(r)$ | $1 - \frac{(2Mr-q^2)r^2}{r^4+(2Mr+q^2)\ell^2}$ | N/A | **EVEN** in $\ell\mapsto-\ell$ | `EXACT_IDENTITY` |
| Nieh–Yan $J = e_a\wedge T^a$ | Axial torsion dependent | Depends on $\omega^{ab}$ | Depends on orientation | `OPEN` |
