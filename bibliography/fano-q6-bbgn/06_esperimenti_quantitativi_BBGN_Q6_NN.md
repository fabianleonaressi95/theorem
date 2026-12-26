# Dossier Quantitativo: Efficienza Parametrica, Ablation, Oversmoothing e Limiti della Rete BBGN–Q6

**Script riproducibile:** `scripts/audits/q6_bbgn_fano_sheaf_ablation_bench.py` (5 seed: `202601..202605`, IC 95%)  
**Output JSON certificato:** `audits/Q6_BBGN_FANO_SHEAF_BENCHMARK.json`  
**Audit dati reali preesistente:** `audits/Q6_SHEAF_GAZEBASEVR.json` (24 soggetti, split *participant-held-out* 17 train / 7 test, nessun leakage tra finestre adiacenti)

**Regola epistemica:** tutti i risultati riportati sono **NUMERIC** sui benchmark dichiarati; vengono documentati esplicitamente sia i vantaggi strutturali sia i regimi in cui la rete BBGN–Q6 **non supera o peggiora** rispetto alle baseline.

---

## 1. Conteggio Esatto di Parametri e Operazioni (Stalk $d = 4$, $N = 64$ nodi, $E = 192$ spigoli)

| Layer / Modulo | Formula parametrica | Parametri ($d=4$) | MACs / sample ($d=4$) | Riduzione vs Non Vincolato |
|---|---|---:|---:|---:|
| **Lineare $64\times 64$ non vincolato** | $64^2 d^2$ | $65{,}536$ | $65{,}536$ | — |
| **Partizione $1 \oplus 7 \oplus 7 \oplus 49$** | $(1^2+7^2+7^2+49^2)d^2$ | $40{,}000$ | $40{,}000$ | **$-39.0\%$** |
| **Equivarianza $GL(3,2)_{\text{diag}}$** | $11\,d^2$ | **$176$** | $2{,}032$ (fattorizzato) | **$-99.73\%$** |
| **Circolante di Singer $C_7$** | $29\,d^2$ | **$464$** | $12{,}560$ | **$-99.29\%$** |
| **Sheaf NSD libero ($192$ spigoli)** | $192\,d^2$ | $3{,}072$ | $6{,}144$ | — (baseline sheaf) |
| **Riduzione antipodale $C$ ($96$ coppie)** | $96\,d^2$ | **$1{,}536$** | $6{,}144$ | **$-50.0\%$** vs NSD |
| **Dualità punto–retta $M_{\text{Fano}}$** | $0$ (fissa su $\mathbb{F}_2$) | **$0$** | $84$ addizioni ($21d$) | $-100\%$ parametri |

**Teorico vs Empirico:** la riduzione parametrica ($-99.73\%$ con $GL(3,2)$, $-50.0\%$ sugli spigoli con $C$) è **esatta per costruzione** (Teorema di Schur / decomposizione isotypic); l'utilità predittiva dipende invece dal regime del task.

---

## 2. Regime A (Favorevole: Segnale Eterofilo + Exchange-Odd + Fano-Duale, $L = 4$) vs Regime B (Controllo Negativo: Segnale Omofilo Pari, $L = 4$)

Valori `media ± IC95%` su 5 seed (`240` campioni: `120` train, `60` val calibrazione temperatura, `60` test).

