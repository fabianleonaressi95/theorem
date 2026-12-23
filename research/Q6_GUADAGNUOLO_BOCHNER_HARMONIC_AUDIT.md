# Audit Q6 rispetto ai lavori di Guadagnuolo, Borgi e collaboratori

**Data:** 2026-12-23  
**Base:** PR #1895 (`feat/q6-borgi-scientific-dossier`), PR #1896 e PR #1898  
**Riferimenti esterni verificati:**
- Guadagnuolo, F. M., Borgi, A., Thanou, D., & Liò, P. (2026). *A Bochner-Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion*. [arXiv:2610.28455v3](https://arxiv.org/abs/2610.28455).
- Guadagnuolo, F. M., Nurisso, M., Galluzzi, F., Allard, A., & Petri, G. (2026). *Harmonic Morphisms and Dynamical Invariants in Network Renormalization*. [arXiv:2604.08386v2](https://arxiv.org/abs/2604.08386).

## 1. Stato tecnico verificato su Q6

| Modulo / Tema | Teoria Guadagnuolo et al. | Stato corretto su Q6 | Evidenza nel repository | Limiti / Prossimi passi |
| :--- | :--- | :--- | :--- | :--- |
| **Bochner–Weitzenböck su cellular sheaves** | Split $L = B + F$ ($B$ PSD, $F$ diagonale a blocchi, `2610.28455` Def. 3.1) | **NUMERIC / VERIFIED ON Q6** | `src/q6_weitzenbock.py`, `src/q6_guadagnuolo_audit.py` | Testato ai gradi 0, 1, 2 su $Q_6$ |
| **Curvatura di Forman matriciale** | Blocchi diagonali $F_{ii}$ come curvatura locale | **NUMERIC / VERIFIED ON Q6** | `audits/Q6_GUADAGNUOLO_AUDIT.json` | Piatto $\lambda_{\min}(F_1)=+2.0$; curvo $O(2)$ $\lambda_{\min}(F_1)=-4.5687$ |
| **Nucleo e olonomia** | Caratterizzazione di $\ker(L)$ tramite olonomia | **NUMERIC / VERIFIED ON TESTED CASES** | `tests/test_q6_guadagnuolo_audit.py` | Piatto $r=2$: $\ker(L_0)=2$; curvo generico $O(2)$: $\ker(L_0)=\{0\}$ |
| **Cheeger & Frustrazione** | Teoremi 4.2–4.4: coefficienti di anisotropia, grafo companion, sincronizzazione $O(d)$ e $\mathbb{S}^{d-1}$ | **PARTIAL / OPEN** | `cheeger_frustration_audit` | Verificati spettro in $[0,2]$ e bound di Rayleigh con BFGS; mancano Teoremi 4.2–4.4 completi e sincronizzazione $O(d)$ |
| **Random Walk di Gremban generalizzato** | $P_{vu}=D_v^{-1/2}M_{vu}D_v^{-1/2}$, $p_{vu}(\xi)=\xi^\top P_{vu}\xi$ su $V\times\mathbb{S}^{d-1}$ | **NUMERIC / VERIFIED ON Q6** (isotropo e anisotropo `GL(2)`) | `anisotropic_gremban_walk_audit`, `tests/test_q6_guadagnuolo_audit.py` | Verificata normalizzazione a $3.1\times 10^{-15}$ su `GL(2)` anisotropo; analisi tempi di mixing `OPEN` |
| **Conviction score & Forman profile** | $c_t(u)=\|X_t[u]\|_F$ sotto interventi su SNN congelata (`2610.28455` Sez. 6) | **NUMERIC / SYNTHETIC** | `train_q6_sheaf_mpnn_conviction_audit` | Task sintetico 1-layer su $Q_6$ (non replica di benchmark esterni); trasporti $SO(2)$ danno Forman nullo al grado 0 |
| **Morfismi armonici ($Q_6 \to Q_k$)** | Conformità orizzontale & intertwining random walk (`2604.08386`) | **VERIFIED ON TESTED PROJECTIONS** ($k=1..5$) | `harmonic_morphism_audit`, `random_partition_conformality_audit` | Coperti tutti $k=1..5$; conservazione esplicita di probabilità di primo ingresso su domini con bordo `OPEN` |
| **Higher-order sheaf morphisms** | Estensione a celle 1D/2D con fasci vettoriali | **OPEN** | &mdash; | Da formulare |

## 2. Distinzione epistemica e limiti residui

- **Teoria generale (`2610.28455`, `2604.08386`):** teoremi pubblicati su arXiv dagli autori citati su complessi cellulari/simpliciali e grafi generali; questo audit **non** dimostra i loro teoremi generali tramite il solo controllo su $Q_6$.
- **Limiti strutturali su PR #1895:** (i) la covarianza `GL(r)` con metrica trasportata è dimostrata operativamente al grado 0; (ii) il filtro di Chebyshev in `src/q6_sheaf_mpnn_prototype.py` è un'espansione polinomiale standard (senza damping di Jackson); (iii) `sheaf_mpnn_layer` è un prototipo di propagazione a singolo strato.
- **Distinzione piatto vs curvo:** il fascio piatto soddisfa $D_{k+1}D_k = 0$ (complesso di cocatene); la connessione curva `from_edge_transports` con olonomia non banale ha $D_1 D_0 \neq 0$ (difetto di curvatura, non un complesso di cocatene standard).
- **Parti ancora `OPEN`:** verifica completa dei Teoremi 4.2–4.4 (anisotropia, grafo companion, sincronizzazione $O(d)$), tempi di mixing del walk anisotropo, profilo di Forman non banale su modelli `GL(r)` addestrati su benchmark reali, probabilità di primo ingresso per morfismi armonici e *higher-order sheaf morphisms*.
