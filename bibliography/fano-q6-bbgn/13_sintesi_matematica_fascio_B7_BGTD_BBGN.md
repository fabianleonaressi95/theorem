# Sintesi matematica autonoma del fascio su \(B_7\), della selezione metrica e del ponte BGTD

**Stato:** nota di sintesi dei dossier 07–12.  
**Repository:** \`fabianleonaressi95/theorem\`  
**Branch:** \`docs/fano-q6-bbgn-dossier-completion\`  
**Perimetro:** la costruzione scalare su \(B_7\) è definita e verificata indipendentemente da BGTD e dalla torsione BBGN; la connessione di rango due è introdotta soltanto dopo aver completato tale costruzione.

Questa nota consolida definizioni, risultati e limiti epistemici. Non identifica il fascio scalare con la connessione BGTD e non identifica l'ostruzione \(D_1^\alpha D_0^\alpha\) con la torsione di Cartan.

---

## 1. Geometria combinatoria e realizzazione razionale di \(B_7\)

Siano \(t_i=i-3\), per \(i=0,\ldots,6\), e
\[
v_i=\left(\frac{1-t_i^2}{1+t_i^2},\frac{2t_i}{1+t_i^2},0\right)\in\mathbb Q^3,
\qquad A=(0,0,1),\quad B=(0,0,-1).
\]
I sette \(v_i\) sono distinti e ordinati ciclicamente sul cerchio unitario del piano \(z=0\). Si definisce \(B_7\) come la triangolazione della bipiramide eptagonale con:

- vertici \(V=\{A,B,v_0,\ldots,v_6\}\), \(|V|=9\);
- spigoli equatoriali \(e_i=[v_i,v_{i+1}]\), raggi \(a_i=[A,v_i]\), \(b_i=[B,v_i]\), indici modulo \(7\), per un totale di \(21\);
- facce superiori \(U_i=[A,v_i,v_{i+1}]\) e inferiori \(L_i=[B,v_{i+1},v_i]\), per un totale di \(14\).

Le orientazioni sono fissate da
\[
\partial U_i=e_i+a_i-a_{i+1},\qquad
\partial L_i=-e_i-b_i+b_{i+1}.
\]
Pertanto
\[
(V,E,F)=(9,21,14),\qquad \chi(B_7)=9-21+14=2.
\]
La realizzazione razionale, l'ordine ciclico e i piani di supporto stretti delle 14 facce sono verificati sul campo \(\mathbb Q\) dallo script \`scripts/audits/q6_b7_affine_reconstruction_stdlib.py\`.

**Proposizione 1 (struttura combinatoria).** Il complesso orientato così definito è una triangolazione della sfera \(S^2\). In particolare i cobordi simpliciali soddisfano \(\partial_1\partial_0=0\) e hanno ranghi \(8\) e \(13\), rispettivamente.

**Stato:** \`EXACT_CERTIFICATE\` per la realizzazione razionale, i dati di incidenza, i piani di supporto e i calcoli razionali; la lettura topologica come triangolazione di \(S^2\) segue dalla struttura combinatoria certificata.

## 2. Definizione del fascio scalare pesato

A ogni cella \(\sigma\) si assegna lo stalk
\[
\mathcal F(\sigma)=\mathbb Q
\quad\text{(oppure }\mathbb R\text{ dopo estensione degli scalari).}
\]
Fissato un vettore positivo \(q=(q_v)_{v\in V}\in\mathbb Q_{>0}^{9}\), i morfismi di restrizione sono definiti come segue:

- se \(v\prec e=[u,v]\), il trasporto da \(v\) a \(e\) moltiplica per il peso dell'altro estremo;
- se \(e\prec t\) e \(z\) è il vertice di \(t\) opposto a \(e\), il trasporto da \(e\) a \(t\) moltiplica per \(q_z\).

Per ogni flag \(v\prec e\prec t\), le due composizioni lungo i due spigoli di \(t\) incidenti a \(v\) coincidono: entrambe moltiplicano per il prodotto dei pesi degli altri due vertici di \(t\). Ci sono \(14\cdot3=42\) quadrati di compatibilità.

Siano \(\partial_0\in M_{21\times9}(\mathbb Z)\) e \(\partial_1\in M_{14\times21}(\mathbb Z)\) i cobordi simpliciali orientati. I cobordi del fascio sono
\[
(D_0)_{e,v}=(\partial_0)_{e,v}F_{v\le e},\qquad
(D_1)_{t,e}=(\partial_1)_{t,e}F_{e\le t}.
\]
Per ogni \(q>0\), ponendo
\[
S_0=\operatorname{diag}(q_v^{-1}),\quad
S_1=\operatorname{diag}((q_uq_v)^{-1})_{e=[u,v]},\quad
S_2=\operatorname{diag}((q_uq_vq_w)^{-1})_{t=[u,v,w]},
\]
si ottengono le identità
\[
S_1D_0S_0^{-1}=\partial_0,\qquad
S_2D_1S_1^{-1}=\partial_1.
\]

**Teorema 2 (equivalenza di complessi).** Per ogni scelta positiva \(q\), il complesso di cocatene del fascio è isomorfo, mediante le mappe diagonali \(S_k\), al complesso simpliciale ordinario di \(B_7\). Di conseguenza
\[
D_1D_0=0,\quad
\operatorname{rk}D_0=8,\quad \operatorname{rk}D_1=13,\quad
(\dim H^0,\dim H^1,\dim H^2)=(1,0,1).
\]
Inoltre \(\ker D_0\) è generato dal vettore dei nove pesi \(q\).

**Stato:** \`PROVED\` per l'identità diagonale valida per ogni \(q>0\); \`EXACT_CERTIFICATE\` per i controlli razionali, i 42 quadrati, i ranghi e i Betti nei casi auditati. La conclusione generale sui ranghi e sui Betti segue dall'isomorfismo di complessi, non da una campionatura di vettori.

### 2.1 Gauge coomologico e metrica euclidea

L'isomorfismo \(S_k\) è in generale non ortogonale. Quindi l'equivalenza di complessi preserva coomologia e ranghi, ma non implica che gli operatori \(L_k\) abbiano lo stesso spettro se, dopo il cambio di coordinate, si mantiene il prodotto interno euclideo standard.

Con
\[
L_0=D_0^TD_0,\quad L_1=D_0D_0^T+D_1^TD_1,\quad L_2=D_1D_1^T,
\]
tracce, autovalori e residui di curvatura nella metrica euclidea standard dipendono da \(q\). Se si trasporta anche il prodotto interno con la metrica indotta dal cambio di coordinate, si ottiene invece l'equivalenza metrica corrispondente.

Per \(q^*=(3,3;1,6,11,8,11,6,1)\), le tracce esatte sono
\[
\operatorname{Tr}L_0=1646,\quad \operatorname{Tr}L_1=3292,\quad
\operatorname{Tr}L_2=1646.
\]
Gli autovalori riportati nei dossier sono calcoli numerici, non certificati algebrici esatti.

## 3. Curvatura di Bochner–Forman del fascio scalare

Nel prodotto interno euclideo standard si definisce il residuo diagonale
\[
F_1(e)=(L_1)_{e,e}-\sum_{e'\ne e}|(L_1)_{e,e'}|.
\]
La sua ricostruzione deve partire da \(L_1\), non da una formula abbreviata sui pesi.

Per due spigoli \(e=[w,a]\), \(e'=[w,b]\) che condividono il vertice \(w\) ma non una faccia, il contributo fuori diagonale sopravvissuto è, a segno vicino, \(q_aq_b\), cioè il prodotto dei pesi degli estremi non condivisi. Gli spigoli che condividono sia un vertice sia una faccia triangolare danno contributi opposti da \(D_0D_0^T\) e \(D_1^TD_1\), che si cancellano. La ricostruzione combinatoria individua due paralleli per ogni spigolo equatoriale e cinque per ogni raggio.

Per \(q^*\) si recuperano esattamente i 21 valori:
\[
\begin{aligned}
F_1(e_i)&=(38,116,34,34,116,38,8),\\
F_1(a_i)&=(2,2,12,194,12,2,2),\\
F_1(b_i)&=(2,2,12,194,12,2,2).
\end{aligned}
\]
Il precedente calcolo abbreviato che produceva valori negativi \(-12\) e \(-64\) è superato: non va citato come risultato di curvatura certificato.

**Stato:** \`EXACT_CERTIFICATE\` per la costruzione razionale di \(L_1\), la cancellazione dei termini trasversali e i 21 valori per \(q^*\). La dipendenza da \(q\) è una proprietà dell'operatore nella metrica euclidea standard.

## 4. Simmetrie, orbite e principio di selezione dei pesi

Il gruppo combinatorio completo è
\[
\operatorname{Aut}(B_7)\cong D_7\times C_2,\qquad
|\operatorname{Aut}(B_7)|=28.
\]
Per \(q^*\), lo stabilizzatore ha ordine \(4\), generato dalla riflessione equatoriale \(v_i\mapsto v_{6-i}\) e dallo scambio \(A\leftrightarrow B\). L'orbita ha quindi cardinalità \(28/4=7\).

Per tutti i 28 automorfismi sono state costruite matrici di permutazione con segno ortogonali \(P_k(g)\) e verificate le identità di equivarianza dei cobordi. L'errore di Frobenius massimo riportato è \(0\). Ne segue la coniugazione ortogonale dei Laplaciani per i sette pesi dell'orbita: si tratta di isometria, non della sola coincidenza degli spettri.

### 4.1 Impossibilità della positività con simmetria ciclica completa

Per pesi \(C_7\)-invarianti normalizzati \((1,\ldots,1;r,r)\), \(r>0\), ogni raggio ha termine diagonale \(r^2+3\). I cinque raggi paralleli contribuiscono \(4+r^2\). Quindi
\[
F_1(a_i)=(r^2+3)-(4+r^2)=-1.
\]
Pertanto nessuna scelta di questa forma può avere \(F_1(e)>0\) su tutti i 21 spigoli. In questa famiglia, la positività stretta impone la rottura di \(C_7\).

### 4.2 Selezione discreta di \(q^*\)

Si considera la famiglia intera normalizzata e \(C_2\times C_2\)-invariante
\[
q=(1,b,c,d,c,b,1;r,r).
\]
Nella prima griglia di 5.940 vettori, tre configurazioni soddisfano la positività stretta ovunque: hanno tutte \((b,c,d)=(6,11,8)\) e \(r=3,4,5\). Il minimo della somma dei pesi seleziona \(r=3\).

L'audit esteso considera 48.000 configurazioni con
\[
1\le b\le15,\quad1\le c,d\le20,\quad1\le r\le8.
\]
632 sono ammissibili. Nella griglia normalizzata \(q_{v_0}=1\), sia \(\sum_\sigma q_\sigma\) sia \(\operatorname{Tr}(L_0)\), minimizzate separatamente, selezionano univocamente
\[
q^*=(1,6,11,8,11,6,1;3,3),
\quad \sum q_\sigma=50,\quad \operatorname{Tr}(L_0)=1646.
\]

**Teorema 3 (selezione su griglia finita).** Nella famiglia, nella normalizzazione e negli intervalli interi dichiarati, \(q^*\) è l'unico minimizzatore di entrambi i funzionali fra le configurazioni con \(F_1(e)>0\) su tutti gli spigoli.

**Stato:** \`PROVED\` per la formula \(F_1(a_i)=-1\) nel caso ciclico; \`EXACT_CERTIFICATE\` per l'enumerazione finita, i 632 ammissibili, i due minimi unici e l'orbita isometrica. **Non è dimostrato un minimo globale nel cono continuo** \(\mathbb R_{>0}^9\). Nel cono continuo il riscalamento \(q\mapsto c q\) è una libertà ulteriore; la normalizzazione è essenziale per parlare di unicità.

## 5. Estensione di rango due e connessione discreta BGTD

Solo dopo aver fissato il fascio scalare si introduce il fibrato associato
\[
\mathcal E(\sigma)=\mathcal F(\sigma)\otimes\mathbb R^2\cong\mathbb R^2.
\]
Gli spazi delle co-catene hanno dimensioni
\[
C^0(B_7;\mathcal E)\cong\mathbb R^{18},\quad
C^1(B_7;\mathcal E)\cong\mathbb R^{42},\quad
C^2(B_7;\mathcal E)\cong\mathbb R^{28}.
\]
La connessione \(SO(2)\) è descritta da trasporti \(R_e=\exp(\alpha_eJ)\), che definiscono cobordi twistati \(D_0^\alpha,D_1^\alpha\) e operatori
\[
\Delta_0^\alpha=(D_0^\alpha)^TD_0^\alpha,\qquad
\Delta_1^\alpha=D_0^\alpha(D_0^\alpha)^T+(D_1^\alpha)^TD_1^\alpha.
\]
Le sezioni globali parallele sono \(\ker D_0^\alpha=\ker\Delta_0^\alpha\).

Il dossier usa una connessione discreta BGTD di riferimento \(\alpha^{LC}\) e confronta quattro regimi:

| Regime | \(\dim\ker\Delta_0^\alpha\) | \(\|D_1^\alpha D_0^\alpha\|_F\) | Intervallo riportato per \(\Delta_1^\alpha\) | \(\lambda_{\min}(F_1^\alpha)\) |
|---|---:|---:|---:|---:|
| Limite piatto \(\alpha=0\) | 2 | 0 | [18.0000, 398.0000] | +2.0000 |
| BGTD \(\alpha^{LC}\) | 0 | 187.1618 | [16.7488, 434.4209] | -77.5572 |
| BGTD + torsione equatoriale | 0 | 187.1618 | [16.7488, 434.4209] | -77.5572 |
| BGTD + torsione apicale antisimmetrica | 0 | 275.3667 | [10.1656, 506.2361] | -161.1289 |

I dati della connessione curva, degli autovalori e dei residui sono numerici. Nel limite piatto, la positività minima \(+2\) deriva dal raddoppio dei 21 valori scalari ed è certificata esattamente. Nel caso curvo, i dati riportano \(\Delta_1^\alpha\succ0\) mentre il residuo \(F_1^\alpha\) è indefinito: la positività del Laplaciano non implica la positività del residuo di Bochner–Forman.

### 5.1 Torsione equatoriale come gauge

La perturbazione \(\tau_{\mathrm{eq}}(e_i)=\delta\), nulla sui raggi, è coniugata alla connessione di riferimento ruotando di \(R(-\delta)\) i frame dell'emisfero inferiore (vertice \(B\), raggi \(b_i\), facce \(L_i\)). I residui di Frobenius riportati per le due identità di coniugazione sono \(3.62\cdot10^{-15}\) e \(3.61\cdot10^{-15}\).

Questa è una verifica numerica a precisione macchina della coniugazione costruita. La forma della gauge è esplicita; i residui floating-point non vanno descritti come un certificato razionale simbolico. La conseguenza attesa della coniugazione ortogonale è l'invarianza degli spettri e degli operatori coniugati.

### 5.2 Torsione apicale antisimmetrica

La scelta \(\tau(a_i)=+0.25\), \(\tau(b_i)=-0.25\) produce le olonomie duali riportate \((+1.75,-1.75,-0.50,\ldots,-0.50)\), con somma nulla. Nel calcolo numerico aumenta la norma dell'ostruzione \(D_1^\alpha D_0^\alpha\) e riduce il minimo spettrale di \(\Delta_1^\alpha\). È quindi distinta dalla perturbazione equatoriale di gauge.

## 6. Tre oggetti da non identificare

1. **Curvatura covariante della connessione:** \(D_1^\alpha D_0^\alpha\) misura l'ostruzione alla proprietà di complesso dei cobordi twistati. Quando non è nullo, \(D_0^\alpha,D_1^\alpha\) non formano un complesso di cocatene ordinario.
2. **Torsione di Cartan:** \(T=d^\alpha e\) richiede una coframe discreta \(e\) e una sua definizione compatibile con la connessione. Non è definita dal solo prodotto \(D_1^\alpha D_0^\alpha\). La sua identificazione completa richiede che la coframe e le convenzioni siano specificate nel modello.
3. **Residuo di Bochner–Forman:** \(F_1^\alpha\) è costruito dal Laplaciano di grado uno e dal suo blocco diagonale/off-diagonale. È un oggetto diverso sia dalla curvatura covariante sia dalla torsione di Cartan.

In particolare, il fatto numerico che \(\Delta_1^\alpha\) sia positivo definito mentre \(F_1^\alpha\) è indefinito non è una contraddizione: sono operatori differenti.

## 7. Registro epistemico consolidato

| Risultato | Stato da riportare | Portata |
|---|---|---|
| Geometria razionale di \(B_7\), incidenze e \(\chi=2\) | \`EXACT_CERTIFICATE\` | Coordinate e combinatoria dichiarate |
| Compatibilità dei 42 quadrati | \`PROVED\` + \`EXACT_CERTIFICATE\` | Definizione del fascio |
| Isomorfismo diagonale con il complesso simpliciale per ogni \(q>0\) | \`PROVED\` | Identità simboliche \(S_k\) |
| Ranghi, Betti e nucleo per il fascio | \`PROVED\` + \`EXACT_CERTIFICATE\` | Conseguenza dell'isomorfismo; verifiche su \(\mathbb Q\) |
| Tracce dei Laplaciani per \(q^*\) | \`EXACT_CERTIFICATE\` | Metrica euclidea standard |
| Autovalori dei Laplaciani scalari | \`NUMERIC\` | Valori approssimati |
| 21 valori \(F_1\) dell'Esempio 5.3 | \`EXACT_CERTIFICATE\` | Ricostruzione diretta da \(L_1\) |
| \(\operatorname{Aut}(B_7)\), stabilizzatore e orbita | \`EXACT_CERTIFICATE\` | Enumerazione finita e matrici di permutazione con segno |
| Impossibilità \(C_7\)-invariante per \(F_1>0\) | \`PROVED\` + \`EXACT_CERTIFICATE\` | Formula valida per ogni \(r>0\) |
| Unicità di \(q^*\) | \`EXACT_CERTIFICATE\` | Solo griglia intera normalizzata di 48.000 elementi |
| Isometria dell'orbita di sette pesi | \`PROVED\` + \`EXACT_CERTIFICATE\` | Equivarianza esatta dei cobordi |
| Spettro e residui BGTD curvi | \`NUMERIC\` | Configurazioni e tolleranze dello script |
| Gauge equatoriale BGTD | \`CONDITIONAL\` + \`NUMERIC\` | Coniugazione esplicita con residui floating-point |
| Torsione di Cartan completa | \`OPEN\` finché non è fissata la coframe discreta | Non deducibile da \(D_1^\alpha D_0^\alpha\) |

## 8. Riproducibilità

Dalla radice del repository, gli audit principali sono:

\`\`\`bash
python scripts/audits/q6_b7_affine_reconstruction_stdlib.py
python scripts/audits/b7_intrinsic_sheaf_exact_verify.py
python scripts/audits/b7_gauge_curvature_symmetry_audit.py
python scripts/audits/b7_orbits_and_selection_principle.py
python scripts/audits/b7_uniqueness_isometry_gauge_audit.py
python scripts/audits/b7_bgtd_sheaf_torsion_bridge.py
\`\`\`

Artefatti JSON associati:

- \`audits/B7_CANONICAL_SHEAF_DATA.json\`
- \`audits/B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json\`
- \`audits/B7_ORBITS_AND_SELECTION_AUDIT.json\`
- \`audits/B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT.json\`
- \`audits/B7_BGTD_SHEAF_TORSION.json\`

Gli script e i JSON sono i riferimenti riproducibili per i valori; questa sintesi non sostituisce i certificati dettagliati né promuove risultati numerici a dimostrazioni esatte.

## 9. Conclusione

La costruzione procede in due livelli logicamente separati. Al primo livello, \(B_7\) porta un fascio scalare pesato il cui complesso è, per ogni scelta positiva dei pesi, isomorfo al complesso simpliciale della sfera. La topologia non determina \(q^*\). La positività del residuo di Bochner–Forman, una simmetria residua \(C_2\times C_2\), una normalizzazione e un criterio di minimalità selezionano invece \(q^*\) univocamente nella griglia intera estesa studiata; non è ancora un teorema di minimo globale continuo.

Al secondo livello, il fascio viene esteso a fibre reali di dimensione due e accoppiato alla connessione discreta BGTD. Le verifiche mostrano sezioni parallele nel limite piatto, la loro scomparsa nel regime curvo e risposte differenti alle perturbazioni di gauge equatoriale e torsione apicale antisimmetrica. Curvatura covariante, torsione di Cartan e residuo di Bochner–Forman restano tre oggetti distinti.

Questa separazione è il punto metodologico centrale: la selezione metrica di \(q^*\) è stabilita prima della connessione; BGTD è un'estensione successiva, non la premessa usata per definire il fascio scalare.