| Modello | Regime A: Acc | Regime A: NLL | Regime A: ECE | Regime B (Neg. Ctrl): Acc | Regime B: NLL | Latenza (ms) |
|---|---:|---:|---:|---:|---:|---:|
| **MLP** | **$0.780 \pm 0.056$** | $0.433$ | $0.081$ | $0.777 \pm 0.042$ | $0.488$ | $3.06$ |
| **Gated Markov M3** | **$0.780 \pm 0.057$** | $0.430$ | $0.089$ | $0.780 \pm 0.036$ | $0.483$ | — |
| **GCN** (fascio banale) | $0.703 \pm 0.063$ | $0.580$ | $0.055$ | $0.860 \pm 0.022$ | $0.319$ | $5.78$ |
| **Hodge-GNN** | $0.703 \pm 0.053$ | $0.614$ | $0.106$ | **$0.913 \pm 0.022$** | $0.308$ | — |
| **NSD ($O(d)$ libero)** | $0.690 \pm 0.053$ | $0.561$ | $0.105$ | $0.583 \pm 0.045$ | $0.656$ | — |
| *Abl: Partizione $1+7+7+49$* | $0.703 \pm 0.071$ | $0.544$ | $0.070$ | $0.630 \pm 0.038$ | $0.656$ | — |
| *Abl: Equiv. $GL(3,2)$* | $0.703 \pm 0.053$ | $0.584$ | $0.101$ | $0.603 \pm 0.072$ | $0.666$ | — |
| *Abl: Dualità $M_{\text{Fano}}$* | $0.653 \pm 0.060$ | $0.613$ | $0.075$ | $0.597 \pm 0.088$ | $0.647$ | — |
| *Abl: Antipodale ($96$ coppie)* | $0.680 \pm 0.100$ | $0.588$ | $0.117$ | $0.690 \pm 0.099$ | $0.581$ | — |
| **BBGN–Q6 Full** (pesi fissi non appresi) | $0.680 \pm 0.041$ | $0.628$ | $0.106$ | $0.650 \pm 0.073$ | $0.637$ | $5.62$ |
| *Shuffled-Label Control* | $0.453 \pm 0.073$ | $0.711$ | $0.092$ | $0.507 \pm 0.071$ | $0.703$ | $6.43$ |

---

## 3. Sweep di Profondità e Oversmoothing (Regime A, $L \in \{1, 2, 4, 8, 16\}$)

| Profondità $L$ | GCN Acc | GCN $E_{\text{Dir}}$ | Hodge-GNN Acc | Hodge-GNN $E_{\text{Dir}}$ | NSD Acc | NSD $E_{\text{Dir}}$ | BBGN–Q6 Acc | BBGN–Q6 $E_{\text{Dir}}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **4** | $0.703$ | $2.0375$ | $0.703$ | $0.5042$ | $0.690$ | $12.696$ | $0.680$ | $9.4865$ |
| **8** | $0.660$ | $0.3299$ | $0.647$ | $0.0335$ | $0.723$ | $1.550$ | $0.660$ | $1.3124$ |
| **16** | $0.620$ | $0.0073$ | **$0.473$** | **$7.98\times 10^{-5}$** | $0.650$ | $0.0669$ | $0.630$ | **$0.2016$** |

---

## 4. Audit GazeBaseVR (`audits/Q6_SHEAF_GAZEBASEVR.json` — Split 17/7 per Soggetto)

- **Provenienza e leakage**: il preprocessing riusa lo split *participant-held-out* 17 train / 7 test su 24 soggetti (nessun leakage tra finestre adiacenti). Lo zip grezzo esterno non è presente nella sandbox, ma il JSON certificato nel repository documenta:
  - `marginal_M1`: acc `0.2873` (`[0.2374, 0.3379]`), log-loss `1.6080`
  - `gated_markov_M3`: acc `0.5168` (`[0.4302, 0.6152]`), log-loss `0.9048`
  - `dynamic_sheaf_M4` (ridge): acc `0.5759`, log-loss `3.7084` (non calibrata)
  - `M4_state_only_ablation` (solo etichette discrete $Q_6$, senza $(h,v)$ continue): **acc `0.5168`** — **identica a `gated_markov_M3`**!
  - `M4_softmax_ce` (con feature $(h,v)$ continue + CE calibrata): acc `0.6432`, log-loss `0.8886`.

---

## 5. Risultati Positivi, Risultati Negativi e Raccomandazione Sui Vincoli

