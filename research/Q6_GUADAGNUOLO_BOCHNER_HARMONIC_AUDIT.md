# Audit Q6 rispetto ai lavori di Guadagnuolo, Borgi e collaboratori

**Data:** 2026-12-23  
**Base:** PR #1895 (`feat/q6-borgi-scientific-dossier`)  
**Riferimenti esterni verificati:**
- Guadagnuolo, F. M., Borgi, A., Thanou, D., & Liò, P. (2026). *A Bochner-Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion*. [arXiv:2610.28455v3](https://arxiv.org/abs/2610.28455).
- Guadagnuolo, F. M., Nurisso, M., Galluzzi, F., Allard, A., & Petri, G. (2026). *Harmonic Morphisms and Dynamical Invariants in Network Renormalization*. [arXiv:2604.08386v2](https://arxiv.org/abs/2604.08386).

## 1. Stato di implementazione e verifica su Q6

| Tema | Teoria Guadagnuolo et al. | Stato attuale su Q6 | Evidenza nel repository | Gap / Azione futura |
| :--- | :--- | :--- | :--- | :--- |
| **Bochner–Weitzenböck su cellular sheaves** | Split $L = B + F$ ($B$ PSD, $F$ diagonale a blocchi) (`2610.28455` Def. 3.1) | **IMPLEMENTATO** per blocchi di rango $r$ arbitrario | `src/q6_weitzenbock.py`, `src/q6_degree_one_cubical_weitzenboeck.py`, `src/q6_guadagnuolo_audit.py` | Estendere il test ai pesi appresi in `Sheaf-MPNN` |
| **Curvatura di Forman matriciale** | Blocchi diagonali $F_{ii}$ come curvatura locale | **VERIFICATO** su $Q_6$: piatto $\lambda_{\min}(F_1)=+2.0$, curvo $\lambda_{\min}(F_1) < 0$ | `audits/Q6_GUADAGNUOLO_AUDIT.json` | Collegare il profilo di Forman ai 240 quadrati vs 160 cubi |
| **Nucleo e olonomia** | Caratterizzazione di $\ker(L)$ tramite olonomia di ciclo | **VERIFICATO** su $Q_6$: piatto $\dim \ker(L_0)=r$, curvo generico $\ker(L_0)=\{0\}$ | `tests/test_q6_guadagnuolo_audit.py` | Classificare sottogruppi di $B_6$ con $\ker(L_0) \neq \{0\}$ |
| **Disuguaglianze di Cheeger & Random Walk** | Cheeger per sheaf e random walk anisotropi / Gremban | **OPEN** su $Q_6$ | &mdash; | Calcolare costante di Cheeger cellulare su $Q_6$ |
| **Conviction score su SNN addestrate** | Importanza nodale sotto interventi su modello congelato | **OPEN** su $Q_6$ | &mdash; | Applicabile dopo training di `Sheaf-MPNN` su benchmark |
| **Morfismi armonici & Rinormalizzazione** | Conformità orizzontale & *harmonic degree* (`2604.08386`) | **VERIFICATO** su proiezioni $Q_6 \to Q_k$ ($k=1..5$): molteplicità costante $1$, intertwining esatto | `src/q6_guadagnuolo_audit.py`, `tests/test_q6_guadagnuolo_audit.py` | Estendere a *sheaf harmonic morphisms* su celle 1D/2D |

## 2. Distinzione epistemica rigorosa

- **Teoria generale (`2610.28455`, `2604.08386`):** teoremi pubblicati su arXiv dagli autori citati su complessi cellulari/simpliciali e grafi generali; **non** dimostriamo automaticamente i loro teoremi tramite il solo audit su $Q_6$.
- **Certificati $Q_6$ nel repository:** verifiche numeriche ed esatte su $Q_6^{(2)}$ e $Q_6^{(3)}$ (`audits/Q6_GUADAGNUOLO_AUDIT.json`, `tests/test_q6_guadagnuolo_audit.py`).
- **Ricerca aperta:** disuguaglianze di Cheeger su $Q_6$, *conviction score* su modelli addestrati e morfismi armonici higher-order con fasci vettoriali.
