# Questioni Aperte e Proposta Tecnica Verificabile per Reti Neurali Geometriche (Fano–$Q_6$–Sheaf NN)

## Parte I — Questioni Matematiche Aperte nel Programma BBGN–$Q_6$

1. **Riproducibilità della tabella di curvatura dell'Esempio 5.3 (`OPEN`)**: recuperare dal manoscritto `arXiv:2610.28455` la definizione esatta degli spigoli paralleli $\tilde e \parallel e$ e delle relative molteplicità nella formula $\operatorname{Ric}_{\mathcal{F}}(e)$ su $B_7$, prima di confrontarne la positività con $\Delta_1^\alpha$ (BGTD) o con $Q_6$.
2. **Estensione Bochner–Forman di grado 1 su $Q_6$ (`OPEN`)**: `docs/Q6_CELLULAR_SHEAF_BOCHNER_FORMAN_BRIDGE.md` dimostra $F_0 = 0$ (grado 0) per il fascio spinoriale $SU(2) \to SO(4)$ sullo 1-scheletro di $Q_6$. L'estensione ai 240 quadrati (ostruzione di placchetta $H_{ij}(v) \neq I_2$) e la derivazione di un termine di curvatura di Forman di grado 1 non nullo restano aperte.
3. **Incompatibilità $C$ vs $PG(5,2)$ e trasporto Möbius (`OPEN`)**: $C(v) = v + \mathbf{1}$ è una traslazione affine che non fissa $\mathbb{F}_2^6\setminus\{0\}$; resta da formalizzare il sottogruppo di $\mathrm{Aff}(6,2)$ compatibile con $C$ e con le azioni dei due sottopiani $PG(2,2)$, nonché il trasporto equivariante di tipo Möbius.
4. **Separazione $\mathbb{F}_2$ vs $\mathbb{R}^6$ (`CONDITIONAL` / `OPEN`)**: poiché $-1=1$ in $\mathbb{F}_2$, la struttura complessa $J^2=-I$ e la relazione $SJ=-JS$ (Teorema F) possono esistere solo sul sollevamento reale $\Lambda^*(\mathbb{R}^6)$ o sullo spazio dei coefficienti del fascio, mai direttamente su $\mathbb{F}_2^6$.

---

## Parte II — Proposta Tecnica Verificabile: Architettura BBGN–Sheaf NN su $Q_6$

L'obiettivo è verificare sperimentalmente se l'organizzazione di $Q_6$ tramite i due sottopiani di Fano ($1+7+7+49$), l'anisotropia dei settori A/B (`T245`) e la struttura di *cellular sheaf* (`Bodnar et al. 2022`, `Guadagnuolo et al. 2026`) forniscano un bias induttivo utile, **senza attribuire all'architettura capacità predittive non ancora misurate**.

### 1. Dati d'ingresso e provenienza
- **Scaffold sintetico già nel repo** (`scripts/benchmark_q6_sheaf_synthetic.py`, eseguito con output in `audits/Q6_SHEAF_SYNTHETIC.json`): flussi binoculari su stati discreti di $Q_6 = \{0,1\}^6$ con separazione tra accoppiamento coerente e controllo permutato (*shuffled control*).
- **Dati reali già collegati nel repo** (`scripts/audit_q6_sheaf_gazebasevr.py`, `research/vesica_spacetime_audit/53_gazebasevr_sheaf_network.md`): serie temporali binoculari (GazeBaseVR) quantizzate su $Q_6$ ($V_L \in \mathbb{F}_2^3$ occhio sinistro, $V_R \in \mathbb{F}_2^3$ occhio destro), oltre a benchmark eterofili standard su grafo per il confronto con Neural Sheaf Diffusion (Bodnar et al. 2022).

### 2. Rappresentazione delle incidenze di Fano su $Q_6$
- I $64$ vertici di $Q_6$ sono partizionati esattamente in $1 + 7 + 7 + 49$:
  - $(0,0)$: stato nullo;
  - $V_L \setminus \{0\}$ e $V_R \setminus \{0\}$: due copie coordinate dei $7$ punti di $PG(2,2)$;
  - $V_L^\times \times V_R^\times$: $49$ stati misti.
- Per ciascun blocco a $7$ punti, le $7$ rette di $PG(2,2)$ definiscono una matrice di incidenza $M_{\text{Fano}} \in \{0,1\}^{7\times 7}$ ($M_{\text{Fano}}^T M_{\text{Fano}} = 2 I_7 + J_7$, rango $4$ su $\mathbb{F}_2$, codice di Hamming $[7,4,3]_2$). Le facce triangolari/iperplanari o i sottospazi di parità vengono rappresentati come proiettori di incidenza sui $7+7$ canali Fano, distinti dal canale misto a $49$ stati.

### 3. Vincoli di equivarianza rispetto a $GL(3,2)$
- Il gruppo di simmetria naturale dei due sottopiani coordinati è $GL(3,2) \times GL(3,2)$ (ordine $168^2$), esteso dallo scambio di settore $S: (x,y) \mapsto (y,x)$ ($S^2 = I$).
- Un layer lineare $W$ su $\mathbb{R}^{64}$ (o su fibre $\mathbb{R}^{64 \times d}$) è vincolato a commutare con l'azione di permutazione di $GL(3,2)_{\text{diag}}$ sui blocchi $1 \oplus 7 \oplus 7 \oplus 49$ (oppure con la sottoclasse ciclica di Singer $C_7 \subset GL(3,2)$ per riduzioni a basso numero di parametri, in linea con `research/fano_heptagonal_bipyramid/`).
- Questo impedisce al modello di mescolare arbitrariamente i canali $1, 7, 7, 49$ rompendo la struttura proiettiva su $\mathbb{F}_2$.