### Risultati positivi documentati
1. **Resistenza all'oversmoothing ($L = 16$)**: in Regime A, `Hodge_GNN` collassa al livello casuale (`0.473`, $E_{\text{Dir}} = 7.98\times 10^{-5}$) e `GCN` scende a `0.620` ($E_{\text{Dir}} = 7.33\times 10^{-3}$), mentre `BBGN_Q6_Full` conserva un'energia di Dirichlet pari a **$0.2016$** (**27×** rispetto a GCN, **2500×** rispetto a Hodge-GNN) e accuratezza `0.630`.
2. **Compressione parametrica esatta**: $GL(3,2)$ riduce il layer lineare da $65{,}536$ a $176$ parametri ($-99.73\%$); l'involuzione antipodale $C$ dimezza i parametri di trasporto sugli spigoli ($1{,}536$ vs $3{,}072$, $-50.0\%$).

### Risultati negativi e limiti documentati
1. **Pesi non appresi vs MLP/M3 (Regime A, $L=4$)**: con mappe di restrizione $SO(2)\times SO(2)$ campionate e **non ottimizzate via gradiente**, `BBGN_Q6_Full` (`0.680 ± 0.041`) **non batte** `MLP` (`0.780 ± 0.056`) né `Gated_Markov_M3` (`0.780 ± 0.057`). La sola struttura fissa di Fano/antipodale non sostituisce l'apprendimento end-to-end delle mappe di restrizione.
2. **Danno su segnali omofili pari (Regime B)**: quando il segnale è omofilo e simmetrico rispetto a $C$ e $S$, i vincoli *signed/exchange-odd* **danneggiano** l'accuratezza di **21–26 punti percentuali** (`BBGN_Q6_Full` `0.650`, `NSD_Od_free` `0.583` vs `Hodge_GNN` `0.913` e `GCN` `0.860`).
3. **GazeBaseVR**: l'ablation `M4_state_only_ablation` (`0.5168` = `M3`) dimostra che senza le feature continue $(h,v)$, la sola codifica discreta $Q_6$ non produce guadagno predittivo.

### Raccomandazione motivata
- **Mantenere**: (1) la partizione $1+7+7+49$ e la riduzione antipodale $C$ ($192 \to 96$ coppie) come parametrizzazione compatta; (2) la coppia di operatori $H_0 = B_0 + F_0$ e $L_1 = D_0 D_0^T + D_1^T D_1$ quando il segno dell'accoppiamento (omofilo vs eterofilo) è **appreso dai dati** (es. angoli $\theta_e$ apprendibili invece che segno forzato $-1$).
- **Rimuovere / rendere condizionale**: il segno eterofilo forzato (*exchange-odd* hard-coded) sui compiti omofili o privi di simmetria antipodale, perché degrada severamente le prestazioni in Regime B.

---

## 6. Ablation Controllata sul Segno: Fisso vs Selezionato su Validazione vs Apprendibile

**Script riproducibile:** `scripts/audits/q6_bbgn_sign_ablation_controlled.py`  
**Output JSON:** `audits/Q6_BBGN_SIGN_ABLATION.json`  
**Condizioni identiche:** 5 seed (`202601..202605`), split `120 / 60 / 60`, stalk $d=4$, riduzione antipodale a $96$ coppie, stessa testa ridge + calibrazione temperatura.

