# Dossier di Confronto Matematico: Q6, Settori Anisotropi A/B, Bochner–Weitzenböck e Morfismi Armonici

**Destinatari:** Alessio Borgi, Francesco Maria Guadagnuolo  
**Repository:** `fabianleonaressi95/theorem`  
**Data:** 2026-12-23  
**Riferimenti esterni verificati:**
- Borgi, A., Silvestri, F., & Liò, P. (2026). *Polynomial Neural Sheaf Diffusion: A Spectral Filtering Approach on Cellular Sheaves*. [arXiv:2512.00242](https://arxiv.org/abs/2512.00242).
- Borgi, A., et al. (2026). *Sheaf-MPNN: A Library for Sheaf Neural Networks as Message Passing*. [arXiv:2611.04670](https://arxiv.org/abs/2611.04670).
- Guadagnuolo, F. M., Borgi, A., Thanou, D., & Liò, P. (2026). *A Bochner–Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion*. [arXiv:2610.28455v3](https://arxiv.org/abs/2610.28455).
- Guadagnuolo, F. M., Nurisso, M., Galluzzi, F., Allard, A., & Petri, G. (2026). *Harmonic Morphisms and Dynamical Invariants in Network Renormalization*. [arXiv:2604.08386v2](https://arxiv.org/abs/2604.08386).

---

## 1. Sintesi Scientifica

Presentiamo una catena di risultati verificati sul complesso cubico 6-dimensionale **$Q_6$** (64 vertici, 192 archi, 240 quadrati, 160 cubi) e su due settori tridimensionali anisotropi **A** e **B** estratti dagli archivi del repository (`188D_FINAL_BUNDLE.zip` e `A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip`).

Il risultato centrale è che **A e B non sono equivalenti sotto il gruppo di simmetria $D_8 \times C_2 < O_h$ che preserva l'adiacenza di $Q_6$** (certificato esatto su $\mathbb{Q}$), e che la loro distinzione emerge in modo netto nella **ripartizione di Hodge tra componente esatta (gradiente) e co-esatta (rotore)**, nella **decomposizione a blocchi Bochner–Forman di grado 1** e nelle **aggregazioni dinamiche su $Q_6 \to Q_3$**, pur presentando autovalori totali $L_1$ molto vicini.

---

## 2. Distinzione Centrale: Connessione Curva vs Complesso Piatto

1. **Connessione curva `R_SO3` (`NUMERIC`):**
   Costruendo il vero operatore covariante trasportato lungo il bordo delle 240 facce $D_1^{\text{cov}}$, si verifica che la connessione `R_SO3` dell'archivio è **curva**:
   $$\|D_1^{\text{cov}} D_0^{\text{cov}}\|_F = 17.689538090379866 = \|\text{difetto di olonomia sui 240 quadrati}\|_F.$$
   Di conseguenza, l'operatore $\Delta_1 = D_0^{\text{cov}} (D_0^{\text{cov}})^T + (D_1^{\text{cov}})^T D_1^{\text{cov}}$ è una matrice simmetrica semidefinita positiva di **connessione curva**, **non** il Laplaciano di Hodge di un complesso di cocatene piatto.

2. **Complesso piatto pesato coerente (`EXACT_CERTIFICATE`):**
   Sostituendo `R_SO3` con il fascio piatto pesato coerente $D_{0,\text{fw}} = W^{1/2} D_{0,\text{flat}}$ e $D_{1,\text{fw}} = D_{1,\text{flat}} W^{-1/2}$ (dove $W = \operatorname{diag}(w_e) \otimes I_3$), l'identità di cocatena
   $$D_{1,\text{fw}} D_{0,\text{fw}} = 0$$
   vale **esattamente nell'anello simbolico $\mathbb{Q}(s_0, \dots, s_{191})$** ($s_e = \sqrt{w_e}$) per qualsiasi scelta di pesi positivi $w_e > 0$ (`reports/T245_EXACT_FLAT_WEIGHTED_CERT.json`).

3. **Decomposizione a blocchi vs Curvatura di Forman (Def. 3.1 vs Eq. (3.4)):**
   La procedura `A = B + F` applicata al grado 1 (`_fast_block_bochner`) implementa la **Definizione 3.1** di Guadagnuolo–Borgi (`arXiv:2610.28455v3`). Nel caso piatto pesato ($D_1 D_0 = 0$) essa agisce su un vero complesso di cocatene su $Q_6^{(2)}$; tuttavia, l'identificazione completa con i teoremi di curvatura di Forman su complessi simpliciali/poliedrali generali (Eq. (3.4) e Teorema di Bochner) resta da verificare ipotesi per ipotesi sul caso cubico pesato. Pertanto la chiamiamo **firma di curvatura del modello a blocchi Q6**.

---

## 3. Confronto Quantitativo tra Settore A e Settore B (`NUMERIC`)

| Grandezza | Settore A | Settore B | Nota |
| :--- | :---: | :---: | :--- |
| **Autovalori gen. $L_1$ totale** | `[6.6370, 7.0434, 7.4342]` | `[6.5655, 7.0558, 7.4153]` | Spettri totali molto vicini |
| **Autovalori gen. grad ($D_0 D_0^T$)** | `[2.8419, 2.8983, 3.2469]` | `[2.8968, 3.5641, 3.6963]` | B più carico su gradiente |
| **Autovalori gen. curl ($D_1^T D_1$)** | `[3.4274, 4.1461, 4.5540]` | `[3.4258, 3.6630, 3.7907]` | A più carico su rotore |
| **Rapporto traccia curl / grad** | **`1.3494`** | **`1.0711`** | **Forte separazione Hodge** |
| **$\lambda_{\min}(B_{1,\text{fw}})$ (complesso piatto)** | `32.4063` | `29.6150` | Parte Bochner PSD |
| **$\lambda_{\min}(F_{1,\text{fw}})$ (complesso piatto)** | `-126.4398` | `-147.9869` | Firma a blocchi $F_1$ |
| **$\operatorname{tr}(F_{1,\text{fw}})$ (complesso piatto)** | `-50926.93` | `-52347.87` | Conserva separazione A/B |
| **Difetto intertwining $Q_6 \to Q_3$ `(0,1,2)`** | `2.3479` | `2.3547` | Aggregazione approssimata |
| **Difetto intertwining $Q_6 \to Q_3$ `(3,4,5)`** | `1.0701` | `0.9538` | (non pesato = `0.0` esatto) |
| **Gap spettrale walk anisotropo $\Delta_B$** | `0.1137` | `0.1096` | Spettro in $[0, 2]$ |
| **Frustrazione $\eta_B$ su $\mathbb{S}^2$ (BFGS)** | `0.1003` | `0.1303` | Upper bound numerico |
| **Hitting time antipodale (mediana)** | `71.0` | `82.0` | Walk su $V(Q_6) \times \mathbb{S}^2$ |

---

## 4. Tabella Epistemica Completa (`EXACT_CERTIFICATE` / `NUMERIC` / `OPEN`)

| Risultato / Componente | Classificazione | Evidenza / File |
| :--- | :---: | :--- |
| SHA-256 di `188D_FINAL_BUNDLE.zip` e `A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip` | **`EXACT_CERTIFICATE`** | `reports/T245_ARCHIVE_MATRIX_REPLAY.json` (PR #1900) |
| Sottogruppo di adiacenza $Q_6$: ordine 16, isomorfo a $D_8 \times C_2$ | **`EXACT_CERTIFICATE`** | `scripts/audits/t245_archive_matrix_replay.py` (PR #1900) |
| Non-trasporto $A \leftrightarrow B$ su tutti i 16 elementi (nodal & edge, 64 testimoni razionali) | **`EXACT_CERTIFICATE`** | `reports/T245_ARCHIVE_MATRIX_REPLAY.json` (PR #1900) |
| Ricostruzione $D_0, D_1$ sugli archi d'archivio ($D_1 D_0 = 0$) e matrici $G_s, K_s$ su $\mathbb{Q}$ | **`EXACT_CERTIFICATE`** | `reports/T245_FEEC_AB_SPECTRAL_COMPARISON.json` (PR #1901) |
| Identità simbolica $D_{1,\text{fw}} D_{0,\text{fw}} = 0$ su $\mathbb{Q}(s_0,\dots,s_{191})$ | **`EXACT_CERTIFICATE`** | `reports/T245_EXACT_FLAT_WEIGHTED_CERT.json` |
| Proiezioni non pesate $Q_6 \to Q_k$ ($k=1..5$): conformità orizzontale & intertwining `0.0` | **`EXACT_CERTIFICATE`** | `src/q6_guadagnuolo_audit.py` (PR #1896/#1899) |
| Spettri generalizzati FEEC & rapporto curl/grad ($\rho_A=1.3494$, $\rho_B=1.0711$) | **`NUMERIC`** | `reports/T245_FEEC_AB_SPECTRAL_COMPARISON.json` (PR #1901) |
| Curvatura `R_SO3`: $\|D_1^{\text{cov}} D_0^{\text{cov}}\|_F = \|\text{olonomia}\|_F = 17.6895$ | **`NUMERIC`** | `reports/T245_FEEC_SHEAF_VALIDATION.json` (PR #1903) |
| Firme a blocchi $B_{1,\text{fw}}, F_{1,\text{fw}}$ per A e B | **`NUMERIC`** | `reports/T245_FEEC_SHEAF_VALIDATION.json` (PR #1903) |
| Difetti di intertwining $Q_6 \to Q_3$ per walk pesati A/B (aggregazione approssimata) | **`NUMERIC`** | `reports/T245_FEEC_SHEAF_VALIDATION.json` (PR #1903) |
| Walk anisotropo $P_{vu}$ su $V(Q_6)\times \mathbb{S}^2$, frustrazione $\eta_B$ e hitting time | **`NUMERIC`** | `reports/T245_AB_BOCHNER_HARMONIC_ANISOTROPY.json` (PR #1902) |
| Verifica completa dei Teoremi di Cheeger 4.2–4.4 (anisotropia, grafo companion, sync $O(3)$) | **`OPEN`** | &mdash; |
| Identificazione rigorosa tra decomposizione a blocchi su $Q_6^{(2)}$ pesato e Eq. (3.4) di Forman | **`OPEN`** | &mdash; |
| Costruzione di mappe di coarse-graining pesate che minimizzino il difetto di intertwining su A/B | **`OPEN`** | &mdash; |