### 4. Ruolo della dualità
- **Dualità di Fano (punti $\leftrightarrow$ rette in $PG(2,2)$)**: scambia il segnale sui $7$ punti con i $7$ vincoli di parità sulle rette tramite $M_{\text{Fano}}$, fornendo un accoppiamento primale–duale esatto su ciascun fattore $\mathbb{F}_2^3$.
- **Involuzione complementare $C(v) = v + \mathbf{1}$**: agisce liberamente su vertici ($64 \to 32$), spigoli ($192 \to 96$) e quadrati ($240 \to 120$). Nel fascio spinoriale/ortogonale, l'equivarianza antipodale $A_i(v+\mathbf{1}) = R A_i(v) R^{-1}$ riduce i gradi di libertà indipendenti del trasporto da $192$ a $96$ coppie antipodali.

### 5. Operatori e funzioni di loss matematiche
- **Laplaciano di fascio di grado 0** (già implementato in `audit_q6_d6_bochner_weitzenbock.py`):
  $$H_0 = \delta_0^* \delta_0 = B_0 + F_0, \qquad E_{\mathcal{F}}(x) = x^T H_0 x = \sum_{e=(u,v)} \|R_{ue} x_u - R_{ve} x_v\|^2.$$
  Per trasporti ortogonali ($O(d)$ / $\rho(SU(2)) \subset SO(4)$) vale $F_0 = 0$; per mappe di restrizione apprese non ortogonali ($GL(d)$), $F_0 \neq 0$ misura il residuo diagonale di Forman.
- **Operatore di grado 1 e torsione anisotropa**: decomposizione di Hodge $L_1 = D_0 D_0^T + D_1^T D_1$ (`T245`), con possibilità di modulare la componente co-esatta $D_1^T D_1$ sui $96$ quadrati attivi ($48$ sinistri + $48$ destri) della coframe *exchange-odd* (`T386.9`).
- **Loss proposta**:
  $$\mathcal{L} = \mathcal{L}_{\text{task}}(y, \hat y) + \lambda_{\text{sheaf}}\,\mathrm{Tr}(X^T H_0 X) + \lambda_{\text{antip}}\,\|A(v+\mathbf{1}) - R A(v) R^{-1}\|_F^2 + \lambda_{\text{parity}}\,\mathcal{L}_{\text{exch}}(S),$$
  dove $\mathcal{L}_{\text{exch}}$ penalizza o controlla la mescolanza tra parte simmetrica ($36$) e antisimmetrica ($28$) rispetto a $S$.

### 6. Test di simmetria e invarianza (criteri di falsificazione)
1. **Test di equivarianza $GL(3,2)$ / $C_7$**: per ogni $g \in GL(3,2)$ (o generatore di Singer $C_7$), verificare $\|\Phi(g \cdot x) - g \cdot \Phi(x)\|_\infty < 10^{-6}$.
2. **Test di covarianza antipodale**: verificare che l'olonomia di placchetta soddisfi $H_{ij}(v+\mathbf{1}) = R H_{ij}(v) R^{-1}$ e che le tracce delle olonomie coincidano sulle $120$ coppie antipodali.
3. **Test *shuffled-control*** (già presente in `benchmark_q6_sheaf_synthetic.py`): la divergenza JS / energia di fascio deve essere significativamente inferiore sui dati accoppiati rispetto al controllo permutato (`mean_JS_divergence = 5.64e-6` vs `shuffled_control = 1.53e-4` sullo scaffold sintetico attuale).
4. **Test Bochner–Forman**: verificare numericamente $H_0 = B_0 + F_0$ con $B_0 \succeq 0$ e controllare che $F_0 = 0$ nel regime ortogonale.

### 7. Esperimenti di confronto
Confrontare a parità di budget parametrico:
- **Baseline 1 (M1/M3)**: modelli marginali e *gated Markov* (già presenti in `benchmark_q6_sheaf_synthetic.py`, dove `M3` ottiene accuratezza `0.3286` vs `M4 dynamic_sheaf` `0.3290` sullo scaffold sintetico — differenza attualmente trascurabile).
- **Baseline 2**: GCN standard (fascio banale) e Neural Sheaf Diffusion con mappe $O(d)$ libere (Bodnar et al. 2022).
- **Modello proposto**: Sheaf NN su $Q_6$ con vincolo $1+7+7+49$, dualità Fano e riduzione antipodale/anisotropa sui $96$ quadrati, valutato su task eterofili e binoculari (GazeBaseVR) con calibrazione probabilistica (*proper scoring rule* / NLL calibrata).

### 8. Limiti attuali e risultati ancora da dimostrare
- **Nessuna superiorità predittiva dimostrata finora**: nello scaffold sintetico attuale (`Q6_SHEAF_SYNTHETIC.json`), `dynamic_sheaf_M4` (`0.3290`) è sostanzialmente alla pari con `gated_markov_M3` (`0.3286`), e la *log-loss* di `M4` (`3.9210`) è dichiarata non calibrata.
- **Gap grado 0 $\to$ grado 1**: manca ancora la dimostrazione di una disuguaglianza di Bochner–Forman di grado 1 sul complesso cubico $Q_6$ con olonomie non banali.
- **Costo computazionale**: l'apprendimento di mappe su tutte le $192$ facce di spigolo e $240$ quadrati richiede la riduzione tramite simmetria ($C$ e $GL(3,2)$) per scalare oltre $Q_6$.