| Profondità & Regime | Variante | Acc (`media ± IC95%`) | NLL | $E_{\text{Dir}}$ | Segno / $\gamma$ appreso o selezionato |
|---|---|---:|---:|---:|---|
| **$L=4$, Regime A** (eterofilo) | `Fixed_Sign_BBGN` | **$0.713 \pm 0.081$** | $0.589$ | $8.889$ | $\gamma_L=+1, \gamma_R=-1$ (fisso) |
| **$L=4$, Regime A** | `Val_Selected_Sign_BBGN` | $0.697 \pm 0.095$ | **$0.581$** | $8.911$ | $\bar\gamma_R = -0.60$ |
| **$L=4$, Regime A** | `Learnable_Sign_BBGN` | $0.703 \pm 0.064$ | $0.602$ | $19.983$ | $\bar\gamma_L = +0.39,\ \bar\gamma_R = -0.05$ |
| **$L=4$, Regime B** (omofilo) | `Fixed_Sign_BBGN` | $0.713 \pm 0.028$ | $0.588$ | $8.830$ | $\gamma_L=+1, \gamma_R=-1$ (fisso) |
| **$L=4$, Regime B** | `Val_Selected_Sign_BBGN` | **$0.813 \pm 0.030$** | **$0.428$** | $8.860$ | $\bar\gamma_R = +1.00$ (5/5 seed) |
| **$L=4$, Regime B** | `Learnable_Sign_BBGN` | $0.737 \pm 0.052$ | $0.519$ | $19.333$ | $\bar\gamma_L = +0.43,\ \bar\gamma_R = +0.26$ |
| **$L=16$, Regime A** (eterofilo) | `Fixed_Sign_BBGN` | $0.620 \pm 0.066$ | $0.663$ | $0.229$ | $\gamma_L=+1, \gamma_R=-1$ (fisso) |
| **$L=16$, Regime A** | `Val_Selected_Sign_BBGN` | $0.627 \pm 0.053$ | $0.672$ | $0.167$ | $\bar\gamma_R = -0.20$ |
| **$L=16$, Regime A** | `Learnable_Sign_BBGN` | **$0.653 \pm 0.028$** | **$0.631$** | $0.239$ | $\bar\gamma_L = +0.57,\ \bar\gamma_R = -0.25$ |
| **$L=16$, Regime B** (omofilo) | `Fixed_Sign_BBGN` | $0.470 \pm 0.044$ | $0.731$ | $0.223$ | collasso per segno forzato |
| **$L=16$, Regime B** | `Val_Selected_Sign_BBGN` | **$0.910 \pm 0.022$** | **$0.255$** | $0.122$ | $\bar\gamma_R = +1.00$ (5/5 seed) |
| **$L=16$, Regime B** | `Learnable_Sign_BBGN` | $0.907 \pm 0.030$ | $0.259$ | $0.181$ | $\bar\gamma_L = +0.92,\ \bar\gamma_R = +0.71$ |

### Conclusioni dell'ablation controllata
1. **Il segno fisso collassa in profondità su segnali omofili ($L=16$, Regime B)**: `Fixed_Sign_BBGN` scende a **`0.470 ± 0.044`** (casuale), mentre `Val_Selected_Sign_BBGN` (`0.910 ± 0.022`) e `Learnable_Sign_BBGN` (`0.907 ± 0.030`) recuperano **+44 punti percentuali**.
2. **In profondità su segnali eterofili ($L=16$, Regime A)**, `Learnable_Sign_BBGN` apprende autonomamente il segno opposto tra i settori ($\bar\gamma_L=+0.57, \bar\gamma_R=-0.25$) e ottiene la migliore accuratezza (`0.653 ± 0.028`) e la migliore NLL (`0.631`).
3. **A bassa profondità ($L=4$, Regime B)**, la selezione discreta su validazione (`0.813`) batte l'ottimizzazione a gradiente a pochi passi (`0.737`), indicando che la scelta discreta $\gamma_R \in \{+1,-1\}$ o un miglior scheduling di ottimizzazione su $\gamma$ è preferibile a $L$ piccolo.

---

## 7. Robustezza Statistica Appaiata, Verifica Anti-Leakage e Costo Parametrico

**Script di audit:** `scripts/audits/q6_bbgn_sign_statistical_audit.py`  
**Output JSON:** `audits/Q6_BBGN_SIGN_STATISTICAL_AUDIT.json`  
*(I risultati delle Sezioni 1–6 restano invariati).*

