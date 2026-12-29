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


# Appendice integrale Q6 / Fano / BBGN per il programma Borgi

I testi e i sorgenti seguenti sono incorporati materialmente in questo dossier. Non sono estratti né riassunti. Per ogni oggetto sono conservati percorso, URL e SHA del file sorgente. Gli script e i JSON sono documentazione di audit: non trasformano automaticamente un risultato numerico in una dimostrazione.

## Dossier numerati pertinenti — testo integrale


### Fonte integrale: `bibliography/fano-q6-bbgn/01_indice_lettura_e_schede.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/01_indice_lettura_e_schede.md
- Blob SHA-1: `c538f59d89530f3d5e50d7c3c7bce3d6e5db3ecf`
- Trascrizione integrale, senza riscrittura:

````markdown
# Indice Bibliografico Completo e Pagine da Leggere (Fano / Q6 / BBGN)

Corpus deduplicato tramite **SHA-256**: **33 PDF unici** (15 allegati dal gruppo di ricerca + 18 nuovi PDF open-access scaricati e verificati).  
Tutti gli hash completi sono registrati in `fano_bibliography_archive/SHA256SUMS.txt` e verificati con `sha256sum -c SHA256SUMS.txt` (0 errori, 0 duplicati).

---

## Parte A — Nuovi PDF Open-Access Scaricati (`fano_bibliography_archive/new_literature/`)

### A1. Piano di Fano, $PG(2,2)$ e Gruppo $GL(3,2) \cong PSL(2,7)$

| File | Autori, Titolo, Anno | Identificatore / Provenienza / Licenza | Pagine PDF da leggere | Rilevanza matematica |
|---|---|---|---|---|
| `Cameron_2015_Projective_and_Polar_Spaces.pdf` | P. J. Cameron, *Projective and Polar Spaces*, QMW Maths Notes 13 (ed. 2000/2015) | Author OA (`cameroncounts.wordpress.com`) | pp. 1–16 (Cap. 1), pp. 17–26 (Cap. 2), pp. 27–38 (Cap. 3, esp. §3.1 su $GF(2)$) | Assiomi proiettivi, piani desarguesiani/pappiani, coordinatizzazione su $\mathbb{F}_2$, sottospazi e dualità |
| `Brown_Loehr_2009_PSL27_GL32.pdf` | E. Brown, N. Loehr, *Why is $PSL(2,7) \cong GL(3,2)$?*, Amer. Math. Monthly / MAA Notes (2009) | Author OA (`personal.math.vt.edu`) | pp. 1–6 (intero articolo) | Isomorfismo eccezionale $\mathrm{Aut}(PG(2,2)) \cong GL(3,2) \cong PSL(2,7)$ (ordine 168), azioni su 7 punti e 7 rette |
| `FushidaHardy_2021_Klein_Quartic_Fano.pdf` | S. Fushida-Hardy, *Crocheting an Isomorphism between the Automorphism Groups of the Klein Quartic and Fano Plane*, Bridges 2021 | OA Proceedings (`archive.bridgesmathart.org`) | pp. 1–4 (intero articolo) | Realizzazione geometrico-topologica dell'isomorfismo $\mathrm{Aut}(\text{Klein}) \cong PSL(2,7) \cong GL(3,2)$ |
| `DeVos_Galois_Exceptional_Actions.pdf` | M. DeVos, *Galois' Exceptional Actions*, SFU Lecture Notes | Author OA (`sfu.ca/~mdevos`) | pp. 1–2 (intero testo) | Azioni transitive di $PSL(2,q)$ su $q$ punti ($q=5,7,11$) e stabilizzatore $S_4$ in $PSL(2,7)$ |
| `Baez_2002_The_Octonions_arXiv_math0105155.pdf` | J. C. Baez, *The Octonions*, Bull. AMS (2002) | `arXiv:math/0105155` (arXiv non-exclusive) | pp. 4–7 (§2.1, tavola di Fano e ottetti), pp. 18–19 | Piano di Fano come regola moltiplicativa degli ottonioni, orientamento ciclico delle 7 rette, $G_2$ e $GL(3,2)$ |

### A2. Configurazioni di Pappo e Desargues

| File | Autori, Titolo, Anno | Identificatore / Provenienza / Licenza | Pagine PDF da leggere | Rilevanza matematica |
|---|---|---|---|---|
| `Horvath_2023_Bridge_Desargues_Pappus_arXiv2305.08859.pdf` | Á. G. Horváth, *The Bridge between Desargues' and Pappus' Theorems*, Discrete Math. (2025) / arXiv (2023) | `arXiv:2305.08859`, DOI: `10.1016/j.disc.2025.114889` (CC-BY 4.0) | pp. 1–10 (intero articolo) | Ponte sintetico tra configurazioni di Desargues e Pappo senza coordinatizzazione |

### A3. Matrici d'Incidenza, Codici Lineari e Matroidi ($F_7$)

