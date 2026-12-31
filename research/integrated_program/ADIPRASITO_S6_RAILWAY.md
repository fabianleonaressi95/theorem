# ADIPRASITO_S6_RAILWAY — Track A ($d=4, M_3$) vs Track B ($d=7, S^6$)

**Certificate:** [`scripts/audits/adiprasito_s6_track_a_b_fh_audit.py`](../../scripts/audits/adiprasito_s6_track_a_b_fh_audit.py) (`EXACT_CERTIFICATE`)  
**Reference:** [`research/Q6_ADIPRASITO_9_2_TWO_TARGETS_AND_GATE_MATRIX_2026-12-09.md`](../Q6_ADIPRASITO_9_2_TWO_TARGETS_AND_GATE_MATRIX_2026-12-09.md)

## 1. Strict Separation of the Two Tracks

| Property | Track A ($d=4$) | Track B ($d=7$) |
|---|---|---|
| Ambient manifold | $M_3 = D(H) \cong \#^{129}(S^1 \times S^2)$ | $M_6 = D([0,1]^6) \cong S^6$ |
| Core / Skeleton | 3-subdivision of $Q_6$: $(448, 576)$, $\dim K=1$ | Cubical 2-skeleton $\Delta = C^{(2)}$, $\dim \Delta=2$ |
| Railway bound $\dim \le d/2-1$ | $1 \le 4/2 - 1 = 1$ ($k=2$) | $2 \le 7/2 - 1 = 2.5$ ($k=3$) |
| Conditions (5′)–(6′) | $H_0$-injectivity ($k-2=0$) | $H_0$ and $H_1$ injectivity ($k-2=1$, forcing $H_1=0$) |
| Nontrivial Lefschetz maps | $\ell^4: B^0\to B^4$, $\ell^2: B^1\to B^3$ | $\ell^7: B^0\to B^7$, $\ell^5: B^1\to B^6$, $\ell^3: B^2\to B^5$, $\ell: B^3\to B^4$ |
| Cubical/Simplicial $(f,h)$ | Core $\chi_K = -128$, cycle rank $129$ | $f_{\text{cub}}(D(C)) = (64, 192, 240, 160, 60, 12, 2)$, $\chi = 2$; simplicial 6-sphere $h$-vector Dehn–Sommerville symmetric |

**Non-transfer rule:** Track A $H_0$ gates do **not** certify Track B $H_1$ gates, and local link screens on $S^6$ do **not** construct the Track A handlebody métro. Global PL métro realization and SDRs remain `OPEN` on both tracks.
