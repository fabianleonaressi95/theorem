# Dossier 26 — Programma di lavoro per Alessio Borgi
## Q6, geometria proiettiva orientata, Fano, Hodge e reti neurali geometriche

**Scopo.** Questo fascicolo è autonomo: contiene la ricostruzione dei risultati Q6 già sviluppati nei dossier precedenti, le questioni ancora aperte e una mappa di orientamento verso i teoremi e gli audit del repository. Non presuppone che il lettore conosca la cronologia della PR.

Repository: [fabianleonaressi95/theorem](https://github.com/fabianleonaressi95/theorem)  
PR di lavoro: [#1983 — aperta, non mergiata](https://github.com/fabianleonaressi95/theorem/pull/1983)  
Cartella dei dossier: [bibliography/fano-q6-bbgn](https://github.com/fabianleonaressi95/theorem/tree/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn)  
Riferimento dei teoremi: [theorems/](https://github.com/fabianleonaressi95/theorem/tree/docs/fano-q6-bbgn-dossier-completion/theorems)

---

## A. Oggetto matematico e convenzioni

Il supporto Q6 è il grafo cubico a 6 dimensioni, con 64 vertici e 192 spigoli; quando si considerano anche le facce quadrate si usa il **2-scheletro cubico** del 6-cubo, con 240 quadrati. Non va confuso né con il complesso simpliciale dei clique né con il cubo completo, che contiene anche 160 3-celle, 60 4-celle, 12 5-celle e una 6-cella.

Le etichette dei vertici sono organizzate in una griglia binaria 8×8, con due fattori (rep/sign) e decomposizione di funzioni
\[
\mathbb R^{64}=V_{00}\oplus V_{10}\oplus V_{01}\oplus V_{11},
\qquad \dim=(1,7,7,49).
\]
Questa è la graduazione ANOVA rep×sign. Non si deve identificarla automaticamente con una decomposizione in irriducibili o con la coomologia del complesso.

Il progetto di geometria proiettiva orientata usa la struttura Fano e i due settori a 7 elementi come dati combinatori da mettere in relazione con Q6. La relazione geometrica completa tra piano di Fano, proiettivizzazione orientata e azione sul carrier Q6 resta da specificare come mappa esplicita, non come analogia figurativa.

## B. Ricostruzione dei risultati Q6 precedenti

### B1. Topologia cubica e Hodge — dossier 14, 15, 16 e teoremi T197–T202

Per il 2-scheletro:
\[
(f_0,f_1,f_2)=(64,192,240),\quad
\chi=64-192+240=112,
\]
\[
(b_0,b_1,b_2)=(1,0,111).
\]
Le mappe cellulari standard soddisfano esattamente \(d_1d_2=0\); i ranghi riportati per il 2-scheletro sono \(\operatorname{rank}d_1=63\), \(\operatorname{rank}d_2=129\). Il rango 111 di \(H_2\) è quindi un fatto topologico del carrier effettivamente usato. Il cubo completo, invece, è contrattile.

**Avvertenza fondamentale:** i 111 modi armonici di grado 2 del 2-scheletro non sono i 49 modi del settore misto rep×sign. Il teorema T201 dimostra che i due spazi di dimensione 49 che erano stati accostati (\(\ker d_3\) e il settore misto \(V_{11}\)) non coincidono: condividono soltanto un costituente irriducibile di dimensione 6 dopo un twist di parità. Non usare l'uguaglianza numerica delle dimensioni come identificazione.

La struttura cup-product del 2-scheletro è stata inoltre verificata come banale in gradi positivi: \(H^1=0\), non ci sono 4-celle nel carrier e il prodotto di classi di grado 2 non dà un'algebra moltiplicativa non banale sullo scheletro. Le possibili strutture moltiplicative vanno cercate nel bulk o nella coomologia relativa, non attribuite al 2-scheletro.

### B2. Simmetrie e settori — dossier 1, 10, 15, 16, 17 e T199

La decomposizione \(1+7+7+49\) è invariante per l'azione prodotto rep×sign studiata nell'audit. Tuttavia, per la realizzazione geometrica incorporata in \(\mathbb R^3\), T199 distingue il gruppo di isometrie del point set (gruppo iperottedrico \(B_3\), ordine 48) dal gruppo combinatorio del cubo sulle etichette a 6 bit. T201 corregge ulteriormente il confronto: soltanto 16 delle 48 isometrie del point set preservano gli spigoli Hamming-1; il gruppo combinatorio completo è \((B_3\times B_3)\rtimes\mathbb Z_2\), ordine 4608.

Quindi:
- i quattro settori ANOVA sono sottospazi invarianti per l'azione prodotto considerata;
- i settori da 7 e 49 dimensioni non sono irriducibili di \(B_3\);
- la struttura Fano/GL(3,2) non va identificata con una rappresentazione reale tridimensionale fedele: il gruppo Fano ha ordine 168 e la sua rappresentazione reale fedele naturale richiede il settore di dimensione 6, non una falsa identificazione con \(O(3)\).

### B3. Positività, energia e rigidità spettrale — T200

Il Laplaciano del grafo Q6 ha spettro esatto
\[
0,2,4,6,8,10,12
\]
con molteplicità binomiali \(\binom 6j\); il gap del grafo è 2. Le forme di Dirichlet sui settori rep e sign hanno spettro da 2 a 6; sul settore misto da 4 a 12. Il fattore 2 del costo energetico misto è una proprietà esatta delle matrici intere del modello auditato. La curvatura di Ollivier del grafo Hamming-1 è riportata costante \(2/7\) su tutti i 192 spigoli.

Questi risultati sono un riferimento matematico per costruire operatori anisotropi, ma non costituiscono ancora un modello neuroscientifico né una prova di prestazioni di una rete neurale.

### B4. Torsione, operatore esterno e stabilità — dossier 15–18

Il modello BBGN usa
\[
H_\tau=\tau(e_{012}-e_{345}),\qquad
K_T=\varepsilon(H_\tau)+\varepsilon(H_\tau)^*
\]
sull'algebra esterna \(\Lambda^*(\mathbb R^6)\), di dimensione 64. Per \(\tau=1\), i certificati riportano simmetria, anticommutazione con lo scambio dei due blocchi, rango 28, nucleo 36 e spettro
\[
\{-\sqrt2^{(2)},-1^{(12)},0^{(36)},1^{(12)},\sqrt2^{(2)}\}.
\]
La relazione polinomiale è
\[
K_T(K_T^2-I)(K_T^2-2I)=0.
\]
La decomposizione graduata dei settori è algebrica e non va chiamata coomologia di Q6. Le analisi di perturbazione distinguono la stabilità del rango nella classe generica dalle condizioni più forti necessarie per conservare l'intero polinomio minimo e l'antisimmetria di scambio.

Il ciclo cubico \(z=c_{012}-c_{345}\) ha \(\partial_2z=0\), supporto di 12 facce e pairing lineare con la torsione nullo per la ragione di bordo
\[
\langle db,z\rangle=\langle b,\partial_2z\rangle=0.
\]
L'invariante quadratico \(\mathcal E_T(z)=12\) e il Gram \(G_T(z)=2I_6\) sono invece informazioni non lineari e gauge-invarianti riportate nel dossier 15.

### B5. Cartan discreto e separazione curvatura/torsione — T190

T190 documenta una costruzione Cartan discreta SO(3) su Q6: la curvatura rotazionale si concentra soprattutto nel settore angolare intra-shell, mentre la torsione di chiusura si concentra soprattutto nel settore misto. È una verifica numerica con convenzioni specifiche e non va confusa con il modello BBGN SO(6) a coframe \(b_{x,k}\), né con il ponte B7. L'interpretazione PSU/Anti-Twin resta dichiaratamente candidata e non dimostra un limite continuo.

### B6. Cobordo covariante e curvature — T114

T114 fornisce un teorema finito di covarianza di gauge per il cobordo cubico con trasporti SU(2), con convenzioni esplicite sugli ancoraggi delle celle. In campo piatto il cobordo è nilpotente; con link curvi il quadrato è in generale non nullo e rappresenta l'ostruzione di curvatura. È un precedente strutturale utile, ma non è lo stesso operatore del fascio B7 SO(2), né prova un limite di Dirac continuo.

---

## C. Mappa di orientamento nel repository

| Riferimento | Dove trovarlo | Perché leggerlo |
|---|---|---|
| T114 | [T114](../../theorems/T114-q6-gauge-covariant-cubical-dirac-kaehler.md) | Definizione e prova della covarianza di gauge del cobordo cubico; distinzione piatto/curvo. |
| T190 | [T190](../../theorems/T190-q6-discrete-cartan-rt.md) | Costruzione Cartan discreta \((R,T)\) e limiti dichiarati. |
| T197 | [T197](../../theorems/T197-q6-cubical-complex-hodge.md) | Quale complesso è Q6, ranghi e Betti del 2-scheletro. |
| T198 | [T198](../../theorems/T198-q6-bulk-boundary-hodge.md) | Relazione bulk-boundary e Hodge. |
| T199 | [T199](../../theorems/T199-q6-symmetry-representation.md) | Gruppo di isometrie e status della decomposizione 1+7+7+49. |
| T200 | [T200](../../theorems/T200-q6-positivity-spectral.md) | Positività e spettro settoriale esatto. |
| T201 | [T201](../../theorems/T201-q6-kernel-mixed-identification.md) | Correzione: i due spazi di dimensione 49 non coincidono; costituente comune di dimensione 6. |
| T202 | [T202](../../theorems/T202-q6-cup-product.md) | Prodotto cup del 2-scheletro: struttura coomologica moltiplicativa banale. |

**Percorso di lettura consigliato:** T197 → T199 → T200 → T201 → T202 → T114 → T190. Prima fissare carrier, simmetrie e Hodge; solo dopo costruire operatori e interpretazioni geometriche.

## D. Programma di lavoro richiesto a Borgi

1. **Audit della geometria proiettiva orientata.** Definire in modo intrinseco gli oggetti proiettivi, l'orientazione, i due settori a 7 elementi e le mappe di incidenza Fano. Produrre matrici d'incidenza e verificare equivarianza rispetto al gruppo effettivo.
2. **Compatibilità Fano–Q6.** Costruire una mappa esplicita tra i punti/rette del piano di Fano e i settori/coordinate del carrier. Specificare dominio, codominio, fibre, kernel e immagine. Non basta la cardinalità 7.
3. **Hodge e trasporto.** Confrontare il cobordo cubico ordinario, il cobordo covariante T114 e gli operatori BBGN; dichiarare per ciascuno se è un complesso, un differenziale covariante con curvatura, o un operatore autoaggiunto.
4. **Canale misto di dimensione 6.** Usare T201 come vincolo: se un accoppiamento tra \(V_{11}\) e \(\ker d_3\) è necessario, isolare il costituente comune twistato di dimensione 6 e costruire un intertwiner canonico, non scelto a caso.
5. **Rete neurale geometrica anisotropa.** Proporre una rete con operatori equivarianti per i gruppi corretti, energy/gap controllabili e ablation per i settori 1,7,7,49. Separare benchmark sintetici, dati visivi e interpretazioni neurobiologiche.
6. **Confronto sperimentale.** Baseline: MLP, CNN, GNN sul grafo, cellular/sheaf neural network e modello anisotropo BBGN. Split dei dati, metriche, semi, intervalli di confidenza e test statistici preregistrati.

## E. Questioni aperte e criteri di accettazione

- **OPEN:** costruzione canonica della mappa Fano→Q6 e prova di commutatività completa.
- **OPEN:** identificazione geometrica intrinseca della graduazione 1+7+7+49 con la geometria proiettiva orientata.
- **OPEN:** interpretazione neuroscientifica dei settori e validazione su dati reali.
- **OPEN:** limite continuo degli operatori discreti e confronto con operatori differenziali standard.

Ogni nuovo risultato va etichettato **PROVED**, **EXACT_CERTIFICATE**, **NUMERIC**, **CONDITIONAL** oppure **OPEN**. I risultati numerici non vanno promossi a teoremi senza una dimostrazione o un certificato esatto.

## F. Materiale precedente incluso in questo fascicolo

La ricostruzione B1–B6 incorpora i contenuti matematici pertinenti dei dossier precedenti 1–21 e del dossier comparativo 25: fascio e pesi B7 sono citati solo quando servono a delimitare il ponte; i dossier Q6 su torsione, algebra esterna, Fano, simmetrie, coomologia, Hodge e Cartan sono riassunti qui in forma autonoma. Per il testo tecnico completo e i certificati sorgente, consultare i dossier numerati nella [cartella del progetto](https://github.com/fabianleonaressi95/theorem/tree/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn), gli script in `scripts/audits/` e i JSON in `audits/`. Questa sezione è una ricostruzione orientativa, non una trascrizione letterale dei file storici.



## Appendici documentali integrali e riferimenti di verifica

Le fonti precedenti non sono sostituite da riassunti: le trascrizioni integrali sono raccolte nei tre archivi seguenti, con percorso originale, URL GitHub e SHA del blob per ogni singolo file.

- [Dossier numerati 01–25, copia integrale](29_materiali_integrali_dossier_01_25.md). Per la lettura Q6: dossier 01–06, 14–17, 21 (fibratura Fano) e 25.
- [Script pertinenti di scripts/audits, copia integrale](30_materiali_integrali_scripts_audits.md): 91 sorgenti tra Python, GAP e shell. Partire da audit_desargues_projective_coordinates.py, audit_fano_theorem.py, q6_bbgn_*, q6_bgn_*, q6_fano_*, q6_kt_*, q6_torsion_exterior_operator.py, t270_fano_q6_representation.py, t276f_singer_q6_c60.py, t277_singer_dh_q6_phase.py e t301_*.
- [Certificati JSON di audits, copia integrale](31_materiali_integrali_audits_json.md): 46 file JSON, ciascuno con link e SHA alla sorgente.

### Orientamento nel repository dei teoremi
- [T114 — Q6 gauge-covariant cubical Dirac–Kähler](../../theorems/T114-q6-gauge-covariant-cubical-dirac-kaehler.md)
- [T190 — Q6 discrete Cartan](../../theorems/T190-q6-discrete-cartan-rt.md)
- [T197 — Q6 cubical complex and Hodge](../../theorems/T197-q6-cubical-complex-hodge.md)
- [T198 — bulk–boundary Hodge](../../theorems/T198-q6-bulk-boundary-hodge.md)
- [T199 — symmetry representation](../../theorems/T199-q6-symmetry-representation.md)
- [T200 — positivity and spectral gap](../../theorems/T200-q6-positivity-spectral.md)
- [T201 — kernel/mixed-sector identification](../../theorems/T201-q6-kernel-mixed-identification.md)
- [T202 — cup product](../../theorems/T202-q6-cup-product.md)

Le etichette epistemiche e i limiti di ciascun risultato restano quelli dei rispettivi dossier e teoremi: gli script sono audit riproducibili, i JSON sono output/certificati, non dimostrazioni automatiche di ogni interpretazione geometrica o neuroscientifica.
