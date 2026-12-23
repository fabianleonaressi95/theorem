# T245 — Exact Archive Matrix Replay (`188D_FINAL_BUNDLE.zip` + `A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip`)

**Data:** 2026-12-23  
**Script:** `scripts/audits/t245_archive_matrix_replay.py`  
**Output JSON:** `reports/T245_ARCHIVE_MATRIX_REPLAY.json`  
**Test:** `tests/test_t245_archive_matrix_replay.py`, `tests/test_t245_fibonacci_q6_triplets.py`

## 1. Verifica degli Archivi Immutabili (`EXACT_CERTIFICATE`)

Entrambi i bundle sono stati verificati tramite `sha256sum` prima della lettura:

- `188D_FINAL_BUNDLE.zip`: `a2660035925a63e04e63ba2ccf15496fb2ef76be75dd3ad9c814977324b76aa2` (match esatto)
- `A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip`: `7ca0cdfeadbe1d693d4f776a5e22d957630b206b842f4b822f3afb578c488922` (match esatto)

## 2. Gruppo di Simmetria $D_8 \times C_2$ (`EXACT_CERTIFICATE`)

Dalle 48 permutazioni con segno di $O_h$ che preservano `X_Oh_reconstructed` (64 vertici), esattamente **16** preservano la matrice di adiacenza `Q6_adjacency`. La verifica algebrica esatta su `S_3x3` certifica che questo sottogruppo di ordine 16 è isomorfo a **$D_8 \times C_2$**:

- Ordine del gruppo: `16`
- Non abeliano: `True`
- Contiene l'inversione centrale $-I_3$: `True`
- Distribuzione degli ordini degli elementi: `{1: 1, 2: 11, 4: 4}`
- Identità chain-map $B D_g = T_g B$: verificata esattamente su interi per tutti i 16 elementi.

## 3. Risultati dei Quattro Problemi di Trasporto su $\mathbb{Q}$ (`EXACT_CERTIFICATE`)

Tutte le matrici IEEE-754 (`Q_tangent`, `J_A`, `J_B`, `X_Oh_reconstructed`) sono state convertite nei corrispondenti interi dyadici esatti (esponenti comuni: `Q_tangent = 64`, `J_AB = 64`, `X_Oh = 54`). Nessuna tolleranza floating-point è stata utilizzata.

| Problema | Equazione testata | Elementi riusciti | Elementi falliti | Primo testimone razionale ($g=0$, riga 3, col 0) |
| :--- | :--- | :---: | :---: | :--- |
| **nodal A &rarr; B** | $D_g Z_A = Z_B R_g$ | **0 / 16** | **16 / 16** | `-69606359529097956...728608 / 16006882481144033...57007` |
| **nodal B &rarr; A** | $D_g Z_B = Z_A R_g$ | **0 / 16** | **16 / 16** | `-62359881517424284...46112 / 25204074374290563...12457` |
| **edge A &rarr; B** | $T_g Y_A = Y_B R_g$ | **0 / 16** | **16 / 16** | `49450028476682185...12944 / 13584574189027895...10269` |
| **edge B &rarr; A** | $T_g Y_B = Y_A R_g$ | **0 / 16** | **16 / 16** | `17045145387911835...88040 / 16413196645777668...3152921` |

Tutti i 64 residui ($16 \times 4$), le matrici `R_g_exact` e i relativi testimoni razionali non nulli sono registrati in `reports/T245_ARCHIVE_MATRIX_REPLAY.json`. Il rango congiunto su $\mathbb{Q}$ di $[J_A \mid J_B]$ è esattamente **6**.

## 4. Classificazione Epistemica

- **`EXACT_CERTIFICATE`**: verifica SHA-256; struttura $D_8 \times C_2$ (ordine 16); identità $B D_g = T_g B$; tutti e quattro i test di trasporto $A \leftrightarrow B$ negativi ($0/16$) su $\mathbb{Q}$ con testimoni razionali esatti; rango congiunto $\operatorname{rank}_{\mathbb{Q}}([J_A \mid J_B]) = 6$.
- **`NUMERIC`**: autovalori in virgola mobile delle forme di Gram ristrette ($A$: `[0.5, 0.6, 0.7]`, $B$: `[0.8, 0.9, 1.0]`).
- **`OPEN`**: qualsiasi eventuale trasporto tra $A$ e $B$ sotto azioni non appartenenti al sottogruppo $D_8 \times C_2 < O_h$ che preserva `Q6_adjacency`, o interpretazioni fisiche/Anti-Twin al di fuori del sottospazio testato.

## 5. Riproduzione

```bash
python3 scripts/audits/t245_archive_matrix_replay.py \
  --rgs-bundle /path/to/188D_FINAL_BUNDLE.zip \
  --a13-bundle /path/to/A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip \
  --output reports/T245_ARCHIVE_MATRIX_REPLAY.json

T245_RGS_BUNDLE=/path/to/188D_FINAL_BUNDLE.zip \
T245_A13_BUNDLE=/path/to/A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip \
pytest -q tests/test_t245_archive_matrix_replay.py tests/test_t245_fibonacci_q6_triplets.py
```
