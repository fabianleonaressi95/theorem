# FROLOV_KERR_TETRAD_CONNECTION_AUDIT — Coframes, Levi-Civita vs Riemann–Cartan

**Certificate:** [`scripts/audits/KERR_FROLOV_SYMBOLIC_CERTIFICATE.py`](../../scripts/audits/KERR_FROLOV_SYMBOLIC_CERTIFICATE.py) (`EXACT_IDENTITY`)

1. **Exact Kerr Orthonormal Coframe (`EXACT_IDENTITY`):**
   $$e^0 = \sqrt{\frac{\Delta}{\Sigma}}(dt - a\sin^2\theta\,d\phi),\quad e^1 = \sqrt{\frac{\Sigma}{\Delta}}dr,\quad e^2 = \sqrt{\Sigma}\,d\theta,\quad e^3 = \frac{\sin\theta}{\sqrt{\Sigma}}\big((r^2+a^2)d\phi - a\,dt\big).$$
   Verified symbolically: $e^T \eta e = g_{\mathrm{BL}}$ identically for $\eta = \operatorname{diag}(-1,1,1,1)$.
2. **Behavior under Sheet Swap:**
   - Reversing $e^1 \mapsto -e^1$ (transverse normal $\ell \mapsto -\ell$) preserves $g = \eta_{ab}e^a\otimes e^b$ while flipping the orientation $\operatorname{vol}_4 = e^0\wedge e^1\wedge e^2\wedge e^3 \mapsto -\operatorname{vol}_4$ and reversing axial quantities.
   - Reversing $a \mapsto -a$ flips the frame-dragging off-diagonal terms in $e^0, e^3$.
3. **Levi-Civita vs Riemann–Cartan:** In Levi-Civita ($T^a=0$), $\omega^a{}_b(e)$ is uniquely fixed by $de^a + \omega^a{}_b\wedge e^b = 0$. In Riemann–Cartan ($T^a \neq 0$), $\omega^a{}_b = \omega^a{}_b(e) + K^a{}_b$ carries independent axial/tensor contorsion $K^a{}_b$, which must be specified before claiming Nieh–Yan axial flux (`OPEN`).