| File | Autori, Titolo, Anno | Identificatore / Provenienza / Licenza | Pagine PDF da leggere | Rilevanza matematica |
|---|---|---|---|---|
| `Sharififar_etal_2024_Fano_NonFano_Matroids_arXiv2407.12215.pdf` | A. Sharififar, P. Sadeghi, N. Aboutorab, *Generalization of the Fano and Non-Fano Index Coding Instances* (2024) | `arXiv:2407.12215` (arXiv non-exclusive) | pp. 1–4, 6–10 | Matroide di Fano $F_7$ rappresentabile linearmente **solo** su campi di caratteristica 2; confronto con non-Fano |
| `Sin_Sorci_Xiang_2020_Linear_Representations_LDPC_arXiv1908.06824.pdf` | P. Sin, J. Sorci, Q. Xiang, *Linear Representations of Finite Geometries and Associated LDPC Codes*, JCTA (2020) | `arXiv:1908.06824`, DOI: `10.1016/j.jcta.2020.105238` (arXiv OA) | pp. 1–6 (rango matrici d'incidenza e codici LDPC) | Rango delle matrici d'incidenza di geometrie finite e caratterizzazione tramite iperpiani |
| `Fleming_2009_Error_Correcting_Codes_Projective_Planes.pdf` | P. Fleming, *Error Correcting Codes and Finite Projective Planes*, MICS (2009) | OA Proceedings (`micsymposium.org`) | pp. 1, 4–10 | Codice di Hamming $[7,4,3]_2$ costruito dalla matrice di incidenza del piano di Fano |
| `Sadiki_etal_2023_Linear_Codes_Fano_Plane.pdf` | F. Sadiki, A. Ibraimi, Y. Salihi, M. Xhaferi, *Three-Dimensional Linear Codes and Coordinated Finite Projective Plane*, JNSM (2023) | OA (`eprints.unite.edu.mk`) | pp. 1–3, 5–8 | Codici lineari tridimensionali su $\mathbb{F}_2$ associati al piano di Fano coordinatizzato |
| `Oxley_1983_Bases_Circuits_Binary_Matroids.pdf` | J. G. Oxley, *On the Numbers of Bases and Circuits in Simple Binary Matroids*, Eur. J. Combin. 4 (1983), 169–178 | Author OA (`math.lsu.edu/~oxley`) | pp. 1–4 (intero teorema principale) | Disuguaglianza $b(M) \ge 2c(M)$ per matroidi binarie semplici; uguaglianza caratterizza la somma diretta con il matroide di Fano $F_7$ |
| `Kingan_2018_Quasiregular_Matroids_EJC.pdf` | S. R. Kingan, *Quasiregular matroids*, Electron. J. Combin. 25(3) (2018), #P3.21 | OA (CC BY-ND 4.0) | pp. 1–4 (introduzione e minori esclusi $F_7, F_7^*$) | Matroidi regolari come matroidi binarie prive di minori $F_7$ e $F_7^*$; decomposizioni su $PG(3,2)$ |

### A4. Cellular Sheaves, Operatori di Hodge, Coomologia Discreta e Sheaf Neural Networks

| File | Autori, Titolo, Anno | Identificatore / Provenienza / Licenza | Pagine PDF da leggere | Rilevanza matematica |
|---|---|---|---|---|
| `Hansen_Ghrist_2019_Spectral_Theory_Cellular_Sheaves_arXiv1808.01513.pdf` | J. Hansen, R. Ghrist, *Toward a Spectral Theory of Cellular Sheaves*, J. Appl. Comput. Topol. 3 (2019), 315–358 | `arXiv:1808.01513`, DOI: `10.1007/s41468-019-00038-7` (arXiv OA) | pp. 5–12 (§2–3: cellular sheaves, cobordo $d$, Laplaciano di Hodge $L_\mathcal{F}^k$), pp. 15–25 | Fondazione della teoria spettrale dei cellular sheaves: decomposizione di Hodge, $\ker(L_\mathcal{F}^k) \cong H^k(X;\mathcal{F})$, interlacing |
| `Curry_2014_Sheaves_Cosheaves_Applications_arXiv1303.3255.pdf` | J. M. Curry, *Sheaves, Cosheaves and Applications*, PhD Thesis, UPenn (2014) | `arXiv:1303.3255` (arXiv OA) | Cap. 4–6 (cellular sheaves/cosheaves e coomologia discreta) | Trattazione categoriale e omologica completa dei fasci cellulari su complessi regolari |
| `Hansen_Gebhart_2020_Sheaf_Neural_Networks_arXiv2012.06333.pdf` | J. Hansen, T. Gebhart, *Sheaf Neural Networks* (2020) | `arXiv:2012.06333` (arXiv OA) | pp. 1–6 (intero articolo) | Prima formulazione delle Sheaf Neural Networks basate sul Laplaciano di fascio per relazioni asimmetriche/segnate |
| `Bodnar_etal_2022_Neural_Sheaf_Diffusion_arXiv2202.04579.pdf` | C. Bodnar, F. Di Giovanni, B. P. Chamberlain, P. Liò, M. Bronstein, *Neural Sheaf Diffusion: A Topological Perspective on Heterophily and Oversmoothing in GNNs*, NeurIPS (2022) | `arXiv:2202.04579`, DOI: `10.52202/068431-1346` (arXiv OA) | pp. 1–10 (teoria, gerarchia di fasci e separazione lineare in $\ker(L_\mathcal{F})$) | Prova che la banalità del fascio causa oversmoothing/eterofilia; mappe di restrizione ortogonali/generali controllano lo spazio armonico |
| `Barbero_etal_2022_Sheaf_NN_Connection_Laplacians_arXiv2206.08702.pdf` | F. Barbero, C. Bodnar, H. S. de Ocáriz Borde, M. Bronstein, P. Veličković, P. Liò, *Sheaf Neural Networks with Connection Laplacians* (2022) | `arXiv:2206.08702` (arXiv OA) | pp. 1–6 | Costruzione di fasci tramite Connection Laplacians ortogonali (allineamento di spazi tangenti) |
| `Sheafification_HOMP_2025_arXiv2509.23020.pdf` | J. Hume, P. Liò, *On the Sheafification of Higher-Order Message Passing*, Cambridge Part III Essay (2025) | `arXiv:2509.23020` (arXiv OA) | pp. 1–10, 19–33 | Estensione della diffusione di fascio al *Higher-Order Message Passing* (HOMP) su complessi cellulari tramite Laplaciani di Hodge di grado $k$ |

---

## Parte B — Corpus Allegato Verificato (`fano_bibliography_archive/attached_corpus/`)

| File (prefisso `6b3042bb-` omesso per brevità) | Autori, Titolo, Anno | Stato legale / Note tecniche | Pagine PDF da leggere | Livello |
|---|---|---|---|---|
| `20_copia-1-7c1f.pdf` | L. Babai, *Combinatorics and Probability — Lecture 20: Finite Projective Planes* (2005) | Dispense universitarie (UChicago) | pp. 1–2 | Fondamento classico |
| `DMmaxi_copia-d6c0.pdf` | L. Babai, *Discrete Mathematics Lecture Notes* (2003–2004, preliminare) | Copyright L. Babai (uso interno studio) | pp. 107–110 (Cap. 7: *Finite Projective Planes*) | Fondamento classico |
| `Dean_copia-bdfd.pdf` | K. Dean, *Projective Geometry* | Nota didattica | pp. 1–8 (priorità pp. 5–8: spazi finiti e Fano) | Fondamento classico |
| `FiniteProjectivePlanes_copia-2ae0.pdf` | B. Doyle, B. Voce, W. C. Lim, C. H. Lo (sup. A. Pál), *Finite Projective Geometry* (2015) | Progetto Imperial College London | pp. 1–17, 20–21 (Bruck–Ryser) | Fondamento classico |
| `finite_geometry_copia-84da.pdf` | A. Bishnoi, *Finite Geometry and Combinatorial Applications* | Dispense universitarie | pp. 17–24 (piani proiettivi, Fano, Desargues), pp. 31–40 | Fondamento classico |
| `bigGeom_copia-f68c.pdf` | C. Godsil, *Geometry: Finite, Real, Imaginary* (2020) | Dispense/libro autore (382 pp.) | pp. 39–46 (Cap. 4: *Projective Planes*), pp. 47–54 (Cap. 5), pp. 67–68 | Fondamento classico |
| `Hout7Engl_copia-756f.pdf` | *Lecture Algebra 2 — Chapter 7: Fields* | Dispense universitarie (encoding testuale parzialmente corrotto sui simboli) | pp. 1–5 (priorità pp. 4–5) | Fondamento classico |
| `jgg0101_copia-6867.pdf` | M. Palej, *A Simple Proof for the Theorems of Pascal and Pappus*, J. Geom. Graph. 1(1) (1997), 1–3 | Articolo pubblicato (JGG) | pp. 1–3 | Fondamento classico |
| `613-Article-Text-pdf-3430-1-10-20250930-dfa5.pdf` | V. O. Pshyk, *On Pappian and Desarguesian affine planes*, Mat. Stud. 64(1) (2025), 92–98 | Articolo OA (*Matematychni Studii*) | pp. 1–7 | Fondamento classico |
| `1-s2.0-S0925772112000247-main_copia-54e1.pdf` | N. Magaud, J. Narboux, P. Schreck, *A case study in formalizing projective geometry in Coq: Desargues theorem*, Comput. Geom. 45 (2012), 406–424 | Elsevier (solo uso interno ricerca; no redistribuzione) | pp. 1–19 | Formalizzazione |
| `fulltext_copia-4701.pdf` | M. Bezem, R. D. A. Hendriks, *On the Mechanization of the Proof of Hessenberg's Theorem in Coherent Logic*, J. Autom. Reason. 40(1) (2008), 61–85 | DOI: `10.1007/s10817-007-9086-x` (VU Research Portal OA) | pp. 2–4, 6–10, 13–20, 22–25 | Formalizzazione |
| `Stolfi_SRC-RR-36_copia-291e.pdf` | J. Stolfi, *Primitives for computational geometry* (DEC SRC-RR-36, 1989 / Academic Press 1991) | **Solo immagine (senza layer OCR)**; copyright DEC SRC (uso interno) | pp. 13–24, 25–70, 71–106, 119–142 (previa OCR) | Fondamento classico (orientamento) |
| `Dalla-geometria-proiettiva-orientata-al-piano-di-Fano-BBGN-su-Q6-7563.pdf` | Baldi–Borgi–Guadagnuolo–Naressi, *Dalla geometria proiettiva orientata al piano di Fano: la costruzione BBGN su Q6* | Nota preliminare interna BBGN | pp. 1–6 | BBGN–Q6 |
| `Torsione-discreta-orientamento-proiettivo-e-geometria-di-Fano-167d.pdf` | Baldi–Borgi–Guadagnuolo–Naressi, *Torsione discreta, orientamento proiettivo e geometria di Fano* | Nota preliminare interna BGN/BBGN | pp. 1–8 | BBGN–Q6 |
| `Poincare_geometria_proiettiva_orientata-39fd.pdf` | F. L. Naressi, *Dall'osservazione celeste alle rappresentazioni geometriche di Poincaré* (dic. 2026) | Nota interna RGS–PRISM | pp. 1–4 | Contesto / orientamento |


## Parte C — Dossier tecnici BBGN–Q6

- **Dossier 25 — Confronto dei difetti di curvatura Fano/BGTD**: `25_confronto_difetti_curvatura_fano_BGTD.md`. Distingue rango della fibra, rango del difetto locale e rango dell'ostruzione globale; dimostra (\operatorname{rank}(I-P)=6), la decomposizione reale (\mathbb R^7=\mathbb R\mathbf1\oplus E_1\oplus E_2\oplus E_3) e il ponte rappresentazionale, lasciando OPEN l'intertwiner effettivo con BGTD e il rango globale della sua matrice (D_1^\alpha D_0^\alpha).

- **Dossier 25, §9 — confronto delle olonomie BGTD/Fourier**: test numerico delle olonomie sulle nove stelle duali e confronto angolare con i tre settori (E_k), con avvertenza esplicita che i complessi primale e duale non sono identificati.

- **Dossier 25, §10 — cellulazione duale comune**: confronto gauge-invariante delle olonomie BGTD e del candidato Fano dualizzato sul medesimo complesso duale (14 vertici, 21 spigoli, 9 facce).

````


### Fonte integrale: `bibliography/fano-q6-bbgn/02_confronto_classici_vs_BBGN_Q6.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/02_confronto_classici_vs_BBGN_Q6.md
- Blob SHA-1: `492636426e2615a21cc6162bd6455a20fd98c6fc`
- Trascrizione integrale, senza riscrittura:

````markdown
# Audit Scientifico: Risultati Classici, Teorema di Guadagnuolo (Esempio 5.3) e Costruzione BBGN su $Q_6$

**Regola epistemica**: nessun risultato originale o ipotesi di programma **BBGN** (Baldi–Borgi–Guadagnuolo–Naressi) viene attribuito alla letteratura classica, e nessuna compatibilità strutturale viene presentata come equivalenza già dimostrata.

Legenda dei livelli epistemici:
- **Teorema dimostrato**: dimostrazione matematica completa (letteratura classica o file di audit formale nel repository).
- **Identità combinatoria esatta**: identità finita verificata su $\mathbb{Z}$ o $\mathbb{Q}$.
- **Certificato computazionale**: verifica eseguita tramite script deterministico riproducibile su $\mathbb{Q}$ o con tolleranza floating-point dichiarata.
- **Evidenza numerica**: spettri, autovalori o metriche empiriche dipendenti da embedding/parametri.
- **Ipotesi o programma di ricerca**: ponte strutturale o estensione non ancora dimostrata.

---

## 1. Confronto Strutturale: Piano di Fano, $GL(3,2)$, Complesso Cubico $Q_6$ e BBGN

| Asse di analisi | Risultati Classici Consolidati | Stato nel Repository & Costruzione BBGN su $Q_6$ | Livello Epistemico & Riferimenti nel Repo |
|---|---|---|---|
| **1. Piano di Fano $PG(2,2)$ e due sottopiani su $Q_6$** | $PG(2,2)$ è l'unico piano proiettivo di ordine $2$ ($7$ punti, $7$ rette, $3$ punti/retta, $3$ rette/punto; Cameron 2015, Babai 2005). In $PG(5,2) = \mathbb{P}(\mathbb{F}_2^6)$, $V_L\oplus\{0\}$ e $\{0\}\oplus V_R$ formano due $PG(2,2)$ sghembi. | $Q_6 = \mathbb{F}_2^6 = V_L \oplus V_R$ ($\mathbb{F}_2^3 \oplus \mathbb{F}_2^3$) individua due copie coordinate di $PG(2,2)$ disgiunte in $PG(5,2)$ e $64 = 1 + 7 + 7 + 49$ stati. | **Teorema dimostrato** (conseguenza diretta della struttura vettoriale su $\mathbb{F}_2^6$; *Dalla geom. proiettiva...* §4.1). **Ipotesi / programma**: compatibilità globale con l'azione di $GL(3,2)\times GL(3,2)$ e $C$. |
| **2. Gruppo $GL(3,2) \cong PSL(2,7)$ e cicli di Singer** | $\mathrm{Aut}(PG(2,2)) \cong GL(3,2) \cong PSL(2,7)$ di ordine $168$ (Brown–Loehr 2009); Singer (1938) dimostra l'esistenza di collineazioni cicliche di ordine $7$ (ciclo di Singer $C_7$). | `FanoSinger.lean` e `research/fano_heptagonal_bipyramid/` studiano l'azione del ciclo di Singer $C_7$ vs il gruppo diedrale $D_7$ della bipiramide eptagonale $B_7$, documentando ostruzioni di rango e non-isomorfismo diretto tra $B_7$ e il grafo di Heawood. | **Identità combinatoria esatta / Teorema dimostrato** per le ostruzioni di rango $C_7$ (`research/fano_singer_oriented_incidence/`); **Ipotesi / programma** per l'immersione equivariante completa in $Q_6$. |
| **3. Matroidi, codici e incidenza** | Il matroide di Fano $F_7$ è rappresentabile linearmente **sse** $\mathrm{char}(\mathbb{F}) = 2$ (Sharififar et al. 2024); caratterizza le matroidi regolari per minori esclusi (Kingan 2018) e l'uguaglianza $b(M)=2c(M)$ (Oxley 1983). La matrice d'incidenza genera il codice di Hamming $[7,4,3]_2$ (Fleming 2009; Sin–Sorci–Xiang 2020). | I 7 punti di ciascun sottopiano coordinato codificano i bit di parità di $PG(2,2)$, ma nei PDF BBGN allegati non è ancora costruita una struttura di incidenza/codifica globale sui $49$ stati misti. | **Teorema dimostrato** (letteratura classica); **Ipotesi o programma di ricerca** per la struttura d'incidenza estesa a $Q_6$. |
| **4. Configurazioni di Pappo e Desargues** | Valgono in $PG(2,2)$ (essendo coordinatizzato sul campo $\mathbb{F}_2$); formalizzazioni in Coq (Magaud–Narboux–Schreck 2012) e logica coerente (Bezem–Hendriks 2008); ponte sintetico (Horváth 2025). | Ciascuno dei due sottopiani $V_L\setminus\{0\}$ e $V_R\setminus\{0\}$ è internamente pappiano e desarguesiano; la presenza di configurazioni di Pappo/Desargues trasverse sui $64$ stati di $Q_6$ è esplicitamente aperta. | **Teorema dimostrato** su singolo $PG(2,2)$; **Ipotesi o programma di ricerca** su $Q_6$ (Teorema 6 / Teorema H). |
| **5. Dualità antipodale vs involuzione complementare $C$** | Stolfi (1991): in geometria proiettiva orientata reale $S^n$, $x \mapsto -x$ è lineare e preserva $S^n$. Su $\mathbb{F}_2$, $-1 = 1$, quindi l'antipodalità lineare collassa nell'identità. | $C(v) = v + \mathbf{1} = 63 - v$ su $Q_6$ ha $C^2 = \mathrm{id}$, $\mathrm{Fix}(C) = \emptyset$, e quozienta $Q_6$ in $32$ vertici, $96$ spigoli, $120$ facce (`docs/Q6_CELLULAR_SHEAF_BOCHNER_FORMAN_BRIDGE.md` §5). $C(0) = \mathbf{1}$, quindi $C$ **non** agisce su $PG(5,2)$. Per la connessione $SU(2)$, $A_i(v+\mathbf{1}) = R A_i(v) R^{-1}$ induce $H_{ij}(v+\mathbf{1}) = R H_{ij}(v) R^{-1}$. | **Identità combinatoria esatta** ($C^2=\mathrm{id}$, orbite $32/96/120$, covarianza di placchetta); **Ipotesi / programma** il trasporto discreto di Möbius (Teorema 5 / Teorema G). |
| **6. Connessione, torsione e decomposizione di Hodge su $Q_6$** | Decomposizione di Hodge su complessi cellulari e fasci (Hansen–Ghrist 2019); torsione discreta su mesh simpliciali (Braune–Gillespie–Tong–Desbrun 2025, DOI `10.1145/3731197`). | (a) **Grado 0 spinoriale** (`docs/Q6_CELLULAR_SHEAF_BOCHNER_FORMAN_BRIDGE.md`, `scripts/audit_q6_d6_bochner_weitzenbock.py`): per $\rho: SU(2) \to SO(4)$, il residuo diagonale di Forman è $F_0 = 0$ e $B_0 = H_0$ (verificato numericamente su dim 128), con dicotomia $\dim \ker B_0 \in \{4,0\}$.<br>(b) **Torsione affine-teleparallela** (`T386.9`): su $Q_6$ (64 vertici, 192 spigoli, 240 quadrati), la coframe $b_{x,k}$ ha curvatura rotazionale nulla e torsione traslazionale non nulla su **96 quadrati** ($48$ sinistra + $48$ destra, $0$ misti) con legge *exchange-odd* $S_* b(\tau) = b(-\tau)$.<br>(c) **Settori FEEC A e B** (`T245`): su $L_1 = D_0 D_0^T + D_1^T D_1$ ($D_1 D_0 = 0$), il rapporto $\mathrm{Tr}(\text{curl})/\mathrm{Tr}(\text{grad})$ separa il settore A (`1.3494`) dal settore B (`1.0711`). | **Teorema dimostrato** (basi $F_0=0$ e dicotomia $4/0$ in grado 0); **Certificato computazionale** (`audit_q6_d6_bochner_weitzenbock.py`, `T386.9`); **Evidenza numerica** (spettri FEEC A/B `T245`); **Ipotesi / programma** per la chiusura grado 1 Bochner–Forman su $Q_6$ e l'operatore $K_T$ globale. |

---

## 2. Recupero e Formalizzazione del Teorema di Guadagnuolo (Esempio 5.3 — Bipiramide Eptagonale $B_7$)

Riferimento: F. M. Guadagnuolo, A. Borgi, D. Thanou, P. Liò, *A Bochner–Weitzenböck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion*, `arXiv:2610.28455` (2026), e protocolli `T386.2`–`T386.5` nel repository.

### Distinzione rigorosa tra i tre livelli

1. **Fascio originale di Guadagnuolo (Esempio 5.3 su $B_7$) — NON è una connessione BGTD né una costruzione su $Q_6$**:
   - Complesso simpliciale $B_7$ (sospensione del 7-ciclo): $9$ vertici ($A, B, v_0,\dots,v_6$), $21$ spigoli ($e_i, a_i, b_i$), $14$ facce triangolari ($U_i, L_i$).
   - Fibre scalari $\mathcal{F}(\sigma) = \mathbb{R}$ su ogni simplesso, pesi $q_A = q_B = 3$, $(q_0,\dots,q_6) = (1,6,11,8,11,6,1)$, restrizioni $F_{v\le e}$ e $F_{e\le t}$ pari al peso del vertice opposto.
   - **Risultato certificato su $\mathbb{Q}$** (`T386.3`, verificato in questa sessione via `fractions.Fraction`): le matrici $D_0 \in M_{21\times 9}(\mathbb{Z})$ e $D_1 \in M_{14\times 21}(\mathbb{Z})$ sono coniugate diagonalmente da $(S_0, S_1, S_2)$ al cobordo simpliciale ordinario $(\partial_0, \partial_1)$ di $S^2$. Pertanto:
     $$D_1 D_0 = 0, \qquad \operatorname{rank}(D_0) = 8, \qquad \operatorname{rank}(D_1) = 13, \qquad (\dim H^0_{\mathcal{F}}, \dim H^1_{\mathcal{F}}, \dim H^2_{\mathcal{F}}) = (1, 0, 1).$$
     Solo la coomologia intermedia $H^1_{\mathcal{F}}$ si annulla (la frase informale «coomologia banale» è imprecisa se riferita a tutti i gradi).
   - **Riproduzione esatta della tabella di curvatura dell'Esempio 5.3 (`EXACT_CERTIFICATE`)**: calcolando direttamente da $L_1 = D_0 D_0^T + D_1^T D_1$ il residuo diagonale di Bochner–Forman $F_1(e) = (L_1)_{e,e} - \sum_{e'\neq e}|(L_1)_{e,e'}|$ (`09_audit_metriche_curvatura_simmetrie_B7.md`), gli spigoli trasversali si cancellano identicamente e sopravvivono i soli spigoli paralleli con prodotto $\pm q_a q_b$ degli **estremi non condivisi** (correggendo la vecchia formula abbreviata $-\sum q_x q_y$). Si recuperano esattamente tutti e $21$ i valori originali: equatoriali `[38, 116, 34, 34, 116, 38, 8]`, raggi superiori/inferiori `[2, 2, 12, 194, 12, 2, 2]`.

2. **Connessione BGTD (Braune–Gillespie–Tong–Desbrun 2025) su $B_7$**:
   - Poiché fibre $\mathbb{R}$ hanno gruppo di struttura $O(1)$ (parte connessa banale), `T386.4`–`T386.5` estendono le fibre a $\mathcal{E}(\sigma) = \mathcal{F}(\sigma)\otimes\mathbb{R}^2 \cong \mathbb{R}^2$ con trasporto duale $R_e = \exp(\alpha_e J) \in SO(2)$ ($\alpha^{LC} = \eta + \lambda$, duale baricentrico).
   - **Attenzione critica**: per questa connessione curva, **$D_1^\alpha D_0^\alpha \neq 0$** (`T386.5` eseguito con successo in questa sessione: $\|D_1^\alpha D_0^\alpha\|_F \approx 187.16$, $\lambda_{\min}(\Delta_1^\alpha) = 16.7488$, $\lambda_{\max}(\Delta_1^\alpha) = 434.4209$, $\dim\ker(\Delta_1^\alpha) = 0$). Poiché $D_1^\alpha D_0^\alpha \neq 0$, il sistema **non è un complesso di cocatene**: $\ker(\Delta_1^\alpha) = \{0\}$ è una proprietà spettrale dell'operatore positivo definito $\Delta_1^\alpha = D_0^\alpha(D_0^\alpha)^T + (D_1^\alpha)^T D_1^\alpha$, **non** l'annullamento della coomologia di fascio.

3. **Estensione BBGN su $Q_6$**:
   - Opera sul complesso cubico $Q_6$ ($64$ vertici, $192$ spigoli, $240$ quadrati) tramite: (i) decomposizione $1+7+7+49$, (ii) fascio spinoriale $SU(2)\to SO(4)$ di grado 0 (`F_0 = 0`), (iii) coframe affine-teleparallela $b_{x,k}$ con torsione *exchange-odd* su $96$ quadrati (`T386.9`), e (iv) operatori FEEC di grado 1 sui settori A e B (`T245`). Questi oggetti **non** vanno fusi senza mappa esplicita con la curvatura di Forman di grado 1 dell'Esempio 5.3 su $B_7$.

````


### Fonte integrale: `bibliography/fano-q6-bbgn/03_questioni_aperte_e_architettura_NN.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/03_questioni_aperte_e_architettura_NN.md
- Blob SHA-1: `9c0e3bb6f88d11eb57f7b12152faac3c0b6a237d`
- Trascrizione integrale, senza riscrittura:

````markdown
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

````


### Fonte integrale: `bibliography/fano-q6-bbgn/04_bibliografia_paper.bib`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/04_bibliografia_paper.bib
- Blob SHA-1: `cc7d508c12c13d5f3269694f49df9dc083fd548f`
- Trascrizione integrale, senza riscrittura:

````bibtex
% Bibliografia per il paper su Piano di Fano, Q6, Costruzione BBGN e Reti Neurali Geometriche
% Autori del progetto: Mauro Baldi, Alessio Borgi, Francesco Guadagnuolo, Fabian Leo Naressi

% === 1. PIANO DI FANO, GEOMETRIA FINITA E GRUPPO GL(3,2) ===

@book{cameron2015projective,
  author    = {Cameron, Peter J.},
  title     = {Projective and Polar Spaces},
  series    = {QMW Maths Notes},
  volume    = {13},
  publisher = {Queen Mary and Westfield College},
  year      = {2000},
  note      = {Second edition (re-integrated 2015)}
}

@article{brown2009why,
  author  = {Brown, Ezra and Loehr, Nicholas},
  title   = {Why is {$PSL(2,7) \cong GL(3,2)$}?},
  journal = {The American Mathematical Monthly},
  year    = {2009},
  volume  = {116},
  number  = {8},
  pages   = {727--732}
}

@inproceedings{fushida2021crocheting,
  author    = {Fushida-Hardy, Shintaro},
  title     = {Crocheting an Isomorphism between the Automorphism Groups of the {K}lein Quartic and {F}ano Plane},
  booktitle = {Proceedings of Bridges 2021: Mathematics, Art, Music, Architecture, Culture},
  pages     = {327--330},
  year      = {2021}
}

@article{baez2002octonions,
  author  = {Baez, John C.},
  title   = {The Octonions},
  journal = {Bulletin of the American Mathematical Society},
  volume  = {39},
  number  = {2},
  pages   = {145--205},
  year    = {2002},
  eprint  = {math/0105155},
  archivePrefix = {arXiv}
}

@misc{babai2005lecture20,
  author = {Babai, L{\'a}szl{\'o}},
  title  = {Combinatorics and Probability -- Lecture 20: Finite Projective Planes},
  year   = {2005},
  note   = {University of Chicago Lecture Notes}
}

@misc{bishnoi2020finite,
  author = {Bishnoi, Anurag},
  title  = {Finite Geometry and Combinatorial Applications},
  year   = {2020},
  note   = {Lecture Notes}
}

@misc{godsil2020geometry,
  author = {Godsil, Chris},
  title  = {Geometry: Finite, Real, Imaginary},
  year   = {2020},
  note   = {University of Waterloo Lecture Notes}
}

% === 2. GEOMETRIA PROIETTIVA ORIENTATA E TEOREMI DI PAPPO / DESARGUES ===

@book{stolfi1991oriented,
  author    = {Stolfi, Jorge},
  title     = {Oriented Projective Geometry: A Framework for Geometric Computations},
  publisher = {Academic Press},
  year      = {1991},
  note      = {Based on DEC SRC Research Report 36 (1989)}
}

@article{horvath2025bridge,
  author  = {Horv{\'a}th, {\'A}kos G.},
  title   = {A bridge between {D}esargues' and {P}appus' theorems},
  journal = {Discrete Mathematics},
  year    = {2025},
  doi     = {10.1016/j.disc.2025.114889},
  eprint  = {2305.08859},
  archivePrefix = {arXiv}
}

@article{magaud2012case,
  author  = {Magaud, Nicolas and Narboux, Julien and Schreck, Pascal},
  title   = {A case study in formalizing projective geometry in {C}oq: {D}esargues theorem},
  journal = {Computational Geometry: Theory and Applications},
  volume  = {45},
  number  = {8},
  pages   = {406--424},
  year    = {2012},
  doi     = {10.1016/j.comgeo.2010.06.004}
}

@article{bezem2008mechanization,
  author  = {Bezem, Marc and Hendriks, Dimitri},
  title   = {On the Mechanization of the Proof of {H}essenberg's Theorem in Coherent Logic},
  journal = {Journal of Automated Reasoning},
  volume  = {40},
  number  = {1},
  pages   = {61--85},
  year    = {2008},
  doi     = {10.1007/s10817-007-9086-x}
}

@article{palej1997simple,
  author  = {Palej, Marian},
  title   = {A Simple Proof for the Theorems of {P}ascal and {P}appus},
  journal = {Journal for Geometry and Graphics},
  volume  = {1},
  number  = {1},
  pages   = {1--3},
  year    = {1997}
}

@article{pshyk2025pappian,
  author  = {Pshyk, V. O.},
  title   = {On {P}appian and {D}esarguesian affine planes},
  journal = {Matematychni Studii},
  volume  = {64},
  number  = {1},
  pages   = {92--98},
  year    = {2025}
}

% === 3. MATRICI D'INCIDENZA, CODICI LINEARI E MATROIDI ===

@misc{sharififar2024generalization,
  author        = {Sharififar, Arman and Sadeghi, Parastoo and Aboutorab, Neda},
  title         = {Generalization of the {F}ano and Non-{F}ano Index Coding Instances},
  year          = {2024},
  eprint        = {2407.12215},
  archivePrefix = {arXiv},
  primaryClass  = {cs.IT}
}

@article{sin2020linear,
  author        = {Sin, Peter and Sorci, Julien and Xiang, Qing},
  title         = {Linear representations of finite geometries and associated {LDPC} codes},
  journal       = {Journal of Combinatorial Theory, Series A},
  year          = {2020},
  doi           = {10.1016/j.jcta.2020.105238},
  eprint        = {1908.06824},
  archivePrefix = {arXiv}
}

@inproceedings{fleming2009error,
  author    = {Fleming, Patrick},
  title     = {Error Correcting Codes and Finite Projective Planes},
  booktitle = {Proceedings of the Midwest Instruction and Computing Symposium (MICS)},
  year      = {2009}
}

@article{sadiki2023three,
  author  = {Sadiki, Flamure and Ibraimi, Alit and Salihi, Ylldrita and Xhaferi, Miranda},
  title   = {Three-Dimensional Linear Codes and Coordinated Finite Projective Plane},
  journal = {Journal of Natural Sciences and Mathematics of UT},
  volume  = {8},
  number  = {13--14},
  pages   = {121--129},
  year    = {2023}
}

@article{singer1938theorem,
  author  = {Singer, James},
  title   = {A Theorem in Finite Projective Geometry and Some Applications to Number Theory},
  journal = {Transactions of the American Mathematical Society},
  volume  = {43},
  number  = {3},
  pages   = {377--385},
  year    = {1938},
  doi     = {10.1090/S0002-9947-1938-1501951-4}
}

@article{oxley1983numbers,
  author  = {Oxley, James G.},
  title   = {On the Numbers of Bases and Circuits in Simple Binary Matroids},
  journal = {European Journal of Combinatorics},
  volume  = {4},
  number  = {2},
  pages   = {169--178},
  year    = {1983},
  doi     = {10.1016/S0195-6698(83)80048-1}
}

@article{kingan2018quasiregular,
  author  = {Kingan, S. R.},
  title   = {Quasiregular matroids},
  journal = {The Electronic Journal of Combinatorics},
  volume  = {25},
  number  = {3},
  pages   = {P3.21},
  year    = {2018},
  doi     = {10.37236/6873}
}

% === 4. TORSIONE DISCRETA, CELLULAR SHEAVES, HODGE E SHEAF NEURAL NETWORKS ===

@article{braune2025discrete,
  author  = {Braune, T. and Gillespie, M. and Tong, Y. and Desbrun, M.},
  title   = {Discrete Torsion of Connection Forms on Simplicial Meshes},
  journal = {ACM Transactions on Graphics},
  volume  = {44},
  number  = {4},
  year    = {2025},
  doi     = {10.1145/3731197}
}

@article{hansen2019toward,
  author        = {Hansen, Jakob and Ghrist, Robert},
  title         = {Toward a Spectral Theory of Cellular Sheaves},
  journal       = {Journal of Applied and Computational Topology},
  volume        = {3},
  pages         = {315--358},
  year          = {2019},
  doi           = {10.1007/s41468-019-00038-7},
  eprint        = {1808.01513},
  archivePrefix = {arXiv}
}

@phdthesis{curry2014sheaves,
  author        = {Curry, Justin Michael},
  title         = {Sheaves, Cosheaves and Applications},
  school        = {University of Pennsylvania},
  year          = {2014},
  eprint        = {1303.3255},
  archivePrefix = {arXiv}
}

@misc{hansen2020sheaf,
  author        = {Hansen, Jakob and Gebhart, Thomas},
  title         = {Sheaf Neural Networks},
  year          = {2020},
  eprint        = {2012.06333},
  archivePrefix = {arXiv},
  primaryClass  = {cs.LG}
}

@inproceedings{bodnar2022neural,
  author        = {Bodnar, Cristian and Di Giovanni, Francesco and Chamberlain, Benjamin P. and Li{\`o}, Pietro and Bronstein, Michael},
  title         = {Neural Sheaf Diffusion: A Topological Perspective on Heterophily and Oversmoothing in {GNN}s},
  booktitle     = {Advances in Neural Information Processing Systems (NeurIPS)},
  year          = {2022},
  doi           = {10.52202/068431-1346},
  eprint        = {2202.04579},
  archivePrefix = {arXiv}
}

@misc{barbero2022sheaf,
  author        = {Barbero, Federico and Bodnar, Cristian and de Oc{\'a}riz Borde, Haitz S{\'a}ez and Bronstein, Michael and Veli{\v{c}}kovi{\'c}, Petar and Li{\`o}, Pietro},
  title         = {Sheaf Neural Networks with Connection Laplacians},
  year          = {2022},
  eprint        = {2206.08702},
  archivePrefix = {arXiv},
  primaryClass  = {cs.LG}
}

@misc{hume2025sheafification,
  author        = {Hume, Jacob and Li{\`o}, Pietro},
  title         = {On the Sheafification of Higher-Order Message Passing},
  year          = {2025},
  eprint        = {2509.23020},
  archivePrefix = {arXiv},
  primaryClass  = {cs.LG}
}

@misc{guadagnuolo2026bochner,
  author        = {Guadagnuolo, Francesco Maria and Borgi, Alessio and Thanou, Dorina and Li{\`o}, Pietro},
  title         = {A {B}ochner--{W}eitzenb{\"o}ck Decomposition for Cellular Sheaf Laplacians, Curvature and Neural Sheaf Diffusion},
  year          = {2026},
  eprint        = {2610.28455},
  archivePrefix = {arXiv}
}


% === 5. ESPONENZIALE DI KANIADAKIS E MODELLI κ DI BALDI ===

@article{kaniadakis2002deformedexp,
  author  = {Kaniadakis, Giorgio and Scarfone, Antonio M.},
  title   = {A new one-parameter deformation of the exponential function},
  journal = {Physica A: Statistical Mechanics and its Applications},
  volume  = {305},
  number  = {1--2},
  pages   = {69--75},
  year    = {2002},
  doi     = {10.1016/S0378-4371(01)00642-2},
  eprint  = {cond-mat/0109537},
  archivePrefix = {arXiv}
}

@article{kaniadakis2013powerlaw,
  author  = {Kaniadakis, Giorgio},
  title   = {Theoretical Foundations and Mathematical Formalism of the Power-Law Tailed Statistical Distributions},
  journal = {Entropy},
  volume  = {15},
  number  = {10},
  pages   = {3983--4010},
  year    = {2013},
  doi     = {10.3390/e15103983}
}

@article{kaniadakis2020epidemiology,
  author  = {Kaniadakis, Giorgio and Baldi, Mauro M. and Deisboeck, Thomas S. and Grisolia, Giulia and Hristopulos, Dionissios T. and Scarfone, Antonio M. and Sparavigna, Amelia and Wada, Tatsuaki and Lucia, Umberto},
  title   = {The κ-statistics approach to epidemiology},
  journal = {Scientific Reports},
  volume  = {10},
  pages   = {19949},
  year    = {2020},
  doi     = {10.1038/s41598-020-76673-3}
}

@article{baldi2026klogistic,
  author  = {Baldi, Mauro Maria and Galuzzi, Bruno Giovanni and Messina, Enza and Kaniadakis, Giorgio},
  title   = {Classification methods based on κ-logistic models},
  journal = {Mathematics and Computers in Simulation},
  volume  = {240},
  pages   = {347--366},
  year    = {2026},
  doi     = {10.1016/j.matcom.2025.07.001}
}

````


### Fonte integrale: `bibliography/fano-q6-bbgn/06_esperimenti_quantitativi_BBGN_Q6_NN.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/06_esperimenti_quantitativi_BBGN_Q6_NN.md
- Blob SHA-1: `e67a9852c5762c49d505896d7017bb3e657e05bf`
- Trascrizione integrale, senza riscrittura:

````markdown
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

````


### Fonte integrale: `bibliography/fano-q6-bbgn/14_ponte_B7_BGTD_Cartan_Q6_BBGN.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/14_ponte_B7_BGTD_Cartan_Q6_BBGN.md
- Blob SHA-1: `2351e728f6982600228471f5404a85d19d6b2fc8`
- Trascrizione integrale, senza riscrittura:

````markdown
# Ponte Formale tra $B_7$–BGTD–Cartan e Torsione Affine–Teleparallela BBGN su $Q_6$

**Script riproducibile:** `scripts/audits/b7_to_q6_cartan_torsion_bridge.py`  
**Output certificato:** `audits/B7_TO_Q6_CARTAN_TORSION_BRIDGE.json`  
**Riferimenti nel repository:** `T386.7` (`q6_b7_q6_equivariant_chain_map.py`), `T386.9` (`q6_affine_teleparallel_torsion.py`), `13_coframe_equazione_cartan_e_gauge_esatto_B7.md`.

---

## 1. Confronto Strutturale dei Due Modelli di Cartan Discreti

| Proprietà | $B_7$ + BGTD + Cartan (`13_...`) | $Q_6$ + BBGN Teleparallelo (`T386.9`) |
|---|---|---|
| **Complesso cellulare** | Bipiramide simpliciale ($9$ V, $21$ E, $14$ F triangolari) | 2-scheletro cubico ($64$ V, $192$ E, $240$ F quadrati) |
| **Gruppo di struttura rotazionale** | $SO(2)$ **curvo** ($\alpha^{LC} = \eta + \lambda$) | $SO(6)$ **piatto** ($U_{x,k} = I_6$ ovunque) |
| **Curvatura covariante** | $D_1^\alpha D_0^\alpha \neq 0$ ($\|D_1^\alpha D_0^\alpha\|_F = 187.1618$) | **Nulla** ($0$ su tutti i $240$ quadrati) |
| **Coframe** | $\theta \in C^1(B_7; \mathbb{R}^2)$ (proiezione nei frame di faccia) | $b_{x,k}(\tau) \in \mathbb{R}^6$ (coframe traslazionale su $Q_6$) |
| **Equazione di Cartan** | $T^\alpha = d^\alpha \theta$ ($T^\eta = 0$, $\|T^{\alpha^{LC}}\|_F = 0.6706$) | $T_{x;ij}(\tau) = (d b)_{x;ij}$ ($96$ quadrati attivi) |
| **Simmetria di scambio** | Scambio apici $A \leftrightarrow B$ ($J \Gamma_{B_7} = -\Gamma_{B_7}$) | Scambio blocchi $S(x,y)=(y,x)$ ($T_{S(f)}(\tau) = -S T_f(\tau)$) |

---

## 2. Distribuzione dei $96$ Quadrati Attivi di $Q_6$ sulla Partizione di Fano e sotto $C(v)=v+\mathbf{1}$ (`EXACT_CERTIFICATE`)

Enumerando esattamente tutti i $240$ quadrati di $Q_6$:
- I **$96$ quadrati** con torsione non nulla $T_{x;ij} \neq 0$ si organizzano in **$48$ coppie antipodali** sotto l'involuzione complementare $C(v) = v + \mathbf{1}$.
- Rispetto alla partizione di Fano $64 = 1 + 7 + 7 + 49$, i $96$ quadrati attivi si ripartiscono esattamente come:
  - `fano_L_7 + origin_1`: **$3$** quadrati; `fano_R_7 + origin_1`: **$3$** quadrati;
  - `fano_L_7` (interni a $V_L\setminus\{0\}$): **$3$** quadrati; `fano_R_7` (interni a $V_R\setminus\{0\}$): **$3$** quadrati;
  - `fano_L_7 + mixed_49`: **$21$** quadrati; `fano_R_7 + mixed_49`: **$21$** quadrati;
  - `mixed_49` (interni ai $49$ stati misti): **$42$** quadrati;
  - quadrati che toccano sia `fano_L_7` sia `fano_R_7`: **$0$**.

---

## 3. Teorema di Annullamento dell'Accoppiamento Lineare via Mappa di Catena $F_2$ (`PROVED` + `EXACT_CERTIFICATE`)

In `T386.7`, la mappa di catena equivariante $F_2 : C_2(B_7) \to C_2(Q_6)$ invia la classe fondamentale $\Gamma_{B_7}$ nel $2$-ciclo anti-invariante:
$$z = c_{012} - c_{345} = \partial[0; 0,1,2] - \partial[0; 3,4,5] \in H_2(Q_6; \mathbb{Q}) \qquad (\partial_2 z = 0,\ S z = -z).$$
Pur avendo **tutte e $6$ le facce** di $c_{012}$ e **tutte e $6$ le facce** di $c_{345}$ torsione non nulla ($12/12$ quadrati attivi), l'integrale discreto della torsione $Q_6$ sul ciclo $z$ si annulla identicamente:
$$\langle T_{Q_6}, c_{012} \rangle = \mathbf{0}, \qquad \langle T_{Q_6}, -c_{345} \rangle = \mathbf{0}, \qquad \langle T_{Q_6}, z \rangle = \mathbf{0} \in \mathbb{Z}^6.$$

**Spiegazione strutturale (`PROVED`):** nella gauge teleparallela $U_{x,k} = I_6$, la torsione di Cartan $T_{Q_6} = d b$ è una **$2$-forma esatta** (cobordo discreto della coframe $b$). Per il teorema di Stokes discreto su qualsiasi $2$-ciclo $z \in \ker \partial_2$:
$$\langle T_{Q_6}, z \rangle = \langle d b, z \rangle = \langle b, \partial_2 z \rangle = \langle b, 0 \rangle = 0.$$

**Conseguenza per il programma BBGN (`PROVED` / `OPEN`):** la torsione teleparallela $T_{Q_6}$ non può accoppiarsi linearmente a $[z] = F_2([\Gamma_{B_7}]) \in H_2(Q_6)$ tramite integrazione su cicli; qualsiasi accoppiamento non banale richiede o un termine **quadratico / di Clifford / di Weitzenböck** (come $K_T = \varepsilon(H_\tau) + \varepsilon(H_\tau)^*$ o $\|T\|_F^2$), oppure una connessione con **curvatura rotazionale non nulla** ($d^\alpha \neq d$).

````


### Fonte integrale: `bibliography/fano-q6-bbgn/15_invariante_quadratico_torsione_Q6_KT.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/15_invariante_quadratico_torsione_Q6_KT.md
- Blob SHA-1: `b66b1bd9ed361f98e9248bb801d1198628fb7bc4`
- Trascrizione integrale, senza riscrittura:

````markdown
# Audit Quadratico della Torsione su $Q_6$, Tensore $G_T(z)$ e Operatore $K_T$ su $\Lambda^*(\mathbb{R}^6)$

**Script riproducibile:** `scripts/audits/q6_quadratic_torsion_and_kt_audit.py`  
**Output certificato:** `audits/Q6_QUADRATIC_TORSION_KT_AUDIT.json`  
**Perimetro:** modello piatto teleparallelo $T = db$ su $Q_6$ (nessuna connessione curva introdotta su $Q_6$).

---

## 1. Audit Esatto del Ciclo $z = c_{012} - c_{345}$ e di $T = db$ (`EXACT_CERTIFICATE`)

- **Ciclo $z$:** $\partial_2 z = 0$ identicamente su $\mathbb{Z}^{192}$, $S z = -z$, supporto su $12$ facce quadrate disgiunte ($6$ in $[0;0,1,2]$, $6$ in $[0;3,4,5]$).
- **Disgiunzione antipodale:** $\operatorname{supp}(z) \cap C(\operatorname{supp}(z)) = \emptyset$ sotto $C(v) = v + \mathbf{1}$.
- **Torsione $T = db$:** $96$ facce attive ($48$ coppie antipodali), $\langle T, z \rangle = 0$ per Stokes discreto ($\partial_2 z = 0$).

---

## 2. Osservabili Quadratici $\mathcal{E}_T(z)$, $G_T(z)$, $M_T(z)$ (`EXACT_CERTIFICATE`)

| Osservabile su $Q_6$ ($\tau = 1$) | Valore / Spettro | Invarianza $O(6)$ | Comportamento sotto $S$ | Stato |
|---|---|---|---|---|
| **$\mathcal{E}_T(z) = \sum_{f\in\operatorname{supp}(z)}\|T_f\|^2$** | **$12$** ($\mathcal{E}_T(Q_6) = 96$) | **Sì** (errore $0$) | Invariante ($+12$) | `EXACT_CERTIFICATE` |
| **$G_T(z) = \sum_{f\in\operatorname{supp}(z)} T_f T_f^T$** | $\mathrm{Tr}=12$, autovalori $[2,2,2,2,2,2]$ ($2 I_6$) | **Covariante** ($Q G_T Q^T$) | **Pari** ($S G_T S^T = +G_T$) | `EXACT_CERTIFICATE` |
| **$M_T(z) = \sum_{f\in\operatorname{supp}(z)} z_f T_f T_f^T$** | **$0$** (tutti gli autovalori $= 0$) | Covariante | **Dispari** ($S M_T S^T = -M_T$) | `EXACT_CERTIFICATE` (risultato negativo) |

**Risultato strutturale:** non solo l'accoppiamento lineare $\langle T, z \rangle$ si annulla, ma anche la contrazione tensoriale *con segno* $M_T(z)$ si cancella identicamente perché le facce opposte di $c_{012}$ e $c_{345}$ hanno segni $z_f = \pm 1$ opposti e medesimo proiettore $T_f T_f^T$. L'osservabile non banale è invece l'**energia quadratica senza segno** $\mathcal{E}_T(z) = 12\,\tau^2 > 0$ (e $G_T(z) = 2\tau^2 I_6$).

**Avvertenza epistemica (`PROVED`):** $\mathcal{E}_T(z)$ dipende dal rappresentante cellulare $z$ e dalla metrica euclidea su $\mathbb{R}^6$; **non** è un invariante della sola classe di omologia $[z] \in H_2(Q_6)$.

---

## 3. Operatore Esterno $K_T = \varepsilon(H_\tau) + \varepsilon(H_\tau)^*$ su $\Lambda^*(\mathbb{R}^6)$ (`EXACT_CERTIFICATE`)

Costruito direttamente sull'algebra esterna reale $\Lambda^*(\mathbb{R}^6)$ ($\dim = 64$) per $H_\tau = e_{012} - e_{345}$:
- **Simmetria:** $K_T^T = K_T$; **anticommutazione esatta:** $\|S_{\Lambda} K_T S_{\Lambda}^T + K_T\|_F = 0.0$.
- **Rango e traccia quadratica:** $\operatorname{rank}(K_T) = \mathbf{28}$, $\operatorname{Tr}(K_T^2) = \mathbf{32}$.
- **Spettro:** $\{-\sqrt{2}\ (\text{m.}2),\ -1\ (\text{m.}12),\ 0\ (\text{m.}36),\ +1\ (\text{m.}12),\ +\sqrt{2}\ (\text{m.}2)\}$.

---

## 4. Confronto con l'Energia Quadratica di Cartan su $B_7$ (`NUMERIC`)

| Modello su $B_7$ | $\mathcal{E}_{T^\alpha}(B_7) = \sum_{t\in F} \|T^\alpha_t\|^2$ | Note |
|---|---:|---|
| Cerniera pura $\eta$ | **$0.000000$** | Torsione primale identicamente nulla |
| BGTD Levi-Civita $\alpha^{LC}$ | $0.449693$ | Indotta dall'offset duale $\lambda$; simmetrica $U/L$ |
| BGTD + $\tau_{\text{apex-anti}}$ | $2.176617$ | Rompe la simmetria $U/L$; invariante sotto gauge $O(2)$ |

**Catena matematica raggiunta:**
$$B_7 \xrightarrow{\text{Cartan } T^\alpha} Q_6 \xrightarrow{T = db,\ \langle T,z\rangle=0} \mathcal{E}_T(z)=12\tau^2\ \&\ K_T\ (\operatorname{rk}=28,\ \operatorname{Tr}K_T^2=32).$$

````


### Fonte integrale: `bibliography/fano-q6-bbgn/16_decomposizione_graduata_KT_clifford_fano.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/16_decomposizione_graduata_KT_clifford_fano.md
- Blob SHA-1: `0ac9cd8b47a2e59a9d0d35fc65991be33adb45e0`
- Trascrizione integrale, senza riscrittura:

````markdown
# Decomposizione Graduata, Algebra di Clifford e Struttura Fano dell'Operatore $K_T$

**Script riproducibile:** `scripts/audits/q6_kt_graded_clifford_fano_audit.py`  
**Output certificato:** `audits/Q6_KT_GRADED_CLIFFORD_FANO_AUDIT.json`  
**Perimetro:** audit algebrico-spettrale di $K_T = \varepsilon(H_\tau) + \varepsilon(H_\tau)^*$ su $\Lambda^*(\mathbb{R}^6)$ ($H_\tau = e_{012} - e_{345}$) e analogo su $B_7$, senza introdurre connessioni curve su $Q_6$.

---

## 1. Decomposizione per Grado $\Lambda^*(\mathbb{R}^6) = \bigoplus_{k=0}^6 \Lambda^k(\mathbb{R}^6)$ (`EXACT_CERTIFICATE`)

Poiché $H_\tau$ ha grado $3$, $K_T$ accoppia gradi distanti $\pm 3$ e si decompone in **tre settori invarianti ortogonali** ($22 + 21 + 21 = 64$):

| Settore graduato | $\dim$ | $\operatorname{rank}(K_T)$ | $\dim\ker(K_T)$ | Spettro esatto |
|---|---:|---:|---:|---|
| **$\Lambda^0 \oplus \Lambda^3 \oplus \Lambda^6$** | $22$ | **$4$** | $18$ | $\{-\sqrt{2}\ (\text{m.}2),\ 0\ (\text{m.}18),\ +\sqrt{2}\ (\text{m.}2)\}$ |
| **$\Lambda^1 \oplus \Lambda^4$** | $21$ | **$12$** | $9$ | $\{-1\ (\text{m.}6),\ 0\ (\text{m.}9),\ +1\ (\text{m.}6)\}$ |
| **$\Lambda^2 \oplus \Lambda^5$** | $21$ | **$12$** | $9$ | $\{-1\ (\text{m.}6),\ 0\ (\text{m.}9),\ +1\ (\text{m.}6)\}$ |
| **Totale $\Lambda^*(\mathbb{R}^6)$** | **$64$** | **$28$** | **$36$** | $\{-\sqrt{2}\ (2),\ -1\ (12),\ 0\ (36),\ +1\ (12),\ +\sqrt{2}\ (2)\}$ |

Per dualità di Hodge $*$ su $\mathbb{R}^6$, i settori $\Lambda^1 \oplus \Lambda^4$ e $\Lambda^2 \oplus \Lambda^5$ sono esattamente isospettrali.

---

## 2. Identità Algebrica di $K_T^2$ e Polinomio Minimo (`PROVED` + `EXACT_CERTIFICATE`)

Poiché $\deg(H_\tau) = 3$ è dispari, $H_\tau \wedge H_\tau = -(e_{012}\wedge e_{345} + e_{345}\wedge e_{012}) = 0$, quindi:
$$\varepsilon(H_\tau)^2 = 0 \quad (\text{norma Frobenius } = 0.0).$$
Ne segue che $K_T^2$ ha la forma di un **Laplaciano di Hodge algebrico**:
$$K_T^2 = \varepsilon(H_\tau)\varepsilon(H_\tau)^* + \varepsilon(H_\tau)^*\varepsilon(H_\tau),$$
con $K_T^2(\mathbf{1}) = \|H_\tau\|^2 \mathbf{1} = 2\,\mathbf{1}$ su $\Lambda^0$ e $K_T^2(e_{012345}) = 2\,e_{012345}$ su $\Lambda^6$. Il polinomio minimo certificato (errore `0.0`) è:
$$K_T (K_T^2 - I)(K_T^2 - 2I) = K_T^5 - 3 K_T^3 + 2 K_T = 0.$$

---

## 3. Teorema del Nucleo Bigraduato rispetto a $V_L \oplus V_R$ (`PROVED` + `EXACT_CERTIFICATE`)

Sotto la fattorizzazione $\Lambda^*(\mathbb{R}^6) \cong \Lambda^*(V_L) \otimes \Lambda^*(V_R)$ ($8 \times 8 = 64$), con bigrado $(p, q)$ ($0 \le p, q \le 3$):
- Il nucleo esatto è:
  $$\ker(K_T) = \bigl(\Lambda^1(V_L) \oplus \Lambda^2(V_L)\bigr) \otimes \bigl(\Lambda^1(V_R) \oplus \Lambda^2(V_R)\bigr), \qquad \dim = 6 \times 6 = \mathbf{36}.$$
- Il complemento attivo invertibile ($\operatorname{rank} = \mathbf{28}$) è costituito esattamente dai sottospazi con **$p \in \{0,3\}$ oppure $q \in \{0,3\}$** ($64 - 36 = 28$).

**Avvertenza critica:** $\operatorname{rank}(K_T) = 28$ e $\dim\ker(K_T) = 36$ sono proprietà **algebriche** della forma $H_\tau = e_{012} - e_{345}$ su $\Lambda^*(V_L)\otimes\Lambda^*(V_R)$ (comuni a ogni $a\,e_{012} + b\,e_{345}$ con $a,b\neq 0$), **non** un'invariante di coomologia topologica di $Q_6$.

---

## 4. Analogo su $B_7$ (`NUMERIC`)

Per ciascuna faccia $t$ di $B_7$, la torsione di Cartan $T^\alpha_t \in \mathbb{R}^2$ induce su $\Lambda^*(\mathbb{R}^2)$ ($\dim=4$) l'operatore $K(T^\alpha_t) = \varepsilon(T^\alpha_t) + \varepsilon(T^\alpha_t)^*$, che soddisfa la relazione di Clifford $K(T^\alpha_t)^2 = \|T^\alpha_t\|^2 I_4$ (con norma media per faccia $\|T^{\alpha^{LC}}_t\| \simeq 0.1792$ nel caso BGTD Levi-Civita, contro $0$ nel caso di cerniera pura $\eta$).

````


### Fonte integrale: `bibliography/fano-q6-bbgn/17_stabilita_parametrica_e_perturbazioni_KT.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/17_stabilita_parametrica_e_perturbazioni_KT.md
- Blob SHA-1: `77a93b0703d70b5ce55528f001122c0bb4aee309`
- Trascrizione integrale, senza riscrittura:

````markdown
# Dossier 17: Stabilità Parametrica, Classificazione delle Perturbazioni, Simmetrie $O(6)$ e Confronto Clifford per $K_T$

**Script riproducibile:** `scripts/audits/q6_kt_stability_perturbations_symmetry_audit.py`  
**Output certificato:** `audits/Q6_KT_STABILITY_PERTURBATIONS_AUDIT.json`

---

## 1. Dipendenza da $\tau \in \mathbb{R}$ (`EXACT_CERTIFICATE`)

Per $H_\tau = \tau(e_{012} - e_{345})$, vale esattamente $K_\tau = \tau K_1$ e $K_\tau^2 = \tau^2 K_1^2$:
- Per **ogni $\tau \neq 0$** (verificato su $\tau \in \{-2, -1, 0.5, 1, 3\}$): $\operatorname{rank}(K_\tau) = \mathbf{28}$, $\dim\ker(K_\tau) = \mathbf{36}$, spettro $\{-\sqrt{2}|\tau|\,(2), -|\tau|\,(12), 0\,(36), +|\tau|\,(12), +\sqrt{2}|\tau|\,(2)\}$, polinomio minimo $K_\tau(K_\tau^2-\tau^2 I)(K_\tau^2-2\tau^2 I)=0$, $\|S_\Lambda K_\tau S_\Lambda^T + K_\tau\|_F = 0$.
- Caso degenere $\tau = 0$: $K_0 = 0$ ($\operatorname{rank} = 0$, $\dim\ker = 64$).

---

## 2. Classificazione delle Perturbazioni $H = H_\tau + \Delta H \in \Lambda^3(\mathbb{R}^6)$ (`EXACT_CERTIFICATE` / `NUMERIC`)

| Perturbazione $H$ | $\operatorname{rank}(K)$ | $\dim\ker(K)$ | $\|S_\Lambda K S_\Lambda^T + K\|_F$ | Err. pol. min. $(1,2)$ |
|---|---:|---:|---:|---:|
| Base $e_{012} - e_{345}$ | **28** | **36** | **`0.00`** | **`0.00`** |
| Tipo I asimmetrica $e_{012} - 2e_{345}$ | **28** | **36** | $5.66$ (rotta) | $67.9$ (rotto) |
| Tipo I simmetrica $e_{012} + e_{345}$ | **28** | **36** | $11.3$ (rotta) | **`0.00`** |
| Tipo I degenere $e_{012}$ (decomponibile) | **16** | **48** | $5.66$ (rotta) | **`0.00`** (su fattori) |
| Tipo II mista $e_{012} - e_{345} + 0.25\,e_{013}$ | **28** | **36** | $1.41$ (rotta) | $0.709$ (rotto) |
| Tipo II mista *exchange-odd* $e_{012} - e_{345} + 0.25(e_{013}-e_{034})$ | **28** | **36** | **`0.00`** | $1.04$ (rotto) |

**Teorema strutturale di rigidità (`PROVED` + `NUMERIC`):**
1. Poiché $H_\tau = e_{012} - e_{345}$ appartiene all'**orbita aperta generica** di $GL(6,\mathbb{R})$ su $\Lambda^3(\mathbb{R}^6)$ (somma di due 3-forme decomponibili disgiunte), **$\operatorname{rank}(K) = 28$ e $\dim\ker(K) = 36$ sono stabili sotto piccole perturbazioni generiche** (salvo degenerazioni verso l'orbita decomponibile $\operatorname{rank}=16$, o verso $0$).
2. Tuttavia, il **polinomio minimo a 5 autovalori** $K(K^2-I)(K^2-2I)=0$ e la **caratterizzazione bigraduata fissa** $\ker = \Lambda^{1,2}(V_L)\otimes\Lambda^{1,2}(V_R)$ **si rompono** appena si esce da $H = \pm(e_{012} \pm e_{345})$ o si aggiungono termini misti $(2,1)\oplus(1,2)$.
3. L'**anticommutazione** $S_\Lambda K S_\Lambda^T = -K$ sopravvive esattamente sse $\Delta H$ è *exchange-odd*.

---

## 3. Simmetrie in $O(6)$ che Preservano $H_\tau$ e Compatibilità Fano (`PROVED` + `NUMERIC`)

- **Sottogruppo che preserva separatamente $V_L, V_R$ e $H_\tau$:** $SO(3) \times SO(3)$ (verificato su matrici casuali con $\det A = \det B = +1$: $H_\tau \mapsto H_\tau$).
- **Con $\det A = \det B = -1$:** $M = \mathrm{diag}(A, B)$ manda $H_\tau \mapsto -H_\tau$; componendo con lo scambio $S$, **$S \circ \mathrm{diag}(A,B)$ preserva esattamente $H_\tau$**. Il gruppo di invarianza esatta di $H_\tau$ in $(O(3)\times O(3))\rtimes \mathbb{Z}_2$ è quindi $(SO(3)\times SO(3))\rtimes \mathbb{Z}_2$.
- **Compatibilità con $GL(3,2)$ / Fano (`PROVED`):** $GL(3,2)$ (ordine $168$) **non** ammette alcuna rappresentazione reale fedele tridimensionale (la più piccola rappresentazione reale fedele ha dimensione $6$, su $\mathbf{1}^\perp \subset \mathbb{R}^7$). Solo il suo sottogruppo $S_4$ (ordine $24$, stabilizzatore di un punto in $PG(2,2)$) si immerge in $O(3)$ (e $A_4 \subset SO(3)$ preserva $e_{012}$). Pertanto la simmetria $SO(3)\times SO(3)$ di $H_\tau$ su $\Lambda^*(\mathbb{R}^6)$ va tenuta **concettualmente distinta** dall'azione di $GL(3,2)\times GL(3,2)$ sui $1+7+7+49$ stati di $\mathbb{F}_2^6$.

---

## 4. Confronto con l'Operatore Locale $K(T^\alpha_t)$ su $B_7$ (`PROVED` + `NUMERIC`)

Su $\Lambda^*(\mathbb{R}^2)$ ($\dim=4$), per una $1$-forma $v = T^\alpha_t \in \mathbb{R}^2$, $K(v) = \varepsilon(v)+\varepsilon(v)^*$ soddisfa la **vera identità di Clifford** $K(v)^2 = \|v\|^2 I_4$ (errore `1.69e-18`), ha **rango pieno $4$** per ogni $v \neq 0$ (autovalori $\pm \|v\|$ ciascuno di molteplicità $2$) ed è **stabile sotto qualsiasi perturbazione** $v + \delta v \neq 0$. Al contrario, $K_T$ su $\Lambda^*(\mathbb{R}^6)$ è generato da una **$3$-forma**, quindi $K_T^2 \not\propto I_{64}$ (3 autovalori distinti $\{0,1,2\}$) e solo il rango $28$ è stabile nell'orbita aperta.

````


### Fonte integrale: `bibliography/fano-q6-bbgn/21_q6_fibratura_fano_b7.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/21_q6_fibratura_fano_b7.md
- Blob SHA-1: `5b6cfe361956d350b03a08e1b9d5950303f817af`
- Trascrizione integrale, senza riscrittura:

````markdown
# Dossier 21 — Q6 come fibratura Fano sulla bipiramide eptagonale B7

**Stato:** WORKING DRAFT — risultati combinatori e algebrici da sottoporre ad audit matriciale indipendente.  
**Classificazione:** EXACT_COMBINATORIAL / EXACT_ALGEBRAIC / EXACT_TOPOLOGICAL / OPEN.  
**Non dichiarato verificato:** in questa versione non sono allegati script eseguiti, output riproducibili o formalizzazione Lean.

## 1. Obiettivo e convenzioni

Si mette in relazione la decomposizione a quattro settori di
\[
Q_6=\mathbb F_2^3\oplus\mathbb F_2^3
\]
con la bipiramide eptagonale \(B_7\), triangolazione di \(S^2\) con 9 vertici, 21 spigoli e 14 facce.

Scriviamo
\[
L=R=\mathbb F_2^3\setminus\{0\}.
\]
I sette elementi non nulli di ciascun fattore sono i punti del piano di Fano \(PG(2,2)\). La decomposizione di \(Q_6\) è
\[
Q_6=\{(0,0)\}\sqcup(L\times\{0\})\sqcup
(\{0\}\times R)\sqcup(L\times R),
\]
con cardinalità \(1+7+7+49=64\).

## 2. Fibratura di insiemi su i nove vertici di B7

Denotiamo i vertici di \(B_7\) con
\[
V(B_7)=\{A_+,A_-\}\cup\{e_a:a\in L\}.
\]
Definiamo le fibre:
\[
F_{A_+}=\{(a,0):a\in L\},\qquad
F_{A_-}=\{(0,b):b\in R\},
\]
e, per ogni \(a\in L\),
\[
F_{e_a}=\{(a,b):b\in R\}.
\]
Allora
\[
Q_6\setminus\{(0,0)\}=
\bigsqcup_{x\in V(B_7)}F_x,\qquad |F_x|=7,
\]
e quindi \(63=9\cdot7\).

La proiezione di insiemi \(\pi:Q_6\setminus\{0\}\to V(B_7)\) è definita da
\[
\pi(a,0)=A_+,\quad \pi(0,b)=A_-,\quad
\pi(a,b)=e_a\quad(a,b\ne0).
\]

**Precisazione strutturale.** Questa è una partizione in fibre e una mappa di insiemi. Non è automaticamente una fibratura topologica, un rivestimento di grafi o una mappa cellulare. In particolare, non si deve dedurre che \(\pi\) preservi tutti gli spigoli del grafo cubico di \(Q_6\). La compatibilità con strutture cellulari superiori è un problema separato.

## 3. Modello ciclico del piano di Fano

Indicizziamo punti e rette con \(\mathbb Z/7\mathbb Z\) e scegliamo il difference set
\[
D=\{0,1,3\},\qquad
\ell_j=\{p_j,p_{j+1},p_{j+3}\}.
\]
Questa è una presentazione ciclica del piano di Fano.

La matrice d'incidenza \(N\in M_7(\mathbb Z)\), con righe indicizzate dai punti e colonne dalle rette, è
\[
N_{ij}=
\begin{cases}
1 & i-j\pmod 7\in\{0,1,3\},\\
0 & \text{altrimenti}.
\end{cases}
\]
Ogni riga e ogni colonna contiene tre 1. Due righe distinte hanno esattamente un 1 in comune; pertanto
\[
\boxed{NN^T=2I_7+J_7},
\]
dove \(J_7\) è la matrice di tutti 1.

Gli autovalori di \(NN^T\) sono \(9\), con molteplicità 1, e \(2\), con molteplicità 6. Ne segue
\[
\det(NN^T)=9\cdot2^6=576,\qquad
\boxed{|\det N|=24}.
\]
In particolare \(N\) è invertibile su \(\mathbb R\).

Sia \(P\) la matrice di permutazione ciclica, con convenzione
\[
Pe_i=e_{i+1},\qquad P^7=I_7.
\]
La traslazione simultanea degli indici di punti e rette preserva l'incidenza; con la convenzione adottata,
\[
\boxed{PN=NP}.
\]
Queste identità sono certificati algebrici esatti della matrice definita sopra; il dossier dovrà allegare un controllo indipendente delle matrici esplicite.

## 4. Corrispondenza tra spigoli B7 e flag Fano

Indichiamo i vertici equatoriali con \(e_i\), \(i\in\mathbb Z/7\mathbb Z\). Gli spigoli sono
\[
E_i^0=(e_i,e_{i+1}),\quad
E_i^+=(A_+,e_i),\quad
E_i^-=(A_-,e_i).
\]
Definiamo
\[
\begin{aligned}
E_i^0&\longleftrightarrow(p_i,\ell_i),\\
E_i^+&\longleftrightarrow(p_{i+1},\ell_i),\\
E_i^-&\longleftrightarrow(p_{i+3},\ell_i).
\end{aligned}
\]
Per ogni \(i\), i tre spigoli corrispondono ai tre punti incidenti alla retta \(\ell_i\). La corrispondenza è quindi una biiezione tra i 21 spigoli di \(B_7\) e i 21 flag punto-retta del piano di Fano.

La costruzione è equivarante rispetto all'azione ciclica \(C_7\) che trasla gli indici. Non si afferma equivarianza rispetto all'intero \(GL(3,2)\), né rispetto a tutto \(D_7\times C_2\), gruppo di automorfismi della bipiramide. La corrispondenza dipende dalla scelta del difference set e delle etichettature: non è canonica senza ulteriori dati.

## 5. Sheaf costante di rango 7: modello piatto di riferimento

Associamo a ogni cella di \(B_7\) lo stesso spazio \(E=\mathbb R^7\), con tutte le mappe di restrizione uguali all'identità. È lo sheaf costante di rango 7.

Poiché \(B_7\) ha 9 vertici, 21 spigoli e 14 triangoli,
\[
C^0(B_7;E)\cong\mathbb R^{63},\quad
C^1(B_7;E)\cong\mathbb R^{147},\quad
C^2(B_7;E)\cong\mathbb R^{98}.
\]
I cobordi sono sette copie dei cobordi simpliciali ordinari di \(B_7\). Essendo \(B_7\) una triangolazione di \(S^2\), per il complesso simpliciale reale ordinario
\[
\operatorname{rank}d_0=9-1=8,\qquad
\operatorname{rank}d_1=14-1=13.
\]
Pertanto, per sette copie,
\[
\boxed{\operatorname{rank}D_0=56,\qquad
\operatorname{rank}D_1=91,\qquad D_1D_0=0.}
\]
La coomologia è
\[
\boxed{\dim H^0=7,\qquad \dim H^1=0,\qquad \dim H^2=7.}
\]
Questi numeri sono conseguenze esatte della topologia di \(S^2\) e della scelta dello sheaf costante; non costituiscono ancora un risultato sul trasporto Fano non banale.

## 6. Distinzione tra sheaf piatto e trasporto con olonomia

Consideriamo separatamente un modello di trasporto sulle fibre identificate con \(\mathbb R^7\):
\[
T_{A_+\to e_i}=I_7,\qquad
T_{A_-\to e_i}=I_7,\qquad
T_{e_i\to e_{i+1}}=P,
\]
con trasporti inversi sugli spigoli orientati al contrario.

Per il triangolo orientato \((A_\pm,e_i,e_{i+1})\), il prodotto dei trasporti lungo il bordo è
\[
H_{\tau_i^\pm}
=T_{e_{i+1}\to A_\pm}
 T_{e_i\to e_{i+1}}
 T_{A_\pm\to e_i}
=P.
\]
Dunque \(H_{\tau_i^\pm}\ne I_7\), e il difetto rispetto al trasporto identico è \(P-I_7\).

Questo è un modello scelto di trasporto con olonomia non banale, non una connessione dedotta canonicamente dalla proiezione \(\pi\). Inoltre, in presenza di tale olonomia, il cobordo covariante costruito ingenuamente dai trasporti non è in generale un differenziale: il suo quadrato può essere non nullo. Non si deve quindi chiamare il risultato un complesso di co-catene senza specificare una costruzione che assicuri \(D_1^\nabla D_0^\nabla=0\).

Per confronto:
- **modello piatto:** tutti i trasporti sono identità, olonomia identica e complesso di co-catene ben definito;
- **modello curvo scelto:** i trasporti equatoriali sono \(P\), l'olonomia triangolare è \(P\), e la chiusura del cobordo covariante richiede un'analisi ulteriore.

## 7. Confronto con i modelli B7 già presenti nel programma

Il modello costante di rango 7 qui definito ha dimensioni \((63,147,98)\). Va tenuto distinto da:
- sheaf scalare pesato su \(B_7\), con dimensioni \((9,21,14)\);
- modello BGTD di rango 2 su \(B_7\), con dimensioni \((18,42,28)\).

Non è dimostrata una riduzione naturale del rango 7 Fano al rango 2 BGTD. Un eventuale morfismo di sheaf, sottosheaf, quoziente o decomposizione in rappresentazioni deve essere costruito e verificato, non dedotto dal solo confronto delle dimensioni.

## 8. Stato epistemico e verifiche richieste

| Affermazione | Stato | Precisazione |
|---|---|---|
| Partizione di \(Q_6\setminus\{0\}\) in nove fibre di cardinalità 7 | EXACT_COMBINATORIAL | Partizione di insiemi |
| Corrispondenza tra 21 spigoli B7 e 21 flag Fano | EXACT_COMBINATORIAL | Dipende dalle etichettature; \(C_7\)-equivariante |
| \(NN^T=2I+J\), \(|\det N|=24\), \(P^7=I\), \(PN=NP\) | EXACT_ALGEBRAIC | Da allegare controllo matriciale indipendente |
| Cohomologia dello sheaf costante di rango 7: \((7,0,7)\) | EXACT_TOPOLOGICAL | Segue da \(B_7\simeq S^2\) |
| Sheaf non costante che realizzi naturalmente l'incidenza Fano | OPEN | Richiede mappe di restrizione compatibili |
| Confronto strutturale rango 7 Fano / rango 2 BGTD | OPEN | Nessuna riduzione canonica dimostrata |
| Compatibilità con complemento antipodale di \(Q_6\) | OPEN | Da definire a livello di fibre e mappe |
| Sollevamento globale Spin(7) | OPEN | Un singolo trasporto in \(SO(7)\) non basta a stabilire una struttura globale |
| Curvatura e difetto \(D_1^\nabla D_0^\nabla\) del trasporto ciclico | OPEN | Richiede matrici covarianti esplicite |

### Piano minimo di audit

1. Generare esplicitamente \(N\) e \(P\) su \(\mathbb Z\), verificando \(NN^T=2I+J\), \(|\det N|=24\), \(P^7=I\) e \(PN=NP\).
2. Enumerare i 21 spigoli B7 e i 21 flag Fano e verificare biiettività e \(C_7\)-equivarianza.
3. Costruire i cobordi del modello costante di rango 7 e verificare esattamente \(D_1D_0=0\), ranghi 56 e 91 e dimensioni coomologiche 7, 0, 7.
4. Definire senza ambiguità orientazioni, trasporti e convenzione di composizione per il modello ciclico; calcolare \(D_1^\nabla D_0^\nabla\) e confrontarlo con le olonomie.
5. Solo dopo questi controlli valutare un confronto con BGTD, complemento \(J(v)=63-v\) e sollevamenti Spin.

**Conclusione provvisoria.** La relazione \(63=9\cdot7\) realizza una fibratura di insiemi naturale rispetto alla decomposizione \(1+7+7+49\), e la scelta ciclica del piano di Fano mette in corrispondenza i 21 spigoli della bipiramide con i 21 flag Fano. Il passaggio da questa struttura combinatoria a uno sheaf non costante o a una connessione BBGN è un problema matematico ulteriore, ancora aperto.


## 9. Audit riproducibile nel repository

È stato aggiunto lo script indipendente, senza dipendenze esterne:

- `scripts/audits/q6_fano_b7_audit.py`

Esegue controlli esatti con aritmetica intera e razionale su:
- matrice d'incidenza Fano e identità (NN^T=2I+J);
- determinante intero di (N);
- (P^7=I) e (PN=NP);
- biiezione ciclica edge–flag;
- matrici cellulari simpliciali di B7, (d_1d_0=0), ranghi e coomologia del modello costante di rango 7.

Comando:
```bash
python3 scripts/audits/q6_fano_b7_audit.py
```

È stato aggiunto anche `.github/workflows/q6-fano-b7-audit.yml`, che esegue lo script su pull request con modifiche pertinenti e su richiesta manuale.

**Stato CI:** i file sono stati committati sul branch della PR, ma al momento della stesura non è stato restituito alcun workflow run associato ai commit. Pertanto lo script è predisposto, non dichiarato eseguito né superato. Il workflow aggiunto nella stessa PR potrà essere attivato automaticamente solo quando GitHub lo riconoscerà nella configurazione del repository; in assenza di un run, il risultato resta NON VERIFICATO.

Lo script non copre ancora il trasporto curvo: olonomie, definizione del cobordo covariante e difetto (D_1^\nabla D_0^\nabla) restano OPEN.


## 10. Audit esatto del trasporto curvo ciclico

È stato aggiunto lo script:

- `scripts/audits/q6_b7_curved_transport_audit.py`

e il workflow GitHub Actions è stato aggiornato per eseguirlo dopo l'audit combinatorio.

### Convenzione matriciale

Le facce sono orientate come
[
(A_+,e_i,e_{i+1}),qquad (A_-,e_i,e_{i+1}).
]
Le co-catene sugli spigoli orientati (u\to v) hanno valori nella fibra al vertice terminale. Si definiscono
[
(D_0^\nabla x)_{uv}=x_v-T_{uv}x_u,
]
e, per una faccia orientata ((a,b,c)),
[
(D_1^\nabla y)_{abc}
=T_{bc}y_{ab}+y_{bc}-y_{ac}.
]
Questa convenzione rende il difetto di composizione
[
(D_1^\nabla D_0^\nabla x)_{abc}
=(T_{ac}-T_{bc}T_{ab})x_a.
]
Nel modello scelto (T_{A_\pm e_i}=I), (T_{e_i e_{i+1}}=P), quindi ogni faccia ha olonomia (H=P) e
[
(D_1^\nabla D_0^\nabla x)_{	au_i^\pm}
=(I-P)x_{A_\pm}.
]

### Certificati algebrici attesi e controllati dallo script

Per (P) ciclica di ordine 7:
[
\operatorname{rank}(I-P)=6.
]
Le matrici hanno dimensioni (D_0^\nabla:147\times63), (D_1^\nabla:98\times147), e il loro prodotto (98\times63). L'audit calcola i ranghi su (mathbb Q) con eliminazione esatta e verifica:
[
\boxed{
\operatorname{rank}D_0^\nabla=62,\quad
\operatorname{rank}D_1^\nabla=91,\quad
\operatorname{rank}(D_1^\nabla D_0^\nabla)=12.
}
]
Inoltre,
[
\boxed{
\|D_1^\nabla D_0^\nabla\|_F^2=196,
\qquad
\|D_1^\nabla D_0^\nabla\|_F=14.
}
]
Il rango 12 è la somma dei due difetti indipendenti sugli apici, ciascuno di rango 6. Il nucleo di (D_0^\nabla) è unidimensionale: sono le sezioni parallele nel sottospazio fissato da (P).

**Interpretazione:** il trasporto ciclico scelto non produce un complesso di co-catene, perché (D_1^\nabla D_0^\nabla\ne0). Il prodotto è precisamente il certificato discreto della curvatura triangolare, non un errore numerico né una violazione accidentale di una relazione di bordo.

**Stato epistemico:** la formula del difetto e i valori sopra sono risultati esatti del modello matriciale specificato; il loro stato operativo resta NON VERIFICATO fino all'esecuzione riuscita dello script in GitHub Actions. Non sono trasferiti automaticamente a una connessione BBGN canonica, che richiede ancora una costruzione geometrica indipendente.

````