### 7.1 Verifica Anti-Leakage (separazione `120 / 60 / 60`)
- **`train` (`0..119`)**: usato esclusivamente per `optimize_learnable_params` ($\theta_L,\theta_R,\gamma_L,\gamma_R$) e per il fit dei pesi ridge $W$.
- **`val` (`120..179`)**: usato esclusivamente per la selezione discreta $s_R \in \{+1,-1\}$ in `Val_Selected_Sign_BBGN` e per la calibrazione della temperatura $T$.
- **`test` (`180..239`)**: completamente isolato (verificato programmaticamente in `verify_anti_leakage`: l'output di ottimizzazione, selezione del segno e calibrazione $T$ è invariante rispetto a qualsiasi perturbazione di `test`).

### 7.2 Costo parametrico esatto

| Variante | Parametri sheaf appresi | Bit selezione su `val` | Pesi ridge ($256\times 2$) | Temperatura $T$ | Totale fittati |
|---|---:|---:|---:|---:|---:|
| `Fixed_Sign_BBGN` | $0$ | $0$ | $512$ | $1$ | **$513$** |
| `Val_Selected_Sign_BBGN` | $0$ | $1$ bit ($\gamma_R \in \{\pm 1\}$) | $512$ | $1$ | **$513$** ($+1$ bit `val`) |
| `Learnable_Sign_BBGN` | $4$ ($\theta_L,\theta_R,\gamma_L,\gamma_R$) | $0$ | $512$ | $1$ | **$517$** ($+0.78\%$) |

### 7.3 Confronto statistico appaiato per seed (IC 95% $t$-Student, $df=4$, $t_{0.975,4}=2.776$)

| Regime & Profondità | Confronto appaiato | $\Delta\text{Acc}$ (`media ± IC95%`) | Vittorie | $\Delta\text{NLL}$ (`media ± IC95%`) | $\Delta\text{Acc}$ per seed (`202601..202605`) |
|---|---|---:|---:|---:|---|
| **$L=4$, Regime A** | `Learnable − Fixed` | $-0.010 \pm 0.106$ | 2/5 | $+0.013 \pm 0.133$ | `[-0.083, +0.117, -0.083, -0.033, +0.033]` |
| **$L=4$, Regime A** | `ValSelected − Fixed` | $-0.017 \pm 0.046$ | 0/5 | $-0.008 \pm 0.022$ | `[0.000, 0.000, -0.083, 0.000, 0.000]` |
| **$L=4$, Regime B** | `ValSelected − Fixed` | **$+0.100 \pm 0.060$** | **5/5** | **$-0.160 \pm 0.058$** | `[+0.067, +0.133, +0.083, +0.167, +0.050]` |
| **$L=4$, Regime B** | `Learnable − ValSel` | $-0.077 \pm 0.058$ | 0/5 | $+0.092 \pm 0.079$ | `[-0.033, -0.117, -0.067, -0.033, -0.133]` |
| **$L=16$, Regime A** | `Learnable − Fixed` | $+0.033 \pm 0.069$ | 3/5 | $-0.032 \pm 0.086$ | `[+0.050, -0.033, +0.083, -0.017, +0.083]` |
| **$L=16$, Regime A** | `ValSelected − Fixed` | $+0.007 \pm 0.060$ | 1/5 | $+0.009 \pm 0.042$ | `[0.000, 0.000, +0.083, -0.050, 0.000]` |
| **$L=16$, Regime B** | `Learnable − Fixed` | **$+0.437 \pm 0.079$** | **5/5** | **$-0.471 \pm 0.167$** | `[+0.383, +0.383, +0.467, +0.417, +0.533]` |
| **$L=16$, Regime B** | `ValSelected − Fixed` | **$+0.440 \pm 0.070$** | **5/5** | **$-0.475 \pm 0.097$** | `[+0.367, +0.433, +0.517, +0.417, +0.467]` |
| **$L=16$, Regime B** | `Learnable − ValSel` | $-0.003 \pm 0.061$ | 2/5 | $+0.004 \pm 0.108$ | `[+0.017, -0.050, -0.050, 0.000, +0.067]` |

**Lettura statistica rigorosa:** il guadagno di `Val_Selected` e `Learnable` su `Fixed_Sign` in **Regime B** ($+10.0\%$ a $L=4$ per `Val_Selected`; $+43.7\%$ / $+44.0\%$ a $L=16$, **5/5 seed**) è statisticamente significativo ($p < 0.05$, IC 95% $t$-appaiato interamente positivo). In **Regime A**, le differenze tra le tre varianti hanno IC 95% che attraversa lo zero e non risultano statisticamente significative su $n=5$ seed.

---

## 8. Replica a 20 Seed con Correzione Holm–Bonferroni (12 Test Globali)

**Script:** `scripts/audits/q6_bbgn_sign_20seed_holm.py` (`202601..202620`, $df=19$, $t_{0.975,19}=2.093$)  
**Output JSON:** `audits/Q6_BBGN_SIGN_20SEED_HOLM.json`

| Condizione | Confronto appaiato | $\Delta\text{Acc}$ (`media ± IC95%`) | Vittorie | $p_{\text{raw}}$ (Acc) | $p_{\text{Holm}}$ (Acc) | $\Delta\text{NLL}$ | $p_{\text{Holm}}$ (NLL) |
|---|---|---:|---:|---:|---:|---:|---:|
| **$L=4$, Regime A** | `Learnable − Fixed` | $+0.010 \pm 0.033$ | 11/20 | $0.5363$ | $1.000$ | $-0.005$ | $1.000$ |
| **$L=4$, Regime A** | `ValSelected − Fixed` | $+0.012 \pm 0.028$ | 8/20 | $0.3953$ | $1.000$ | $-0.004$ | $1.000$ |
| **$L=4$, Regime B** | `Learnable − Fixed` | **$+0.068 \pm 0.036$** | **17/20** | $7.71\times 10^{-4}$ | **$0.00694$** | $-0.097$ | **$5.22\times 10^{-5}$** |
| **$L=4$, Regime B** | `ValSelected − Fixed` | **$+0.093 \pm 0.036$** | **18/20** | $3.01\times 10^{-5}$ | **$3.01\times 10^{-4}$** | $-0.137$ | **$4.12\times 10^{-6}$** |
| **$L=4$, Regime B** | `Learnable − ValSel` | $-0.025 \pm 0.025$ | 6/20 | $0.0478$ | $0.3824$ (NS) | $+0.039$ | $0.0668$ (NS) |
| **$L=16$, Regime A** | `Learnable − Fixed` | $+0.023 \pm 0.028$ | 13/20 | $0.1023$ | $0.7164$ (NS) | $-0.022$ | $0.8829$ (NS) |
| **$L=16$, Regime A** | `ValSelected − Fixed` | $+0.007 \pm 0.025$ | 3/20 | $0.5848$ | $1.000$ | $-0.009$ | $1.000$ |
| **$L=16$, Regime B** | `Learnable − Fixed` | **$+0.422 \pm 0.021$** | **20/20** | $4.44\times 10^{-20}$ | **$5.32\times 10^{-19}$** | $-0.480$ | **$3.49\times 10^{-15}$** |
| **$L=16$, Regime B** | `ValSelected − Fixed` | **$+0.436 \pm 0.024$** | **20/20** | $2.49\times 10^{-19}$ | **$2.74\times 10^{-18}$** | $-0.501$ | **$6.40\times 10^{-18}$** |
| **$L=16$, Regime B** | `Learnable − ValSel` | $-0.014 \pm 0.018$ | 4/20 | $0.1216$ | $0.7296$ (NS) | $+0.021$ | $1.000$ |

**Esito della replica a 20 seed:** tutti i guadagni su **Regime B** rispetto al segno fisso sopravvivono alla correzione globale di Holm–Bonferroni ($p_{\text{Holm}} \le 0.00694$ a $L=4$; $p_{\text{Holm}} < 10^{-17}$ a $L=16$); la differenza tra `Learnable` e `ValSelected` a $L=4$ non è significativa dopo correzione Holm ($p_{\text{Holm}} = 0.3824$); in **Regime A** nessuna differenza raggiunge la significatività dopo correzione.
