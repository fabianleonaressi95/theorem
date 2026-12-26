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
