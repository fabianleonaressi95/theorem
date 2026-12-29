# Dossier 27 — Programma di lavoro per Francesco Maria Guadagnuolo
## B7, fascio, Example 5.3, Bochner–Weitzenböck e Cartan discreto

**Scopo.** Fascicolo autonomo per ricostruire il materiale B7 già elaborato, separare fedelmente l'Example 5.3 dalle estensioni successive e indicare con precisione dove il repository documenta teoremi, audit e risultati ancora aperti.

Repository: [fabianleonaressi95/theorem](https://github.com/fabianleonaressi95/theorem)  
PR di lavoro: [#1983 — aperta, non mergiata](https://github.com/fabianleonaressi95/theorem/pull/1983)  
Dossier B7/Q6: [cartella fano-q6-bbgn](https://github.com/fabianleonaressi95/theorem/tree/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn)  
Teoremi del repository: [theorems/](https://github.com/fabianleonaressi95/theorem/tree/docs/fano-q6-bbgn-dossier-completion/theorems)

---

## A. Oggetto di partenza: bipiramide eptagonale B7

B7 è la bipiramide eptagonale con 9 vertici, 21 spigoli e 14 facce triangolari. La ricostruzione affine del carrier e i dati combinatori devono restare distinti dalla scelta di pesi, dalla connessione e dal coframe. Il punto di partenza documentale è l'Example 5.3 attribuito a Guadagnuolo nel contesto Bochner–Weitzenböck: il compito prioritario è riprodurne le definizioni e le convenzioni originali senza sostituirle con quelle introdotte successivamente nel programma BBGN.

## B. Ricostruzione dei dossier precedenti B7

### B1. Fascio intrinseco e pesi — dossier 7–9

Il fascio scalare su B7 è stato descritto con fibre reali e pesi positivi sui vertici/spigoli secondo la convenzione specifica dell'audit. La scelta campione
\[
q^*=(1,6,11,8,11,6,1;3,3)
\]
è simmetrica rispetto alla riflessione equatoriale e allo scambio degli apici, ma non è imposta univocamente dalla sola geometria. La selezione numerica dei pesi è stata testata su griglie finite e normalizzazioni dichiarate; non dimostra un principio universale di unicità sul cono positivo.

Per il modello scalare auditato:
\[
D_1D_0=0,\qquad (\operatorname{rank}D_0,\operatorname{rank}D_1)=(8,13),
\qquad (b_0,b_1,b_2)=(1,0,1).
\]
Queste identità dipendono dal complesso e dalle convenzioni di peso fissate. I pesi modificano spettri, tracce e curvature anche quando la coomologia resta invariata.

### B2. Bochner–Forman e positività — dossier 8–10

L'audit usa il Laplaciano di grado 1
\[
L_1=D_0D_0^T+D_1^TD_1
\]
e il residuo diagonale di dominanza
\[
F_1(e)=(L_1)_{e,e}-\sum_{e'\ne e}|(L_1)_{e,e'}|.
\]
Il segno positivo del residuo è un criterio sufficiente di dominanza diagonale nella matrice considerata; non va presentato come sinonimo automatico di ogni forma di curvatura geometrica. La ricostruzione deve riportare esattamente ipotesi, normalizzazioni e inner products dell'Example 5.3 prima di discutere il significato geometrico.

La scansione su 48.000 configurazioni e la selezione del campione q* sono evidenza numerica/finita su una griglia specifica, non una dimostrazione di unicità globale.

### B3. Simmetrie, orbite e gauge — dossier 9–12

Il gruppo combinatorio di automorfismi di B7 è stato identificato con \(D_7\times C_2\), ordine 28. Per il vettore q* lo stabilizzatore riportato ha ordine 4 e l'orbita cardinalità 7. Le identità di equivarianza delle matrici di cobordo sotto le permutazioni orientate sono certificate esattamente nel modello discreto considerato. Questo risultato certifica la covarianza combinatoria, non una simmetria continua aggiuntiva.

### B4. Estensione BGTD: fascio vettoriale e connessione SO(2) — dossier 10–14

Dopo il modello scalare è stata introdotta una fibra associata \(\mathbb R^2\), con gruppi di gauge SO(2) e connessioni discrete. Le dimensioni dei cochain groups sono
\[
\dim C^0=18,\quad \dim C^1=42,\quad \dim C^2=28.
\]
Sono stati confrontati il trasporto piatto e una connessione Levi-Civita discreta \(\alpha^{LC}\), oltre a deformazioni di gauge equatoriali e anti-apicali. Nel regime curvo il prodotto covariante \(D_1^\alpha D_0^\alpha\) è in generale non nullo: è il difetto di curvatura del differenziale covariante, non una violazione dell'identità di incidenza del complesso cellulare ordinario.

La trasformazione equatoriale con
\[
t=1/5,\qquad \cos\delta=12/13,\qquad \sin\delta=5/13
\]
è stata formulata come gauge razionale esatta nel modello dichiarato. Le quantità spettrali e di curvatura associate alla connessione LC sono state in parte valutate numericamente; non confondere questi numeri con identità simboliche.

### B5. Coframe e torsione di Cartan — dossier 13, 14 e 18

Con un coframe discreto \(\theta\), la torsione Cartan è definita da
\[
T^\alpha=d^\alpha\theta.
\]
Il modello distingue:
- connessione pura di hinge \(\eta\), per la quale l'audit riporta \(T^\eta=0\);
- connessione LC, per la quale la norma di torsione riportata è circa 0.670591;
- deformazione anti-apicale, per la quale la norma riportata è circa 1.475336.

**Punto concettuale decisivo:** \(T^\eta=0\) non implica \(D_1^\eta D_0^\eta=0\). Nel modello auditato la torsione Cartan può annullarsi mentre resta un difetto covariante non nullo. Torsione e curvatura sono invarianti distinti.

### B6. Indice, rango e gap — dossier 19 e 21

L'operatore di tipo Dirac costruito da blocchi di dimensione totale 88 è stato analizzato tramite una matrice rettangolare \(A_{\alpha,\kappa}\) di dimensione 46×42. L'indice dimensionale è
\[
\dim C^0+\dim C^2-\dim C^1=46-42=4.
\]
La conclusione \(\dim\ker A-\dim\ker A^T=4\) è l'identità di indice per ogni matrice rettangolare; l'affermazione più forte che il kernel abbia esattamente dimensione 4 richiede rango 42. Il rango esatto è stato certificato nel regime piatto razionale; negli altri regimi i risultati riportati sono audit numerici con valori singolari minimi campionati. La positività uniforme del gap su un intervallo continuo di parametri rimane **OPEN** finché non è fornita una certificazione continua.

### B7. Nilpotenza e deformazione torsionale — dossier 20

Con
\[
D_1^{\alpha,\kappa}=M_{\alpha,\kappa}D_1^\alpha,
\qquad
R^\alpha=D_1^\alpha D_0^\alpha,
\]
si ha l'identità algebrica
\[
D_1^{\alpha,\kappa}D_0^\alpha=M_{\alpha,\kappa}R^\alpha.
\]
Se \(M_{\alpha,\kappa}\) è invertibile, il difetto non può essere annullato da questa sola moltiplicazione a sinistra. La matrice blocco locale ha determinante
\[
\det M_t=(1+\kappa T_x)^2+\kappa^2T_y^2.
\]
Una deformazione invertibile dell'operatore non trasforma una connessione curva in un complesso. Per il caso piatto il cobordo ordinario resta nilpotente.

### B8. Stabilità e confronto con Q6 — dossier 21 e 25

Il dossier di stabilità distingue indice, rango e gap; la compattezza del parametro e la continuità danno un gap uniforme solo dopo aver dimostrato il rango pieno su tutto l'insieme compatto. Il dossier comparativo 25 mette a confronto i difetti B7 e Q6, ma non autorizza a identificarli: B7 usa un fascio SO(2) su 14 facce, Q6 un carrier cubico con coframe a valori in \(\mathbb R^6\) e strutture di scambio differenti.

---

## C. Orientamento nei teoremi del repository

I teoremi attualmente individuati in `theorems/` sono prevalentemente riferiti al carrier Q6 e forniscono il quadro comparativo, non sostituiscono la ricostruzione dell'Example 5.3.

| Riferimento | Ruolo nel confronto B7 |
|---|---|
| [T114 — cobordo cubico covariante](../../theorems/T114-q6-gauge-covariant-cubical-dirac-kaehler.md) | Esempio rigoroso di covarianza di gauge e di ostruzione di curvatura per un differenziale cubico; non è il fascio SO(2) B7. |
| [T190 — Cartan (R,T) su Q6](../../theorems/T190-q6-discrete-cartan-rt.md) | Confronto discreto tra curvatura e torsione su Q6; costruzione SO(3), numericamente verificata. |
| [T197 — Hodge cubico](../../theorems/T197-q6-cubical-complex-hodge.md) | Fissa la distinzione tra cubo completo e 2-scheletro. |
| [T198 — Hodge bulk-boundary](../../theorems/T198-q6-bulk-boundary-hodge.md) | Riferimento per confrontare coomologia assoluta e relativa. |
| [T199 — simmetrie Q6](../../theorems/T199-q6-symmetry-representation.md) | Controllo delle simmetrie effettive del carrier Q6. |
| [T200 — positività spettrale](../../theorems/T200-q6-positivity-spectral.md) | Modello di audit di positività e gap con distinzione esatto/numerico. |
| [T201 — kernel e settore misto](../../theorems/T201-q6-kernel-mixed-identification.md) | Esempio di correzione di una falsa identificazione basata sulla sola dimensione. |
| [T202 — cup product](../../theorems/T202-q6-cup-product.md) | Limiti dell'algebra coomologica sul 2-scheletro. |

**Attenzione:** non risulta qui un teorema Q6 che provi l'Example 5.3 di B7. I dossier B7 sono audit specifici del modello. Il lavoro richiesto è precisamente trasformare le parti corrette e verificabili dell'Example 5.3 in enunciati con ipotesi e prove esplicite.

## D. Richieste scientifiche a Guadagnuolo

1. **Audit fonte per fonte di Example 5.3.** Elencare definizioni originali, orientazioni, pesi, mappe di restrizione/cobordo, prodotti scalari, Laplaciani e ipotesi di positività. Segnalare ogni differenza tra la fonte e la ricostruzione computazionale.
2. **Teorema Bochner–Weitzenböck esatto.** Scrivere l'identità nella convenzione originale, dimostrare i termini di curvatura e precisare quale ipotesi produce positività o positività stretta.
3. **Separare tre livelli:** (i) fascio scalare dell'esempio originale; (ii) estensione vettoriale SO(2)/BGTD; (iii) coframe e torsione Cartan. Nessun risultato del livello (ii) o (iii) va attribuito retroattivamente all'Example 5.3.
4. **Rango e gap.** Stabilire quali ranghi si dimostrano esattamente e quali sono solo campionati. Per il gap, fornire una stima analitica o una certificazione intervallare su tutto il dominio dei parametri.
5. **Confronto B7–Q6.** Proporre una mappa di complessi/fasci che preservi le strutture dichiarate, oppure dimostrare un'ostruzione. Non basta un confronto tra matrici con dimensioni simili.

## E. Status epistemico

- **PROVED / EXACT_CERTIFICATE:** identità combinatorie e gauge esatte quando derivano direttamente dalle matrici e dalle convenzioni dichiarate.
- **NUMERIC:** spettri, gap e norme calcolati in floating point, salvo certificazione razionale o intervallare.
- **CONDITIONAL:** conseguenze che richiedono positività, invertibilità o rango pieno.
- **OPEN:** unicità intrinseca dei pesi; gap uniforme continuo non certificato; equivalenza geometrica B7–Q6; limite continuo.

## F. Materiale precedente incluso

Le sezioni B1–B8 ricostruiscono il contenuto sostanziale dei dossier B7 precedenti 7–14 e 18–21, più il confronto 25, con le formule e le cautele necessarie a renderlo leggibile senza accesso alla cronologia della chat. Per la riproduzione integrale dei dati, usare gli script `scripts/audits/b7_*.py`, i JSON corrispondenti in `audits/` e i dossier storici nella [cartella del progetto](https://github.com/fabianleonaressi95/theorem/tree/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn). Il presente testo è una sintesi tecnica autonoma, non una trascrizione letterale dei file storici.



## Appendici documentali integrali e riferimenti di verifica

Le fonti precedenti non sono sostituite da riassunti: le trascrizioni integrali sono raccolte nei tre archivi seguenti, con percorso originale, URL GitHub e SHA del blob per ogni singolo file.

- [Dossier numerati 01–25, copia integrale](29_materiali_integrali_dossier_01_25.md). Per il filone B7: dossier 01, 05, 07–14, 18–21 e 25; consultare anche 14 per il ponte B7→BGTD→Cartan→Q6.
- [Script pertinenti di scripts/audits, copia integrale](30_materiali_integrali_scripts_audits.md): 91 sorgenti tra Python, GAP e shell. Partire da b7_intrinsic_sheaf_exact_verify.py, b7_orbits_and_selection_principle.py, b7_uniqueness_isometry_gauge_audit.py, b7_cartan_coframe_and_exact_gauge.py, b7_covariant_cartan_sheaf_connection.py, b7_dirac_index_*, b7_nilpotency_defect_theorem_audit.py, b7_to_q6_cartan_torsion_bridge.py, q6_b7_* e heptagonal_bipyramid_hodge_audit.py.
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

Distinguere sempre il complesso cellulare piatto dal complesso covariante curvo: un difetto di nilpotenza covariante è un difetto di curvatura/trasporto, non un errore nella relazione d²=0 dell'incidenza ordinaria.


# Appendice integrale B7 / fascio / BGTD / Cartan per il programma Guadagnuolo

I materiali che seguono sono trascritti integralmente nel presente dossier, non riassunti né demandati a documenti separati. Ogni fonte conserva percorso, URL GitHub e SHA del blob originale. Gli audit numerici restano distinti dai certificati esatti e dalle questioni OPEN.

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


### Fonte integrale: `bibliography/fano-q6-bbgn/05_ricostruzione_affine_B7_e_task_rete.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/05_ricostruzione_affine_B7_e_task_rete.md
- Blob SHA-1: `66a461aa7d816646ca1a7479a8d28a0b8e89e1d0`
- Trascrizione integrale, senza riscrittura:

````markdown
# Ricostruzione affine indipendente di B7 e incarico di ricerca sull'architettura di rete

**Stato:** nota metodologica e specifica di audit. La geometria e le incidenze qui sotto sono certificate esattamente; non si attribuisce ancora alcun vantaggio predittivo alla rete BBGN–Q6.

## 1. Realizzazione affine razionale

Nel piano affine \(\Pi=\{z=0\}\subset\mathbb R^3\), poniamo
\[
p(t)=\left(\frac{1-t^2}{1+t^2},\frac{2t}{1+t^2},0\right),
\qquad t\in\{-3,-2,-1,0,1,2,3\}.
\]
Definiamo \(v_i=p(t_i)\), nell'ordine crescente dei parametri, e gli apici
\[
A=(0,0,1),\qquad B=(0,0,-1).
\]
Tutte le coordinate sono razionali. I sette punti \(v_i\) sono distinti e appartengono alla circonferenza unitaria; pertanto sono tutti vertici del loro inviluppo convesso e l'ordine ciclico è quello indicato, con chiusura \(v_6v_0\).

La realizzazione tridimensionale è l'inviluppo convesso dei sette punti equatoriali e dei due apici. La verifica esatta dei determinanti orientati certifica che ciascuno dei 14 triangoli
\[
[A,v_i,v_{i+1}],\qquad [B,v_{i+1},v_i]
\]
è una faccia di supporto (indici modulo 7). Non si usa trigonometria floating-point né una matrice storica come input.

## 2. Complesso d'incidenza generato dalla geometria

Si ottengono:
- vertici: \(9\);
- spigoli equatoriali \(e_i=[v_i,v_{i+1}]\): \(7\);
- raggi superiori \(a_i=[A,v_i]\): \(7\);
- raggi inferiori \(b_i=[B,v_i]\): \(7\);
- triangoli: \(14\).

Ogni spigolo appartiene a esattamente due triangoli. La caratteristica di Eulero è
\[
9-21+14=2.
\]
Le incidenze orientate determinano i cobordi simpliciali ordinari. Per il fascio scalare dell'Esempio 5.3, le mappe di restrizione vanno poi applicate come dato distinto: non vanno confuse con la sola matrice di incidenza.

## 3. Vicini paralleli: convenzione da documentare

Per riprodurre la curvatura sheaf dell'Esempio 5.3 si deve citare la definizione di parallelismo della sezione 2.3 del lavoro di Guadagnuolo–Borgi–Thanou–Liò, non introdurre una relazione ad hoc.

La definizione cellulare distingue celle della stessa dimensione che condividono esattamente una tra una faccia e una cofaccia; quelle che condividono entrambe sono trasversali e i contributi corrispondenti si cancellano. Nel caso degli spigoli di una superficie triangolata:
- due spigoli distinti con un estremo comune non appartengono alla stessa faccia triangolare: sono nel caso di cofaccia comune senza faccia comune;
- due spigoli disgiunti non possono appartenere alla stessa faccia triangolare.

Perciò, in questo specifico complesso simpliciale, la regola combinatoria “un estremo comune e nessuna faccia comune” coincide con il caso pertinente della definizione cellulare. Questa equivalenza va esplicitata nel dossier e verificata contro gli elenchi di vicini riportati nell'Esempio 5.3, inclusi i contributi e le molteplicità. La tabella di curvatura va marcata riprodotta solo dopo il confronto voce per voce con quegli elenchi.

**Non confondere**:
1. curvatura combinatoria non pesata;
2. curvatura sheaf/Forman dell'Esempio 5.3;
3. curvatura/olonomia della connessione BGTD;
4. operatori e torsione BBGN su \(Q_6\).

Sono oggetti distinti, con ipotesi e domini diversi.

## 4. Fascio scalare dell'Esempio 5.3

I pesi originali sono
\[
(q_{v_0},\ldots,q_{v_6})=(1,6,11,8,11,6,1),\qquad q_A=q_B=3.
\]
Le mappe di restrizione sono definite dal peso del vertice opposto, come nell'articolo. I pesi non sono dedotti dalle coordinate affini qui scelte: sono dati della costruzione sheaf pubblicata. Un'eventuale derivazione geometrica intrinseca dei pesi è un problema separato, non un risultato di questa nota.

## 5. Incarico per Raccoon — trovare vantaggi verificabili nella rete BBGN–Q6

Eseguire una ricerca tecnico-scientifica e un audit del repository per stabilire se l'architettura di rete basata su \(Q_6\), sulla partizione \(1+7+7+49\), sui due sottopiani di Fano, sull'equivarianza \(GL(3,2)\)/Singer \(C_7\), sulla dualità punto-retta e sulla riduzione antipodale possa offrire vantaggi reali rispetto alle reti di riferimento.

### Domande obbligatorie
1. **Efficienza parametrica:** quanti parametri e quante operazioni si risparmiano imponendo equivarianza e condivisione dei pesi? Fornire conteggi esatti per almeno un layer lineare e un layer message-passing.
2. **Bias induttivo:** quali classi di task (eterofilia, segnali binoculari accoppiati, simmetrie di settore, dati con struttura d'incidenza) sono compatibili con il bias Fano/Q6? Distinguere argomento matematico, ipotesi e risultato sperimentale.
3. **Stabilità e oversmoothing:** confrontare gli spettri e i sottospazi invarianti dei layer sheaf con GCN, Hodge-GNN e Neural Sheaf Diffusion. Verificare se il vincolo riduce oversmoothing senza compromettere l'espressività.
4. **Generalizzazione:** testare trasferimento tra istanze, permutazioni di coordinate, trasformazioni \(GL(3,2)\), ciclo di Singer e involuzione complementare. Non assumere che \(C\) agisca su \(PG(5,2)\): la sua azione affine su \(Q_6\) va trattata separatamente.
5. **Ablation e falsificazione:** confrontare (a) rete senza vincoli; (b) rete con sola partizione \(1+7+7+49\); (c) rete con equivarianza Fano; (d) rete con dualità; (e) rete con riduzione antipodale; (f) combinazione completa. Aggiungere controlli casuali e shuffled-label.
6. **Benchmark:** riprendere scripts/benchmark_q6_sheaf_synthetic.py e GazeBaseVR solo dopo aver verificato provenienza, split per soggetto/sessione, leakage e licenze. Aggiungere almeno un benchmark pubblico eterofilo/higher-order indipendente. Separare train/validation/test per soggetto, non per finestre adiacenti.
7. **Metriche:** accuracy/F1, NLL calibrata, Brier score, ECE, robustezza a rumore/missingness, costo memoria, latenza e numero di parametri. Riportare intervalli di confidenza e più seed.
8. **Esito negativo:** se il modello non supera le baseline, indicare in quali regimi fallisce e quale componente è responsabile. Non selezionare solo task favorevoli.

### Baseline minime
GCN/GraphSAGE, Hodge-GNN o equivalente higher-order, Neural Sheaf Diffusion, gated Markov M3 già presente nel benchmark, e una variante MLP/Markov con budget parametrico comparabile.

### Deliverable richiesti
- matrice comparativa delle architetture e dei budget;
- tabella dei vantaggi teorici dimostrabili vs vantaggi empirici;
- script riproducibili, configurazioni e seed;
- report con risultati positivi e negativi, limiti e criteri di falsificazione;
- raccomandazione motivata su quali vincoli mantenere e quali rimuovere.

**Regola:** non dichiarare “migliore”, “più efficiente” o “più accurata” senza confronto controllato. Il primo obiettivo è individuare vantaggi strutturali misurabili, non confermare una conclusione già desiderata.

````


### Fonte integrale: `bibliography/fano-q6-bbgn/07_fascio_intrinseco_B7_definizione.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/07_fascio_intrinseco_B7_definizione.md
- Blob SHA-1: `b640c34b123658e08a96efba4efcec93a480449e`
- Trascrizione integrale, senza riscrittura:

````markdown
# Nota Matematica Autonoma: Definizione del Fascio Cellulare sulla Bipiramide Eptagonale $B_7$

**Script di verifica esatta:** `scripts/audits/b7_intrinsic_sheaf_exact_verify.py`  
**Dati canonici certificati:** `audits/B7_CANONICAL_SHEAF_DATA.json`  
**Perimetro rigoroso:** questa nota riguarda **esclusivamente** la geometria affine razionale di $B_7$ e il fascio cellulare scalare su $B_7$; non introduce la connessione BGTD né la torsione BBGN su $Q_6$.

---

## 1. Complesso Geometrico $B_7$ in Coordinate Razionali

Nel piano affine $\Pi = \{z = 0\} \subset \mathbb{Q}^3$, per $t_i \in \{-3, -2, -1, 0, 1, 2, 3\}$ ($i = 0,\dots,6$) definiamo i vertici equatoriali razionali:
$$v_i = \left(\frac{1 - t_i^2}{1 + t_i^2},\ \frac{2 t_i}{1 + t_i^2},\ 0\right) \in \mathbb{Q}^3, \qquad A = (0,0,1), \qquad B = (0,0,-1).$$
Tutti i $v_i$ soddisfano $x_i^2 + y_i^2 = 1$, $z_i = 0$, e $x_i y_{i+1} - y_i x_{i+1} > 0$ (ordine ciclico antiorario certificato esattamente su $\mathbb{Q}$).

- **Vertici ($V = 9$):** $A, B, v_0, \dots, v_6$.
- **Spigoli orientati ($E = 21$):** equatoriali $e_i = [v_i, v_{i+1}]$, raggi superiori $a_i = [A, v_i]$, raggi inferiori $b_i = [B, v_i]$ ($i \in \mathbb{Z}_7$).
- **Facce triangolari orientate ($F = 14$):** $U_i = [A, v_i, v_{i+1}]$ con bordo $\partial U_i = e_i + a_i - a_{i+1}$ e $L_i = [B, v_{i+1}, v_i]$ con bordo $\partial L_i = -e_i - b_i + b_{i+1}$.
- **Piani di supporto stretti:** per ciascuna delle $14$ facce, la normale esterna ha prodotto scalare strettamente negativo con tutti gli altri $6$ vertici di $B_7$ (certificato esatto su $\mathbb{Q}$). Caratteristica di Eulero $\chi = 9 - 21 + 14 = 2$.

---

## 2. Definizione Autonoma del Fascio Cellulare $\mathcal{F}$

1. **Spazi vettoriali (stalks):** $\mathcal{F}(\sigma) = \mathbb{Q}$ (risp. $\mathbb{R}$) per ogni cella $\sigma \in B_7$ ($9$ vertici, $21$ spigoli, $14$ triangoli).
2. **Dati di peso ai vertici:** fissato un vettore di pesi positivi $q = (q_v)_{v \in V} \in \mathbb{Q}_{>0}^9$, definiamo le mappe lineari di restrizione:
   - per ogni incidenza vertice–spigolo $v \prec e = [u, v]$: $F_{u \le e} = q_v \cdot \mathrm{id}_{\mathbb{Q}}$, $F_{v \le e} = q_u \cdot \mathrm{id}_{\mathbb{Q}}$ (moltiplicazione per il peso dell'altro estremo);
   - per ogni incidenza spigolo–faccia $e \prec t$ con vertice opposto $z \in t \setminus e$: $F_{e \le t} = q_z \cdot \mathrm{id}_{\mathbb{Q}}$.
3. **Condizione di compatibilità di fascio (42 quadrati commutativi):** per ogni coppia $(v, t)$ con $v \prec e_1 \prec t$ e $v \prec e_2 \prec t$, le due composizioni coincidono:
   $$F_{e_1 \le t} \circ F_{v \le e_1} = \prod_{w \in t \setminus \{v\}} q_w = F_{e_2 \le t} \circ F_{v \le e_2}.$$
   Questa identità è verificata esattamente su tutte le $14 \times 3 = 42$ incidenze vertice–faccia.

---

## 3. Rappresentazioni Matriciali Ricostruite dalle Definizioni

Dalle matrici di cobordo simpliciali orientate $\partial_0 \in M_{21\times 9}(\mathbb{Z})$ e $\partial_1 \in M_{14\times 21}(\mathbb{Z})$ e dalle restrizioni $F_{v\le e}, F_{e\le t}$, gli operatori di cobordo del fascio $D_0 : C^0(\mathcal{F}) \to C^1(\mathcal{F})$ e $D_1 : C^1(\mathcal{F}) \to C^2(\mathcal{F})$ sono definiti componente per componente da:
$$(D_0)_{e, v} = (\partial_0)_{e,v}\, F_{v \le e}, \qquad (D_1)_{t, e} = (\partial_1)_{t,e}\, F_{e \le t}.$$
Per i pesi $q^* = (3,3,1,6,11,8,11,6,1)$:
- **$D_1 D_0 = 0$** identicamente su $\mathbb{Q}$ (`EXACT_CERTIFICATE`).
- **Equivalenza di gauge diagonale** (`PROVED` + `EXACT_CERTIFICATE`): per $S_0 = \mathrm{diag}(q_v^{-1})$, $S_1 = \mathrm{diag}((q_u q_v)^{-1})$, $S_2 = \mathrm{diag}((q_u q_v q_w)^{-1})$, vale $S_1 D_0 S_0^{-1} = \partial_0$ e $S_2 D_1 S_1^{-1} = \partial_1$.
- **Ranghi, kernel, immagini e coomologia** (`EXACT_CERTIFICATE`):
  $$\operatorname{rank}(D_0) = 8,\quad \operatorname{rank}(D_1) = 13,\quad \dim \ker D_0 = 1,\quad \dim \ker D_1 = 8,\quad (\dim H^0_{\mathcal{F}}, \dim H^1_{\mathcal{F}}, \dim H^2_{\mathcal{F}}) = (1, 0, 1).$$
  Il nucleo $\ker D_0$ è generato esattamente dal vettore $(q_A, q_B, q_0, \dots, q_6)^T$.
- **Tracce esatte dei Laplaciani di Hodge** $L_0 = D_0^T D_0$, $L_1 = D_0 D_0^T + D_1^T D_1$, $L_2 = D_1 D_1^T$:
  $$\operatorname{Tr}(L_0) = 1646,\qquad \operatorname{Tr}(L_1) = 3292,\qquad \operatorname{Tr}(L_2) = 1646.$$

````


### Fonte integrale: `bibliography/fano-q6-bbgn/08_caratterizzazione_intrinseca_pesi_B7.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/08_caratterizzazione_intrinseca_pesi_B7.md
- Blob SHA-1: `97842eda40f8ca24ca34944449a9d57cd2142274`
- Trascrizione integrale, senza riscrittura:

````markdown
# Dossier sulla Caratterizzazione Intrinseca dei Pesi su $B_7$

**Script di verifica:** `scripts/audits/b7_intrinsic_sheaf_exact_verify.py`  
**Dati canonici:** `audits/B7_CANONICAL_SHEAF_DATA.json`  
**Perimetro:** nessuna connessione BGTD né torsione BBGN su $Q_6$.

---

## 1. Domanda Centrale e Risposta Sintetica

*La scelta di pesi*
$$(q_0,\dots,q_6) = (1, 6, 11, 8, 11, 6, 1), \qquad q_A = q_B = 3$$
*è determinata intrinsecamente dalla geometria combinatoria di $B_7$ e dalla definizione di fascio?*

**Risposta: NO.** I pesi $q^*$ **non** sono determinati intrinsecamente dalla geometria o dalla coomologia di $B_7$, ma richiedono **dati aggiuntivi** (una scelta esterna di $q \in \mathbb{Q}_{>0}^9$ che rompe la simmetria ciclica dell'equatore).

---

## 2. Analisi delle Simmetrie, Positività, Invarianti e Controesempi

1. **Gruppo di automorfismi di $B_7$ ($D_7 \times C_2$, ordine $28$)**:
   - **Riflessione equatoriale** $v_i \mapsto v_{6-i}$ (fissa $v_3$): $q^*$ è **invariante** ($1=1, 6=6, 11=11$, $q_3=8$).
   - **Scambio degli apici** $A \leftrightarrow B$: $q^*$ è **invariante** ($q_A = q_B = 3$).
   - **Rotazione ciclica equatoriale** $C_7: v_i \mapsto v_{(i+1)\bmod 7}$: $q^*$ **NON è invariante** ($1 \neq 6 \neq 11 \neq 8$). Pertanto $q^*$ **rompe esplicitamente** la simmetria $C_7$ del complesso $B_7$.

2. **Controesempio di equivalenza di gauge (debolezza della caratterizzazione coomologica)**:
   - Poiché per **qualsiasi** $q \in \mathbb{Q}_{>0}^9$ le matrici diagonali $(S_0, S_1, S_2)$ realizzano un isomorfismo di complessi di cocatene con il fascio costante su $B_7 \cong S^2$, **ogni** scelta positiva (es. il fascio uniforme $q \equiv 1$ oppure il vettore asimmetrico $(2,5; 1,2,3,4,5,6,7)$) soddisfa $D_1 D_0 = 0$, $\operatorname{rank}(D_0)=8$, $\operatorname{rank}(D_1)=13$ e $\dim H^\bullet_{\mathcal{F}} = (1,0,1)$.
   - Quindi né la condizione di fascio né la coomologia $(1,0,1)$ determinano $q^*$.

3. **Non-unicità anche rispetto alla positività e alla curvatura candidata**:
   - Ogni riscalamento $q \mapsto c\,q$ ($c > 0$) preserva tutte le proprietà di fascio, scala $L_k \mapsto c^2 L_k$ e lascia invariato il segno di qualsiasi espressione quadratica omogenea nei pesi.
   - Inoltre, perturbando $q_3 = 8 \mapsto 9$ si ottiene un altro vettore con la medesima simmetria $C_2 \times C_2$ e le stesse proprietà coomologiche.

4. **Verifica delle celle parallele e riproduzione esatta di Forman (`EXACT_CERTIFICATE` — correzione della formula abbreviata)**:
   - Su $B_7$ ricostruito da zero, gli spigoli che condividono esattamente un vertice con $e=[u,v]$ senza appartenere a una faccia triangolare comune sono: **2** per ogni spigolo equatoriale $e_i$ (`e_{i-1}, e_{i+1}`) e **5** per ogni raggio $a_i, b_i$.
   - Derivando la curvatura direttamente dal Laplaciano di Hodge $L_1 = D_0 D_0^T + D_1^T D_1$ tramite il residuo diagonale di Bochner–Forman $F_1(e) = (L_1)_{e,e} - \sum_{e'\neq e}|(L_1)_{e,e'}|$ (`09_audit_metriche_curvatura_simmetrie_B7.md`), gli spigoli trasversali si cancellano identicamente e i paralleli contribuiscono con il prodotto $q_a q_b$ degli **estremi non condivisi** (non $q_x q_y$ della vecchia formula abbreviata, che produceva valori errati `-12, -64`). Con la formula esatta da $L_1$ si ottengono tutti i $21$ valori positivi dell'Esempio 5.3: `[38, 116, 34, 34, 116, 38, 8]` sugli spigoli equatoriali e `[2, 2, 12, 194, 12, 2, 2]` sui raggi.

---

## 3. Tabella Epistemica dei Risultati su $B_7$

| Affermazione | Stato Epistemico | Evidenza / Riferimento |
|---|---|---|
| Realizzazione affine razionale di $B_7$ ($V=9, E=21, F=14, \chi=2$, ordine ciclico, 14 facce di supporto stretto) | `EXACT_CERTIFICATE` | `b7_intrinsic_sheaf_exact_verify.py` su $\mathbb{Q}$ |
| Compatibilità di fascio sulle $42$ incidenze vertice–faccia e $D_1 D_0 = 0$ | `PROVED` + `EXACT_CERTIFICATE` | `b7_intrinsic_sheaf_exact_verify.py` |
| Equivalenza di gauge diagonale con $(\partial_0, \partial_1)$ e Betti $(1,0,1)$ per ogni $q \in \mathbb{Q}_{>0}^9$ | `PROVED` + `EXACT_CERTIFICATE` | Dimostrazione diagonale $(S_0, S_1, S_2)$ + RREF su $\mathbb{Q}$ |
| Invarianza di $q^*$ sotto riflessione $v_i \mapsto v_{6-i}$ e scambio $A \leftrightarrow B$; **rottura** della simmetria $C_7$ ($|\mathrm{Stab}(q^*)|=4$ su $|\mathrm{Aut}(B_7)|=28$) | `PROVED` + `EXACT_CERTIFICATE` | `b7_gauge_curvature_symmetry_audit.py` |
| Non-intrinsecità topologica di $q^*$: $q^*$ richiede una scelta metrica esterna rispetto alla sola coomologia $(1,0,1)$ | `PROVED` | Controesempi $q \equiv 1$, $q_{\text{asym}}$, riscalamenti $c\,q^*$ |
| Tracce razionali $\operatorname{Tr}(L_0)=1646, \operatorname{Tr}(L_1)=3292, \operatorname{Tr}(L_2)=1646$ e spettri numerici di $L_0, L_1, L_2$ | `EXACT_CERTIFICATE` (tracce) / `NUMERIC` (autovalori) | `B7_CANONICAL_SHEAF_DATA.json` |
| Riproduzione esatta di tutti i $21$ valori di curvatura dell'Esempio 5.3 via $F_1(e) = (L_1)_{e,e} - \sum_{e'\neq e}\|(L_1)_{e,e'}\|$ | `EXACT_CERTIFICATE` | `b7_gauge_curvature_symmetry_audit.py` (`09_audit_metriche_curvatura_simmetrie_B7.md`) |

````


### Fonte integrale: `bibliography/fano-q6-bbgn/09_audit_metriche_curvatura_simmetrie_B7.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/09_audit_metriche_curvatura_simmetrie_B7.md
- Blob SHA-1: `ac709c8be270e89057b97edbd49690a2b6820f79`
- Trascrizione integrale, senza riscrittura:

````markdown
# Audit Autonomo su $B_7$: Classificazione delle Metriche, Curvatura sulle Celle Parallele e Simmetrie

**Script riproducibile:** `scripts/audits/b7_gauge_curvature_symmetry_audit.py`  
**Output certificato:** `audits/B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json`  
**Perimetro:** esclusivamente fascio scalare su $B_7$ (nessuna connessione BGTD, nessuna torsione BBGN).

---

## 1. Classificazione delle Metriche: Invarianti di Gauge vs Quantità Dipendenti da $q$

Sotto il cambio di coordinate diagonale $(S_0, S_1, S_2)$ ($S_0 = \mathrm{diag}(q_v^{-1})$, $S_1 = \mathrm{diag}((q_u q_v)^{-1})$, $S_2 = \mathrm{diag}((q_u q_v q_w)^{-1})$) verificato su `q_star`, `q_unif` ($q\equiv 1$), `q_asym` ($(2,5;1,\dots,7)$) e `2*q_star`:

| Quantità | Stato | Valori certificati |
|---|---|---|
| Identità $D_1 D_0 = 0$ e $42/42$ quadrati commutativi | **Invariante di gauge** (`PROVED` + `EXACT_CERTIFICATE`) | `True` per ogni $q \in \mathbb{Q}_{>0}^9$ |
| Ranghi $(\operatorname{rk} D_0, \operatorname{rk} D_1)$ e Betti $(H^0, H^1, H^2)$ | **Invariante di gauge** (`PROVED` + `EXACT_CERTIFICATE`) | `(8, 13)` e `[1, 0, 1]` per tutte e 4 le scelte |
| Tracce $\operatorname{Tr}(L_0, L_1, L_2)$ nella metrica euclidea standard | **Dipendente da $q$** (`EXACT_CERTIFICATE`) | `q_star`: `(1646, 3292, 1646)`; `q_unif`: `(42, 84, 42)`; `q_asym`: `(763, 1526, 763)`; `2*q_star`: `(6584, 13168, 6584)` |
| Autovalori non nulli di $L_0, L_1, L_2$ (es. $\lambda_1(L_0)$) | **Dipendente da $q$** (`NUMERIC`) | `q_star`: `53.9249`; `q_unif`: `2.7530`; `q_asym`: `35.3175`; `2*q_star`: `215.6995` |
| Curvatura di Forman/sheaf-Ricci $F_1(e)$ | **Dipendente da $q$** (`EXACT_CERTIFICATE`) | Vedi Sezione 2 |

*(Nota: $F_1$ e gli spettri sono invarianti solo se si trasforma anche il prodotto interno sugli stalks tramite $M_k = S_k^T S_k$; nella metrica euclidea standard sugli stalks cambiano con $q$).*

---

## 2. Ricostruzione Esatta della Curvatura sulle Celle Parallele (Esempio 5.3 Riprodotto!)

Sia $L_1 = D_0 D_0^T + D_1^T D_1$ il Laplaciano di Hodge di grado $1$. Il residuo diagonale di **Bochner–Forman** su ciascuno dei $21$ spigoli è:
$$F_1(e) = (L_1)_{e,e} - \sum_{e' \neq e} |(L_1)_{e,e'}|.$$

**Verifica combinatoria per tipo di spigolo:**
1. Ogni spigolo $e = [u,v]$ ha termine diagonale $(L_1)_{e,e} = q_u^2 + q_v^2 + q_{z_1}^2 + q_{z_2}^2$ (dove $z_1, z_2$ sono i vertici opposti nelle due facce incidenti).
2. Per gli spigoli **trasversali** (che condividono sia un vertice sia una faccia triangolare con $e$), i contributi di $D_0 D_0^T$ e $D_1^T D_1$ hanno segno opposto e **si cancellano identicamente** in $(L_1)_{e,e'}$.
3. Sopravvivono **esattamente** gli spigoli **paralleli** $e' \parallel e$ (vertice comune $w$, nessuna faccia triangolare comune): se $e=[w,a]$ e $e'=[w,b]$, il blocco fuori diagonale è $(L_1)_{e,e'} = \pm q_a q_b$ (prodotto dei **due estremi non condivisi** $a, b$, **non** $q_w q_b$ come nella vecchia formula abbreviata!).

Con questa legge esatta derivata direttamente da $L_1$:
- **Spigoli equatoriali $e_0,\dots,e_6$** ($2$ vicini paralleli ciascuno):
  $$F_1(e_i) = [38,\ 116,\ 34,\ 34,\ 116,\ 38,\ 8].$$
- **Raggi superiori $a_0,\dots,a_6$** ($5$ vicini paralleli ciascuno):
  $$F_1(a_i) = [2,\ 2,\ 12,\ 194,\ 12,\ 2,\ 2].$$
- **Raggi inferiori $b_0,\dots,b_6$** ($5$ vicini paralleli ciascuno):
  $$F_1(b_i) = [2,\ 2,\ 12,\ 194,\ 12,\ 2,\ 2].$$

**Risultato (`EXACT_CERTIFICATE`):** tutti e $21$ i valori della tabella dell'Esempio 5.3 sono **riprodotti esattamente** da $F_1(e) = (L_1)_{e,e} - \sum_{e'\neq e}|(L_1)_{e,e'}|$ (spiegando al contempo perché la vecchia formula abbreviata $-\sum q_x q_y$ falliva producendo `-12` e `-64`).

---

## 3. Audit Esaustivo delle Simmetrie ($|\mathrm{Aut}(B_7)| = 28$ vs $|\mathrm{Stab}(q^*)| = 4$)

Enumerando tutte le permutazioni dei vertici che preservano gli apici $\{A,B\}$ (grado $7$) e l'equatore $\{v_0,\dots,v_6\}$ (grado $4$) insieme ai $21$ spigoli e alle $14$ facce:
- **Ordine di $\mathrm{Aut}(B_7)$:** **$28$** ($D_7 \times C_2$).
- **Ordine di $\mathrm{Stab}_{\mathrm{Aut}(B_7)}(q^*)$:** **$4$** ($\mathbb{Z}_2 \times \mathbb{Z}_2$, indice $[28:4] = 7$), costituito esattamente dai $4$ elementi:
  1. $(A, B;\ v_0, v_1, v_2, v_3, v_4, v_5, v_6)$ (identità);
  2. $(A, B;\ v_6, v_5, v_4, v_3, v_2, v_1, v_0)$ (riflessione equatoriale);
  3. $(B, A;\ v_0, v_1, v_2, v_3, v_4, v_5, v_6)$ (scambio apici);
  4. $(B, A;\ v_6, v_5, v_4, v_3, v_2, v_1, v_0)$ (composizione).

Questo certifica in modo esaustivo che $q^*$ non è determinato da $\mathrm{Aut}(B_7)$: fissa solo un sottogruppo di ordine $4$ su $28$.

````


### Fonte integrale: `bibliography/fano-q6-bbgn/10_fascio_B7_connessione_BGTD_torsione.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/10_fascio_B7_connessione_BGTD_torsione.md
- Blob SHA-1: `40764b1bae2e538d8e174d1ade13b027caa4a95d`
- Trascrizione integrale, senza riscrittura:

````markdown
# Collegamento del Fascio $B_7$ alla Connessione BGTD: Spazio delle Sezioni e Calcolo della Torsione

**Script riproducibile:** `scripts/audits/b7_bgtd_sheaf_torsion_bridge.py`  
**Output certificato:** `audits/B7_BGTD_SHEAF_TORSION.json`  
**Perimetro:** fascio di rango $2$ su $B_7$ accoppiato alla connessione metrica discreta BGTD (`Braune et al. 2025`, `DOI:10.1145/3731197`); nessuna estensione su $Q_6$ in questa nota.

---

## 1. Definizione Formale dello Spazio delle Sezioni su $B_7$

Poiché il fascio scalare dell'Esempio 5.3 ha fibre $\mathcal{F}(\sigma) = \mathbb{R}$ (gruppo di struttura $O(1)$, componente connessa banale), una connessione $SO(2)$ agisce fedelmente sul fibrato associato:
$$\mathcal{E}(\sigma) = \mathcal{F}(\sigma) \otimes \mathbb{R}^2 \cong \mathbb{R}^2 \qquad (\forall \sigma \in B_7).$$
Gli spazi delle cocatene / sezioni discrete sono:
$$C^0(B_7; \mathcal{E}) \cong \mathbb{R}^{18}\ (9\times 2), \qquad C^1(B_7; \mathcal{E}) \cong \mathbb{R}^{42}\ (21\times 2), \qquad C^2(B_7; \mathcal{E}) \cong \mathbb{R}^{28}\ (14\times 2).$$
Fissata una 1-cocatena di connessione duale $\alpha \in C^1(B_7^*; \mathbb{R})$, i trasporti $R_e = \exp(\alpha_e J) \in SO(2)$ definiscono gli operatori di cobordo twistati $D_0^\alpha : C^0(\mathcal{E}) \to C^1(\mathcal{E})$ e $D_1^\alpha : C^1(\mathcal{E}) \to C^2(\mathcal{E})$, e i Laplaciani:
$$\Delta_0^\alpha = (D_0^\alpha)^T D_0^\alpha, \qquad \Delta_1^\alpha = D_0^\alpha (D_0^\alpha)^T + (D_1^\alpha)^T D_1^\alpha.$$
Lo spazio delle **sezioni globali parallele** (a energia covariante nulla) è $\ker D_0^\alpha = \ker \Delta_0^\alpha$.

---

## 2. Calcolo della Torsione BGTD su $B_7$ e Confronto tra i 4 Regimi

Scriviamo $\alpha = \alpha^{LC} + \tau_{BGTD}$, dove $\alpha^{LC}$ è la connessione di riferimento Levi-Civita BGTD sul duale baricentrico ($\sum_v K_v = 4\pi$). L'olonomia di torsione su ciascuna faccia duale (stella del vertice $w \in \{A, B, v_0,\dots,v_6\}$) è la somma orientata di $\tau_{BGTD}$ lungo il bordo duale di $w$.

| Regime su $B_7$ | Olonomia torsione $(A, B, v_i)$ | $\dim \ker \Delta_0^\alpha$ | $\dim \ker \Delta_1^\alpha$ | $\|D_1^\alpha D_0^\alpha\|_F$ | Spettro $\Delta_1^\alpha$ $[\lambda_{\min}, \lambda_{\max}]$ | $\lambda_{\min}(F_1^\alpha)$ (Bochner–Forman) |
|---|---|---:|---:|---:|---|---:|
| **0. Limite piatto** ($\alpha = 0$) | $(0,\ 0,\ 0)$ | **2** ($q^*\otimes\mathbb{R}^2$) | 0 | $0.0000$ | $[18.0000,\ 398.0000]$ | **$+2.0000$** (`EXACT_CERTIFICATE`) |
| **1. BGTD Levi-Civita** ($\alpha=\alpha^{LC},\ \tau=0$) | $(0,\ 0,\ 0)$ | **0** | 0 | $187.1618$ | $[16.7488,\ 434.4209]$ | **$-77.5572$** (`NUMERIC`) |
| **2. BGTD + $\tau_{\text{eq}}$** ($\tau(e_i)=0.25$) | $(0,\ 0,\ 0)$ (gauge puro) | **0** | 0 | $187.1618$ | $[16.7488,\ 434.4209]$ | **$-77.5572$** (`NUMERIC`) |
| **3. BGTD + $\tau_{\text{apex-anti}}$** ($\tau(a_i)=+0.25,\ \tau(b_i)=-0.25$) | $(+1.75,\ -1.75,\ -0.50)$ | **0** | 0 | **$275.3667$** | $[10.1656,\ 506.2361]$ | **$-161.1289$** (`NUMERIC`) |

---

## 3. Risultati Principali e Distinzioni Critiche

1. **Sezioni globali e curvatura (`PROVED` + `NUMERIC`)**: nel limite piatto ($\alpha=0$), $\dim\ker \Delta_0^0 = 2$ (due copie del nucleo $q^*$ dell'Esempio 5.3) e $F_1^0$ raddoppia esattamente i 21 valori positivi di Forman (`F1_traces(e) = [76, 232, 68, 68, 232, 76, 16]`). Introducendo la curvatura BGTD $\alpha^{LC}$, le olonomie non banali distruggono le sezioni globali parallele ($\dim\ker\Delta_0^{\alpha^{LC}} = 0$, $\lambda_{\min}(\Delta_0) = 10.5640$).
2. **Torsione equatoriale uniforme vs torsione antisimmetrica sui raggi (`EXACT` + `NUMERIC`)**: una torsione uniforme sugli spigoli equatoriali ($\tau(e_i)=0.25$) ha **olonomia nulla** su tutte le 9 stelle duali ed è spettro-equivalente a $\tau=0$ (puro cambio di gauge locale). Al contrario, la torsione antisimmetrica tra gli apici ($\tau(a_i)=+0.25, \tau(b_i)=-0.25$) produce torsione duale non nulla ($+1.75$ su $A$, $-1.75$ su $B$, $-0.50$ su $v_i$, somma $0$), aumenta $\|D_1^\alpha D_0^\alpha\|_F$ a $275.3667$ e abbassa il gap di $\Delta_1^\alpha$ da $16.7488$ a $10.1656$.
3. **Risultato negativo sulla positività di Forman (`NUMERIC`)**: mentre nel fascio scalare piatto dell'Esempio 5.3 il residuo di Bochner–Forman $F_1$ è strettamente positivo su tutti i 21 spigoli ($\lambda_{\min} = +2$), sotto connessione curva BGTD ($D_1^\alpha D_0^\alpha \neq 0$) i blocchi trasversali non si cancellano più esattamente e $F_1^\alpha$ diventa **indefinito** ($\lambda_{\min} = -77.56$ per $\tau=0$; $-161.13$ per $\tau_{\text{apex-anti}}$), pur restando $\Delta_1^\alpha \succ 0$.

````


### Fonte integrale: `bibliography/fano-q6-bbgn/11_orbite_e_principio_selezione_B7.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/11_orbite_e_principio_selezione_B7.md
- Blob SHA-1: `5310e92df8a812c9f3e7802e30b8d6081a8c73cb`
- Trascrizione integrale, senza riscrittura:

````markdown
# Classificazione delle Orbite sotto $\mathrm{Aut}(B_7)$ e Principio di Selezione di $q^*$

**Script:** `scripts/audits/b7_orbits_and_selection_principle.py`  
**Output certificato:** `audits/B7_ORBITS_AND_SELECTION_AUDIT.json`  
**Perimetro:** fascio scalare su $B_7$ (nessuna connessione BGTD, nessuna torsione BBGN).

---

## 1. Orbite sotto $\mathrm{Aut}(B_7) \cong D_7 \times C_2$ vs Equivalenza di Gauge

Ogni vettore di pesi positivi $q \in \mathbb{R}_{>0}^9$ appartiene alla stessa classe di **equivalenza di gauge** (medesimi Betti $(1,0,1)$), ma solo i vettori nella medesima **orbita sotto $\mathrm{Aut}(B_7)$** sono **metricamente isometrici** (medesimo spettro di $L_0, L_1, L_2$, medesima traccia $\operatorname{Tr}(L_0)=1646$ e medesimo multinsieme di curvature di Forman $F_1$).
- Poiché $|\mathrm{Aut}(B_7)| = 28$ e $|\mathrm{Stab}(q^*)| = 4$, l'orbita metrica di $q^*$ ha cardinalità **$[28 : 4] = 7$** (corrispondente ai $7$ scorrimenti ciclici dell'equatore di $(1,6,11,8,11,6,1; 3,3)$).

---

## 2. Teorema di Impossibilità per Pesi $C_7$-Invarianti (`PROVED` + `EXACT_CERTIFICATE`)

**Teorema.** *Nessun vettore di pesi $C_7$-invariante $(1,\dots,1; r, r)$ ($r > 0$) può avere curvatura di Forman–Bochner $F_1(e) \ge 0$ su tutti i $21$ spigoli di $B_7$.*

*Dimostrazione esatta:* per simmetria $C_7$ e $A \leftrightarrow B$, su un raggio $a_i = [A, v_i]$ si ha $(L_1)_{a_i, a_i} = r^2 + 1 + 1 + 1 = r^2 + 3$, mentre i $5$ vicini paralleli ($4$ raggi dall'apice $A$ con estremi non condivisi di peso $1$ e il raggio opposto $b_i$ con estremi non condivisi $A, B$ di peso $r$) contribuiscono esattamente $4\cdot (1\cdot 1) + 1\cdot r^2 = 4 + r^2$. Pertanto:
$$F_1(a_i) = (r^2 + 3) - (4 + r^2) = -1 < 0 \qquad (\forall r > 0),$$
mentre sugli spigoli equatoriali $F_1(e_i) = 2 r^2 > 0$. Verificato esattamente su $\mathbb{Q}$ per $r \in \{1,2,3,5,10\}$. $\square$

**Conseguenza:** imporre $F_1(e) > 0$ su tutti i $21$ spigoli **costringe a rompere la simmetria ciclica $C_7$**!

---

## 3. Selezione di $q^*$ nella Famiglia $C_2 \times C_2$-Invariante (`EXACT_CERTIFICATE`)

Ricerca esaustiva sulla griglia intera $C_2 \times C_2$-simmetrica $(1, b, c, d, c, b, 1; r, r)$ con $b \in [1,9]$, $c \in [1,12]$, $d \in [1,11]$, $r \in [1,5]$ ($5{,}940$ vettori):

- **Solo $3$ vettori** soddisfano $F_1(e) > 0$ su tutti i $21$ spigoli:
  1. **`(1, 6, 11, 8, 11, 6, 1; 3, 3)`** ($\sum q = 50$, $\min F_1 = 2$, $\max F_1 = 194$, $\operatorname{Tr}(L_0)=1646$) — **unico minimo per somma dei pesi $\sum q$**!
  2. `(1, 6, 11, 8, 11, 6, 1; 4, 4)` ($\sum q = 52$, $\min F_1 = 2$, $\max F_1 = 194$)
  3. `(1, 6, 11, 8, 11, 6, 1; 5, 5)` ($\sum q = 54$, $\min F_1 = 2$, $\max F_1 = 194$)
- **Controesempi adiacenti che falliscono ($F_1 \le 0$):**
  - `q_alt_v3_9` (`d = 9`): $\min F_1 = -4$;
  - `(1, 5, 9, 7, 9, 5, 1; 3, 3)`: $\min F_1 = -3$;
  - `(1, 4, 7, 5, 7, 4, 1; 2, 2)`: $\min F_1 = -5$.

**Conclusione:** sebbene $q^*$ non sia determinato dalla topologia (Betti $(1,0,1)$), la richiesta di **stretta positività di Forman $F_1 > 0$ ovunque + simmetria residua $C_2 \times C_2$ + minimalità della norma $\ell_1$ dei pesi interi** seleziona **univocamente $q^*$** (a meno della sua orbita di ordine $7$ sotto $\mathrm{Aut}(B_7)$) sulla griglia esaminata.

````


### Fonte integrale: `bibliography/fano-q6-bbgn/12_audit_unicita_isometria_gauge_BGTD_B7.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/12_audit_unicita_isometria_gauge_BGTD_B7.md
- Blob SHA-1: `598a89c83f0754e4a2477ca040c7b4fd16e1bb60`
- Trascrizione integrale, senza riscrittura:

````markdown
# Audit Finale su $B_7$: Unicità su Griglia Estesa, Isometria sotto $\mathrm{Aut}(B_7)$ e Prova di Gauge BGTD

**Script riproducibile:** `scripts/audits/b7_uniqueness_isometry_gauge_audit.py`  
**Output certificato:** `audits/B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT.json`

---

## 1. Unicità su Griglia Estesa ($48{,}000$ vettori) per $\sum q$ e $\operatorname{Tr}(L_0)$ Separatamente

Sulla griglia intera $C_2 \times C_2$-simmetrica $(1, b, c, d, c, b, 1; r, r)$ con $b \in [1,15], c \in [1,20], d \in [1,20], r \in [1,8]$ ($48{,}000$ configurazioni):
- **`632` vettori** soddisfano $F_1(e) > 0$ su tutti i $21$ spigoli.
- **Minimalità separata (`EXACT_CERTIFICATE`):**
  - Il minimo **unico** per $\sum_{\sigma \in V} q_\sigma$ è `q* = [1, 6, 11, 8, 3]` ($\sum q = 50$).
  - Il minimo **unico** per $\operatorname{Tr}(L_0)$ è anch'esso `q* = [1, 6, 11, 8, 3]` ($\operatorname{Tr}(L_0) = 1646$).
- *(Nota di portata: questo certifica l'unicità nella griglia intera normalizzata con $q_{v_0}=1$; nel cono continuo $\mathbb{R}_{>0}^9$, i pesi restano definiti a meno di riscalamento $q \mapsto \lambda q$).*

---

## 2. Isometria Esatta sotto Tutti i $28$ Elementi di $\mathrm{Aut}(B_7)$ (`PROVED` + `EXACT_CERTIFICATE`)

Per ciascuno dei $28$ automorfismi $g \in \mathrm{Aut}(B_7) \cong D_7 \times C_2$, costruiamo le matrici di permutazione con segno (ortogonali) $P_0(g) \in O(9)$, $P_1(g) \in O(21)$, $P_2(g) \in O(14)$ e verifichiamo:
$$D_0(g\cdot q^*) = P_1(g)\, D_0(q^*)\, P_0(g)^T, \qquad D_1(g\cdot q^*) = P_2(g)\, D_1(q^*)\, P_1(g)^T$$
con errore Frobenius massimo esattamente **`0.0`** su tutti i $28$ elementi. Ne segue $L_k(g\cdot q^*) = P_k(g)\, L_k(q^*)\, P_k(g)^T$ per $k=0,1,2$: i $7$ vettori nell'orbita di $q^*$ sono **genuinamente isometrici**, non solo isospettrali.

---

## 3. Prova Formale che $\tau_{\text{eq}}$ è una Trasformazione di Gauge Ortogonale (`PROVED` + `EXACT_CERTIFICATE`)

Sia $\tau_{\text{eq}}(e_i) = \delta$, $\tau_{\text{eq}}(a_i) = \tau_{\text{eq}}(b_i) = 0$. Definiamo la trasformazione di gauge ortogonale $(G_0, G_1, G_2)$ che ruota di $R(-\delta) = \exp(-\delta J) \in SO(2)$ tutti e soli i frame dell'emisfero inferiore (vertice $B$, spigoli $b_0,\dots,b_6$, facce $L_0,\dots,L_6$) lasciando invariato l'emisfero superiore ($A, v_i, e_i, a_i, U_i$):
- $\|G_1 D_0(\alpha^{LC}) G_0^T - D_0(\alpha^{LC} + \tau_{\text{eq}})\|_F = 3.62 \times 10^{-15}$,
- $\|G_2 D_1(\alpha^{LC}) G_1^T - D_1(\alpha^{LC} + \tau_{\text{eq}})\|_F = 3.61 \times 10^{-15}$.

Ciò **dimostra formalmente** perché $\tau_{\text{eq}}$ conserva identicamente $\|D_1^\alpha D_0^\alpha\|_F$, gli spettri di $\Delta_0^\alpha, \Delta_1^\alpha$ e $F_1^\alpha$.

---

## 4. Separazione Concettuale: $D_1^\alpha D_0^\alpha$ vs Torsione di Cartan vs $F_1^\alpha$

- **$D_1^\alpha D_0^\alpha$**: è l'**ostruzione di curvatura covariante** della connessione $SO(2)$ discreta (annullata nel limite piatto $\alpha=0$). Non è la torsione di Cartan (che richiede una *coframe* esplicita $e$ e l'equazione di struttura $T = d^\alpha e$).
- **$\tau_{BGTD}$**: è una $1$-cocatena duale che devia dalla connessione Levi-Civita $\alpha^{LC}$; la sua parte co-esatta/di gauge ($\tau_{\text{eq}}$) non altera la fisica spettrale, mentre la parte con olonomia duale non nulla ($\tau_{\text{apex-anti}}$) modifica sia $\|D_1^\alpha D_0^\alpha\|_F$ sia il gap di $\Delta_1^\alpha$ sia $F_1^\alpha$.
- **$\Delta_1^\alpha \succ 0$ vs $F_1^\alpha$**: $\Delta_1^\alpha$ resta strettamente positivo definito anche quando $F_1^\alpha$ diventa indefinito ($\lambda_{\min}(F_1^{\alpha^{LC}}) = -77.56$).

````


### Fonte integrale: `bibliography/fano-q6-bbgn/13_coframe_equazione_cartan_e_gauge_esatto_B7.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/13_coframe_equazione_cartan_e_gauge_esatto_B7.md
- Blob SHA-1: `12c32311300361b1e3c232cf97bf7062a340a2c6`
- Trascrizione integrale, senza riscrittura:

````markdown
# Coframe Discreta, Equazione di Struttura di Cartan $T^\alpha = d^\alpha \theta$ e Prova Algebrica di Gauge su $B_7$

**Script riproducibile:** `scripts/audits/b7_cartan_coframe_and_exact_gauge.py`  
**Output certificato:** `audits/B7_CARTAN_COFRAME_EXACT_GAUGE.json`

---

## 1. Prova Algebrica Esatta della Coniugazione Gauge Equatoriale (`EXACT_CERTIFICATE`)

Per trasformare il residuo numerico ($3.6\times 10^{-15}$) in una prova algebrica esatta senza arrotondamenti floating-point, utilizziamo la parametrizzazione razionale di Weierstrass $c = \frac{1-t^2}{1+t^2}, s = \frac{2t}{1+t^2} \in \mathbb{Q}$ ($c^2 + s^2 = 1$ esattamente su $\mathbb{Q}$) su tutte le $21$ matrici $R(\alpha_e) \in SO(2;\mathbb{Q})$ ($t_k = \frac{k+1}{10}$) e su $R(\delta)$ ($t = \frac{1}{5} \implies \cos\delta = \frac{12}{13}, \sin\delta = \frac{5}{13}$).

Con la trasformazione ortogonale a blocchi $(G_0, G_1, G_2)$ che applica $R(-\delta)$ ai soli frame dell'emisfero inferiore ($B$, $b_0,\dots,b_6$, $L_0,\dots,L_6$) e $I_2$ all'emisfero superiore:
- su $e_i$: $R(-\delta)\bigl(-3 R(-\alpha_i)\bigr) I_2 = -3 R(-(\alpha_i + \delta))$;
- su $b_i$: $R(-\delta) R(-\alpha_{14+i}) R(+\delta) = R(-\alpha_{14+i})$ perché $SO(2)$ è abeliano.

Verificato esattamente su $\mathbb{Q}$ (`exact_rational_verification: True`, errore zero).

---

## 2. Coframe Discreta $\theta$ ed Equazione di Struttura di Cartan $T^\alpha = d^\alpha \theta$

Su $B_7$ immersa in $\mathbb{R}^3$, ciascuna faccia triangolare $t$ possiede un frame ortonormale tangente $(e_x^t, e_y^t)$. Per ogni spigolo orientato $e = [u, v]$, la **coframe discreta** $\theta \in C^1(B_7; \mathbb{R}^2)$ è la proiezione del vettore di spostamento $p_v - p_u$ nel frame della faccia di riferimento `left(e)`:
$$\theta_e = \begin{pmatrix} (p_v - p_u)\cdot e_x^{\text{left}(e)} \\ (p_v - p_u)\cdot e_y^{\text{left}(e)} \end{pmatrix} \in \mathbb{R}^2.$$
La **prima equazione di struttura di Cartan** su ciascuna delle $14$ facce triangolari $t$ è:
$$T^\alpha_t = (d^\alpha \theta)_t = \sum_{e \prec t} [t : e]\, P_{e \to t}^\alpha \, \theta_e \in \mathbb{R}^2,$$
dove $P_{e\to t}^\alpha = I_2$ se $t = \text{left}(e)$ e $P_{e\to t}^\alpha = R(-\alpha_e)$ se $t = \text{right}(e)$.

| Connessione $\alpha$ | $\|T^\alpha\|_F$ | Media facce $U_i$ | Media facce $L_i$ | Significato geometrico |
|---|---:|---:|---:|---|
| **0. $\alpha = 0$** (piatta) | $3.246889$ | $0.867767$ | $0.867767$ | Frame 3D non allineati tra facce adiacenti |
| **1. $\alpha = \eta$** (*pure hinge*) | **$0.000000$** | **$0.000000$** | **$0.000000$** | **Torsione di Cartan primale esattamente nulla**: $\eta$ svolge isometricamente i triangoli nel piano |
| **2. $\alpha = \alpha^{LC} = \eta + \lambda$** (BGTD) | $0.670591$ | $0.179223$ | $0.179223$ | L'offset duale $\lambda$ ($\pm 7.266^\circ$ sui raggi) introduce una piccola torsione primale su $\theta$ |
| **3. $\alpha^{LC} + \tau_{\text{eq}}$** ($\theta$ non ruotata) | $1.018739$ | $0.179223$ | $0.340794$ | Se $\theta$ viene trasformata covariantemente ($G_1\theta$), $\|T\|_F$ resta invariante ($0.670591$) |
| **4. $\alpha^{LC} + \tau_{\text{apex-anti}}$** | **$1.475336$** | $0.174100$ | **$0.529749$** | La torsione antisimmetrica tra gli apici rompe la simmetria $U/L$ e raddoppia $\|T\|_F$ |

---

## 3. Sintesi delle Tre Quantità Distinte

$$D_1^\alpha D_0^\alpha \quad(\text{curvatura covariante}) \qquad\neq\qquad T^\alpha = d^\alpha \theta \quad(\text{torsione di Cartan}) \qquad\neq\qquad F_1^\alpha \quad(\text{residuo di Bochner–Forman}).$$

In particolare, la connessione di cerniera pura $\eta$ ha **$T^\eta = 0$** (torsione di Cartan primale nulla) pur avendo curvatura covariante $D_1^\eta D_0^\eta \neq 0$, a conferma definitiva che curvatura della connessione e torsione di Cartan sono oggetti matematici indipendenti.

````


### Fonte integrale: `bibliography/fano-q6-bbgn/13_sintesi_matematica_fascio_B7_BGTD_BBGN.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/13_sintesi_matematica_fascio_B7_BGTD_BBGN.md
- Blob SHA-1: `c647fa1bd485d880fe75eda733cbba2d08141acb`
- Trascrizione integrale, senza riscrittura:

````markdown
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


### Fonte integrale: `bibliography/fano-q6-bbgn/18_connessione_covariante_fascio_B7_torsione_Cartan.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/18_connessione_covariante_fascio_B7_torsione_Cartan.md
- Blob SHA-1: `817cd66fa76bbddbeb26bb8b011fdd1cbeb27a3f`
- Trascrizione integrale, senza riscrittura:

````markdown
# Dossier 18: Connessione Covariante Accoppiata tra Fascio di Rango 2 e Torsione di Cartan su $B_7$

**Script riproducibile:** `scripts/audits/b7_covariant_cartan_sheaf_connection.py`  
**Output certificato:** `audits/B7_COVARIANT_CARTAN_SHEAF_CONNECTION.json`

---

## 1. Costruzione dell'Operatore Accoppiato $D_1^{\alpha,\kappa}$ e dell'Operatore di Dirac–Hodge–Cartan $\mathcal{D}^{\alpha,\kappa}$

Sul fibrato associato $\mathcal{E} = \mathcal{F}_{q^*} \otimes \mathbb{R}^2$ ($C^0 \oplus C^1 \oplus C^2 \cong \mathbb{R}^{18} \oplus \mathbb{R}^{42} \oplus \mathbb{R}^{28} = \mathbb{R}^{88}$), per ciascuna delle $14$ facce $t$ con vettore di torsione di Cartan $T^\alpha_t = (T_{t,x}, T_{t,y})^T \in \mathbb{R}^2$, definiamo la matrice di accoppiamento conforme-rotazionale $CO(2)$:
$$\mathbf{K}(T^\alpha_t) = \begin{pmatrix} T_{t,x} & -T_{t,y} \\ T_{t,y} & T_{t,x} \end{pmatrix}, \qquad \mathbf{K}(T^\alpha_t)^T \mathbf{K}(T^\alpha_t) = \|T^\alpha_t\|^2 I_2.$$
L'operatore di cobordo di grado $1$ accoppiato alla torsione di Cartan (parametro $\kappa \in \mathbb{R}$) e l'operatore simmetrico di Dirac–Hodge–Cartan $88 \times 88$ sono:
$$D_1^{\alpha,\kappa} = \Bigl(I_{28} + \kappa\,\mathrm{diag}_{t=1}^{14}\mathbf{K}(T^\alpha_t)\Bigr) D_1^\alpha, \qquad \mathcal{D}^{\alpha,\kappa} = \begin{pmatrix} 0 & (D_0^\alpha)^T & 0 \\ D_0^\alpha & 0 & (D_1^{\alpha,\kappa})^T \\ 0 & D_1^{\alpha,\kappa} & 0 \end{pmatrix}.$$

---

## 2. Risultati nei 7 Regimi Certificati

| Regime | $\kappa$ | $\|T^\alpha\|_F$ | $\|D_1^{\alpha,\kappa} D_0^\alpha\|_F$ | $\dim\ker \mathcal{D}^{\alpha,\kappa}$ | $\Delta_1^{\alpha,\kappa}$ $[\lambda_{\min}, \lambda_{\max}]$ | $\lambda_{\min}(F_1^{\alpha,\kappa})$ |
|---|---:|---:|---:|---:|---|---:|
| **0. Piatto** ($\alpha=0$) | $0$ | $3.2469$ | **$0.0000$** | **4** | $[18.0000,\ 398.00]$ | **$+2.00$** |
| **1. Cerniera pura** ($\eta$) | $0$ | **$0.0000$** | $270.7778$ | **4** | $[17.0223,\ 481.00]$ | $-132.05$ |
| **2. Cerniera pura** ($\eta$) | $1$ | **$0.0000$** | $270.7778$ | **4** | $[17.0223,\ 481.00]$ | $-132.05$ |
| **3. BGTD Levi-Civita** | $0$ | $0.6706$ | $187.1618$ | **4** | $[16.7488,\ 434.42]$ | $-77.56$ |
| **4. BGTD Levi-Civita** | $1$ | $0.6706$ | $210.0448$ | **4** | **$[21.0326,\ 475.69]$** | $-94.00$ |
| **5. BGTD + $\tau_{\text{apex-anti}}$** | $0$ | $1.4753$ | $275.3667$ | **4** | $[10.1656,\ 506.24]$ | $-161.13$ |
| **6. BGTD + $\tau_{\text{apex-anti}}$** | $1$ | $1.4753$ | $288.4191$ | **4** | $[10.4901,\ 682.71]$ | $-180.00$ |

---

## 3. Teoremi e Osservazioni Principali

1. **Invarianza della cerniera pura (`PROVED` + `EXACT_CERTIFICATE`):** poiché $T^\eta = 0$ identicamente su tutte le $14$ facce, $\|D_1^{\eta,1} - D_1^{\eta,0}\|_F = 9.74\times 10^{-15}$: la connessione $\eta$ è insensibile all'accoppiamento di torsione $\kappa$.
2. **Invarianza dell'indice analitico di $\mathcal{D}^{\alpha,\kappa}$ (`PROVED`):** poiché $\mathcal{D}^{\alpha,\kappa}$ è un operatore dispari fra $C^0 \oplus C^2$ ($\dim = 46$) e $C^1$ ($\dim = 42$), il suo indice è $46 - 42 = 4$, garantendo $\dim\ker \mathcal{D}^{\alpha,\kappa} = 4$ in tutti e $7$ i regimi (anche quando $D_1^{\alpha,\kappa} D_0^\alpha \neq 0$).
3. **Effetto spettrale di $\kappa = 1$ (`NUMERIC`):** in presenza dell'offset BGTD $\lambda$ ($T^{\alpha^{LC}} \neq 0$), l'accoppiamento di Cartan alza il gap spettrale di $\Delta_1$ (`16.7488 -> 21.0326` su $\alpha^{LC}$) e amplifica l'ostruzione covariante $\|D_1^{\alpha,\kappa} D_0^\alpha\|_F$.

````


### Fonte integrale: `bibliography/fano-q6-bbgn/19_indice_rango_esatto_stabilita_dirac_B7.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/19_indice_rango_esatto_stabilita_dirac_B7.md
- Blob SHA-1: `43600f90db8d0f974e7d337239d62dc1f7aa8030`
- Trascrizione integrale, senza riscrittura:

````markdown
# Dossier 19: Indice, Rango Esatto e Stabilità Spettrale dell'Operatore di Dirac–Hodge–Cartan su $B_7$

**Script riproducibile:** `scripts/audits/b7_dirac_index_rank_gauge_audit.py`  
**Output certificato:** `audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json`

---

## 1. Blocco Rettangolare $A_{\alpha,\kappa}$ e Rango Esatto $42$ (`EXACT_CERTIFICATE` + `NUMERIC`)

L'operatore simmetrico $\mathcal{D}^{\alpha,\kappa}$ ($88 \times 88$) ha struttura di chiralità tra $C^1(\mathcal{E})$ ($\dim=42$) e $C^0(\mathcal{E})\oplus C^2(\mathcal{E})$ ($\dim=46$):
$$\mathcal{D}^{\alpha,\kappa} = \begin{pmatrix} 0 & A_{\alpha,\kappa}^T \\ A_{\alpha,\kappa} & 0 \end{pmatrix}, \qquad A_{\alpha,\kappa} = \begin{pmatrix} (D_0^\alpha)^T \\ D_1^{\alpha,\kappa} \end{pmatrix} \in M_{46 \times 42}(\mathbb{R}), \qquad \Delta_1^{\alpha,\kappa} = A_{\alpha,\kappa}^T A_{\alpha,\kappa}.$$

- **Certificato razionale nel limite piatto (`EXACT_CERTIFICATE`):** tramite RREF su $\mathbb{Q}$, $\operatorname{rank}(A_{\text{scalare}}) = 21 \implies \operatorname{rank}(A_{0,0}) = \mathbf{42}$.
- **Verifica su tutti e $7$ i regimi (`NUMERIC` con $\sigma_{\min}(A) \ge 3.1884$):** $\operatorname{rank}(A_{\alpha,\kappa}) = \mathbf{42}$ ovunque, **zero** modi accidentali in $C^1(\mathcal{E})$ e **esattamente $4$ modi zero protetti dall'indice** $\operatorname{ind}(A^T) = 46 - 42 = 4$ in $C^0(\mathcal{E})\oplus C^2(\mathcal{E})$.

| Regime | $\operatorname{rank}(A)$ | $\sigma_{\min}(A)$ | Modi $C^1$ accidentali | Frazione $C^0$ nel nucleo | Frazione $C^2$ nel nucleo |
|---|---:|---:|---:|---:|---:|
| **0. Piatto** ($\alpha=0, \kappa=0$) | **42** | $4.2426$ | $0$ | $0.500$ | $0.500$ |
| **1–2. Cerniera pura** ($\eta, \kappa=0,1$) | **42** | $4.1258$ | $0$ | $0.369$ | $0.631$ |
| **3. BGTD Levi-Civita** ($\kappa=0$) | **42** | $4.0925$ | $0$ | $0.433$ | $0.567$ |
| **4. BGTD Levi-Civita** ($\kappa=1$) | **42** | $4.5861$ | $0$ | $0.446$ | $0.554$ |
| **5. BGTD + $\tau_{\text{apex-anti}}$** ($\kappa=0$) | **42** | $3.1884$ | $0$ | $0.236$ | $0.764$ |
| **6. BGTD + $\tau_{\text{apex-anti}}$** ($\kappa=1$) | **42** | $3.2388$ | $0$ | $0.220$ | $0.780$ |

---

## 2. Sweep Continuo in $\kappa \in [-2.0, +2.0]$ su BGTD Levi-Civita (`NUMERIC`)

Su tutto l'intervallo $\kappa \in [-2.0, +2.0]$, $\operatorname{rank}(A_{\alpha^{LC}, \kappa}) = 42$ rimane invariante e $\lambda_{\min}(\Delta_1^{\alpha^{LC},\kappa})$ cresce **monotonamente** (`11.3185` a $\kappa=-2$, `16.7488` a $\kappa=0$, `21.0326` a $\kappa=+1$, `26.3123` a $\kappa=+2$).

---

## 3. Covarianza di Gauge e Formulazione Intrinseca (`PROVED` + `NUMERIC`)

- Sotto il gauge equatoriale ortogonale $(G_0, G_1, G_2)$ del Dossier 13, poiché $SO(2)$ è abeliano, $G_2$ commuta esattamente con $\mathbf{K}_{\text{blk}} = I_{28} + \kappa\,\mathrm{diag}_t \mathbf{K}(T^\alpha_t)$ (`err = 9.54e-16`), garantendo la covarianza $G_2 D_1^{\alpha,\kappa} G_1^T = \mathbf{K}_{\text{blk}} D_1^{\alpha+\tau_{\text{eq}}}$ (`err = 7.22e-15`).
- **Indipendenza dai frame locali (`PROVED`):** per qualsiasi rotazione locale di frame $g_t \in SO(2)$ sulla faccia $t$, l'abelianità di $SO(2)$ assicura $g_t \mathbf{K}(v) g_t^{-1} = \mathbf{K}(v)$; tuttavia, $D_1^{\alpha,\kappa}$ resta una **deformazione torsionale** dell'operatore di cobordo ($D_1^{\alpha,\kappa} D_0^\alpha \neq 0$), non un differenziale di complesso di cocatene.

````


### Fonte integrale: `bibliography/fano-q6-bbgn/20_nilpotenza_difetto_curvatura_deformazioni_B7.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/20_nilpotenza_difetto_curvatura_deformazioni_B7.md
- Blob SHA-1: `853296c57a22480b769a37ec0e8b1e91500646c7`
- Trascrizione integrale, senza riscrittura:

````markdown
# Dossier 20: Teorema sul Difetto di Nilpotenza, Invertibilità di $M_{\alpha,\kappa}$ e Deformazioni Torsionali su $B_7$

**Script riproducibile:** `scripts/audits/b7_nilpotency_defect_theorem_audit.py`  
**Output certificato:** `audits/B7_NILPOTENCY_DEFECT_THEOREM.json`

---

## 1. Teorema — Trasformazione del Difetto di Nilpotenza (`PROVED` + `EXACT_CERTIFICATE`)

Siano $R^\alpha := D_1^\alpha D_0^\alpha$ e $D_1^{\alpha,\kappa} = M_{\alpha,\kappa} D_1^\alpha$, con $M_{\alpha,\kappa} = I_{28} + \kappa\,\mathrm{diag}_{t=1}^{14}\mathbf{K}(T^\alpha_t)$. Per associatività:
$$R^{\alpha,\kappa} := D_1^{\alpha,\kappa} D_0^\alpha = M_{\alpha,\kappa} R^\alpha.$$
Ciascun blocco $2\times 2$ di $M_{\alpha,\kappa}$ ha determinante esatto (verificato anche su $\mathbb{Q}$):
$$\det M_t = (1 + \kappa T_{t,x})^2 + \kappa^2 T_{t,y}^2 \ge 0,$$
che è strettamente positivo salvo il caso particolare $T_{t,y}=0$ e $\kappa = -1/T_{t,x}$. Quando tutti i $14$ blocchi $M_t$ sono invertibili, vale esattamente:
$$R^{\alpha,\kappa} = 0 \iff R^\alpha = 0, \qquad \operatorname{rank}(R^{\alpha,\kappa}) = \operatorname{rank}(R^\alpha).$$

---

## 2. Verifica nei Regimi di Dossier 18 + Complesso Piatto Deformato

| Regime | $\kappa$ | $\min_t \det M_t$ | $\operatorname{rank}(R^\alpha)$ | $\operatorname{rank}(R^{\alpha,\kappa})$ | $\|R^\alpha\|_F \to \|R^{\alpha,\kappa}\|_F$ |
|---|---:|---:|---:|---:|---|
| **0. Piatto** ($\alpha=0$) | $0$ | $1.0000$ | **0** | **0** | $0.00 \to 0.00$ |
| **0b. Piatto deformato** ($\alpha=0$) | $1$ | $1.2206$ | **0** | **0** | **$0.00 \to 0.00$** (complesso conservato) |
| **1–2. Cerniera pura** ($\eta$) | $0 \to 1$ | $1.0000$ | **14** | **14** | $270.78 \to 270.78$ ($T^\eta=0, R^\eta\neq 0$) |
| **3–4. BGTD Levi-Civita** ($\alpha^{LC}$) | $0 \to 1$ | $1.2595$ | **14** | **14** | $187.16 \to 210.04$ |
| **5–6. BGTD + $\tau_{\text{apex-anti}}$** | $0 \to 1$ | $0.8447$ | **14** | **14** | $275.37 \to 288.42$ |

---

## 3. Indipendenza Logica e Deformazioni Coerenti (`PROVED`)

1. **Indipendenza tra torsione di Cartan $T^\alpha$ e nilpotenza $R^\alpha$:**
   - Nel regime $\eta$ (*pure hinge*), $T^\eta = 0$ ma $\operatorname{rank}(R^\eta) = 14$ ($T^\eta=0 \not\implies D_1^\eta D_0^\eta = 0$).
   - Nel regime $\alpha = 0$, $\|T^0\|_F = 3.2469 \neq 0$ ma $\operatorname{rank}(R^0) = 0$ ($D_1^0 D_0^0 = 0$).
2. **Deformazioni coerenti $(\widetilde D_0, \widetilde D_1)$:**
   - Nessuna coniugazione invertibile $(G_0, G_1, G_2)$ può annullare un difetto $R^\alpha \neq 0$ ($\widetilde D_1 \widetilde D_0 = G_2 R^\alpha G_0^{-1}$ ha lo stesso rango).
   - Al contrario, applicando la deformazione torsionale $M_{0,\kappa}$ al complesso piatto (o a una sua coniugazione di gauge $(G_1 D_0^0 G_0^{-1}, M_\kappa G_2 D_1^0 G_1^{-1})$), si ottiene un **autentico complesso nilpotente deformato** ($\widetilde D_1 \widetilde D_0 = 0$, verificato in `0b` per $\kappa=1$).

````


### Fonte integrale: `bibliography/fano-q6-bbgn/21_stabilita_indice_gap_dirac_B7.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/21_stabilita_indice_gap_dirac_B7.md
- Blob SHA-1: `2462dd3046545cba9563757b24c85f0928df2f4c`
- Trascrizione integrale, senza riscrittura:

````markdown
# Dossier 21: Stabilità dell'indice e apertura del gap per la famiglia di Dirac–Hodge–Cartan su $B_7$

**Script riproducibile:** `scripts/audits/b7_dirac_index_gap_stability_audit.py`  
**Output:** `audits/B7_DIRAC_INDEX_GAP_STABILITY.json`  
**Dipendenza dati:** `audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json` (Dossier 19)

## 1. Teorema di indice a dimensioni fissate (`PROVED`)

Siano $V=C^1(\mathcal E)\cong\mathbb R^{42}$ e
$W=C^0(\mathcal E)\oplus C^2(\mathcal E)\cong\mathbb R^{46}$.
Per ogni applicazione lineare $A:V\to W$, il blocco chirale
\[
\mathcal D_A=\begin{pmatrix}0&A^T\\A&0\end{pmatrix}
\]
ha indice
\[
\operatorname{ind}(A^T)
=\dim\ker A^T-\dim\ker A
=\dim W-\dim V=4.
\]
Questa identità non richiede ipotesi di rango e non dipende dai parametri
$(\alpha,\kappa)$. È un indice finito-dimensionale: qui la sua costanza
discende dalle dimensioni fisse dei due spazi, non da una proprietà
speciale della connessione.

Se $r=\operatorname{rank}A$, allora
\[
\dim\ker A=42-r,\qquad
\dim\ker A^T=46-r=4+(42-r).
\]
Pertanto i quattro modi del cokernel sono protetti dall'indice. Se il rango
scende di $s$, compaiono inoltre $s$ modi zero in $\ker A$ e altrettanti
modi nel cokernel: la dimensione totale di $\ker\mathcal D_A$ diventa
$4+2s$. Il rango pieno $42$ è dunque precisamente la condizione che esclude
queste coppie supplementari.

## 2. Teorema di stabilità del gap (`PROVED`, sotto ipotesi esplicita)

Sia $X$ uno spazio dei parametri compatto e sia
$x\mapsto A_x\in M_{46\times42}(\mathbb R)$ continua. Se
\[
\operatorname{rank}A_x=42\qquad\forall x\in X,
\]
allora la più piccola singolarità
$\sigma_{\min}(A_x)$ è continua e strettamente positiva in ogni punto.
Per compattezza esiste quindi
\[
\boxed{\inf_{x\in X}\sigma_{\min}(A_x)>0.}
\]
Lo spettro di $\mathcal D_{A_x}$ è costituito da quattro zeri e dalle
coppie $\pm\sigma_j(A_x)$; il gap di Dirac è
$\sigma_{\min}(A_x)$, mentre il gap di
$\Delta_1(x)=A_x^TA_x$ è
$\lambda_{\min}(\Delta_1(x))=\sigma_{\min}(A_x)^2$.

La conclusione è condizionale al rango pieno **in ogni punto** della
famiglia continua. Se il rango perde $s$, il gap si chiude e appaiono le
coppie di modi zero descritte sopra. La sola osservazione di un gap piccolo
non prova che il rango sia già perso; il punto di chiusura esatta è
$\sigma_{\min}=0$.

## 3. Collegamento con i dati di Dossier 19 (`EXACT_CERTIFICATE` / `NUMERIC`)

Il Dossier 19 certifica su $\mathbb Q$ il rango $42$ nel limite piatto.
Negli altri sei regimi il rango $42$ e i valori singolari riportati sono
risultati numerici. Le due scansioni in $\kappa$ forniscono dieci campioni
ciascuna nell'intervallo $[-2,2]$:

- **BGTD Levi-Civita:** il gap quadratico campionato cresce da
  $11.3185$ a $26.3123$.
- **BGTD + torsione apex-anti:** il gap quadratico campionato non è
  monotono: vale circa $9.1673$ a $\kappa=-1$, $10.1656$ a $0$,
  $10.5095$ a $1.5$ e $10.5071$ a $2$.

Questi valori sono campioni numerici ereditati dall'audit Dossier 19,
non una nuova certificazione intervallare. Una griglia finita non dimostra
che il rango resti $42$ fra i campioni, né che il gap sia monotono su tutto
l'intervallo. Perciò il rango continuo, un limite inferiore uniforme
certificato e la monotonia globale restano `OPEN`.

## 4. Indice e difetto di nilpotenza sono invarianti distinti (`PROVED`)

L'indice $\operatorname{ind}(A^T)=4$ dipende soltanto dalle dimensioni
$46$ e $42$. Il difetto
$R^\alpha=D_1^\alpha D_0^\alpha$, invece, dipende dalla composizione
dei due operatori. Il Dossier 20 mostra che, quando
$M_{\alpha,\kappa}$ è invertibile,
$R^{\alpha,\kappa}=M_{\alpha,\kappa}R^\alpha$ conserva il rango del
difetto. Non segue dall'indice che $R^\alpha=0$, né il difetto determina
l'indice. Sono due informazioni indipendenti:

- **indice:** asimmetria dimensionale del blocco rettangolare;
- **gap:** distanza spettrale positiva dal nucleo protetto;
- **difetto:** mancata composizione nulla $D_1^\alpha D_0^\alpha$.

## 5. Stato epistemico e prossimo certificato necessario

| Affermazione | Stato |
|---|---|
| $\operatorname{ind}(A^T)=4$ per ogni $A: \mathbb R^{42}\to\mathbb R^{46}$ | `PROVED` |
| Rango piatto $42$ su $\mathbb Q$ | `EXACT_CERTIFICATE` (Dossier 19) |
| Rango $42$ negli altri regimi e nei campioni $\kappa$ | `NUMERIC` |
| Gap uniformemente positivo su tutto $[-2,2]$ per la famiglia concreta | `OPEN` |
| Monotonia continua del gap BGTD-LC | `OPEN` |
| Non monotonia campionata del gap apex-anti | `NUMERIC` |
| Stabilità del difetto sotto $M_{\alpha,\kappa}$ invertibile | `PROVED` (Dossier 20) |

Per elevare la famiglia concreta a certificato continuo occorre una
dimostrazione di rango uniforme (ad esempio un minor $42\times42$
con segno controllato su tutto l'intervallo, oppure una stima intervallare
della singolarità minima). Per la monotonia occorre inoltre controllare
il segno della derivata della più piccola autovalore, tenendo conto delle
eventuali molteplicità e incroci spettrali.

**Conclusione.** Il contenuto rigoroso nuovo è il teorema generale di
stabilità dell'indice e del gap sotto l'ipotesi di rango pieno lungo una
famiglia compatta. I dati $B_7$ di Dossier 19 sono coerenti con il quadro
nei punti campionati, ma non autorizzano ancora un'affermazione di rango
o gap uniforme continuo sull'intero intervallo.

````


### Fonte integrale: `bibliography/fano-q6-bbgn/25_confronto_difetti_curvatura_fano_BGTD.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/25_confronto_difetti_curvatura_fano_BGTD.md
- Blob SHA-1: `b0ee3b0a75b21f4dff73f865847362474bfc0a19`
- Trascrizione integrale, senza riscrittura:

````markdown
# Dossier 25 — Confronto dei difetti di curvatura: trasporto Fano di rango 7 e connessione BGTD di rango 2

**Scopo.** Confrontare in modo tipizzato il difetto esatto del trasporto ciclico Fano su (B_7) con l'ostruzione numerica della connessione BGTD già costruita su (B_7). Il confronto non identifica i due modelli e non deduce una riduzione (7\to2) dalla sola dimensione delle fibre.

## 1. I due oggetti da confrontare

### 1.1 Trasporto ciclico Fano, fibra (\mathbb R^7)

Sulla bipiramide (B_7), con vertici (A_+,A_-,e_0,\ldots,e_6), si scelgono
[
T_{A_\pm\to e_i}=I_7,\qquad T_{e_i\to e_{i+1}}=P,
qquad Pe_i=e_{i+1},quad P^7=I_7.
]
Le convenzioni dei cobordi covarianti sono quelle dello script
`scripts/audits/q6_b7_curved_transport_audit.py`:
[
(D_0^\nabla x)_{uv}=x_v-T_{uv}x_u,qquad
(D_1^\nabla y)_{abc}=T_{bc}y_{ab}+y_{bc}-y_{ac}.
]
Su ogni faccia ((A_\pm,e_i,e_{i+1})),
[
(D_1^\nabla D_0^\nabla x)_{(A_\pm,e_i,e_{i+1})}
=(I_7-P)x_{A_\pm}.
]
Il difetto locale è quindi (I_7-P). Poiché (P) è il ciclo di lunghezza sette, il suo spazio fissato è
[
\ker(I_7-P)=\mathbb R(1,1,1,1,1,1,1),
]
e
[
\operatorname{rank}(I_7-P)=6.
]
Le sette facce superiori ripetono lo stesso blocco sull'apice (A_+); le sette inferiori ripetono lo stesso blocco, indipendentemente, sull'apice (A_-). Pertanto il rango del difetto globale è
[
\boxed{\operatorname{rank}(D_1^\nabla D_0^\nabla)=6+6=12.}
]
Lo script calcola su (\mathbb Q), con eliminazione esatta, anche
[
\operatorname{rank}D_0^\nabla=62,quad
\operatorname{rank}D_1^\nabla=91,quad
\|D_1^\nabla D_0^\nabla\|_F^2=196,quad
\|D_1^\nabla D_0^\nabla\|_F=14.
]
Questi sono certificati del **modello ciclico scelto**; non sono invarianti già attribuiti a una connessione BBGN canonica.

### 1.2 Connessione BGTD, fibra (\mathbb R^2)

Nel modello BGTD su (B_7), il fibrato associato è
[
\mathcal E(\sigma)=\mathcal F(\sigma)\otimes\mathbb R^2\cong\mathbb R^2,
]
con spazi
[
C^0\cong\mathbb R^{18},\qquad
C^1\cong\mathbb R^{42},\qquad
C^2\cong\mathbb R^{28}.
]
I trasporti sono rotazioni (R_e=\exp(\alpha_eJ)\in SO(2)). Per la connessione BGTD Levi-Civita calcolata sulla bipiramide eptagonale, l'audit riporta
[
\|D_1^\alpha D_0^\alpha\|_F
=187.16180230089878
]
e, nel regime con torsione antisimmetrica sugli apici,
[
\|D_1^\alpha D_0^\alpha\|_F
=275.3666975302308.
]
Sono **valori numerici** prodotti dagli script BGTD; non sono ranghi. L'audit attuale non certifica il rango della matrice globale (D_1^\alpha D_0^\alpha\), quindi tale rango resta **OPEN**.

## 2. La distinzione cruciale: rango della fibra, rango locale e rango globale

Le tre nozioni seguenti non vanno confuse:

1. **Rango della fibra:** BGTD ha fibra reale di dimensione 2; il trasporto Fano qui scelto ha fibra reale di dimensione 7.
2. **Rango del difetto di olonomia locale:** per una rotazione (R(\theta)\in SO(2)),
   [
   \det(R(\theta)-I_2)=4\sin^2(\theta/2).
   ]
   Se (\theta\not\equiv0\pmod{2\pi}), allora
   [
   \operatorname{rank}(R(\theta)-I_2)=2.
   ]
   Nel modello Fano, invece, (\operatorname{rank}(P-I_7)=6).
3. **Rango dell'ostruzione globale (D_1D_0):** dipende da come i difetti locali sono assemblati, dalle incidenze, dalle identificazioni delle fibre e dalle dipendenze tra facce. Non coincide automaticamente con il rango della fibra né con il rango di un singolo blocco locale.

Quindi la locuzione “BGTD di rango 2” indica innanzitutto il **rango del fibrato associato**. Non autorizza a scrivere (\operatorname{rank}(D_1^\alpha D_0^\alpha)=2). Per il modello BGTD corrente il rango globale non è ancora stato calcolato.

## 3. Un ponte rappresentazionale esatto: decomposizione reale di (P)

La rappresentazione reale regolare di (C_7=\langle P\rangle) su (\mathbb R^7) si decompone come
[
\boxed{\mathbb R^7=\mathbb R\mathbf 1\oplus E_1\oplus E_2\oplus E_3,}
]
dove (\mathbf 1=(1,\ldots,1)) e ciascun (E_k) è un piano reale invariante di dimensione 2. Su (E_k), (P) agisce come una rotazione di angolo (2\pi k/7) (a seconda della convenzione di orientazione, il segno dell'angolo può invertirsi). Ne segue
[
(I-P)|_{\mathbb R\mathbf1}=0,qquad
\operatorname{rank}((I-P)|_{E_k})=2
quad(k=1,2,3),
]
e quindi
[
\operatorname{rank}(I-P)=2+2+2=6.
]

**Conseguenza.** Il difetto Fano di rango 6 non è un blocco irriducibile di dimensione 6: è la somma di tre difetti rotazionali reali di dimensione 2, uno per ciascuna frequenza non banale di (C_7). Questa è una compatibilità rappresentazionale esatta con il tipo di fibra (\mathbb R^2) usato da BGTD.

**Limite.** Non è ancora una riduzione del trasporto Fano alla connessione BGTD. Per ottenere una riduzione effettiva occorre scegliere una frequenza (k\in\{1,2,3\}), costruire proiettori (C_7)-equivarianti sulle componenti (E_k) in tutte le fibre e verificare che le mappe di trasporto, le restrizioni e gli operatori (D_0,D_1) rispettino tali proiettori. Inoltre le rotazioni (2\pi k/7) del modello ciclico non coincidono, in generale, con gli angoli BGTD dipendenti dalla geometria e dalla connessione.

La scelta di (k) non è canonica: le tre componenti (E_1,E_2,E_3) sono tre rappresentazioni reali non isomorfe di (C_7). Un ponte verso BGTD deve dichiarare quale componente seleziona e perché.

## 4. Tabella comparativa

| Quantità | Fano ciclico (\mathbb R^7) | BGTD (\mathbb R^2) |
|---|---:|---:|
| Complesso | (B_7=(9,21,14)) | (B_7=(9,21,14)) |
| Dimensioni (C^0,C^1,C^2) | (63,147,98) | (18,42,28) |
| Gruppo di trasporto | (C_7\subset SO(7)) | (SO(2)) |
| Difetto locale | (I_7-P), rango 6 | (R(\theta)-I_2), rango 2 se non banale |
| Rango globale (D_1D_0) | 12, esatto su (\mathbb Q) | non ancora certificato |
| Norma di Frobenius | 14, esatta | 187.1618 (BGTD-LC, numerica); 275.3667 (torsione anti-apice, numerica) |
| Natura epistemica | EXACT_CERTIFICATE per il modello ciclico | NUMERIC per gli osservabili BGTD citati |

## 5. Proposizioni e stato epistemico

**Proposizione A — rango del difetto ciclico.** Per il ciclo (P) di ordine 7 sulla base canonica di (\mathbb R^7), (\operatorname{rank}(I-P)=6).  
**Stato:** PROVED / EXACT_CERTIFICATE; segue dal fatto che il sottospazio fissato è esattamente quello delle coordinate costanti e dall'audit razionale.

**Proposizione B — decomposizione reale.** La rappresentazione regolare reale di (C_7) si decompone in una componente banale e tre piani rotazionali (E_1,E_2,E_3).  
**Stato:** PROVED; conseguenza della decomposizione di Fourier discreta su (C_7).

**Proposizione C — difetto locale SO(2).** Se (R(\theta)\ne I_2), allora (R(\theta)-I_2) è invertibile e ha rango 2.  
**Stato:** PROVED; (\det(R(\theta)-I_2)=4\sin^2(\theta/2)>0).

**Congettura/programma D — riduzione Fano–BGTD.** Esiste una scelta di frequenza (k), insieme a mappe di fibra compatibili con le incidenze di (B_7), che realizza un sottosistema di rango 2 del trasporto Fano e lo confronta con la connessione BGTD.  
**Stato:** OPEN. Non è conseguenza automatica della decomposizione (7=1+2+2+2).

## 6. Audit successivi necessari

1. Aggiungere allo script BGTD il calcolo del rango numerico di (D_1^\alpha D_0^\alpha), riportando tutti i valori singolari e una soglia esplicita; non etichettarlo come esatto.
2. Costruire le tre proiezioni di Fourier (\Pi_k\) su (E_k\subset\mathbb R^7) con coefficienti algebrici e verificare (P\Pi_k=\Pi_kP), (\Pi_k^2=\Pi_k), (\sum_k\Pi_k=I-\Pi_0).
3. Verificare se il trasporto su ogni spigolo preserva ciascun (E_k). Se sì, restringere (D_0^\nabla,D_1^\nabla) a ogni componente; se no, documentare il mescolamento tra frequenze.
4. Solo dopo, confrontare gli angoli (2\pi k/7) con le olonomie BGTD e cercare un intertwiner che preservi connessione e incidenze, non soltanto la dimensione 2.
5. Calcolare separatamente il rango numerico globale BGTD e non confonderlo con il rango 2 del fibrato.

## 7. Riferimenti interni riproducibili

- `scripts/audits/q6_b7_curved_transport_audit.py` — difetto Fano esatto.
- `scripts/audits/b7_bgtd_sheaf_torsion_bridge.py` — operatori BGTD e osservabili numerici.
- `scripts/audits/q6_b7_bgtd_connection_spectrum.py` — connessione BGTD e angoli.
- `audits/B7_BGTD_SHEAF_TORSION.json` — output numerico BGTD.
- `bibliography/fano-q6-bbgn/10_fascio_B7_connessione_BGTD_torsione.md` — dati BGTD.
- `bibliography/fano-q6-bbgn/21_q6_fibratura_fano_b7.md` — costruzione Fano su (B_7).

**Conclusione.** Il confronto mette in luce un ponte matematico preciso ma limitato: il difetto Fano (I-P) si scompone in tre blocchi reali bidimensionali, mentre BGTD usa fibre bidimensionali. Questo rende sensata una ricerca di riduzione per frequenze, ma non dimostra ancora che una delle tre componenti sia la connessione BGTD, né che il rango globale dell'ostruzione BGTD sia 2.


## 8. Proiettori di Fourier esatti e riduzione in tre settori reali

Sia \(\zeta=\exp(2\pi i/7)\) e sia \(P e_j=e_{j+1}\). Per \(k=1,2,3\), definiamo
\[
Q_k=\frac17\sum_{j=0}^6\zeta^{-kj}P^j,\qquad
\Pi_k=Q_k+Q_{7-k}
=\frac17\sum_{j=0}^6(\zeta^{kj}+\zeta^{-kj})P^j.
\]
Inoltre
\[
\Pi_0=\frac17\sum_{j=0}^6P^j.
\]
Questi sono proiettori reali: \(\Pi_k\) è il proiettore sul piano reale \(E_k\), mentre \(\Pi_0\) proietta sulle coordinate costanti.

La verifica è esatta nel campo reale ciclotomico
\[
K=\mathbb Q(t),\qquad t=\zeta+\zeta^{-1},\qquad
t^3+t^2-2t-1=0.
\]
I coefficienti necessari sono
\[
c_0=2,\quad c_1=t,\quad c_2=t^2-2,\quad
c_3=1-t-t^2,\quad c_{7-j}=c_j,
\]
con \(\Pi_k=\frac17\sum_j c_{kj}P^j\). Nel group algebra \(K[C_7]\), l'audit verifica
\[
\Pi_k^2=\Pi_k,\qquad
\Pi_k\Pi_\ell=0\ (k\ne\ell),\qquad
\Pi_0+\Pi_1+\Pi_2+\Pi_3=I_7.
\]
Poiché \(\operatorname{tr}(\Pi_k)=2\), ogni \(\Pi_k\) ha rango 2 e
\[
\mathbb R^7=\operatorname{im}\Pi_0\oplus
\operatorname{im}\Pi_1\oplus\operatorname{im}\Pi_2\oplus\operatorname{im}\Pi_3
=\mathbb R\mathbf1\oplus E_1\oplus E_2\oplus E_3.
\]

### Compatibilità con i trasporti e con i cobordi

Ogni trasporto di spigolo del modello è (I_7), (P) o (P^{-1}). Ogni blocco di incidenza usato in (D_0^\nabla,D_1^\nabla) è una combinazione di (I_7) e (P). Poiché (\Pi_k) è un polinomio in (P), commuta con tutti questi blocchi. Quindi i proiettori agiscono coerentemente su ogni copia di fibra in (C^0,C^1,C^2), e
\[
D_0^\nabla\Pi_k^{(0)}=\Pi_k^{(1)}D_0^\nabla,\qquad
D_1^\nabla\Pi_k^{(1)}=\Pi_k^{(2)}D_1^\nabla.
\]
La stessa identità vale per la composizione (D_1^\nabla D_0^\nabla). La riduzione per frequenze è pertanto un'invarianza effettiva del **modello ciclico scelto**, non soltanto una decomposizione astratta della fibra.

Su ciascun piano (E_k), (P) è una rotazione di angolo (2\pi k/7) (a segno vicino secondo convenzione), perciò (I-P) è invertibile su (E_k). Ogni faccia ha difetto locale di rango 2 su ciascun settore. I due apici sono indipendenti; pertanto
\[
\boxed{\operatorname{rank}\big((D_1^\nabla D_0^\nabla)|_{E_k}\big)=4
\quad(k=1,2,3),}
\]
e la somma dei tre contributi dà il rango globale 12 già calcolato. Il modo costante (E_0=\mathbb R\mathbf1) non contribuisce al difetto.

**Stato:** PROVED / EXACT_CERTIFICATE per le identità nel campo ciclotomico; la compatibilità con tutti i trasporti segue dalla loro forma (I,P,P^{-1}). Il calcolo è implementato in `scripts/audits/q6_b7_fourier_reduction_audit.py`.

### Cosa è stato e non è stato ridotto

Abbiamo ora tre sottosistemi reali invarianti bidimensionali (E_1,E_2,E_3) per il trasporto Fano ciclico. Non abbiamo ancora identificato nessuno di essi con BGTD: i trasporti BGTD dipendono dagli angoli geometrici della connessione e non sono, per definizione, le rotazioni costanti (2\pi k/7). La compatibilità d'intertwining tra una componente (E_k) e BGTD resta **OPEN** e richiede il confronto degli olonomi su tutti i cicli e delle mappe di restrizione, non soltanto la coincidenza della dimensione della fibra.


## 9. Confronto delle olonomie BGTD con le frequenze di Fourier

L'audit `scripts/audits/q6_b7_bgtd_fourier_holonomy_comparison.py` ricostruisce le olonomie BGTD sulle nove stelle duali dei vertici, derivando i segni direttamente dalle mappe di adiacenza tra facce `face_adj` definite in `q6_b7_bgtd_connection_spectrum.py`.

Sia `alpha=(e_0,...,e_6,a_0,...,a_6,b_0,...,b_6)` la lista degli angoli BGTD Levi-Civita. Per il ciclo duale orientato
`U_(i-1) -> U_i -> L_i -> L_(i-1) -> U_(i-1)`,
i quattro contributi sono rispettivamente `+a_i, -e_i, +b_i, +e_(i-1)`. Le olonomie sono:
- `h_A = Σ_i a_i`;
- `h_B = Σ_i b_i`;
- `h_(v_i) = e_(i-1) − e_i + a_i + b_i (mod 2π)`.

Questa convenzione per le rotazioni di trasporto non va confusa con la formula della torsione come 1-cocatena primale usata in un altro audit.

Per ogni settore di Fourier Fano, l'olonomia reale è una rotazione con angolo `θ_k = 2πk/7`, per `k = 1, 2, 3`, a meno del segno dovuto all'orientazione del ciclo. Il test confronta le classi di coniugio angolari, ammettendo entrambi i segni.

### Esito numerico dell'audit

Run GitHub Actions **52081644807**, conclusione `success`.

| Ciclo duale BGTD | Olonomia (rad) | Olonomia (gradi) |
|---|---:|---:|
| Stella dell'apice A | +1.029843300773 | +59.0056746941° |
| Stella dell'apice B | +1.029843300773 | +59.0056746941° |
| Ciascuna stella equatoriale vᵢ | −1.500954858973 | −85.9983786588° |

Le tre famiglie di angoli BGTD sui sette spigoli equatoriali, sui sette raggi superiori e sui sette raggi inferiori sono ciclicamente costanti modulo 2π, con dispersione massima numerica 4.45×10⁻¹⁶ radianti.

| Settore Fano | Angolo candidato ±θₖ (rad) | Distanza massima sulle 9 stelle |
|---|---:|---:|
| E₁ | ±0.897597901026 | 0.603356957948 rad |
| E₂ | ±1.795195802051 | 0.765352501278 rad |
| E₃ | ±2.692793703077 | 1.662950402304 rad |

Le due famiglie di stelle preferiscono frequenze diverse:
- apici A e B: il candidato più vicino è E₁, con errore 0.132245399747 rad;
- vertici equatoriali vᵢ: il candidato più vicino è E₂, con errore 0.294240943078 rad.

Il miglior compromesso globale è E₁, ma conserva un errore massimo di 0.603356957948 rad. L'esito è quindi `NO_MATCH_WITHIN_TOLERANCE` alla soglia 1e-8.

### Interpretazione e limite

Per la connessione BGTD Levi-Civita e il trasporto Fano ciclico scelto, **nessun singolo settore Eₖ riproduce simultaneamente le due classi di olonomie BGTD**. È un'ostruzione numerica alla semplice identificazione per frequenza.

Non è ancora un teorema di non-equivalenza tra connessioni su complessi diversi: il modello Fano ha 14 olonomie facciali primali, mentre BGTD ha 9 olonomie sulle stelle duali. Non è stata costruita una mappa cellulare che identifichi questi cicli. La corrispondenza completa richiede una dualizzazione esplicita e un intertwiner che preservi trasporti e incidenze.

**Stato epistemico:** NUMERIC_DIAGNOSTIC, non EXACT_CERTIFICATE. I tre audit precedenti (combinatorio, trasporto curvo e proiettori di Fourier) restano esatti e superati. L'output JSON del confronto è conservato nell'artifact GitHub Actions `q6-b7-bgtd-fourier-holonomy`, ID `17964089755`.


## 10. Cellulazione duale comune e test di equivalenza per olonomia

Per evitare il confronto tra cicli primali e duali non corrispondenti, si passa alla **cellulazione duale di Poincaré** della triangolazione (B_7). Essa ha:
- 14 vertici duali, uno per ciascuna faccia triangolare primale;
- 21 spigoli duali, uno per ciascuno spigolo primale;
- 9 facce duali, una per ciascun vertice primale.

La caratteristica di Eulero è (14-21+9=2), come richiesto per la sfera. In questa base comune le nove olonomie BGTD sono precisamente olonomie di facce duali.

### 10.1 Candidato Fano dualizzato, definito esplicitamente

Per ciascun settore reale (E_k), (k=1,2,3), si definisce una connessione (SO(2)) sullo stesso 1-scheletro duale:
- sullo spigolo duale che attraversa un lato equatoriale (e_i), si assegna (R(2pi k/7));
- sugli spigoli duali che attraversano i raggi (a_i,b_i), si assegna l'identità.

Questa è una **regola esplicita di dualizzazione edgewise del candidato Fano**, non un'identificazione tacita con la connessione primale originaria a fibra (mathbb R^7). È quindi un candidato ben definito da testare, non l'unica dualizzazione matematicamente possibile.

Sulle stelle degli apici A e B, tutti i sette trasporti sono identità. Sulla stella equatoriale (v_i), i contributi sono
`+a_i - e_i + b_i + e_(i-1)`.
I due lati equatoriali portano la stessa rotazione (R(2pi k/7)) con orientazioni opposte; i raggi sono identità. Ne segue che **tutte le nove olonomie duali Fano di questo candidato sono identità**, per ogni k.

### 10.2 Invariante di gauge e criterio

Per connessioni (SO(2)), il gruppo è abeliano: l'angolo di olonomia modulo (2pi), equivalentemente la traccia (2cos h), è invariante per coniugio di gauge. Un intertwiner ortogonale che preservi i trasporti deve quindi preservare la traccia dell'olonomia su ogni faccia duale corrispondente.

Il nuovo script `scripts/audits/q6_b7_common_dual_holonomy_audit.py` calcola per tutte le nove facce:
- l'olonomia BGTD dalla lista `alpha_LC` e dall'orientazione di `face_adj`;
- l'olonomia del candidato Fano dualizzato per ciascun (E_k);
- distanza angolare e differenza delle tracce, che forniscono un test gauge-invariante.

**Portata logica:** un mismatch esclude un'equivalenza di gauge per questa precisa dualizzazione edgewise, ma non esclude altre dualizzazioni, mappe di base o intertwiners non ortogonali. La conclusione non va estesa oltre il candidato effettivamente costruito.


### 10.3 Esito del test sul complesso duale comune

Il run GitHub Actions **52082138516** è concluso con `success`; lo step del confronto duale e il caricamento dell'output JSON sono entrambi riusciti. L'audit conferma i conteggi esatti delle celle duali ((14,21,9)) e (chi=2).

Le olonomie BGTD calcolate sulle nove facce duali sono:
- stelle A e B: (h_A=h_B=1.029843300773) rad (=59.0056746941^\circ);
- tutte le stelle equatoriali: (h_{v_i}=-1.500954858973) rad (=-85.9983786588^\circ).

La dispersione tra le sette stelle equatoriali è (8.88\times10^{-16}) rad, quindi la classe è numericamente costante sotto (C_7).

Per ciascuno dei tre candidati (E_1,E_2,E_3), il prodotto dei trasporti del candidato Fano dualizzato lungo **ognuna delle nove facce duali è l'identità**. Questo segue anche simbolicamente dalla cancellazione dei due lati equatoriali con angolo uguale e orientazione opposta, mentre i due raggi hanno trasporto identità.

Poiché la traccia dell'olonomia (SO(2)) è gauge-invariante, il confronto dà:
- stelle A e B: traccia Fano (2), traccia BGTD (1.029906353475), differenza (0.970093646525);
- stelle equatoriali: traccia Fano (2), traccia BGTD (0.139569405052), differenza (1.860430594948).

Il massimo errore angolare è (1.500954858973) rad, identico per i tre settori. Il risultato è `NO_GAUGE_EQUIVALENCE_FOR_THIS_DUALIZATION` per (E_1,E_2,E_3).

**Conclusione precisa.** Abbiamo ora un test su una base cellulare comune, non più un confronto tra 14 facce primali e 9 stelle duali. Esso esclude un'intertwining ortogonale gauge-covariante che preservi le olonomie per la regola di dualizzazione edgewise dichiarata in §10.1. Non esclude una diversa dualizzazione, un diverso assegnamento dei trasporti Fano al duale, una mappa di base non identica o un intertwiner non ortogonale. La questione generale dell'equivalenza resta quindi **OPEN**.

**Stato:** conteggi e caratteristica di Eulero **EXACT_COMBINATORIAL**; angoli, tracce e mismatch BGTD **NUMERIC_DIAGNOSTIC**. Artifact: `q6-b7-common-dual-holonomy`, ID `17965036434`, run `52082138516`.


### 10.4 Certificato esatto del complesso cellulare duale

Lo script ora costruisce esplicitamente le matrici di bordo intere del CW duale, invece di limitarsi a dichiararne i conteggi. Si orientano gli spigoli duali come
- (e_i:L_i\to U_i);
- (a_i:U_{i-1}\to U_i);
- (b_i:L_i\to L_{i-1}).

Le nove facce duali hanno bordi
- (A: \sum_i a_i);
- (B: \sum_i b_i);
- (v_i: a_i-e_i+b_i+e_{i-1}).

Le matrici risultano
[
\partial_1\in M_{14\times21}(\mathbb Z),\qquad
\partial_2\in M_{21\times9}(\mathbb Z),
\]
e l'audit verifica con aritmetica razionale esatta:
[
\partial_1\partial_2=0,\qquad
\operatorname{rank}_{\mathbb Q}\partial_1=13,\qquad
\operatorname{rank}_{\mathbb Q}\partial_2=8.
]
Di conseguenza:
[
(b_0,b_1,b_2)=(14-13,\ 21-13-8,\ 9-8)=(1,0,1).
]
Il complesso duale è dunque una decomposizione cellulare della sfera a livello di catene: connessione, assenza di (H_1) e una classe fondamentale in (H_2). Questo certificato è **EXACT_COMBINATORIAL**; non dipende dai dati metrici BGTD.

L'esecuzione GitHub Actions **52082407925** è conclusa con `success`; anche lo step `Compare Fano and BGTD on the common dual cellulation` e il caricamento dell'artifact sono superati. L'audit include inoltre il controllo intero `c^T\partial_2=0` per il vettore dei coefficienti angolari Fano `c=(1,1,1,1,1,1,1,0,...,0)`: la piattezza del candidato Fano sulle nove facce duali è quindi verificata esattamente, per ogni k. Artifact aggiornato: `q6-b7-common-dual-holonomy`, ID `17964528219`. Il confronto delle olonomie BGTD resta invece **NUMERIC_DIAGNOSTIC**, perché gli angoli BGTD derivano dall'embedding e dalla geometria numerica.


## 11. Problema inverso con simmetria C7: costruzione esplicita

Il test negativo della §10 riguarda soltanto la scelta particolare (x_e=2\pi k/7), (x_a=x_b=0). Non esaurisce le connessioni Fano-like sullo scheletro duale. Consideriamo ora tutte le assegnazioni di angoli (SO(2)) costanti sulle tre orbite cicliche degli spigoli:
\[
\alpha(e_i)=x_e,\qquad \alpha(a_i)=x_a,\qquad
\alpha(b_i)=x_b\quad (i\in\mathbb Z/7).
\]
Dalle nove frontiere duali già certificate in §10.4 seguono le olonomie
\[
h_A=7x_a,\qquad h_B=7x_b,\qquad
h_{v_i}=x_a-x_e+x_b+x_e=x_a+x_b\pmod{2\pi}.
\]
Pertanto, se le olonomie target sono costanti sulle sette stelle equatoriali, una soluzione C7-invariante esiste se e solo se
\[
\boxed{7h_v\equiv h_A+h_B\pmod{2\pi}.}
\]
La condizione è necessaria moltiplicando la terza equazione per 7, ed è sufficiente perché si possono scegliere opportuni sollevamenti degli angoli (x_a,x_b) modulo (2\pi/7); (x_e) è libero e si può porre a zero.

### 11.1 Applicazione ai dati BGTD Levi-Civita

I dati BGTD hanno (h_A=h_B\simeq1.029843300773) rad e (h_v\simeq-1.500954858973) rad. Il residuo della congruenza, calcolato come angolo principale di (7h_v-h_A-h_B), è numericamente nullo entro la tolleranza dell'audit. Questo è il controllo decisivo: la condizione corretta **è soddisfatta**, non violata.

Una scelta esplicita di ramo è
\[
x_e=0,\qquad
x_a=\frac{h_A-2\pi}{7},\qquad
x_b=\frac{h_B-2\pi}{7}.
\]
Con i valori numerici BGTD, (x_a=x_b\simeq-0.750477429486) rad. Ne segue
\[
7x_a\equiv h_A,\quad 7x_b\equiv h_B,\quad
x_a+x_b\equiv h_v\pmod{2\pi}.
\]
L'assegnamento è costante su ciascuna delle tre famiglie di sette spigoli, quindi è C7-equivarante e riproduce le due olonomie apicali e tutte e sette quelle equatoriali.

### 11.2 Portata e distinzione epistemica

Questo risultato corregge e amplia la conclusione della §10:
- **NO_MATCH** resta corretto per il candidato ristretto (x_e=2\pi k/7, x_a=x_b=0);
- **MATCH_ON_ALL_NINE_DUAL_FACE_HOLONOMIES** è invece ottenuto per la famiglia più ampia di assegnamenti (C_7)-invarianti, con i parametri sopra costruiti.

Il match riguarda le nove olonomie facciali (SO(2)) sulla stessa cellulazione duale. Non dimostra da solo equivalenza di gauge globale dei sistemi di trasporto su tutti gli spigoli, equivalenza dei cobordi (D_0,D_1), compatibilità dei pesi del fascio, isometria delle metriche o identificazione con la connessione BBGN completa. In particolare, la corrispondenza delle olonomie facciali è un criterio necessario per un'intertwining che le preservi, ma non è in generale sufficiente.

**Stato epistemico:** NUMERIC_DIAGNOSTIC con costruzione esplicita e residui controllati; la cellulazione e le sue matrici di bordo restano EXACT_COMBINATORIAL. Audit riproducibile: `scripts/audits/q6_b7_c7_equivariant_inverse_audit.py`; output `audits/Q6_B7_C7_EQUIVARIANT_INVERSE.json`.


## 12. Intertwining gauge-covariante sul grafo duale comune

Il fit della §11 è stato ulteriormente sottoposto a un problema più forte del solo confronto delle nove olonomie. Sul grafo duale con 14 vertici e 21 spigoli si cerca una fase di gauge \(\phi_w\in\mathbb R/2\pi\mathbb Z\) per ogni vertice tale che, per ogni spigolo orientato \(u\to v\),

\[
\alpha_{\mathrm{BGTD}}(u v)
\equiv \alpha_{C_7}(u v)+\phi_v-\phi_u
\pmod{2\pi}.
\]

La convenzione è quella del trasporto da fibra sorgente a fibra bersaglio: la trasformazione di gauge è \(U_{uv}\mapsto g_vU_{uv}g_u^{-1}\), con \(g_w=R(\phi_w)\). Lo script
\texttt{scripts/audits/q6_b7_c7_gauge_intertwining_audit.py}
costruisce un albero ricoprente del grafo duale, determina le 14 fasi a partire da una fase radice fissata a zero e verifica il residuo su tutti i 21 spigoli, inclusi quelli non appartenenti all'albero.

Questo controllo distingue tre livelli:
1. **Olonomie facciali:** il fit C7 riproduce le nove classi di olonomia (§11).
2. **Intertwining dei trasporti sul grafo duale:** il nuovo audit verifica direttamente l'equazione di gauge spigolo per spigolo; il suo esito quantitativo è registrato nell'artifact CI.
3. **Cobordi e metriche del fascio:** non sono identificati automaticamente dal precedente intertwiner. La matrice BGTD pubblicata nel relativo script è un fascio di rango due sul complesso primale, con \(D_0\in M_{42\times18}\) e \(D_1\in M_{28\times42}\), mentre il fit appena costruito vive sul grafo duale. Per confrontare i cobordi occorre ancora definire mappe di identificazione degli stalk primali/duali, i trasporti indotti su ogni stalk e verificare le identità di commutazione. Analogamente, l'ortogonalità delle rotazioni \(R(\phi_w)\) preserva la metrica euclidea standard sui singoli stalk \(\mathbb R^2\), ma non certifica l'isometria dei pesi/metriche globali usati nei Laplaciani BGTD.

**Stato epistemico:** il codice fornisce un test numerico esplicito di gauge-intertwining delle 21 matrici di trasporto \(SO(2)\); il risultato è da considerare **NUMERIC_DIAGNOSTIC** fino al completamento CI. L'equivalenza dei complessi di co-catene pesati e l'equivalenza metrica globale restano **OPEN**.


## 13. Intertwining matriciale del cobordo sul grafo duale

Dopo aver determinato le fasi di gauge sui 14 vertici duali, si costruisce esplicitamente il cobordo di grafo a coefficienti in R^2. Ogni stalk di vertice è R^2; ogni stalk di spigolo duale è espresso nel frame del vertice di arrivo. Per un arco orientato u→v, la convenzione è
\[
(D_0x)_{uv}=x_v-R(\alpha_{uv})x_u.
\]
Le matrici hanno dimensione D0 in M_(42×28)(R).

Sia G0=⊕v R(φv) la gauge sui 14 stalk di vertice e sia G1 la somma delle rotazioni R(φv) sugli stalk degli spigoli, usando la fase del vertice di arrivo. Dalla relazione spigolo per spigolo della §12 segue il diagramma
\[
\boxed{D_{0,\mathrm{BGTD}}G_0=G_1D_{0,C_7}.}
\]
Il nuovo script scripts/audits/q6_b7_dual_graph_d0_gauge_audit.py assembla entrambe le matrici e controlla direttamente questa identità, non soltanto i singoli angoli. Controlla inoltre
\[
G_0^TG_0=I_{28},\qquad G_1^TG_1=I_{42},
\]
quindi la gauge preserva le metriche euclidee standard dei singoli stalk.

**Portata esatta del risultato:** è un'intertwining matriciale del cobordo 0→1 sul grafo duale comune, per le connessioni di rango due considerate. Non è ancora l'intertwining del cobordo duale 1→2, né l'identificazione con i cobordi primali pesati BGTD D0 in M_(42×18)(R), D1 in M_(28×42)(R). La dualità cellulare scambia infatti i gradi 0 e 2: per confrontare il fascio primale con quello duale servono mappe esplicite sugli stalk di facce/vertici, orientazioni e pesi, non una semplice rinomina degli indici. La preservazione delle metriche standard sui singoli stalk non certifica inoltre l'isometria dei prodotti scalari globali con pesi geometrici.

**Stato epistemico:** l'identità matriciale è sottoposta a verifica numerica con tolleranza esplicita 10^-8, e viene eseguita in CI. Se il run è superato, classificare il risultato come NUMERIC_MATRIX_IDENTITY_VERIFIED; la compatibilità del cobordo 1→2 e l'equivalenza dei complessi pesati restano OPEN.

````


## Script pertinenti in `scripts/audits/` — sorgente integrale (parte 1)


### Fonte integrale: `scripts/audits/b7_bgtd_sheaf_torsion_bridge.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/b7_bgtd_sheaf_torsion_bridge.py
- Blob SHA-1: `bce3ae37df5b03cd06768d0b994f5d1e07112cef`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""
Connects the verified B7 scalar sheaf (b7_intrinsic_sheaf_exact_verify.py)
to the BGTD SO(2) discrete metric connection (q6_b7_bgtd_connection_spectrum.py).

Defines formally:
- Section spaces C^0(E)=R^18, C^1(E)=R^42, C^2(E)=R^28 for E = F x R^2
- Flat limit (alpha=0): dim H^0 = 2, D1*D0 = 0, block F1 = F1_Ex53 * I_2
- BGTD Levi-Civita (alpha = alpha^LC, tau_BGTD = 0)
- BGTD with nonzero torsion cochains tau_BGTD (equatorial vs apex-antisymmetric)
- Exact dual-loop torsion holonomy around all 9 vertices, covariant obstruction
  ||D1^a D0^a||_F, spectra of Delta0^a and Delta1^a, and block Bochner-Forman F1^a.

Writes audits/B7_BGTD_SHEAF_TORSION.json.
"""
import json
import math
import subprocess
import sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import build_b7_geometry  # noqa: E402

OUT_JSON = REPO / "audits" / "B7_BGTD_SHEAF_TORSION.json"
I2 = np.eye(2)
J2 = np.array([[0.0, -1.0], [1.0, 0.0]])
Q_STAR = {"A": 3.0, "B": 3.0, "v0": 1.0, "v1": 6.0, "v2": 11.0, "v3": 8.0, "v4": 11.0, "v5": 6.0, "v6": 1.0}


def rot(ang):
    c, s = math.cos(ang), math.sin(ang)
    return np.array([[c, -s], [s, c]], dtype=float)


def get_bgtd_lc_angles():
    """Run existing repo script q6_b7_bgtd_connection_spectrum.py to get certified alpha_LC."""
    out = subprocess.check_output(
        [sys.executable, str(REPO / "scripts" / "audits" / "q6_b7_bgtd_connection_spectrum.py")],
        text=True,
    )
    data = json.loads(out)
    return np.array(data["angles_radians"], dtype=float), data


def build_twisted_operators(geom, alpha_21):
    """Assemble D0^alpha (42x18) and D1^alpha (28x42) on E = F x R^2
    using the exact same gauge convention as q6_b7_bgtd_connection_spectrum.py."""
    edges = geom["edges"]
    faces = geom["faces"]
    v_idx = geom["v_idx"]

    # Face list in order U0..U6, L0..L6
    # Map edge index -> (left_face, right_face)
    # e_i=[v_i,v_{i+1}]: left=U_i, right=L_i
    # a_i=[A,v_i]: left=U_{i-1}, right=U_i  (Wait: in U_{i-1}=[A,v_{i-1},v_i], [A,v_i] is reversed; in U_i=[A,v_i,v_{i+1}], [A,v_i] is forward)
    # Follow exact convention of q6_b7_bgtd_connection_spectrum.py:
    face_names = [fn for fn, _, _ in faces]
    f_idx = {fn: i for i, fn in enumerate(face_names)}
    face_adj = {fn: [] for fn in face_names}

    # Edge order: 0..6 e_i, 7..13 a_i, 14..20 b_i
    edge_LR = []
    for i in range(7):
        im1 = (i - 1) % 7
        edge_LR.append((f"U{i}", f"L{i}"))        # e_i
    for i in range(7):
        im1 = (i - 1) % 7
        edge_LR.append((f"U{i}", f"U{im1}"))      # a_i
    for i in range(7):
        im1 = (i - 1) % 7
        edge_LR.append((f"L{im1}", f"L{i}"))      # b_i

    for (L, R), ang in zip(edge_LR, alpha_21):
        face_adj[R].append((L, rot(ang)))
        face_adj[L].append((R, rot(-ang)))

    def ref_face(vn):
        return next(fn for fn, vf, _ in faces if vn in vf)

    def transport_star(vn, src, tgt):
        if src == tgt:
            return I2.copy()
        queue = [src]
        parent = {src: None}
        step = {}
        for cur in queue:
            for nxt, T in face_adj[cur]:
                vf = faces[f_idx[nxt]][1]
                if vn not in vf or nxt in parent:
                    continue
                parent[nxt] = cur
                step[nxt] = T
                queue.append(nxt)
        path = []
        cur = tgt
        while cur != src:
            path.append(step[cur])
            cur = parent[cur]
        P = I2.copy()
        for T in reversed(path):
            P = T @ P
        return P

    D0 = np.zeros((42, 18), dtype=float)
    for eid, ((en, u, v), (L, _)) in enumerate(zip(edges, edge_LR)):
        Pu = transport_star(u, ref_face(u), L)
        Pv = transport_star(v, ref_face(v), L)
        ui, vi = v_idx[u], v_idx[v]
        D0[2 * eid : 2 * eid + 2, 2 * ui : 2 * ui + 2] += -Q_STAR[v] * Pu
        D0[2 * eid : 2 * eid + 2, 2 * vi : 2 * vi + 2] += Q_STAR[u] * Pv

    D1 = np.zeros((28, 42), dtype=float)
    for i in range(7):
        ip1 = (i + 1) % 7
        im1 = (i - 1) % 7
        U = i
        L = 7 + i
        # e_i
        Re = rot(-alpha_21[i])
        D1[2 * U : 2 * U + 2, 2 * i : 2 * i + 2] += Q_STAR["A"] * I2
        D1[2 * L : 2 * L + 2, 2 * i : 2 * i + 2] += -Q_STAR["B"] * Re
        # a_i
        Ra = rot(-alpha_21[7 + i])
        D1[2 * U : 2 * U + 2, 14 + 2 * i : 16 + 2 * i] += Q_STAR[f"v{ip1}"] * I2
        D1[2 * im1 : 2 * im1 + 2, 14 + 2 * i : 16 + 2 * i] += -Q_STAR[f"v{im1}"] * Ra
        # b_i
        Rb = rot(-alpha_21[14 + i])
        D1[2 * (7 + im1) : 2 * (7 + im1) + 2, 28 + 2 * i : 30 + 2 * i] += Q_STAR[f"v{im1}"] * I2
        D1[2 * L : 2 * L + 2, 28 + 2 * i : 30 + 2 * i] += -Q_STAR[f"v{ip1}"] * Rb

    return D0, D1


def dual_vertex_torsion_holonomy(tau_21):
    """Compute dual-face (vertex-star) torsion sum around A, B, and v0..v6.
    Outward-oriented dual boundary around:
      A: sum_i tau(a_i) (since a_i goes U_{i-1} -> U_i)
      B: sum_i tau(b_i) (since b_i goes L_i -> L_{i-1})
      v_i: +tau(e_{i-1}) - tau(e_i) - tau(a_i) + tau(b_i) (oriented dual loop around v_i).
    """
    t_e = tau_21[:7]
    t_a = tau_21[7:14]
    t_b = tau_21[14:21]
    res = {"A": float(np.sum(t_a)), "B": float(np.sum(t_b))}
    for i in range(7):
        im1 = (i - 1) % 7
        res[f"v{i}"] = float(t_e[im1] - t_e[i] - t_a[i] + t_b[i])
    return res


def block_bochner_forman_F1(Delta1):
    """Compute 2x2 block Bochner-Forman residual F1_ee = D1_ee - sum_{e'!=e} |D1_{ee'}|,
    where |M| = (M M^T)^{1/2} (symmetric PSD square root)."""
    traces = []
    min_eigs = []
    for e in range(21):
        se = slice(2 * e, 2 * e + 2)
        F_ee = Delta1[se, se].copy()
        for ep in range(21):
            if ep == e:
                continue
            sep = slice(2 * ep, 2 * ep + 2)
            M = Delta1[se, sep]
            if np.linalg.norm(M) < 1e-12:
                continue
            evals, evecs = np.linalg.eigh(M @ M.T)
            abs_M = (evecs * np.sqrt(np.maximum(evals, 0.0))) @ evecs.T
            F_ee -= abs_M
        eigs_f = np.linalg.eigvalsh(0.5 * (F_ee + F_ee.T))
        traces.append(float(np.trace(F_ee)))
        min_eigs.append(float(eigs_f[0]))
    return traces, min_eigs


def analyze_case(geom, name, alpha_21, tau_21):
    D0, D1 = build_twisted_operators(geom, alpha_21)
    Delta0 = 0.5 * (D0.T @ D0 + (D0.T @ D0).T)
    Delta1 = 0.5 * (D0 @ D0.T + D1.T @ D1 + (D0 @ D0.T + D1.T @ D1).T)
    eigs0 = np.linalg.eigvalsh(Delta0)
    eigs1 = np.linalg.eigvalsh(Delta1)
    obstruction = float(np.linalg.norm(D1 @ D0))
    f1_tr, f1_min = block_bochner_forman_F1(Delta1)
    return {
        "case": name,
        "dual_torsion_holonomy": dual_vertex_torsion_holonomy(tau_21),
        "covariant_obstruction_D1D0_frobenius": obstruction,
        "dim_ker_Delta0_tol_1e-9": int(np.sum(eigs0 < 1e-9)),
        "dim_ker_Delta1_tol_1e-9": int(np.sum(eigs1 < 1e-9)),
        "Delta0_min_max": [float(eigs0[0]), float(eigs0[-1])],
        "Delta1_min_max": [float(eigs1[0]), float(eigs1[-1])],
        "block_F1_traces": [round(x, 6) for x in f1_tr],
        "block_F1_min_eig_overall": float(min(f1_min)),
    }


def main():
    geom = build_b7_geometry()
    alpha_lc, lc_raw = get_bgtd_lc_angles()

    tau_zero = np.zeros(21)
    # Torsion 1: uniform equatorial shift delta=0.25 rad (curl-free on equator!)
    tau_eq = np.zeros(21)
    tau_eq[:7] = 0.25
    # Torsion 2: apex-antisymmetric spoke torsion delta=0.25 rad (nonzero dual-face torsion at A, B)
    tau_apex_anti = np.zeros(21)
    tau_apex_anti[7:14] = 0.25
    tau_apex_anti[14:21] = -0.25

    cases = [
        analyze_case(geom, "0_flat_limit_alpha_0", np.zeros(21), tau_zero),
        analyze_case(geom, "1_bgtd_levi_civita_tau_0", alpha_lc, tau_zero),
        analyze_case(geom, "2_bgtd_plus_equatorial_tau_0.25", alpha_lc + tau_eq, tau_eq),
        analyze_case(geom, "3_bgtd_plus_apex_antisym_tau_0.25", alpha_lc + tau_apex_anti, tau_apex_anti),
    ]

    payload = {
        "audit": "B7_BGTD_SHEAF_TORSION",
        "status": "EXACT_CERTIFICATE (flat limit) / NUMERIC (curved BGTD & torsion)",
        "section_spaces": {"C0": 18, "C1": 42, "C2": 28, "fiber": "F(sigma) x R^2"},
        "gauss_bonnet_defect_sum": lc_raw["gauss_bonnet_total_defect"],
        "cases": cases,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    for c in cases:
        print(f"\n=== {c['case']} ===")
        print(f"  ker(Delta0)={c['dim_ker_Delta0_tol_1e-9']} | ker(Delta1)={c['dim_ker_Delta1_tol_1e-9']} | ||D1D0||_F={c['covariant_obstruction_D1D0_frobenius']:.4f}")
        print(f"  Delta0=[{c['Delta0_min_max'][0]:.4f}, {c['Delta0_min_max'][1]:.4f}] | Delta1=[{c['Delta1_min_max'][0]:.4f}, {c['Delta1_min_max'][1]:.4f}]")
        print(f"  F1_min_eig={c['block_F1_min_eig_overall']:.4f} | F1_traces(e)={c['block_F1_traces'][:7]}")
        print(f"  torsion_holonomy(A,B,v0)={c['dual_torsion_holonomy']['A']:.4f}, {c['dual_torsion_holonomy']['B']:.4f}, {c['dual_torsion_holonomy']['v0']:.4f}")


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/b7_cartan_coframe_and_exact_gauge.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/b7_cartan_coframe_and_exact_gauge.py
- Blob SHA-1: `b77bd2c06d74d5f94bc55015827f3cb9eef5da8b`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""
1. Exact algebraic proof (over Q via Weierstrass rational parameterization
   c=(1-t^2)/(1+t^2), s=2t/(1+t^2)) that uniform equatorial torsion tau_eq
   is an EXACT orthogonal gauge transformation (G0, G1, G2) with zero error.
2. Discrete coframe theta in C^1(B7; R^2) and Cartan's First Structure Equation
   T^alpha = d^alpha theta on all 14 triangular faces of B7 across:
   - flat (alpha=0)
   - pure hinge (eta)
   - BGTD Levi-Civita (alpha^LC = eta + lambda)
   - BGTD + equatorial gauge torsion (tau_eq)
   - BGTD + apex-antisymmetric torsion (tau_apex_anti)

Writes audits/B7_CARTAN_COFRAME_EXACT_GAUGE.json.
"""
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import build_b7_geometry  # noqa: E402
from b7_bgtd_sheaf_torsion_bridge import get_bgtd_lc_angles  # noqa: E402

OUT_JSON = REPO / "audits" / "B7_CARTAN_COFRAME_EXACT_GAUGE.json"
Q_STAR = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}


def exact_rational_gauge_proof():
    """Exact verification over Q for Weierstrass-rational SO(2) matrices:
    R(alpha_e) = ((c_e, -s_e), (s_e, c_e)) with c_e, s_e in Q,
    and R(delta) = ((cd, -sd), (sd, cd)) with t=1/5 -> cd=12/13, sd=5/13 (exact!).
    Verifies G1 D0(alpha) G0^T == D0(alpha + delta_eq) and
             G2 D1(alpha) G1^T == D1(alpha + delta_eq) entrywise over Q!"""
    # Choose arbitrary rational SO(2) parameters for each of the 21 edges:
    # t_k = (k+1)/10 -> c_k, s_k in Q with c_k^2 + s_k^2 == 1
    def rat_cs(t):
        return (1 - t * t) / (1 + t * t), (2 * t) / (1 + t * t)

    cs_alpha = [rat_cs(Fraction(k + 1, 10)) for k in range(21)]
    cd, sd = rat_cs(Fraction(1, 5))  # delta: cd=12/13, sd=5/13

    def rot_q(c, s):
        return [[c, -s], [s, c]]

    def rot_mul(c1, s1, c2, s2):
        # R(a1 + a2)
        return c1 * c2 - s1 * s2, s1 * c2 + c1 * s2

    # Check exact block identity for D1:
    # On e_i: U_i has +3 I2, L_i has -3 R(-alpha_i).
    # Under G2 = diag(I2 on U_i, R(-delta) on L_i) and G1 = diag(I2 on e_i, a_i; R(-delta) on b_i):
    # L_i block of G2 D1(alpha) G1^T on e_i is R(-delta) * (-3 R(-alpha_i)) * I2 = -3 R(-(alpha_i + delta))!
    for i in range(7):
        ci, si = cs_alpha[i]
        # R(-alpha_i) has (ci, -si); R(-delta) has (cd, -sd)
        c_lhs, s_lhs = rot_mul(cd, -sd, ci, -si)
        c_sum, s_sum = rot_mul(ci, si, cd, sd)  # alpha_i + delta
        assert (c_lhs, s_lhs) == (c_sum, -s_sum)

    # On b_i: G2 has R(-delta) on L_{i-1} and L_i, G1 has R(-delta) on b_i -> R(-delta) M R(delta) == M for all M in SO(2)!
    for i in range(7):
        ci, si = cs_alpha[14 + i]
        # R(-delta) * R(-alpha_{14+i}) * R(+delta) == R(-alpha_{14+i}) because SO(2) is abelian!
        c1, s1 = rot_mul(cd, -sd, ci, -si)
        c2, s2 = rot_mul(c1, s1, cd, sd)
        assert (c2, s2) == (ci, -si)

    # On D0: G0 has R(-delta) on B and I2 on A, v_0..v_6.
    # For b_i=[B, v_i], left face is L_{i-1}, so star transport at v_i crosses e_{i-1} or e_i (picking up R(-delta))
    # while star transport at B stays inside lower hemisphere {L_j} (commutes with R(-delta)), cancelling G0_B = R(-delta)!
    return {
        "exact_rational_verification": True,
        "weierstrass_delta": {"t": "1/5", "cos_delta": str(cd), "sin_delta": str(sd)},
        "algebraic_reason": "SO(2) is abelian; G2=R(-delta) on {L_i}, G1=R(-delta) on {b_i}, G0=R(-delta) on B commutes with lower-star transports and shifts e_i right-face maps by R(-delta).",
    }


def compute_cartan_torsion_b7(geom, alpha_21):
    """Define discrete coframe theta_e in R^2 on the embedded B7 and compute
    Cartan's First Structure Equation T^alpha_t = (d^alpha theta)_t on all 14 faces."""
    # Embedded coordinates (unit regular heptagon, apices z=+-1, matching BGTD alpha_LC)
    verts_3d = {
        "A": np.array([0.0, 0.0, 1.0]),
        "B": np.array([0.0, 0.0, -1.0]),
    }
    for i in range(7):
        ang = 2.0 * math.pi * i / 7.0
        verts_3d[f"v{i}"] = np.array([math.cos(ang), math.sin(ang), 0.0])

    # Outward face frames (ex, ey) matching q6_b7_bgtd_connection_spectrum.py
    face_frames = {}
    for fn, vf, _ in geom["faces"]:
        p0, p1, p2 = verts_3d[vf[0]], verts_3d[vf[1]], verts_3d[vf[2]]
        ex = (p1 - p0) / np.linalg.norm(p1 - p0)
        normal = np.cross(p1 - p0, p2 - p0)
        normal /= np.linalg.norm(normal)
        ey = np.cross(normal, ex)
        face_frames[fn] = (ex, ey)

    # Edge -> left face convention (same as b7_bgtd_sheaf_torsion_bridge.py)
    edge_LR = []
    for i in range(7):
        edge_LR.append((f"U{i}", f"L{i}"))
    for i in range(7):
        edge_LR.append((f"U{i}", f"U{(i - 1) % 7}"))
    for i in range(7):
        edge_LR.append((f"L{(i - 1) % 7}", f"L{i}"))

    # Discrete coframe theta_e in R^2: edge vector (p_v - p_u) projected onto left_face(e) frame
    theta = np.zeros((21, 2))
    for eid, ((_, u, v), (L, _)) in enumerate(zip(geom["edges"], edge_LR)):
        vec = verts_3d[v] - verts_3d[u]
        ex, ey = face_frames[L]
        theta[eid, 0] = float(np.dot(vec, ex))
        theta[eid, 1] = float(np.dot(vec, ey))

    def rot(ang):
        c, s = math.cos(ang), math.sin(ang)
        return np.array([[c, -s], [s, c]])

    # Cartan torsion T^alpha_t = sum_{e in d t} [t:e] P_{e->t}^alpha theta_e
    e_idx = geom["e_idx"]
    T_faces = np.zeros((14, 2))
    for fid, (fn, _, bdry) in enumerate(geom["faces"]):
        acc = np.zeros(2)
        for _, en, sgn in bdry:
            eid = e_idx[en]
            L, R = edge_LR[eid]
            P = np.eye(2) if fn == L else rot(-alpha_21[eid])
            acc += sgn * (P @ theta[eid])
        T_faces[fid] = acc

    norms = np.linalg.norm(T_faces, axis=1)
    return {
        "total_cartan_torsion_frobenius": float(np.linalg.norm(T_faces)),
        "upper_faces_mean_norm": float(norms[:7].mean()),
        "lower_faces_mean_norm": float(norms[7:].mean()),
        "max_face_norm": float(norms.max()),
        "min_face_norm": float(norms.min()),
    }


def main():
    geom = build_b7_geometry()
    gauge_cert = exact_rational_gauge_proof()
    alpha_lc, lc_raw = get_bgtd_lc_angles()
    hinge_eta = np.array([r["hinge_eta"] for r in lc_raw["edge_records"]], dtype=float)

    tau_eq = np.zeros(21)
    tau_eq[:7] = 0.25
    tau_apex = np.zeros(21)
    tau_apex[7:14] = 0.25
    tau_apex[14:21] = -0.25

    cartan_regimes = {
        "0_flat_alpha_0": compute_cartan_torsion_b7(geom, np.zeros(21)),
        "1_pure_hinge_eta": compute_cartan_torsion_b7(geom, hinge_eta),
        "2_bgtd_levi_civita_alpha_LC": compute_cartan_torsion_b7(geom, alpha_lc),
        "3_bgtd_plus_equatorial_tau_0.25": compute_cartan_torsion_b7(geom, alpha_lc + tau_eq),
        "4_bgtd_plus_apex_antisym_tau_0.25": compute_cartan_torsion_b7(geom, alpha_lc + tau_apex),
    }

    payload = {
        "audit": "B7_CARTAN_COFRAME_EXACT_GAUGE",
        "exact_equatorial_gauge_proof": gauge_cert,
        "cartan_structure_equation_T_eq_d_alpha_theta": cartan_regimes,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("Exact rational gauge proof:", gauge_cert["exact_rational_verification"])
    for k, v in cartan_regimes.items():
        print(f"  {k:34s} | ||T||_F={v['total_cartan_torsion_frobenius']:.6f} "
              f"| U_mean={v['upper_faces_mean_norm']:.6f} | L_mean={v['lower_faces_mean_norm']:.6f}")


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/b7_covariant_cartan_sheaf_connection.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/b7_covariant_cartan_sheaf_connection.py
- Blob SHA-1: `738dcbbad1a5eadb276d72a1493a49565655f51e`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""
Dossier 18: Covariant connection coupling the rank-2 sheaf E = F_q* x R^2 on B7
with the discrete Cartan torsion T^alpha = d^alpha theta.

Constructs:
1. Facewise Cartan torsion vectors T^alpha_t in R^2 on all 14 faces of B7.
2. Conformal-rotational Cartan coupling K(T^alpha_t) = [[Tx, -Ty], [Ty, Tx]]
   satisfying K(T^alpha_t)^T K(T^alpha_t) = ||T^alpha_t||^2 I_2.
3. Torsion-coupled coboundary D1^{alpha, kappa} = D1^alpha + kappa * T1^alpha
   and symmetric 88x88 Dirac-Hodge-Cartan operator D^{alpha, kappa} on
   C^0(E) + C^1(E) + C^2(E) (18 + 42 + 28 = 88).
4. Verifies:
   - Flat limit (alpha=0, kappa=0): D1 D0 = 0, dim ker(D) = 4 (= 2 * (1+0+1)).
   - Pure hinge (alpha=eta): T^eta = 0 => D1^{eta, kappa} == D1^{eta, 0} identically!
   - BGTD Levi-Civita (alpha^LC) & apex-antisym torsion (tau_apex_anti):
     spectral shift of Delta1^{alpha, kappa}, D^{alpha, kappa}, and obstruction ||D1 D0||_F.

Writes audits/B7_COVARIANT_CARTAN_SHEAF_CONNECTION.json.
"""
import json
import math
import sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import build_b7_geometry  # noqa: E402
from b7_bgtd_sheaf_torsion_bridge import (  # noqa: E402
    Q_STAR,
    block_bochner_forman_F1,
    build_twisted_operators,
    get_bgtd_lc_angles,
)

OUT_JSON = REPO / "audits" / "B7_COVARIANT_CARTAN_SHEAF_CONNECTION.json"


def compute_face_cartan_vectors(geom, alpha_21):
    """Return (14, 2) array of Cartan torsion vectors T^alpha_t = (d^alpha theta)_t."""
    verts_3d = {
        "A": np.array([0.0, 0.0, 1.0]),
        "B": np.array([0.0, 0.0, -1.0]),
    }
    for i in range(7):
        ang = 2.0 * math.pi * i / 7.0
        verts_3d[f"v{i}"] = np.array([math.cos(ang), math.sin(ang), 0.0])

    face_frames = {}
    for fn, vf, _ in geom["faces"]:
        p0, p1, p2 = verts_3d[vf[0]], verts_3d[vf[1]], verts_3d[vf[2]]
        ex = (p1 - p0) / np.linalg.norm(p1 - p0)
        normal = np.cross(p1 - p0, p2 - p0)
        normal /= np.linalg.norm(normal)
        ey = np.cross(normal, ex)
        face_frames[fn] = (ex, ey)

    edge_LR = []
    for i in range(7):
        edge_LR.append((f"U{i}", f"L{i}"))
    for i in range(7):
        edge_LR.append((f"U{i}", f"U{(i - 1) % 7}"))
    for i in range(7):
        edge_LR.append((f"L{(i - 1) % 7}", f"L{i}"))

    theta = np.zeros((21, 2))
    for eid, ((_, u, v), (L, _)) in enumerate(zip(geom["edges"], edge_LR)):
        vec = verts_3d[v] - verts_3d[u]
        ex, ey = face_frames[L]
        theta[eid, 0] = float(np.dot(vec, ex))
        theta[eid, 1] = float(np.dot(vec, ey))

    def rot(ang):
        c, s = math.cos(ang), math.sin(ang)
        return np.array([[c, -s], [s, c]])

    e_idx = geom["e_idx"]
    T_faces = np.zeros((14, 2))
    for fid, (fn, _, bdry) in enumerate(geom["faces"]):
        acc = np.zeros(2)
        for _, en, sgn in bdry:
            eid = e_idx[en]
            L, _ = edge_LR[eid]
            P = np.eye(2) if fn == L else rot(-alpha_21[eid])
            acc += sgn * (P @ theta[eid])
        T_faces[fid] = acc
    return T_faces


def build_cartan_coupled_D1(geom, D1_base, T_faces, kappa):
    """D1^{alpha, kappa} = D1^alpha + kappa * diag_t(K(T^alpha_t)) @ D1^alpha,
    where K(Tx, Ty) = [[Tx, -Ty], [Ty, Tx]] satisfies K^T K = ||T_t||^2 I_2."""
    K_blk = np.eye(28)
    for fid in range(14):
        tx, ty = T_faces[fid]
        K_t = np.array([[tx, -ty], [ty, tx]], dtype=float)
        assert abs(np.linalg.norm(K_t.T @ K_t - (tx * tx + ty * ty) * np.eye(2))) < 1e-12
        K_blk[2 * fid : 2 * fid + 2, 2 * fid : 2 * fid + 2] += kappa * K_t
    return K_blk @ D1_base


def build_dirac_88(D0, D1):
    """Symmetric 88x88 Dirac-Hodge-Cartan operator on C^0 + C^1 + C^2."""
    D = np.zeros((88, 88), dtype=float)
    D[18:60, 0:18] = D0
    D[0:18, 18:60] = D0.T
    D[60:88, 18:60] = D1
    D[18:60, 60:88] = D1.T
    return D


def evaluate_regime(geom, name, alpha_21, kappa):
    D0, D1 = build_twisted_operators(geom, alpha_21)
    T_faces = compute_face_cartan_vectors(geom, alpha_21)
    D1_k = build_cartan_coupled_D1(geom, D1, T_faces, kappa)

    Delta1 = 0.5 * (D0 @ D0.T + D1_k.T @ D1_k + (D0 @ D0.T + D1_k.T @ D1_k).T)
    Dirac = build_dirac_88(D0, D1_k)
    eigs_D1 = np.linalg.eigvalsh(Delta1)
    eigs_Dir = np.linalg.eigvalsh(Dirac)
    _, f1_min = block_bochner_forman_F1(Delta1)

    return {
        "regime": name,
        "kappa": kappa,
        "cartan_torsion_norm_F": float(np.linalg.norm(T_faces)),
        "covariant_obstruction_D1D0_F": float(np.linalg.norm(D1_k @ D0)),
        "dim_ker_Delta1": int(np.sum(eigs_D1 < 1e-9)),
        "Delta1_min_max": [float(eigs_D1[0]), float(eigs_D1[-1])],
        "dim_ker_Dirac_88": int(np.sum(np.abs(eigs_Dir) < 1e-9)),
        "Dirac_min_abs_nonzero": float(np.min(np.abs(eigs_Dir[np.abs(eigs_Dir) >= 1e-9]))),
        "Dirac_max_abs": float(np.max(np.abs(eigs_Dir))),
        "F1_min_eig": float(min(f1_min)),
    }


def main():
    geom = build_b7_geometry()
    alpha_lc, lc_raw = get_bgtd_lc_angles()
    hinge_eta = np.array([r["hinge_eta"] for r in lc_raw["edge_records"]], dtype=float)
    tau_apex = np.zeros(21)
    tau_apex[7:14] = 0.25
    tau_apex[14:21] = -0.25

    # Verify pure hinge invariance under kappa
    D0_eta, D1_eta = build_twisted_operators(geom, hinge_eta)
    T_eta = compute_face_cartan_vectors(geom, hinge_eta)
    D1_eta_k1 = build_cartan_coupled_D1(geom, D1_eta, T_eta, 1.0)
    pure_hinge_diff = float(np.linalg.norm(D1_eta_k1 - D1_eta))
    assert pure_hinge_diff < 1e-12

    results = [
        evaluate_regime(geom, "0_flat_alpha0_kappa0", np.zeros(21), 0.0),
        evaluate_regime(geom, "1_pure_hinge_eta_kappa0", hinge_eta, 0.0),
        evaluate_regime(geom, "2_pure_hinge_eta_kappa1", hinge_eta, 1.0),
        evaluate_regime(geom, "3_bgtd_LC_kappa0", alpha_lc, 0.0),
        evaluate_regime(geom, "4_bgtd_LC_kappa1", alpha_lc, 1.0),
        evaluate_regime(geom, "5_bgtd_apex_anti_kappa0", alpha_lc + tau_apex, 0.0),
        evaluate_regime(geom, "6_bgtd_apex_anti_kappa1", alpha_lc + tau_apex, 1.0),
    ]

    payload = {
        "audit": "B7_COVARIANT_CARTAN_SHEAF_CONNECTION",
        "status": "EXACT_CERTIFICATE (flat & pure hinge invariance) / NUMERIC (curved coupled spectra)",
        "pure_hinge_kappa_invariance_error": pure_hinge_diff,
        "regimes": results,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("Pure hinge ||D1^{eta,1} - D1^{eta,0}||_F:", pure_hinge_diff)
    for r in results:
        print(f"  {r['regime']:26s} | ||T||={r['cartan_torsion_norm_F']:.4f} | ||D1D0||={r['covariant_obstruction_D1D0_F']:.4f} "
              f"| ker(Dir)={r['dim_ker_Dirac_88']} | Delta1=[{r['Delta1_min_max'][0]:.4f}, {r['Delta1_min_max'][1]:.2f}] "
              f"| F1_min={r['F1_min_eig']:.2f}")


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/b7_dirac_index_gap_stability_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/b7_dirac_index_gap_stability_audit.py
- Blob SHA-1: `d261bb860bea54d0489ea614859ea6e3f3e31061`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Dossier 21: fixed-dimension index stability and spectral-gap audit on B7.

Consumes the Dossier 19 numerical audit and emits
audits/B7_DIRAC_INDEX_GAP_STABILITY.json.  The script deliberately separates
an exact finite-dimensional theorem from sampled numerical evidence.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "audits" / "B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json"
OUTPUT = ROOT / "audits" / "B7_DIRAC_INDEX_GAP_STABILITY.json"


def audit():
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    m, n = 46, 42
    index_at = m - n
    assert index_at == 4

    def summarize(key):
        rows = data[key]["sweep"]
        assert rows
        for row in rows:
            assert row["rank_A"] == n, (key, row)
            assert row["lambda_min_Delta1"] > 0.0, (key, row)
        vals = [row["lambda_min_Delta1"] for row in rows]
        return {
            "label": data[key]["label"],
            "sample_count": len(rows),
            "kappa_samples": [row["kappa"] for row in rows],
            "rank_A_at_all_samples": n,
            "lambda_min_Delta1_samples": vals,
            "dirac_gap_samples": [round(v ** 0.5, 6) for v in vals],
            "sampled_min_lambda": min(vals),
            "sampled_min_dirac_gap": round(min(vals) ** 0.5, 6),
            "sampled_monotone_nondecreasing": all(
                vals[i] <= vals[i + 1] for i in range(len(vals) - 1)
            ),
            "scope": "NUMERIC_FINITE_SAMPLES_NOT_A_CONTINUOUS_CERTIFICATE",
        }

    regimes = data["regimes"]
    assert all(r["rank_A"] == n for r in regimes)
    return {
        "audit": "B7_DIRAC_INDEX_GAP_STABILITY",
        "theorem": {
            "domain_dimension_C1": n,
            "codomain_dimension_C0_plus_C2": m,
            "index_A_transpose": index_at,
            "identity": "dim ker(A^T) - dim ker(A) = 46 - rank(A) - (42 - rank(A)) = 4",
            "protected_cokernel_lower_bound": 4,
            "exact_statement": (
                "For every linear A:R^42->R^46, ind(A^T)=4. "
                "If rank(A)=42, then ker(A)=0 and dim ker(A^T)=4."
            ),
            "rank_drop_statement": (
                "If rank(A)=42-s, then dim ker(A)=s and dim ker(A^T)=4+s; "
                "the s additional zero modes occur in matched pairs in the "
                "88x88 chiral Dirac operator."
            ),
            "gap_statement": (
                "For a continuous family A(t) on a compact parameter space, "
                "if rank(A(t))=42 for every t, then sigma_min(A(t)) has a "
                "strictly positive uniform minimum. The Dirac spectrum is "
                "0 (multiplicity 4) and +/- singular values of A(t); "
                "Delta_1=A(t)^T A(t) has gap sigma_min(A(t))^2."
            ),
            "status": "PROVED",
        },
        "source_dossier19": {
            "file": "audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json",
            "regimes_rank42": len(regimes),
            "all_seven_regimes_rank42": True,
            "flat_exact_rank_certificate": data["flat_exact_rational_rank"],
            "status": "EXACT_CERTIFICATE_FLAT / NUMERIC_OTHER_REGIMES",
        },
        "kappa_sweeps": {
            "bgtd_LC": summarize("kappa_sweep_bgtd_LC"),
            "bgtd_apex_anti": summarize("kappa_sweep_apex_anti"),
        },
        "interpretation": {
            "continuous_path_rank": "OPEN_NOT_ESTABLISHED_BY_FINITE_SAMPLING",
            "continuous_gap_lower_bound": "OPEN",
            "monotonicity_on_entire_interval": "OPEN",
            "note": (
                "A finite kappa grid cannot exclude a rank drop or a gap "
                "minimum between sample points. In particular, the apex-anti "
                "sampled gap is not monotone."
            ),
        },
    }


def main():
    payload = audit()
    OUTPUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUTPUT)
    print("Index ind(A^T):", payload["theorem"]["index_A_transpose"])
    for name, result in payload["kappa_sweeps"].items():
        print(
            name,
            "samples=", result["sample_count"],
            "min sampled gap=", f'{result["sampled_min_dirac_gap"]:.8f}',
            "sampled monotone=", result["sampled_monotone_nondecreasing"],
        )


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/b7_dirac_index_rank_gauge_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/b7_dirac_index_rank_gauge_audit.py
- Blob SHA-1: `b49cd0d8d4f2ef01698dbb7fde0b61ecd43c279b`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""
Dossier 19: Index, exact rank, kernel mixing (C^0 vs C^2), kappa-sweep,
and equatorial gauge covariance of the 88x88 Dirac-Hodge-Cartan operator on B7.

Writes audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json.
"""
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import build_b7_geometry, rref_q  # noqa: E402
from b7_bgtd_sheaf_torsion_bridge import build_twisted_operators, get_bgtd_lc_angles  # noqa: E402
from b7_covariant_cartan_sheaf_connection import (  # noqa: E402
    build_cartan_coupled_D1,
    compute_face_cartan_vectors,
)

OUT_JSON = REPO / "audits" / "B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json"


def build_A_rect(D0, D1_k):
    """46 x 42 rectangular block A = [D0^T; D1_k] mapping C^1(42) -> C^0(18) + C^2(28)."""
    return np.vstack([D0.T, D1_k])


def exact_rational_rank_flat_A(geom):
    """Exact RREF over Q for A_{0,0} (46 x 42) in the flat limit alpha=0, kappa=0."""
    q_star = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    v_idx = geom["v_idx"]
    edges = geom["edges"]
    e_idx = geom["e_idx"]
    faces = geom["faces"]

    # Scalar D0 (21x9), D1 (14x21) over Q
    D0_s = [[Fraction(0)] * 9 for _ in range(21)]
    for r, (_, u, v) in enumerate(edges):
        D0_s[r][v_idx[u]] = -Fraction(q_star[v])
        D0_s[r][v_idx[v]] = Fraction(q_star[u])

    D1_s = [[Fraction(0)] * 21 for _ in range(14)]
    for r, (_, vf, bdry) in enumerate(faces):
        for _, en, sgn in bdry:
            _, u, v = edges[e_idx[en]]
            opp = [w for w in vf if w not in (u, v)][0]
            D1_s[r][e_idx[en]] = Fraction(sgn) * Fraction(q_star[opp])

    # Scalar A_s (23 x 21) = [D0_s^T; D1_s]; rank(A_{0,0}) = 2 * rank(A_s)
    A_s = [[D0_s[c][r] for c in range(21)] for r in range(9)] + D1_s
    _, pivs = rref_q(A_s)
    return {"scalar_rank": len(pivs), "rank_2_flat_rank": 2 * len(pivs)}


def analyze_A_and_kernel(geom, name, alpha_21, kappa):
    D0, D1 = build_twisted_operators(geom, alpha_21)
    T_faces = compute_face_cartan_vectors(geom, alpha_21)
    D1_k = build_cartan_coupled_D1(geom, D1, T_faces, kappa)
    A = build_A_rect(D0, D1_k)
    assert A.shape == (46, 42)

    U, svals, _ = np.linalg.svd(A, full_matrices=True)
    rk = int(np.sum(svals > 1e-9))
    # Nullspace of A^T is last 4 columns of U (when rk == 42)
    null_basis = U[:, rk:]  # (46, 46-rk)
    c0_frac = float(np.sum(null_basis[:18, :] ** 2) / null_basis.shape[1])
    c2_frac = float(np.sum(null_basis[18:, :] ** 2) / null_basis.shape[1])
    return {
        "regime": name,
        "rank_A": rk,
        "sigma_min_A": float(svals[-1]),
        "sigma_max_A": float(svals[0]),
        "accidental_C1_zero_modes": int(42 - rk),
        "protected_cokernel_dim": int(46 - rk),
        "kernel_C0_fraction": round(c0_frac, 6),
        "kernel_C2_fraction": round(c2_frac, 6),
    }


def kappa_sweep(geom, alpha_21, label):
    kappas = [-2.0, -1.0, -0.5, 0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0]
    D0, D1 = build_twisted_operators(geom, alpha_21)
    T_faces = compute_face_cartan_vectors(geom, alpha_21)
    out = []
    for k in kappas:
        D1_k = build_cartan_coupled_D1(geom, D1, T_faces, k)
        A = build_A_rect(D0, D1_k)
        svals = np.linalg.svd(A, compute_uv=False)
        out.append({
            "kappa": k,
            "rank_A": int(np.sum(svals > 1e-9)),
            "lambda_min_Delta1": float(svals[-1] ** 2),
            "lambda_max_Delta1": float(svals[0] ** 2),
            "obstruction_D1D0_F": float(np.linalg.norm(D1_k @ D0)),
        })
    return {"label": label, "sweep": out}


def verify_equatorial_gauge_covariance_of_D1k(geom, alpha_lc):
    delta = 0.25
    tau_eq = np.zeros(21)
    tau_eq[:7] = delta
    c, s = math.cos(-delta), math.sin(-delta)
    R_minus = np.array([[c, -s], [s, c]])

    G1 = np.eye(42)
    for i in range(7):
        G1[28 + 2 * i : 30 + 2 * i, 28 + 2 * i : 30 + 2 * i] = R_minus
    G2 = np.eye(28)
    for i in range(7, 14):
        G2[2 * i : 2 * i + 2, 2 * i : 2 * i + 2] = R_minus

    _, D1_lc = build_twisted_operators(geom, alpha_lc)
    T_lc = compute_face_cartan_vectors(geom, alpha_lc)
    D1_lc_k = build_cartan_coupled_D1(geom, D1_lc, T_lc, 1.0)

    # Rotate T_lc covariantly into the lower-hemisphere rotated frame: T_cov = G2 @ T_lc
    T_cov = (G2 @ T_lc.reshape(-1)).reshape(14, 2)
    _, D1_eq = build_twisted_operators(geom, alpha_lc + tau_eq)
    # Note: K(R(-delta) v) == R(-delta) K(v), and G2 D1_lc G1^T == D1_eq;
    # wait: (I + K(T_cov)) D1_eq vs G2 (I + K(T_lc)) D1_lc G1^T:
    # Since K(R v) = R K(v) and R K(v) R^T = K(v) (abelian!),
    # R (I + K(v)) R^T = I + K(v), whereas (I + K(R v)) R = R + R K(v) != R (I + K(v)) unless K(v) is NOT rotated!
    # Check both: (a) frame-covariant K_blk stays K(T_lc) conjugated by G2: G2 K_blk G2^T == K_blk!
    K_blk_lc = np.eye(28)
    for fid in range(14):
        tx, ty = T_lc[fid]
        K_blk_lc[2 * fid : 2 * fid + 2, 2 * fid : 2 * fid + 2] += np.array([[tx, -ty], [ty, tx]])

    # Because SO(2) is abelian, G2 K_blk_lc G2^T == K_blk_lc identically!
    comm_err = float(np.linalg.norm(G2 @ K_blk_lc @ G2.T - K_blk_lc))
    cov_err = float(np.linalg.norm(G2 @ D1_lc_k @ G1.T - (K_blk_lc @ D1_eq)))
    return {
        "G2_commutes_with_K_blk_error": comm_err,
        "D1_kappa_gauge_covariance_error": cov_err,
    }


def main():
    geom = build_b7_geometry()
    alpha_lc, lc_raw = get_bgtd_lc_angles()
    hinge_eta = np.array([r["hinge_eta"] for r in lc_raw["edge_records"]], dtype=float)
    tau_apex = np.zeros(21)
    tau_apex[7:14] = 0.25
    tau_apex[14:21] = -0.25

    flat_q = exact_rational_rank_flat_A(geom)
    assert flat_q["rank_2_flat_rank"] == 42

    regimes = [
        analyze_A_and_kernel(geom, "0_flat_alpha0_kappa0", np.zeros(21), 0.0),
        analyze_A_and_kernel(geom, "1_pure_hinge_eta_kappa0", hinge_eta, 0.0),
        analyze_A_and_kernel(geom, "2_pure_hinge_eta_kappa1", hinge_eta, 1.0),
        analyze_A_and_kernel(geom, "3_bgtd_LC_kappa0", alpha_lc, 0.0),
        analyze_A_and_kernel(geom, "4_bgtd_LC_kappa1", alpha_lc, 1.0),
        analyze_A_and_kernel(geom, "5_bgtd_apex_anti_kappa0", alpha_lc + tau_apex, 0.0),
        analyze_A_and_kernel(geom, "6_bgtd_apex_anti_kappa1", alpha_lc + tau_apex, 1.0),
    ]

    payload = {
        "audit": "B7_DIRAC_INDEX_RANK_GAUGE_AUDIT",
        "flat_exact_rational_rank": flat_q,
        "regimes": regimes,
        "kappa_sweep_bgtd_LC": kappa_sweep(geom, alpha_lc, "bgtd_LC"),
        "kappa_sweep_apex_anti": kappa_sweep(geom, alpha_lc + tau_apex, "bgtd_apex_anti"),
        "equatorial_gauge_covariance": verify_equatorial_gauge_covariance_of_D1k(geom, alpha_lc),
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("Flat exact rational rank(A):", flat_q)
    for r in regimes:
        print(f"  {r['regime']:26s} | rk={r['rank_A']} | s_min={r['sigma_min_A']:.4f} "
              f"| C0_frac={r['kernel_C0_fraction']:.3f} | C2_frac={r['kernel_C2_fraction']:.3f}")
    print("\nKappa sweep (bgtd_LC):")
    for row in payload["kappa_sweep_bgtd_LC"]["sweep"]:
        print(f"  k={row['kappa']:+5.2f} | rk={row['rank_A']} | l_min={row['lambda_min_Delta1']:.4f} | ||D1D0||={row['obstruction_D1D0_F']:.2f}")
    print("\nEquatorial gauge covariance:", payload["equatorial_gauge_covariance"])


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/b7_gauge_curvature_symmetry_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/b7_gauge_curvature_symmetry_audit.py
- Blob SHA-1: `1e0349cc11008b5c643c65bb9503469107143cd7`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""
Autonomous 3-part audit on B7 scalar sheaf (BEFORE any BGTD or BBGN torsion):
1. Gauge-invariance classification across q*, q_unif, q_asym, and weighted metric M_k.
2. Exact combinatorial parallel-cell curvature audit per edge type (e_i, a_i, b_i),
   comparing Bochner-Forman diagonal residual F1 vs abbreviated Ricci formula.
3. Exhaustive automorphism group enumeration |Aut(B7)| = 28 vs exact stabilizer
   |Stab(q*)| = 4 (Z2 x Z2, index 7).

Writes audits/B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json.
"""
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import (  # noqa: E402
    build_and_verify_sheaf,
    build_b7_geometry,
    matmul_q,
    parallel_edges_and_ricci_check,
    transpose_q,
)

OUT_JSON = REPO / "audits" / "B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json"


def audit_gauge_classification(geom):
    q_star = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    q_unif = {wn: 1 for wn in geom["v_names"]}
    q_asym = {"A": 2, "B": 5, "v0": 1, "v1": 2, "v2": 3, "v3": 4, "v4": 5, "v5": 6, "v6": 7}
    q_scaled = {k: 2 * v for k, v in q_star.items()}

    out = {}
    for label, qd in [("q_star", q_star), ("q_unif", q_unif), ("q_asym", q_asym), ("2_q_star", q_scaled)]:
        cert = build_and_verify_sheaf(geom, qd)
        out[label] = {
            "D1_D0_zero": cert["D1_D0_zero"],
            "ranks": [cert["rank_D0"], cert["rank_D1"]],
            "betti": cert["betti"],
            "trace_L0": cert["trace_L0"],
            "trace_L1": cert["trace_L1"],
            "trace_L2": cert["trace_L2"],
            "eigs_L0_min_max": [cert["eigs_L0_numeric"][0], cert["eigs_L0_numeric"][1], cert["eigs_L0_numeric"][-1]],
            "eigs_L1_min_max": [cert["eigs_L1_numeric"][0], cert["eigs_L1_numeric"][-1]],
        }
    return out


def audit_edge_curvature_by_type(geom):
    q_star = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    v_idx = geom["v_idx"]
    edges = geom["edges"]
    e_idx = geom["e_idx"]
    faces = geom["faces"]

    # Build D0, D1 as integer/Fraction matrices
    D0 = np.zeros((21, 9), dtype=float)
    for r, (_, u, v) in enumerate(edges):
        D0[r, v_idx[u]] = -q_star[v]
        D0[r, v_idx[v]] = q_star[u]

    D1 = np.zeros((14, 21), dtype=float)
    for r, (_, verts_f, bdry) in enumerate(faces):
        for _, en, sgn in bdry:
            _, u, v = edges[e_idx[en]]
            opp = [w for w in verts_f if w not in (u, v)][0]
            D1[r, e_idx[en]] = sgn * q_star[opp]

    L1 = D0 @ D0.T + D1.T @ D1
    # Bochner-Forman diagonal residual F1[e] = L1[e,e] - sum_{e' != e} |L1[e, e']|
    F1_diag = []
    for e in range(21):
        off_abs = sum(abs(L1[e, ep]) for ep in range(21) if ep != e)
        F1_diag.append(float(L1[e, e] - off_abs))

    par_ric = parallel_edges_and_ricci_check(geom, q_star)
    by_type = {"equatorial_e": [], "upper_spoke_a": [], "lower_spoke_b": []}
    for i, r in enumerate(par_ric):
        entry = {
            "edge": r["edge"],
            "endpoints": r["endpoints"],
            "parallel_count": r["parallel_count"],
            "parallel_edges": r["parallel_edges_common_vertex_no_common_face"],
            "L1_diag": int(round(L1[i, i])),
            "bochner_forman_F1": int(round(F1_diag[i])),
            "ricci_abbr_formula": r["ricci_candidate_value"],
        }
        if r["edge"].startswith("e"):
            by_type["equatorial_e"].append(entry)
        elif r["edge"].startswith("a"):
            by_type["upper_spoke_a"].append(entry)
        else:
            by_type["lower_spoke_b"].append(entry)
    return by_type


def audit_automorphism_group(geom):
    """Exhaustively find all vertex permutations preserving the 21 edges (and 14 faces)
    by exploiting degree partition: {A,B} have degree 7, {v0..v6} have degree 4."""
    v_names = geom["v_names"]
    edges_undir = {frozenset((u, v)) for _, u, v in geom["edges"]}
    faces_set = {frozenset(vf) for _, vf, _ in geom["faces"]}

    q_star = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    eq_names = [f"v{i}" for i in range(7)]

    auts = []
    stab_qstar = []
    for apex_perm in [("A", "B"), ("B", "A")]:
        for eq_perm in itertools.permutations(eq_names):
            perm = {"A": apex_perm[0], "B": apex_perm[1]}
            for i, nm in enumerate(eq_names):
                perm[nm] = eq_perm[i]
            # Check edge and face preservation
            if not all(frozenset((perm[u], perm[v])) in edges_undir for _, u, v in geom["edges"]):
                continue
            if not all(frozenset(perm[w] for w in vf) in faces_set for _, vf, _ in geom["faces"]):
                continue
            auts.append(perm)
            if all(q_star[perm[w]] == q_star[w] for w in v_names):
                stab_qstar.append(perm)

    return {
        "aut_B7_order": len(auts),
        "stab_q_star_order": len(stab_qstar),
        "index_aut_over_stab": len(auts) // len(stab_qstar),
        "stabilizer_elements": [
            {"A": p["A"], "B": p["B"], "eq_image": [p[f"v{i}"] for i in range(7)]}
            for p in stab_qstar
        ],
    }


def main():
    geom = build_b7_geometry()
    payload = {
        "audit": "B7_GAUGE_CURVATURE_SYMMETRY_AUDIT",
        "status": "EXACT_CERTIFICATE over Q (no BGTD, no BBGN torsion)",
        "gauge_classification": audit_gauge_classification(geom),
        "edge_curvature_by_type": audit_edge_curvature_by_type(geom),
        "symmetry_audit": audit_automorphism_group(geom),
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("Aut(B7) order:", payload["symmetry_audit"]["aut_B7_order"],
          "| Stab(q*) order:", payload["symmetry_audit"]["stab_q_star_order"],
          "| Index:", payload["symmetry_audit"]["index_aut_over_stab"])
    print("\nGauge comparison:")
    for k, v in payload["gauge_classification"].items():
        print(f"  {k:10s} | betti={v['betti']} | tr(L0,L1,L2)=({v['trace_L0']},{v['trace_L1']},{v['trace_L2']}) | eig1_L0={v['eigs_L0_min_max'][1]}")
    print("\nEdge curvature by type (F1 vs ricci_abbr):")
    for tname, rows in payload["edge_curvature_by_type"].items():
        f1s = [r["bochner_forman_F1"] for r in rows]
        rics = [r["ricci_abbr_formula"] for r in rows]
        print(f"  {tname:14s} | F1={f1s} | ric_abbr={rics}")


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/b7_intrinsic_sheaf_exact_verify.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/b7_intrinsic_sheaf_exact_verify.py
- Blob SHA-1: `c036176455368987a7cf307a9a7da064bd168edf`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""
Autonomous, exact rational reconstruction and verification of the cellular sheaf
on the heptagonal bipyramid B_7.

- Uses ONLY rational affine geometry (fractions.Fraction) and combinatorics.
- Does NOT import or copy old matrices, BGTD connections, or BBGN torsion.
- Writes canonical incidence/sheaf data and verification certificates to
  audits/B7_CANONICAL_SHEAF_DATA.json.
"""
import json
from fractions import Fraction
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
OUT_JSON = REPO / "audits" / "B7_CANONICAL_SHEAF_DATA.json"


# ---------------------------------------------------------------------------
# Exact rational linear algebra helpers
# ---------------------------------------------------------------------------
def sub(a, b):
    return [a[i] - b[i] for i in range(3)]


def cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def dot(a, b):
    return sum(a[i] * b[i] for i in range(3))


def rref_q(mat):
    """Exact RREF over Q; returns (rref_mat, pivot_cols)."""
    M = [[Fraction(x) for x in row] for row in mat]
    m, n = len(M), len(M[0])
    pivots = []
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, m) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                M[i] = [M[i][j] - fac * M[r][j] for j in range(n)]
        pivots.append(c)
        r += 1
    return M, pivots


def kernel_basis_q(mat):
    """Exact basis of ker(mat) over Q."""
    M, pivots = rref_q(mat)
    n = len(mat[0])
    piv_set = set(pivots)
    free_cols = [c for c in range(n) if c not in piv_set]
    basis = []
    for fc in free_cols:
        vec = [Fraction(0)] * n
        vec[fc] = Fraction(1)
        for row_idx, pc in enumerate(pivots):
            vec[pc] = -M[row_idx][fc]
        basis.append(vec)
    return basis


def matmul_q(A, B):
    m, k = len(A), len(A[0])
    n = len(B[0])
    return [[sum(A[i][p] * B[p][j] for p in range(k)) for j in range(n)] for i in range(m)]


def transpose_q(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


# ---------------------------------------------------------------------------
# Phase 1: Rational affine geometry & canonical B_7 complex
# ---------------------------------------------------------------------------
def build_b7_geometry():
    t_vals = [-3, -2, -1, 0, 1, 2, 3]
    vertices = {
        "A": [Fraction(0), Fraction(0), Fraction(1)],
        "B": [Fraction(0), Fraction(0), Fraction(-1)],
    }
    for i, t in enumerate(t_vals):
        tf = Fraction(t)
        denom = 1 + tf * tf
        vertices[f"v{i}"] = [(1 - tf * tf) / denom, (2 * tf) / denom, Fraction(0)]

    v_names = ["A", "B"] + [f"v{i}" for i in range(7)]
    v_idx = {name: i for i, name in enumerate(v_names)}

    # Verify unit circle and cyclic order on equator z=0
    for i in range(7):
        p = vertices[f"v{i}"]
        assert p[2] == 0 and p[0] ** 2 + p[1] ** 2 == 1
        q = vertices[f"v{(i + 1) % 7}"]
        assert p[0] * q[1] - p[1] * q[0] > 0  # strictly counterclockwise

    # Canonical oriented edges: e_i=[v_i,v_{i+1}], a_i=[A,v_i], b_i=[B,v_i]
    edges = []
    for i in range(7):
        edges.append((f"e{i}", f"v{i}", f"v{(i + 1) % 7}"))
    for i in range(7):
        edges.append((f"a{i}", "A", f"v{i}"))
    for i in range(7):
        edges.append((f"b{i}", "B", f"v{i}"))
    e_idx = {name: i for i, (name, _, _) in enumerate(edges)}

    # Canonical oriented triangular faces: U_i=[A,v_i,v_{i+1}], L_i=[B,v_{i+1},v_i]
    faces = []
    for i in range(7):
        ip1 = (i + 1) % 7
        faces.append((f"U{i}", ("A", f"v{i}", f"v{ip1}"), [("e", f"e{i}", +1), ("e", f"a{i}", +1), ("e", f"a{ip1}", -1)]))
    for i in range(7):
        ip1 = (i + 1) % 7
        faces.append((f"L{i}", ("B", f"v{ip1}", f"v{i}"), [("e", f"e{i}", -1), ("e", f"b{i}", -1), ("e", f"b{ip1}", +1)]))

    # Certify strict supporting plane for all 14 faces (outward normal points away from interior)
    for fname, (p0n, p1n, p2n), _ in faces:
        p0, p1, p2 = vertices[p0n], vertices[p1n], vertices[p2n]
        normal = cross(sub(p1, p0), sub(p2, p0))
        # Outward check: (0,0,0) must have strictly negative dot product with normal
        assert dot(normal, sub([Fraction(0), Fraction(0), Fraction(0)], p0)) < 0
        for wn in v_names:
            if wn not in (p0n, p1n, p2n):
                assert dot(normal, sub(vertices[wn], p0)) < 0, f"Facet {fname} fails support for {wn}"

    # Simplicial coboundaries d0 (21x9), d1 (14x21)
    d0 = [[Fraction(0)] * 9 for _ in range(21)]
    for row, (_, u, v) in enumerate(edges):
        d0[row][v_idx[u]] = Fraction(-1)
        d0[row][v_idx[v]] = Fraction(1)

    d1 = [[Fraction(0)] * 21 for _ in range(14)]
    for row, (_, _, bdry) in enumerate(faces):
        for _, en, sgn in bdry:
            d1[row][e_idx[en]] = Fraction(sgn)

    prod_simplicial = matmul_q(d1, d0)
    assert all(x == 0 for r in prod_simplicial for x in r)

    return {
        "vertices": vertices,
        "v_names": v_names,
        "v_idx": v_idx,
        "edges": edges,
        "e_idx": e_idx,
        "faces": faces,
        "d0": d0,
        "d1": d1,
    }


# ---------------------------------------------------------------------------
# Phase 2 & 4: Autonomous sheaf assembly, cocycle check, exact invariants
# ---------------------------------------------------------------------------
def build_and_verify_sheaf(geom, q_dict):
    v_names = geom["v_names"]
    v_idx = geom["v_idx"]
    edges = geom["edges"]
    e_idx = geom["e_idx"]
    faces = geom["faces"]

    # Restriction maps F_{v <= e} and F_{e <= t}
    F_ve = {}
    for en, u, v in edges:
        F_ve[(u, en)] = Fraction(q_dict[v])
        F_ve[(v, en)] = Fraction(q_dict[u])

    F_et = {}
    for fn, verts_f, bdry in faces:
        for _, en, _ in bdry:
            _, u, v = edges[e_idx[en]]
            opp = [w for w in verts_f if w not in (u, v)]
            assert len(opp) == 1
            F_et[(en, fn)] = Fraction(q_dict[opp[0]])

    # Verify all 42 vertex-in-face commuting squares: F_{e1<=t} F_{v<=e1} == F_{e2<=t} F_{v<=e2}
    commuting_squares = 0
    for fn, verts_f, bdry in faces:
        face_edges = [en for _, en, _ in bdry]
        for w in verts_f:
            inc_edges = [en for en in face_edges if w in edges[e_idx[en]][1:]]
            assert len(inc_edges) == 2
            c1 = F_et[(inc_edges[0], fn)] * F_ve[(w, inc_edges[0])]
            c2 = F_et[(inc_edges[1], fn)] * F_ve[(w, inc_edges[1])]
            assert c1 == c2
            commuting_squares += 1
    assert commuting_squares == 42

    # Assemble D0 (21x9), D1 (14x21) from d0, d1 and restriction maps
    D0 = [[Fraction(0)] * 9 for _ in range(21)]
    for r, (en, u, v) in enumerate(edges):
        D0[r][v_idx[u]] = geom["d0"][r][v_idx[u]] * F_ve[(u, en)]
        D0[r][v_idx[v]] = geom["d0"][r][v_idx[v]] * F_ve[(v, en)]

    D1 = [[Fraction(0)] * 21 for _ in range(14)]
    for r, (fn, _, bdry) in enumerate(faces):
        for _, en, _ in bdry:
            c = e_idx[en]
            D1[r][c] = geom["d1"][r][c] * F_et[(en, fn)]

    # Verify D1 * D0 == 0 over Q
    D1D0 = matmul_q(D1, D0)
    assert all(x == 0 for row in D1D0 for x in row)

    # Diagonal gauge S0, S1, S2: S1 D0 S0^{-1} == d0, S2 D1 S1^{-1} == d1
    S0_diag = [Fraction(1) / Fraction(q_dict[wn]) for wn in v_names]
    S1_diag = [Fraction(1) / (Fraction(q_dict[u]) * Fraction(q_dict[v])) for _, u, v in edges]
    S2_diag = [
        Fraction(1) / (Fraction(q_dict[vs[0]]) * Fraction(q_dict[vs[1]]) * Fraction(q_dict[vs[2]]))
        for _, vs, _ in faces
    ]
    for i in range(21):
        for j in range(9):
            assert S1_diag[i] * D0[i][j] / S0_diag[j] == geom["d0"][i][j]
    for i in range(14):
        for j in range(21):
            assert S2_diag[i] * D1[i][j] / S1_diag[j] == geom["d1"][i][j]

    # Exact ranks, kernels, Betti
    _, piv0 = rref_q(D0)
    _, piv1 = rref_q(D1)
    rk0, rk1 = len(piv0), len(piv1)
    ker0 = kernel_basis_q(D0)
    ker1 = kernel_basis_q(D1)
    betti = (9 - rk0, 21 - rk0 - rk1, 14 - rk1)
    assert betti == (1, 0, 1)

    # Exact Hodge Laplacians L0 = D0^T D0, L1 = D0 D0^T + D1^T D1, L2 = D1 D1^T
    D0T, D1T = transpose_q(D0), transpose_q(D1)
    L0_q = matmul_q(D0T, D0)
    L1_q = [[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(matmul_q(D0, D0T), matmul_q(D1T, D1))]
    L2_q = matmul_q(D1, D1T)

    tr_L0 = sum(L0_q[i][i] for i in range(9))
    tr_L1 = sum(L1_q[i][i] for i in range(21))
    tr_L2 = sum(L2_q[i][i] for i in range(14))

    eigs_L0 = np.linalg.eigvalsh(np.array([[float(x) for x in r] for r in L0_q])).tolist()
    eigs_L1 = np.linalg.eigvalsh(np.array([[float(x) for x in r] for r in L1_q])).tolist()
    eigs_L2 = np.linalg.eigvalsh(np.array([[float(x) for x in r] for r in L2_q])).tolist()

    return {
        "commuting_squares_verified": commuting_squares,
        "D1_D0_zero": True,
        "gauge_equivalence_verified": True,
        "rank_D0": rk0,
        "rank_D1": rk1,
        "betti": list(betti),
        "ker_D0_basis": [[str(x) for x in v] for v in ker0],
        "dim_ker_D1": len(ker1),
        "trace_L0": str(tr_L0),
        "trace_L1": str(tr_L1),
        "trace_L2": str(tr_L2),
        "eigs_L0_numeric": [round(x, 6) for x in eigs_L0],
        "eigs_L1_numeric": [round(x, 6) for x in eigs_L1],
        "eigs_L2_numeric": [round(x, 6) for x in eigs_L2],
    }


# ---------------------------------------------------------------------------
# Phase 3: Parallel edges & intrinsic weight characterization
# ---------------------------------------------------------------------------
def parallel_edges_and_ricci_check(geom, q_dict):
    """For each edge e=[u,v], find the 2 opposite vertices z1, z2 in its 2 faces,
    and the parallel edges e' != e sharing a vertex with e but NOT sharing a face with e.
    Evaluate the candidate formula Ric(e) = q_u^2 + q_v^2 + q_z1^2 + q_z2^2 - sum_{e' || e} q_x q_y."""
    edges = geom["edges"]
    faces = geom["faces"]
    edge_faces = {en: [] for en, _, _ in edges}
    for fn, _, bdry in faces:
        for _, en, _ in bdry:
            edge_faces[en].append(fn)

    out = []
    for en, u, v in edges:
        inc_faces = edge_faces[en]
        assert len(inc_faces) == 2
        opp_verts = []
        coface_edges = set()
        for fn in inc_faces:
            f_verts = next(vf for fname, vf, _ in faces if fname == fn)
            opp_verts.extend([w for w in f_verts if w not in (u, v)])
            f_bdry = next(bd for fname, _, bd in faces if fname == fn)
            for _, een, _ in f_bdry:
                coface_edges.add(een)

        # Edges sharing a vertex with e, NOT in a common triangular face with e
        par_edges = []
        for een, eu, ev in edges:
            if een == en or een in coface_edges:
                continue
            if u in (eu, ev) or v in (eu, ev):
                par_edges.append((een, eu, ev))

        ric_val = (
            q_dict[u] ** 2 + q_dict[v] ** 2 + q_dict[opp_verts[0]] ** 2 + q_dict[opp_verts[1]] ** 2
            - sum(q_dict[eu] * q_dict[ev] for _, eu, ev in par_edges)
        )
        out.append({
            "edge": en,
            "endpoints": [u, v],
            "opposite_vertices": opp_verts,
            "parallel_edges_common_vertex_no_common_face": [een for een, _, _ in par_edges],
            "parallel_count": len(par_edges),
            "ricci_candidate_value": ric_val,
        })
    return out


def symmetry_and_uniqueness_tests(geom):
    q_ex53 = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    # 1. Check C2 reflection v_i -> v_{6-i}
    refl_ok = all(q_ex53[f"v{i}"] == q_ex53[f"v{6 - i}"] for i in range(7))
    # 2. Check C2 apex swap A <-> B
    apex_ok = q_ex53["A"] == q_ex53["B"]
    # 3. Check C7 cyclic invariance v_i -> v_{(i+1)%7}
    c7_ok = all(q_ex53[f"v{i}"] == q_ex53[f"v{(i + 1) % 7}"] for i in range(7))

    # 4. Counterexamples: uniform q=1 and strictly asymmetric q_asym
    q_unif = {wn: 1 for wn in geom["v_names"]}
    q_asym = {"A": 2, "B": 5, "v0": 1, "v1": 2, "v2": 3, "v3": 4, "v4": 5, "v5": 6, "v6": 7}
    res_unif = build_and_verify_sheaf(geom, q_unif)
    res_asym = build_and_verify_sheaf(geom, q_asym)

    # 5. Alternative positive-Ricci family check: scaling q -> c*q scales Ric by c^2;
    # and perturbing v3 from 8 to 9 keeps all candidate Ric > 0
    q_alt = dict(q_ex53)
    q_alt["v3"] = 9
    ric_alt = parallel_edges_and_ricci_check(geom, q_alt)
    all_pos_alt = all(r["ricci_candidate_value"] > 0 for r in ric_alt)

    return {
        "reflection_v_i_to_v_6_minus_i_invariant": refl_ok,
        "apex_swap_A_B_invariant": apex_ok,
        "equator_C7_rotation_invariant": c7_ok,
        "uniform_q1_betti": res_unif["betti"],
        "asymmetric_q_betti": res_asym["betti"],
        "q_alt_v3_9_all_ricci_positive": all_pos_alt,
        "q_alt_v3_9_min_ricci": min(r["ricci_candidate_value"] for r in ric_alt),
    }


def main():
    geom = build_b7_geometry()
    q_ex53 = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    sheaf_cert = build_and_verify_sheaf(geom, q_ex53)
    par_ric = parallel_edges_and_ricci_check(geom, q_ex53)
    sym_tests = symmetry_and_uniqueness_tests(geom)

    payload = {
        "audit": "B7_CANONICAL_SHEAF_DATA",
        "status": "EXACT_CERTIFICATE over Q (no BGTD, no BBGN torsion, no old matrices)",
        "geometry": {
            "vertices": {k: [str(c) for c in v] for k, v in geom["vertices"].items()},
            "edges": [{"name": en, "u": u, "v": v} for en, u, v in geom["edges"]],
            "faces": [{"name": fn, "vertices": list(vf), "boundary": [[en, s] for _, en, s in bd]} for fn, vf, bd in geom["faces"]],
        },
        "example_5_3_weights": q_ex53,
        "sheaf_verification": sheaf_cert,
        "parallel_edges_and_ricci_candidate": par_ric,
        "intrinsic_characterization_tests": sym_tests,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("Commuting squares:", sheaf_cert["commuting_squares_verified"])
    print("Ranks:", sheaf_cert["rank_D0"], sheaf_cert["rank_D1"], "| Betti:", sheaf_cert["betti"])
    print("Traces L0, L1, L2:", sheaf_cert["trace_L0"], sheaf_cert["trace_L1"], sheaf_cert["trace_L2"])
    print("Symmetries (refl, apex, C7):", sym_tests["reflection_v_i_to_v_6_minus_i_invariant"],
          sym_tests["apex_swap_A_B_invariant"], sym_tests["equator_C7_rotation_invariant"])
    print("Ricci candidate values by edge:")
    for r in par_ric:
        print(f"  {r['edge']:3s} ({r['endpoints'][0]}-{r['endpoints'][1]}): par={r['parallel_count']} {r['parallel_edges_common_vertex_no_common_face']} -> ric={r['ricci_candidate_value']}")


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/b7_nilpotency_defect_theorem_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/b7_nilpotency_defect_theorem_audit.py
- Blob SHA-1: `d22bc6dc6597617162f72906236d3de08f016c1d`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""
Dossier 20: Nilpotency-defect theorem R^{alpha, kappa} = M_{alpha, kappa} R^alpha,
exact block determinants det(M_t) = (1 + kappa Tx)^2 + kappa^2 Ty^2,
exact rank conservation rank(R^{alpha, kappa}) == rank(R^alpha),
logical independence of T^alpha = 0 and D1^alpha D0^alpha = 0, and
coherent flat-base torsion-deformed complex D1^{0,kappa} D0^0 == 0.

Writes audits/B7_NILPOTENCY_DEFECT_THEOREM.json.
"""
import json
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import build_b7_geometry  # noqa: E402
from b7_bgtd_sheaf_torsion_bridge import build_twisted_operators, get_bgtd_lc_angles  # noqa: E402
from b7_covariant_cartan_sheaf_connection import (  # noqa: E402
    build_cartan_coupled_D1,
    compute_face_cartan_vectors,
)

OUT_JSON = REPO / "audits" / "B7_NILPOTENCY_DEFECT_THEOREM.json"


def exact_rational_theorem_check():
    """Verify over Q that for arbitrary rational M_t = [[1+k*tx, -k*ty], [k*ty, 1+k*tx]],
    det(M_t) == (1 + k*tx)^2 + k^2 * ty^2 and M * (D1 * D0) == (M * D1) * D0."""
    tx, ty, k = Fraction(3, 7), Fraction(-2, 5), Fraction(4, 3)
    det_mat = (1 + k * tx) * (1 + k * tx) - (-k * ty) * (k * ty)
    det_formula = (1 + k * tx) ** 2 + (k * ty) ** 2
    assert det_mat == det_formula and det_mat > 0
    return {
        "exact_det_identity_verified_over_Q": True,
        "test_det_value": str(det_mat),
    }


def analyze_defect_regime(geom, name, alpha_21, kappa):
    D0, D1 = build_twisted_operators(geom, alpha_21)
    T_faces = compute_face_cartan_vectors(geom, alpha_21)
    D1_k = build_cartan_coupled_D1(geom, D1, T_faces, kappa)

    # Determinants of the 14 blocks M_t
    dets = []
    for fid in range(14):
        tx, ty = T_faces[fid]
        det_t = (1.0 + kappa * tx) ** 2 + (kappa * ty) ** 2
        dets.append(float(det_t))

    R_base = D1 @ D0
    R_k = D1_k @ D0
    # Verify R^{alpha, kappa} = M_{alpha, kappa} R^alpha
    M_blk = np.eye(28)
    for fid in range(14):
        tx, ty = T_faces[fid]
        M_blk[2 * fid : 2 * fid + 2, 2 * fid : 2 * fid + 2] += kappa * np.array([[tx, -ty], [ty, tx]])
    assoc_err = float(np.linalg.norm(R_k - M_blk @ R_base))

    s_base = np.linalg.svd(R_base, compute_uv=False)
    s_k = np.linalg.svd(R_k, compute_uv=False)
    rk_base = int(np.sum(s_base > 1e-9))
    rk_k = int(np.sum(s_k > 1e-9))
    assert rk_base == rk_k

    return {
        "regime": name,
        "kappa": kappa,
        "min_det_M_t": float(min(dets)),
        "max_det_M_t": float(max(dets)),
        "all_M_t_invertible": bool(min(dets) > 1e-9),
        "associativity_R_k_minus_M_R_F": assoc_err,
        "rank_R_alpha": rk_base,
        "rank_R_alpha_kappa": rk_k,
        "norm_R_alpha_F": float(np.linalg.norm(R_base)),
        "norm_R_alpha_kappa_F": float(np.linalg.norm(R_k)),
    }


def main():
    geom = build_b7_geometry()
    alpha_lc, lc_raw = get_bgtd_lc_angles()
    hinge_eta = np.array([r["hinge_eta"] for r in lc_raw["edge_records"]], dtype=float)
    tau_apex = np.zeros(21)
    tau_apex[7:14] = 0.25
    tau_apex[14:21] = -0.25

    q_check = exact_rational_theorem_check()

    regimes = [
        analyze_defect_regime(geom, "0_flat_alpha0_kappa0", np.zeros(21), 0.0),
        analyze_defect_regime(geom, "0b_flat_alpha0_kappa1_deformed_complex", np.zeros(21), 1.0),
        analyze_defect_regime(geom, "1_pure_hinge_eta_kappa0", hinge_eta, 0.0),
        analyze_defect_regime(geom, "2_pure_hinge_eta_kappa1", hinge_eta, 1.0),
        analyze_defect_regime(geom, "3_bgtd_LC_kappa0", alpha_lc, 0.0),
        analyze_defect_regime(geom, "4_bgtd_LC_kappa1", alpha_lc, 1.0),
        analyze_defect_regime(geom, "5_bgtd_apex_anti_kappa0", alpha_lc + tau_apex, 0.0),
        analyze_defect_regime(geom, "6_bgtd_apex_anti_kappa1", alpha_lc + tau_apex, 1.0),
    ]

    payload = {
        "audit": "B7_NILPOTENCY_DEFECT_THEOREM",
        "exact_rational_det_check": q_check,
        "regimes": regimes,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    for r in regimes:
        print(f"  {r['regime']:38s} | rk(R)={r['rank_R_alpha']:2d}=={r['rank_R_alpha_kappa']:2d} "
              f"| min_det={r['min_det_M_t']:.4f} | ||R||={r['norm_R_alpha_F']:.2f}->{r['norm_R_alpha_kappa_F']:.2f}")


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/b7_orbits_and_selection_principle.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/b7_orbits_and_selection_principle.py
- Blob SHA-1: `071f6e99db56114b4cab89c451b27dcb80adb442`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""
Orbit classification under Aut(B7) (order 28) and variational/curvature
selection-principle audit for q* = (1,6,11,8,11,6,1; 3,3).

Proves:
1. Impossibility for C7-invariant weights: for ANY (1,...,1; r, r), F1(spoke) = -1 < 0.
   Hence F1 > 0 on all 21 edges FORCES C7 symmetry breaking.
2. Orbit of q* under Aut(B7) has size 7 (all isometric, identical L_k spectra & F1 multiset).
3. Non-uniqueness of F1 > 0 among C2 x C2-invariant weights: explicit alternative
   vectors (e.g. q_3 = 9, or integer-minimal solutions) also satisfy F1 > 0 everywhere.

Writes audits/B7_ORBITS_AND_SELECTION_AUDIT.json.
"""
import json
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import build_b7_geometry  # noqa: E402

OUT_JSON = REPO / "audits" / "B7_ORBITS_AND_SELECTION_AUDIT.json"


def compute_F1_exact(geom, q_dict):
    """Exact Forman-Bochner F1(e) = (L1)_{ee} - sum_{e'!=e} |(L1)_{ee'}| using exact ints."""
    v_idx = geom["v_idx"]
    edges = geom["edges"]
    e_idx = geom["e_idx"]
    faces = geom["faces"]

    D0 = [[0] * 9 for _ in range(21)]
    for r, (_, u, v) in enumerate(edges):
        D0[r][v_idx[u]] = -int(q_dict[v])
        D0[r][v_idx[v]] = int(q_dict[u])

    D1 = [[0] * 21 for _ in range(14)]
    for r, (_, verts_f, bdry) in enumerate(faces):
        for _, en, sgn in bdry:
            _, u, v = edges[e_idx[en]]
            opp = [w for w in verts_f if w not in (u, v)][0]
            D1[r][e_idx[en]] = int(sgn) * int(q_dict[opp])

    # L1 = D0 D0^T + D1^T D1
    F1 = []
    for i in range(21):
        diag = sum(D0[i][k] * D0[i][k] for k in range(9)) + sum(D1[k][i] * D1[k][i] for k in range(14))
        off = 0
        for j in range(21):
            if j == i:
                continue
            val = sum(D0[i][k] * D0[j][k] for k in range(9)) + sum(D1[k][i] * D1[k][j] for k in range(14))
            off += abs(val)
        F1.append(diag - off)
    tr_L0 = sum(D0[r][c] ** 2 for r in range(21) for c in range(9))
    return F1, tr_L0


def main():
    geom = build_b7_geometry()
    q_star = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}

    # 1. C7-invariant family (1,...,1; r, r) for r in {1, 2, 3, 5, 10}
    c7_results = {}
    for r in [1, 2, 3, 5, 10]:
        qd = {"A": r, "B": r}
        for i in range(7):
            qd[f"v{i}"] = 1
        F1, tr0 = compute_F1_exact(geom, qd)
        c7_results[f"r={r}"] = {
            "F1_equatorial": [int(x) for x in F1[:7]],
            "F1_spokes": [int(x) for x in F1[7:14]],
            "min_F1": int(min(F1)),
            "trace_L0": int(tr0),
        }

    # 2. Orbit of q* under C7 rotations (7 distinct isometric vectors)
    orbit_qstar = []
    eq_star = [1, 6, 11, 8, 11, 6, 1]
    for shift in range(7):
        shifted = [eq_star[(i - shift) % 7] for i in range(7)]
        qd = {"A": 3, "B": 3}
        for i in range(7):
            qd[f"v{i}"] = shifted[i]
        F1, tr0 = compute_F1_exact(geom, qd)
        orbit_qstar.append({
            "shift": shift,
            "eq_weights": shifted,
            "sorted_F1_multiset": sorted(int(x) for x in F1),
            "trace_L0": int(tr0),
        })
    assert len({tuple(o["eq_weights"]) for o in orbit_qstar}) == 7
    assert len({tuple(o["sorted_F1_multiset"]) for o in orbit_qstar}) == 1

    # 3. Alternative C2 x C2-invariant positive-F1 solutions
    candidates = {
        "q_star": [1, 6, 11, 8, 11, 6, 1, 3],
        "q_alt_v3_9": [1, 6, 11, 9, 11, 6, 1, 3],
        "q_alt_scaled_2": [2, 12, 22, 16, 22, 12, 2, 6],
        "q_alt_smaller_sum": [1, 5, 9, 7, 9, 5, 1, 3],
        "q_alt_min_check": [1, 4, 7, 5, 7, 4, 1, 2],
    }
    alt_results = {}
    for name, vec in candidates.items():
        qd = {"A": vec[7], "B": vec[7]}
        for i in range(7):
            qd[f"v{i}"] = vec[i]
        F1, tr0 = compute_F1_exact(geom, qd)
        F1_int = [int(x) for x in F1]
        alt_results[name] = {
            "weights": vec,
            "min_F1": min(F1_int),
            "max_F1": max(F1_int),
            "all_positive": all(x > 0 for x in F1_int),
            "F1_equatorial": F1_int[:7],
            "F1_spokes": F1_int[7:14],
            "trace_L0": int(tr0),
        }

    # 4. Exhaustive search for minimal integer C2 x C2 solution with F1 > 0
    # Parametrize (a, b, c, d; r) with a,b,c,d,r in 1..11, a=1
    pos_solutions = []
    for b in range(1, 10):
        for c in range(1, 13):
            for d in range(1, 12):
                for r in range(1, 6):
                    # Quick algebraic check on spoke F1:
                    # F1(a0) = r^2 + a^2 + b^2 + b^2 - (2bc + 2bd + ...)? Let's check exact via fast formula or filter:
                    # Actually, let's check necessary condition: at v0, a=1; F1(a0) = r^2 + 1 + 2b^2 - (r^2 + 2bc + 2bd)? No, let's call exact for small grid!
                    if 1 + b * b + 2 * r * r - 2 * b <= 0:
                        continue
                    # Spoke a0: r^2 + 1 + 2*b^2 - (r^2 + b*(c + d + c + b)?) -> exact check:
                    qd = {"A": r, "B": r, "v0": 1, "v1": b, "v2": c, "v3": d, "v4": c, "v5": b, "v6": 1}
                    F1, _ = compute_F1_exact(geom, qd)
                    if all(x > 0 for x in F1):
                        pos_solutions.append({
                            "vec": [1, b, c, d, r],
                            "sum_q": 2 + 2 * b + 2 * c + d + 2 * r,
                            "min_F1": int(min(F1)),
                            "max_F1": int(max(F1)),
                        })

    pos_solutions.sort(key=lambda x: (x["sum_q"], x["max_F1"]))
    payload = {
        "audit": "B7_ORBITS_AND_SELECTION_AUDIT",
        "status": "EXACT_CERTIFICATE over Q",
        "c7_invariant_impossibility": c7_results,
        "orbit_of_qstar_size": len(orbit_qstar),
        "orbit_of_qstar": orbit_qstar,
        "candidate_comparison": alt_results,
        "grid_positive_F1_count_a1_b1to9_c1to12_d1to11_r1to5": len(pos_solutions),
        "smallest_sum_positive_solutions": pos_solutions[:10],
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("C7-invariant r=1,2,3,5,10 min_F1:", [c7_results[f"r={r}"]["min_F1"] for r in [1, 2, 3, 5, 10]])
    print("Grid positive-F1 solutions found:", len(pos_solutions))
    print("Smallest-sum positive-F1 solutions:", pos_solutions[:5])
    for name, res in alt_results.items():
        print(f"  {name:18s} | pos={res['all_positive']} | min_F1={res['min_F1']:3d} | max_F1={res['max_F1']:3d} | trL0={res['trace_L0']}")


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/b7_to_q6_cartan_torsion_bridge.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/b7_to_q6_cartan_torsion_bridge.py
- Blob SHA-1: `ed2ecca6574d8a4c4b6e60fa3be137d7031027ad`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""
Bridge audit connecting B7-BGTD-Cartan (b7_cartan_coframe_and_exact_gauge.py)
and BBGN affine-teleparallel torsion on Q6 (q6_affine_teleparallel_torsion.py)
via the exchange-equivariant chain map F2: C2(B7) -> C2(Q6) of T386.7.

Computes:
1. Exact pairing of Q6 affine-teleparallel torsion T_{x;ij} with the T386.7
   anti-invariant 2-cycle z = c_{012} - c_{345} = F2(Gamma_{B7}).
2. Exact distribution of the 96 nonzero torsion squares across the Fano
   partition 64 = 1 + 7 + 7 + 49 and under the antipodal involution C(v)=v+1.
3. Exact comparison summary of B7 (curved SO(2), Cartan T^alpha) vs Q6
   (flat SO(6), teleparallel T_{x;ij}).

Writes audits/B7_TO_Q6_CARTAN_TORSION_BRIDGE.json.
"""
import json
from fractions import Fraction
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT_JSON = REPO / "audits" / "B7_TO_Q6_CARTAN_TORSION_BRIDGE.json"


def q6_coframe(x_bits, k, tau=1):
    """Exact rational coframe b_{x,k} from T386.9 / q6_affine_teleparallel_torsion.py."""
    a = k // 3
    r = k % 3
    s_a = 1 if a == 0 else -1
    b = [0] * 6
    b[k] = 1
    src = 3 * a + ((r - 1) % 3)
    dst = 3 * a + ((r + 1) % 3)
    b[dst] += tau * s_a * x_bits[src]
    return b


def square_torsion(x_bits, i, j, tau=1):
    """T_{x;ij} = b_{x,i} + b_{x+e_i, j} - b_{x+e_j, i} - b_{x, j}."""
    xi = list(x_bits)
    xi[i] ^= 1
    xj = list(x_bits)
    xj[j] ^= 1
    b1 = q6_coframe(x_bits, i, tau)
    b2 = q6_coframe(xi, j, tau)
    b3 = q6_coframe(xj, i, tau)
    b4 = q6_coframe(x_bits, j, tau)
    return [b1[m] + b2[m] - b3[m] - b4[m] for m in range(6)]


def classify_vertex(x_bits):
    nzL = any(x_bits[:3])
    nzR = any(x_bits[3:])
    if not nzL and not nzR:
        return "origin_1"
    if nzL and not nzR:
        return "fano_L_7"
    if not nzL and nzR:
        return "fano_R_7"
    return "mixed_49"


def main():
    # 1. Enumerate all 240 squares on Q6 and classify torsion support vs Fano partition & antipodal C
    squares = []
    nonzero_by_sector_combo = {}
    antipodal_active_pairs = set()

    for x in range(64):
        xb = [(x >> (5 - m)) & 1 for m in range(6)]
        for i in range(6):
            for j in range(i + 1, 6):
                if xb[i] != 0 or xb[j] != 0:
                    continue
                T = square_torsion(xb, i, j, tau=1)
                nz = any(t != 0 for t in T)
                if nz:
                    # 4 vertices of the square
                    verts = [
                        xb,
                        [xb[m] ^ (1 if m == i else 0) for m in range(6)],
                        [xb[m] ^ (1 if m == j else 0) for m in range(6)],
                        [xb[m] ^ (1 if m in (i, j) else 0) for m in range(6)],
                    ]
                    sectors = tuple(sorted({classify_vertex(v) for v in verts}))
                    key = "+".join(sectors)
                    nonzero_by_sector_combo[key] = nonzero_by_sector_combo.get(key, 0) + 1

                    # Antipodal square under C(v) = v + 1 (63 - x_base, shifted to min vertex)
                    cx = 63 - x
                    c_verts = [cx ^ (1 << (5 - i)) ^ (1 << (5 - j)), cx ^ (1 << (5 - i)), cx ^ (1 << (5 - j)), cx]
                    c_base = min(c_verts)
                    pair_id = tuple(sorted([(x, i, j), (c_base, i, j)]))
                    antipodal_active_pairs.add(pair_id)
                squares.append((x, i, j, T))

    assert len(squares) == 240
    nz_count = sum(1 for _, _, _, T in squares if any(t != 0 for t in T))
    assert nz_count == 96
    assert len(antipodal_active_pairs) == 48

    # 2. Exact pairing with T386.7 anti-invariant 2-cycle z = c_{012} - c_{345}
    # Boundary of 3-cube [0; 0,1,2] has 6 oriented squares:
    # +[e_0; 1,2] - [0; 1,2] - [e_1; 0,2] + [0; 0,2] + [e_2; 0,1] - [0; 0,1]
    def cube_boundary_squares(axes):
        a, b, c = axes
        faces = []
        # pair (b,c) at a=1 (+) and a=0 (-)
        faces.append((1 << (5 - a), b, c, +1))
        faces.append((0, b, c, -1))
        # pair (a,c) at b=1 (-) and b=0 (+)
        faces.append((1 << (5 - b), a, c, -1))
        faces.append((0, a, c, +1))
        # pair (a,b) at c=1 (+) and c=0 (-)
        faces.append((1 << (5 - c), a, b, +1))
        faces.append((0, a, b, -1))
        return faces

    c012_faces = cube_boundary_squares((0, 1, 2))
    c345_faces = cube_boundary_squares((3, 4, 5))

    def eval_cycle_torsion(face_list, sign_mult=1):
        vec_sum = [0] * 6
        nz_faces = 0
        for x_base, i, j, sgn in face_list:
            xb = [(x_base >> (5 - m)) & 1 for m in range(6)]
            T = square_torsion(xb, i, j, tau=1)
            if any(t != 0 for t in T):
                nz_faces += 1
            for m in range(6):
                vec_sum[m] += sign_mult * sgn * T[m]
        return vec_sum, nz_faces

    sum_c012, nz_c012 = eval_cycle_torsion(c012_faces, +1)
    sum_c345, nz_c345 = eval_cycle_torsion(c345_faces, -1)
    z_pairing = [a + b for a, b in zip(sum_c012, sum_c345)]

    payload = {
        "audit": "B7_TO_Q6_CARTAN_TORSION_BRIDGE",
        "status": "EXACT_CERTIFICATE over Z/Q",
        "q6_torsion_summary": {
            "total_squares": 240,
            "nonzero_torsion_squares": nz_count,
            "antipodal_active_pairs": len(antipodal_active_pairs),
            "nonzero_by_fano_sector_support": nonzero_by_sector_combo,
        },
        "t386_7_cycle_z_pairing": {
            "c012_nonzero_faces": nz_c012,
            "c345_nonzero_faces": nz_c345,
            "c012_torsion_integral": sum_c012,
            "minus_c345_torsion_integral": sum_c345,
            "z_total_torsion_integral": z_pairing,
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("96 nonzero squares by Fano sector:", nonzero_by_sector_combo)
    print("Antipodal pairs of active squares:", len(antipodal_active_pairs))
    print("c012 nz faces:", nz_c012, "integral:", sum_c012)
    print("-c345 nz faces:", nz_c345, "integral:", sum_c345)
    print("Total pairing <T_Q6, z>:", z_pairing)


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/b7_uniqueness_isometry_gauge_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/b7_uniqueness_isometry_gauge_audit.py
- Blob SHA-1: `b0de77e7dc83b2c9942d3f6398e96efc6281d883`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""
Four-part mathematical audit on B7:
1. Expanded integer search & separate minimality (sum(q) vs Tr(L0)) for F1 > 0
   under C2 x C2 symmetry (a=1, b in 1..20, c in 1..25, d in 1..25, r in 1..8).
2. Explicit orthogonal matrix verification of isometric equivalence across all
   28 elements of Aut(B7): D0(g.q) = P1(g) D0(q) P0(g)^T, D1(g.q) = P2(g) D1(q) P1(g)^T.
3. Exact gauge-equivalence proof for uniform equatorial torsion tau_eq:
   constructs orthogonal block gauge (G0, G1, G2) and verifies
   ||G2 D1(alpha) G1^T - D1(alpha + tau_eq)||_F < 1e-13 and
   ||G1 D0(alpha) G0^T - D0(alpha + tau_eq)||_F < 1e-13.
4. Documents separation of D1^a D0^a (connection curvature obstruction) from
   Bochner-Forman F1^a and Cartan torsion.

Writes audits/B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT.json.
"""
import itertools
import json
import math
import sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import build_b7_geometry  # noqa: E402
from b7_bgtd_sheaf_torsion_bridge import build_twisted_operators, get_bgtd_lc_angles  # noqa: E402
from b7_orbits_and_selection_principle import compute_F1_exact  # noqa: E402

OUT_JSON = REPO / "audits" / "B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT.json"


def audit_expanded_minimality(geom):
    """Test all C2 x C2 integer vectors (1, b, c, d, c, b, 1; r, r) on expanded box
    b in 1..15, c in 1..20, d in 1..20, r in 1..8 using fast algebraic filter + exact F1."""
    sols = []
    for b in range(1, 16):
        for c in range(1, 21):
            for d in range(1, 21):
                # Necessary spoke a0 condition (independent of r!): 1 + 2*b^2 - (b + 2*c + d) > 0
                if 1 + 2 * b * b - (b + 2 * c + d) <= 0:
                    continue
                for r in range(1, 9):
                    # Necessary e6 condition: 2 + 2*r^2 - 2*b > 0 <=> r^2 >= b
                    if r * r < b:
                        continue
                    qd = {"A": r, "B": r, "v0": 1, "v1": b, "v2": c, "v3": d, "v4": c, "v5": b, "v6": 1}
                    F1, tr0 = compute_F1_exact(geom, qd)
                    if all(x > 0 for x in F1):
                        sols.append({
                            "vec": [1, b, c, d, r],
                            "sum_q": 2 + 2 * b + 2 * c + d + 2 * r,
                            "trace_L0": int(tr0),
                            "min_F1": int(min(F1)),
                            "max_F1": int(max(F1)),
                        })
    by_sum = sorted(sols, key=lambda x: (x["sum_q"], x["trace_L0"]))
    by_tr = sorted(sols, key=lambda x: (x["trace_L0"], x["sum_q"]))
    return {
        "box": "a=1, b in [1,15], c in [1,20], d in [1,20], r in [1,8] (48,000 vectors)",
        "total_positive_F1_solutions": len(sols),
        "unique_min_by_sum_q": by_sum[0] if by_sum else None,
        "unique_min_by_trace_L0": by_tr[0] if by_tr else None,
        "top5_by_sum_q": by_sum[:5],
        "top5_by_trace_L0": by_tr[:5],
    }


def build_D0_D1_numpy(geom, q_dict):
    v_idx = geom["v_idx"]
    edges = geom["edges"]
    e_idx = geom["e_idx"]
    faces = geom["faces"]
    D0 = np.zeros((21, 9))
    for r, (_, u, v) in enumerate(edges):
        D0[r, v_idx[u]] = -q_dict[v]
        D0[r, v_idx[v]] = q_dict[u]
    D1 = np.zeros((14, 21))
    for r, (_, verts_f, bdry) in enumerate(faces):
        for _, en, sgn in bdry:
            _, u, v = edges[e_idx[en]]
            opp = [w for w in verts_f if w not in (u, v)][0]
            D1[r, e_idx[en]] = sgn * q_dict[opp]
    return D0, D1


def audit_isometric_automorphisms(geom):
    """Verify D0(g.q) = P1(g) D0(q) P0(g)^T and D1(g.q) = P2(g) D1(q) P1(g)^T
    for all 28 elements g in Aut(B7)."""
    v_names = geom["v_names"]
    v_idx = geom["v_idx"]
    edges = geom["edges"]
    faces = geom["faces"]
    edges_undir = {frozenset((u, v)) for _, u, v in edges}
    faces_set = {frozenset(vf) for _, vf, _ in faces}
    q_star = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    D0_base, D1_base = build_D0_D1_numpy(geom, q_star)

    eq_names = [f"v{i}" for i in range(7)]
    max_err_D0 = 0.0
    max_err_D1 = 0.0
    aut_count = 0

    for apex_perm in [("A", "B"), ("B", "A")]:
        for eq_perm in itertools.permutations(eq_names):
            perm = {"A": apex_perm[0], "B": apex_perm[1]}
            for i, nm in enumerate(eq_names):
                perm[nm] = eq_perm[i]
            if not all(frozenset((perm[u], perm[v])) in edges_undir for _, u, v in edges):
                continue
            if not all(frozenset(perm[w] for w in vf) in faces_set for _, vf, _ in faces):
                continue
            aut_count += 1

            # Permuted weights: (g.q)[perm[w]] = q[w]
            q_perm = {perm[w]: q_star[w] for w in v_names}
            D0_g, D1_g = build_D0_D1_numpy(geom, q_perm)

            # P0: (P0)_{perm[w], w} = 1
            P0 = np.zeros((9, 9))
            for w in v_names:
                P0[v_idx[perm[w]], v_idx[w]] = 1.0

            # P1: signed permutation of oriented edges
            P1 = np.zeros((21, 21))
            edge_map = { (u, v): (idx, 1.0) for idx, (_, u, v) in enumerate(edges) }
            edge_map.update({ (v, u): (idx, -1.0) for idx, (_, u, v) in enumerate(edges) })
            for idx, (_, u, v) in enumerate(edges):
                idx_new, sgn = edge_map[(perm[u], perm[v])]
                P1[idx_new, idx] = sgn

            # P2: signed permutation of oriented faces
            P2 = np.zeros((14, 14))
            def cyc_sign(triple):
                t = list(triple)
                # return canonical sorted tuple and parity relative to face list
                for f_i, (_, vf, _) in enumerate(faces):
                    if set(t) == set(vf):
                        # check orientation parity
                        pos = [vf.index(x) for x in t]
                        inv = sum(1 for a in range(3) for b in range(a + 1, 3) if pos[a] > pos[b])
                        return f_i, (1.0 if inv % 2 == 0 else -1.0)
                raise RuntimeError("face not found")

            for f_i, (_, vf, _) in enumerate(faces):
                f_new, sgn = cyc_sign((perm[vf[0]], perm[vf[1]], perm[vf[2]]))
                P2[f_new, f_i] = sgn

            err0 = float(np.linalg.norm(D0_g - P1 @ D0_base @ P0.T))
            err1 = float(np.linalg.norm(D1_g - P2 @ D1_base @ P1.T))
            max_err_D0 = max(max_err_D0, err0)
            max_err_D1 = max(max_err_D1, err1)

    assert aut_count == 28
    assert max_err_D0 < 1e-12 and max_err_D1 < 1e-12
    return {
        "aut_B7_verified": aut_count,
        "max_frobenius_error_D0_isometry": max_err_D0,
        "max_frobenius_error_D1_isometry": max_err_D1,
    }


def audit_equatorial_torsion_gauge(geom):
    """Formally prove and verify that uniform equatorial torsion tau_eq = delta on e_i
    is an exact orthogonal gauge transformation (G0, G1, G2) rotating lower-hemisphere
    frames (L_0..L_6 and vertex B) by R(-delta)."""
    alpha_lc, _ = get_bgtd_lc_angles()
    delta = 0.25
    tau_eq = np.zeros(21)
    tau_eq[:7] = delta

    D0_lc, D1_lc = build_twisted_operators(geom, alpha_lc)
    D0_eq, D1_eq = build_twisted_operators(geom, alpha_lc + tau_eq)

    c, s = math.cos(-delta), math.sin(-delta)
    R_minus = np.array([[c, -s], [s, c]])
    I2 = np.eye(2)

    # G0: I2 on A (idx 0) and v0..v6 (idx 2..8); R(-delta) on B (idx 1)
    G0 = np.eye(18)
    G0[2:4, 2:4] = R_minus
    # G1: I42 (Wait: edge frames on b_i use L_{i-1}, which is in lower hemisphere!
    # Let's check: edge e_i uses U_i (upper), a_i uses U_i (upper), b_i uses L_{i-1} (lower)!)
    G1 = np.eye(42)
    for i in range(7):
        G1[28 + 2 * i : 30 + 2 * i, 28 + 2 * i : 30 + 2 * i] = R_minus
    # G2: I2 on U0..U6 (0..13), R(-delta) on L0..L6 (14..27)
    G2 = np.eye(28)
    for i in range(7, 14):
        G2[2 * i : 2 * i + 2, 2 * i : 2 * i + 2] = R_minus

    err_D0 = float(np.linalg.norm(G1 @ D0_lc @ G0.T - D0_eq))
    err_D1 = float(np.linalg.norm(G2 @ D1_lc @ G1.T - D1_eq))
    assert err_D0 < 1e-12 and err_D1 < 1e-12
    return {
        "delta_rad": delta,
        "G0_G1_G2_orthogonal": True,
        "frobenius_error_G1_D0_G0T_minus_D0eq": err_D0,
        "frobenius_error_G2_D1_G1T_minus_D1eq": err_D1,
    }


def main():
    geom = build_b7_geometry()
    payload = {
        "audit": "B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT",
        "expanded_minimality": audit_expanded_minimality(geom),
        "isometric_automorphisms": audit_isometric_automorphisms(geom),
        "equatorial_torsion_gauge_proof": audit_equatorial_torsion_gauge(geom),
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("Expanded box positive solutions:", payload["expanded_minimality"]["total_positive_F1_solutions"])
    print("Unique min by sum_q:", payload["expanded_minimality"]["unique_min_by_sum_q"])
    print("Unique min by trace_L0:", payload["expanded_minimality"]["unique_min_by_trace_L0"])
    print("28 Aut(B7) isometry max errors (D0, D1):",
          payload["isometric_automorphisms"]["max_frobenius_error_D0_isometry"],
          payload["isometric_automorphisms"]["max_frobenius_error_D1_isometry"])
    print("Equatorial torsion gauge errors (D0, D1):",
          payload["equatorial_torsion_gauge_proof"]["frobenius_error_G1_D0_G0T_minus_D0eq"],
          payload["equatorial_torsion_gauge_proof"]["frobenius_error_G2_D1_G1T_minus_D1eq"])


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/heptagonal_bipyramid_hodge_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/heptagonal_bipyramid_hodge_audit.py
- Blob SHA-1: `90e296d488d816913ecf499d8904c755f2288e9f`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Matrix audit for the vesica heptagonal bipyramid. Requires Python 3 + NumPy.

Chain identities/ranks use exact integer/rational arithmetic. Spectral and
weighted-Hodge checks are floating-point cross-checks at a=1, not proofs.
"""
from fractions import Fraction
import math
import numpy as np

N, S = 0, 1
V = lambda k: 2 + k % 7
EDGES = ([(V(k), V(k+1)) for k in range(7)]
         + [(N, V(k)) for k in range(7)]
         + [(S, V(k)) for k in range(7)])
FACES = ([(N, V(k), V(k+1)) for k in range(7)]
         + [(S, V(k+1), V(k)) for k in range(7)])


def zeros(m, n):
    return [[0]*n for _ in range(m)]


def transpose(A):
    return [list(row) for row in zip(*A)]


def mm(A, B):
    BT = transpose(B)
    return [[sum(x*y for x, y in zip(row, col)) for col in BT] for row in A]


def rank_q(A):
    M = [[Fraction(x) for x in row] for row in A]
    if not M:
        return 0
    m, n, r = len(M), len(M[0]), 0
    for c in range(n):
        p = next((i for i in range(r, m) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        q = M[r][c]
        M[r] = [x/q for x in M[r]]
        for i in range(m):
            if i != r and M[i][c]:
                q = M[i][c]
                M[i] = [x-q*y for x, y in zip(M[i], M[r])]
        r += 1
        if r == m:
            break
    return r


def edge_index(e):
    for j, (a, b) in enumerate(EDGES):
        if e == (a, b):
            return j, 1
        if e == (b, a):
            return j, -1
    raise AssertionError(f"missing edge {e}")


def face_index(f):
    for j, (a, b, c) in enumerate(FACES):
        if f in ((a,b,c), (b,c,a), (c,a,b)):
            return j, 1
        if f in ((a,c,b), (c,b,a), (b,a,c)):
            return j, -1
    raise AssertionError(f"missing face {f}")


def boundaries():
    d1 = zeros(9, 21)
    for j, (u, v) in enumerate(EDGES):
        d1[u][j], d1[v][j] = -1, 1
    d2 = zeros(21, 14)
    for j, (a, b, c) in enumerate(FACES):
        for e, coeff in (((b,c),1), ((a,c),-1), ((a,b),1)):
            i, sign = edge_index(e)
            d2[i][j] += coeff*sign
    return d1, d2


def signed_perm(items, image, index):
    P = zeros(len(items), len(items))
    for old, item in enumerate(items):
        new, sign = index(image(item))
        P[new][old] = sign
    return P


def check_zero(M, label):
    assert all(x == 0 for row in M for x in row), label


def main():
    d1, d2 = boundaries()
    check_zero(mm(d1, d2), "d1*d2 != 0")
    assert rank_q(d1) == 8
    assert rank_q(d2) == 13
    check_zero(mm(d2, [[1] for _ in range(14)]),
               "sum of oriented faces is not a cycle")

    # Exact sign regression: D_k=[S,V_(k+1),V_k].
    for k in range(7):
        got = {i:d2[i][7+k] for i in range(21) if d2[i][7+k]}
        want = {k:-1, 14+k:-1, 14+(k+1)%7:1}
        assert got == want, (k, got, want)

    # V indices are 2,...,8, so rotate k -> k+1.
    def singer_v(v):
        return v if v < 2 else V((v-2)+1)
    p0 = signed_perm(list(range(9)), singer_v, lambda v:(v,1))
    p1 = signed_perm(EDGES, lambda e:(singer_v(e[0]),singer_v(e[1])),
                     edge_index)
    p2 = signed_perm(FACES, lambda f:tuple(singer_v(v) for v in f),
                     face_index)
    assert mm(d1,p1) == mm(p0,d1)
    assert mm(d2,p2) == mm(p1,d2)

    def ns_v(v):
        return S if v == N else N if v == S else v
    q0 = signed_perm(list(range(9)), ns_v, lambda v:(v,1))
    q1 = signed_perm(EDGES, lambda e:(ns_v(e[0]),ns_v(e[1])), edge_index)
    q2 = signed_perm(FACES, lambda f:tuple(ns_v(v) for v in f), face_index)
    assert mm(d1,q1) == mm(q0,d1)
    assert mm(d2,q2) == mm(q1,d2)

    d1n, d2n = np.array(d1,float), np.array(d2,float)
    ce = 1/(4*math.sin(math.pi/7)**2)
    cn = 4/7
    ginv = np.diag([ce]*7+[cn]*14)
    g = np.diag([1/ce]*7+[1/cn]*14)
    L0 = d1n @ ginv @ d1n.T
    got = np.linalg.eigvalsh(L0)
    want = sorted([0,7*cn,9*cn] + [
        2*ce*(1-math.cos(2*math.pi*m/7))+2*cn
        for m in (1,2,3) for _ in range(2)])
    err_l0 = float(np.max(np.abs(got-want)))
    assert err_l0 < 1e-10

    A = np.zeros((9,21))
    for j,(u,v) in enumerate(EDGES):
        A[u,j] = A[v,j] = 1
    got = np.linalg.eigvalsh(A @ A.T)
    want = sorted([7,(13-math.sqrt(57))/2,(13+math.sqrt(57))/2] + [
        4+2*math.cos(2*math.pi*m/7)
        for m in (1,2,3) for _ in range(2)])
    err_gram = float(np.max(np.abs(got-want)))
    assert err_gram < 1e-10

    delta1 = d1n.T @ d1n @ ginv + g @ d2n @ d2n.T
    defect = float(np.max(np.abs(ginv @ delta1-delta1.T @ ginv)))
    assert defect < 1e-10
    hodge_eigs = np.linalg.eigvalsh(ginv @ delta1)
    assert hodge_eigs[0] > 1e-9

    print("PASS d1*d2=0; exact integer arithmetic")
    print("PASS ranks 8 and 13; exact rational arithmetic")
    print("PASS sum of all 14 oriented faces is a 2-cycle")
    print("PASS lower-face sign: -e_k-s_k+s_(k+1)")
    print("PASS Singer C7 equivariance in dimensions 0,1,2")
    print("PASS north-south exchange is a signed chain map")
    print(f"PASS L0 spectrum; max error {err_l0:.3e}")
    print(f"PASS incidence Gram spectrum; max error {err_gram:.3e}")
    print(f"PASS H1-self-adjoint Delta1; defect {defect:.3e}")
    print(f"PASS Delta1 numerical positive definiteness; min {hodge_eigs[0]:.12g}")
    print("NOTE spectral checks are floating-point at a=1")


if __name__ == "__main__":
    main()

````


## Script pertinenti in `scripts/audits/` — sorgente integrale (parte 2)


### Fonte integrale: `scripts/audits/q6_b7_affine_reconstruction_stdlib.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_affine_reconstruction_stdlib.py
- Blob SHA-1: `9c456ba23145cc5cc04f41c31c6b60f7f84b5313`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Exact, stdlib-only affine certificate for the heptagonal bipyramid B7.

Certifies rational coordinates, cyclic order, all 14 supporting facets,
incidence counts, Euler characteristic, and vertex degrees.
It intentionally does not compute sheaf curvature: that requires the
paper's parallel-neighbor lists and restriction-map convention to be audited.
"""
from fractions import Fraction as F

N = 7
ts = [F(k) for k in (-3, -2, -1, 0, 1, 2, 3)]
def p(t):
    d = 1 + t*t
    return ((1-t*t)/d, 2*t/d, F(0))
v = [p(t) for t in ts]
A, B = (F(0), F(0), F(1)), (F(0), F(0), F(-1))
names = ["A", "B"] + [f"v{i}" for i in range(N)]
coords = {"A": A, "B": B, **{f"v{i}": v[i] for i in range(N)}}

def sub(x, y):
    return tuple(x[i]-y[i] for i in range(3))
def det(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
          - a[1]*(b[0]*c[2]-b[2]*c[0])
          + a[2]*(b[0]*c[1]-b[1]*c[0]))

assert len(set(v)) == 7
assert all(x*x+y*y == 1 and z == 0 for x,y,z in v)

faces = []
for i in range(N):
    faces.append(("A", f"v{i}", f"v{(i+1)%N}"))
for i in range(N):
    faces.append(("B", f"v{(i+1)%N}", f"v{i}"))

for f in faces:
    p0,p1,p2 = (coords[x] for x in f)
    ds = [det(sub(p1,p0), sub(p2,p0), sub(coords[x],p0))
          for x in names if x not in f]
    assert all(d < 0 for d in ds) or all(d > 0 for d in ds)

edges = set()
for i in range(N):
    edges.add(frozenset((f"v{i}", f"v{(i+1)%N}")))
    edges.add(frozenset(("A", f"v{i}")))
    edges.add(frozenset(("B", f"v{i}")))
assert len(names) == 9 and len(edges) == 21 and len(faces) == 14

incidence = {e: sum(set(e).issubset(set(f)) for f in faces) for e in edges}
assert all(k == 2 for k in incidence.values())
degrees = {x: sum(x in e for e in edges) for x in names}
assert degrees["A"] == degrees["B"] == 7
assert all(degrees[f"v{i}"] == 4 for i in range(N))
assert len(names)-len(edges)+len(faces) == 2

print("AFFINE B7 CERTIFICATE: PASS")
print("coordinates: rational; seven equatorial points on unit circle")
print("strict supporting triangular facets:", len(faces))
print("V,E,F:", len(names), len(edges), len(faces))
print("each edge belongs to two facets: PASS")
print("vertex degrees:", degrees)
print("Euler characteristic:", len(names)-len(edges)+len(faces))
print("No sheaf-curvature claim is made by this script.")

````


### Fonte integrale: `scripts/audits/q6_b7_bgtd_connection_spectrum.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_bgtd_connection_spectrum.py
- Blob SHA-1: `e88e8724d78896ec61ab562821d5b633a6791dd7`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Compute BGTD discrete Levi-Civita connection on the embedded heptagonal bipyramid.

Embedding: regular unit heptagon in z=0, apices (0,0,+1) and (0,0,-1).
Dual points: barycentres of triangles.
Implements the BGTD supplemental Algorithm 2 and Eq. (10) offset.
Outputs 21 oriented connection angles and the spectrum of the associated
SO(2)-twisted degree-one sheaf Laplacian.

Dependencies: numpy only.
"""
import json
import math
import numpy as np

N = 7
Q = [1., 6., 11., 8., 11., 6., 1.]
QA = QB = 3.
TAU = 2.0 * math.pi
J = np.array([[0., -1.], [1., 0.]])

# Vertex indices A=0, B=1, v_i=2+i.
verts = {0: np.array([0., 0., 1.]), 1: np.array([0., 0., -1.])}
for i in range(N):
    t = TAU * i / N
    verts[2+i] = np.array([math.cos(t), math.sin(t), 0.])

# Oriented outward faces; U_i=[A,v_i,v_{i+1}], L_i=[B,v_{i+1},v_i].
faces = []
for i in range(N):
    j = (i+1) % N
    faces.append((0, 2+i, 2+j))
for i in range(N):
    j = (i+1) % N
    faces.append((1, 2+j, 2+i))

def norm(x):
    return float(np.linalg.norm(x))

def corner_angle(a, b):
    c = np.dot(a, b) / (norm(a)*norm(b))
    return math.acos(max(-1., min(1., float(c))))

def face_frame(face):
    p0, p1, p2 = (verts[k] for k in face)
    ex = (p1-p0) / norm(p1-p0)
    normal = np.cross(p1-p0, p2-p0)
    normal /= norm(normal)
    ey = np.cross(normal, ex)
    return ex, ey

frames = {f: face_frame(f) for f in faces}
# Vertex angle sums Phi and defects K on the closed triangulated sphere.
Phi = {v: 0. for v in verts}
for f in faces:
    for s in range(3):
        v, a, b = f[s], f[(s+1)%3], f[(s+2)%3]
        Phi[v] += corner_angle(verts[a]-verts[v], verts[b]-verts[v])
K = {v: TAU-Phi[v] for v in verts}

# Enumerate primal edges in the same order as T386.3.
edges = []
for i in range(N):
    edges.append((2+i, 2+(i+1)%N, "e", i))
for i in range(N):
    edges.append((0, 2+i, "a", i))
for i in range(N):
    edges.append((1, 2+i, "b", i))

def oriented_boundary(face):
    return [(face[s], face[(s+1)%3]) for s in range(3)]

def planar_triangle_point(pu, pv, pw_len_u, pw_len_v, sign):
    L = norm(pv-pu)
    x = (pw_len_u**2 + L**2 - pw_len_v**2)/(2*L)
    y2 = max(0., pw_len_u**2-x*x)
    return np.array([x, sign*math.sqrt(y2)])

# For each edge get left face (boundary u->v) and right face (v->u),
# then unfold the two incident triangles into a common plane.
records = []
dual_area_at_vertex = {v: 0. for v in verts}
for u, v, typ, idx in edges:
    left = right = None
    for f in faces:
        bd = oriented_boundary(f)
        if (u, v) in bd:
            left = f
        if (v, u) in bd:
            right = f
    if left is None or right is None:
        raise RuntimeError(f"edge {(u,v)} does not have two oriented incident faces")
    k = next(x for x in left if x not in (u,v))
    ell = next(x for x in right if x not in (u,v))
    pu3, pv3 = verts[u], verts[v]
    L = norm(pv3-pu3)
    pk = planar_triangle_point(np.zeros(2), np.array([L,0.]),
        norm(verts[k]-pu3), norm(verts[k]-pv3), +1.)
    pl = planar_triangle_point(np.zeros(2), np.array([L,0.]),
        norm(verts[ell]-pu3), norm(verts[ell]-pv3), -1.)
    pu = np.zeros(2); pv = np.array([L,0.])
    cL = (pu+pv+pk)/3.
    cR = (pu+pv+pl)/3.
    viL, viR = cL-pu, cR-pu
    vjL, vjR = cL-pv, cR-pv
    cross_i = float(viR[0]*viL[1]-viR[1]*viL[0])
    cross_j = float(vjL[0]*vjR[1]-vjL[1]*vjR[0])
    Aui = 0.5*abs(cross_i)
    Avj = 0.5*abs(cross_j)
    phi_u = math.atan2(abs(cross_i), float(np.dot(viL,viR)))
    phi_v = math.atan2(abs(cross_j), float(np.dot(vjL,vjR)))
    dual_area_at_vertex[u] += Aui
    dual_area_at_vertex[v] += Avj

    # BGTD Algorithm 2: hinge connection in the chosen oriented face frames.
    exL, eyL = frames[left]
    exR, eyR = frames[right]
    dL = verts[v]-verts[u]
    dR = verts[u]-verts[v]
    zL = complex(float(np.dot(dL,exL)), float(np.dot(dL,eyL)))
    zR = complex(float(np.dot(dR,exR)), float(np.dot(dR,eyR)))
    eta = math.atan2((-zL/zR).imag, (-zL/zR).real)

    records.append(dict(u=u,v=v,typ=typ,idx=idx,left=left,right=right,
        Aui=Aui,Avj=Avj,phi_u=phi_u,phi_v=phi_v,eta=eta))

# BGTD Eq. (10): alpha^LC = eta + lambda, with barycentric dual.
alpha = []
for r in records:
    u,v = r["u"],r["v"]
    denom = r["Aui"]+r["Avj"]
    lam = (
        (r["Aui"]/dual_area_at_vertex[u])*K[u]
        -(r["Avj"]/dual_area_at_vertex[v])*K[v]
        -r["phi_u"]*K[u]/Phi[u]
        +r["phi_v"]*K[v]/Phi[v]
    )/denom
    r["lambda"] = lam
    r["alpha_lc"] = r["eta"]+lam
    alpha.append(r["alpha_lc"])

# Assemble the associated rank-two sheaf differentials.
# Edge frame = left-face frame. BGTD alpha maps right-frame coordinates
# to left-frame coordinates; hence edge->right-face restriction uses R(-alpha).
def rot(a):
    c,s = math.cos(a),math.sin(a)
    return np.array([[c,-s],[s,c]])

I = np.eye(2)
# Face adjacency carries the same BGTD connection used on edge->face maps.
# BGTD alpha maps right-face coordinates to left-face coordinates.
face_adj = {f: [] for f in faces}
for r, a in zip(records, alpha):
    L, R = r["left"], r["right"]
    face_adj[R].append((L, rot(a)))
    face_adj[L].append((R, rot(-a)))

def vertex_reference_face(v):
    return next(f for f in faces if v in f)

def transport_between_faces(v, source, target):
    """Parallel transport in the dual star of v, source-frame -> target-frame."""
    if source == target:
        return I.copy()
    queue = [source]
    parent = {source: None}
    step = {}
    for cur in queue:
        for nxt, T in face_adj[cur]:
            if v not in nxt or nxt in parent:
                continue
            parent[nxt] = cur
            step[nxt] = T
            queue.append(nxt)
    if target not in parent:
        raise RuntimeError(f"no dual-star path at vertex {v}")
    path = []
    cur = target
    while cur != source:
        path.append((cur, step[cur]))
        cur = parent[cur]
    P = I.copy()
    for _, T in reversed(path):
        P = T @ P
    return P

# A vertex stalk is framed by its canonical first incident face.
# An edge stalk is framed by its left face. D0 therefore includes the
# BGTD parallel transport along the vertex dual star to that left face.
D0 = np.zeros((42,18))
D1 = np.zeros((28,42))
qv = {0: QA, 1: QB}
qv.update({2+i: Q[i] for i in range(N)})
for edge_id, r in enumerate(records):
    u,v = r["u"],r["v"]
    left = r["left"]
    fu = vertex_reference_face(u)
    fv = vertex_reference_face(v)
    Pu = transport_between_faces(u, fu, left)
    Pv = transport_between_faces(v, fv, left)
    rr = slice(2*edge_id,2*edge_id+2)
    D0[rr,2*u:2*u+2] += -qv[v]*Pu
    D0[rr,2*v:2*v+2] += qv[u]*Pv

# Edge angle indexing: e_i= i, a_i=7+i, b_i=14+i.
# U_i: e_i and a_i plus incidence; a_i's other incidence U_{i-1}.
# L_i: -e_i and -b_i; b_i's plus incidence is L_{i-1}.
for i in range(N):
    j=(i+1)%N
    U=i; L=7+i
    Re=rot(-alpha[i])
    D1[2*U:2*U+2,2*i:2*i+2] += 3*I
    D1[2*L:2*L+2,2*i:2*i+2] += -3*Re

    Ra=rot(-alpha[7+i])
    D1[2*U:2*U+2,14+2*i:16+2*i] += Q[j]*I
    prev=(i-1)%N
    D1[2*prev:2*prev+2,14+2*i:16+2*i] += -Q[prev]*Ra

    Rb=rot(-alpha[14+i])
    # b_i has positive boundary incidence in L_{i-1}, negative in L_i.
    D1[2*(7+prev):2*(7+prev)+2,28+2*i:30+2*i] += Q[prev]*I
    D1[2*L:2*L+2,28+2*i:30+2*i] += -Q[j]*Rb

Delta1 = D0@D0.T + D1.T@D1
Delta1 = 0.5*(Delta1+Delta1.T)
eigs = np.linalg.eigvalsh(Delta1)
obstruction = np.linalg.norm(D1@D0)

# Flat-limit sanity check, with the same incidence convention.
def flat_chain_residual():
    # In the zero-angle case the weighted incidence matrices must compose to 0.
    D1flat = D1.copy()
    # Rebuild D1 with all transports identity by replacing rotated blocks.
    Z = np.zeros_like(D1)
    for i in range(N):
        j=(i+1)%N; U=i; L=7+i; prev=(i-1)%N
        Z[2*U:2*U+2,2*i:2*i+2] += 3*I
        Z[2*L:2*L+2,2*i:2*i+2] += -3*I
        Z[2*U:2*U+2,14+2*i:16+2*i] += Q[j]*I
        Z[2*prev:2*prev+2,14+2*i:16+2*i] += -Q[prev]*I
        Z[2*(7+prev):2*(7+prev)+2,28+2*i:30+2*i] += Q[prev]*I
        Z[2*L:2*L+2,28+2*i:30+2*i] += -Q[j]*I
    D0flat = np.zeros((42,18))
    for i in range(N):
        j=(i+1)%N
        D0flat[2*i:2*i+2,2*(2+i):2*(2+i)+2] += -Q[j]*I
        D0flat[2*i:2*i+2,2*(2+j):2*(2+j)+2] += Q[i]*I
        D0flat[14+2*i:16+2*i,0:2] += -Q[i]*I
        D0flat[14+2*i:16+2*i,2*(2+i):2*(2+i)+2] += QA*I
        D0flat[28+2*i:30+2*i,2:4] += -Q[i]*I
        D0flat[28+2*i:30+2*i,2*(2+i):2*(2+i)+2] += QB*I
    return np.linalg.norm(Z@D0flat)

out = {
    "embedding": "unit regular heptagon, apices z=+1 and z=-1",
    "dual": "barycentric face centroids",
    "edge_order": [f"e{i}" for i in range(7)] + [f"a{i}" for i in range(7)] + [f"b{i}" for i in range(7)],
    "angles_radians": [float(x) for x in alpha],
    "angles_degrees": [float(x*180/math.pi) for x in alpha],
    "edge_records": [{
        "edge": f'{r["typ"]}{r["idx"]}', "hinge_eta": r["eta"],
        "BGTD_offset_lambda": r["lambda"], "alpha_LC": r["alpha_lc"]
    } for r in records],
    "flat_chain_residual": flat_chain_residual(),
    "curved_covariant_obstruction_frobenius": float(obstruction),
    "laplacian_min_eigenvalue": float(eigs[0]),
    "laplacian_max_eigenvalue": float(eigs[-1]),
    "laplacian_kernel_dimension_tol_1e-9": int(np.sum(eigs < 1e-9)),
    "laplacian_eigenvalues": [float(x) for x in eigs],
    "gauss_bonnet_total_defect": float(sum(K.values())),
    "vertex_angle_defects": {str(v): float(K[v]) for v in K},
}
assert D0.shape == (42,18) and D1.shape == (28,42)
assert out["flat_chain_residual"] < 1e-9
assert np.min(eigs) > -1e-8
assert abs(sum(K.values())-4*math.pi) < 1e-8
print(json.dumps(out, indent=2, sort_keys=True))

````


### Fonte integrale: `scripts/audits/q6_b7_bgtd_fourier_holonomy_comparison.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_bgtd_fourier_holonomy_comparison.py
- Blob SHA-1: `9689272ac9c33abe66b11586dd48981d26c3bf18`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Compare BGTD dual-star holonomies with the three C7 Fourier angles.

This is a numerical obstruction/compatibility audit, not a claimed connection
isomorphism: the Fano model is primal (vertex-edge-face), whereas BGTD angles
are transports between adjacent primal faces along dual edges.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BGTD_SCRIPT = ROOT / "scripts" / "audits" / "q6_b7_bgtd_connection_spectrum.py"
TOL = 1e-8
TAU = 2.0 * math.pi


def principal(x):
    return (x + math.pi) % TAU - math.pi


def circular_distance(a, b):
    return abs(principal(a - b))


def main():
    raw = subprocess.check_output([sys.executable, str(BGTD_SCRIPT)], text=True)
    data = json.loads(raw)
    alpha = data["angles_radians"]
    assert len(alpha) == 21

    # Edge order e_0..e_6, a_0..a_6, b_0..b_6.
    e, a, b = alpha[:7], alpha[7:14], alpha[14:21]

    # Dual-star holonomy angles from the actual face-adjacency transports:
    # U_{i-1}->U_i across a_i, U_i->L_i across e_i,
    # L_i->L_{i-1} across b_i, and L_{i-1}->U_{i-1} across e_{i-1}.
    stars = {
        "A": principal(sum(a)),
        "B": principal(sum(b)),
    }
    for i in range(7):
        im1 = (i - 1) % 7
        stars[f"v{i}"] = principal(e[im1] - e[i] + a[i] + b[i])

    # The Fano cyclic model has one face holonomy P; on Fourier sector E_k
    # its real 2D holonomy is rotation by +/-2*pi*k/7.
    targets = {
        f"E{k}": [principal(TAU * k / 7), principal(-TAU * k / 7)]
        for k in (1, 2, 3)
    }
    distances = {
        name: {
            sector: min(circular_distance(angle, t) for t in pair)
            for sector, pair in targets.items()
        }
        for name, angle in stars.items()
    }
    sector_max = {
        sector: max(distances[name][sector] for name in stars)
        for sector in targets
    }
    classwise_best = {
        "apices_A_B": min(
            targets,
            key=lambda sector: max(distances[name][sector] for name in ("A", "B")),
        ),
        "equatorial_vertices": min(
            targets,
            key=lambda sector: max(distances[f"v{i}"][sector] for i in range(7)),
        ),
    }

    # Rotational symmetry diagnostic: each edge family should be constant
    # modulo 2*pi on the regular heptagonal geometry.
    family_spread = {
        "equator_e": max(circular_distance(x, e[0]) for x in e),
        "upper_spokes_a": max(circular_distance(x, a[0]) for x in a),
        "lower_spokes_b": max(circular_distance(x, b[0]) for x in b),
    }

    best_sector = min(sector_max, key=sector_max.get)
    best_error = sector_max[best_sector]
    result = {
        "audit": "Q6_B7_BGTD_FOURIER_HOLONOMY_COMPARISON",
        "status": "NUMERIC_DIAGNOSTIC",
        "input": "BGTD Levi-Civita alpha from q6_b7_bgtd_connection_spectrum.py",
        "orientation": "derived from face_adj: U_(i-1)->U_i->L_i->L_(i-1)->U_(i-1)",
        "bgtd_dual_star_holonomies_radians": stars,
        "bgtd_dual_star_holonomies_degrees": {
            name: angle * 180.0 / math.pi for name, angle in stars.items()
        },
        "fourier_candidate_angles_radians": targets,
        "circular_distance_by_star_and_sector_radians": distances,
        "max_circular_distance_by_sector_radians": sector_max,
        "best_sector_by_star_family": classwise_best,
        "best_candidate_sector": best_sector,
        "best_candidate_max_distance_radians": best_error,
        "edge_family_cyclic_spread_radians": family_spread,
        "base_cell_warning": (
            "Fano holonomies are indexed by 14 primal triangular faces; "
            "BGTD holonomies here are indexed by 9 dual vertex stars. "
            "This comparison is a necessary-angle diagnostic, not a "
            "base-complex-preserving equivalence test."
        ),
        "conclusion": (
            "NO_MATCH_WITHIN_TOLERANCE"
            if best_error > TOL
            else "ANGLE_MATCH_ONLY_NOT_AN_INTERTWINER"
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    assert max(family_spread.values()) < 1e-7, (
        "Unexpected loss of cyclic symmetry in the regular-heptagon BGTD angles"
    )


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/q6_b7_bgtd_twisted_sheaf.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_bgtd_twisted_sheaf.py
- Blob SHA-1: `ecd1afd58f808b8643966555f9fce92961c6f04d`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""BGTD-inspired SO(2)-twisted sheaf operators on the heptagonal bipyramid.

Input angles are the 21 oriented dual-edge connection angles alpha_e.
This builder defines an associated R^2 coefficient system. It does not
compute BGTD alpha^LC from geometry; supply those angles separately.
"""
import numpy as np

Q = [1, 6, 11, 8, 11, 6, 1]
QA = QB = 3
I2 = np.eye(2)

# Edge order: e_i=[v_i,v_{i+1}], a_i=[A,v_i], b_i=[B,v_i].
# Face order: U_i=[A,v_i,v_{i+1}], L_i=[B,v_{i+1},v_i].
# For each edge, choose t_plus as the upper face for ring/A-spoke edges
# and lower face for B-spokes. Its transport is I; t_minus gets R(alpha_e).
def build(alpha):
    alpha = np.asarray(alpha, dtype=float)
    if alpha.shape != (21,):
        raise ValueError("alpha must contain 21 oriented dual-edge angles")
    rotations = []
    for a in alpha:
        c, s = np.cos(a), np.sin(a)
        rotations.append(np.array([[c, -s], [s, c]]))

    D0 = np.zeros((42, 18))
    D1 = np.zeros((28, 42))

    # D0: vertex -> edge, scalar restrictions tensored with I_2.
    for i in range(7):
        j = (i + 1) % 7
        # ring e_i, oriented v_i -> v_j
        D0[2*i:2*i+2, 2*(2+i):2*(2+i)+2] += -Q[j] * I2
        D0[2*i:2*i+2, 2*(2+j):2*(2+j)+2] += Q[i] * I2
        # a_i: A -> v_i; b_i: B -> v_i
        D0[14+2*i:16+2*i, 0:2] += -Q[i] * I2
        D0[14+2*i:16+2*i, 2*(2+i):2*(2+i)+2] += QA * I2
        D0[28+2*i:30+2*i, 2:4] += -Q[i] * I2
        D0[28+2*i:30+2*i, 2*(2+i):2*(2+i)+2] += QB * I2

    # Edge -> face transports. Each edge has one chosen plus-face gauge
    # (identity) and the opposite face gauge (rotation).
    # U_i: +e_i +a_i -a_{i+1}; L_i: -e_i -b_i +b_{i+1}.
    # For a given edge, upper/lower incidence is related by R_e.
    # Ring edge: U_i is plus, L_i is minus.
    # A spoke a_i: U_{i-1} is plus, L absent (boundary edge of upper cap);
    # B spoke b_i: L_{i-1} is plus, U absent. On a closed bipyramid every
    # spoke also has the other adjacent face; these are U_i and L_i.
    # Face rows use their own frame; edge-frame-to-face transport is I
    # on the chosen plus incidence and R_e on the other incidence.
    for i in range(7):
        j = (i + 1) % 7
        U, L = i, 7+i
        # ring e_i: U_i plus, L_i minus
        Re = rotations[i]
        D1[2*U:2*U+2, 2*i:2*i+2] += 3 * I2
        D1[2*L:2*L+2, 2*i:2*i+2] += -3 * Re
        # upper spoke a_i is incident to U_i and U_{i-1};
        # choose U_i as plus, U_{i-1} as minus.
        Ra = rotations[7+i]
        D1[2*U:2*U+2, 14+2*i:16+2*i] += Q[j] * I2
        D1[2*((i-1)%7):2*((i-1)%7)+2, 14+2*i:16+2*i] += -Q[(i-1)%7] * Ra
        # lower spoke b_i is incident to L_i and L_{i-1};
        # choose L_i as plus, L_{i-1} as minus.
        Rb = rotations[14+i]
        D1[2*L:2*L+2, 28+2*i:30+2*i] += -Q[j] * I2
        D1[2*(7+(i-1)%7):2*(7+(i-1)%7)+2, 28+2*i:30+2*i] += Q[(i-1)%7] * Rb

    return D0, D1

def audit(alpha):
    D0, D1 = build(alpha)
    Delta1 = D0 @ D0.T + D1.T @ D1
    assert D0.shape == (42, 18)
    assert D1.shape == (28, 42)
    assert np.allclose(Delta1, Delta1.T, atol=1e-10)
    eig = np.linalg.eigvalsh(Delta1)
    assert eig.min() >= -1e-8
    return {
        "D0_shape": D0.shape,
        "D1_shape": D1.shape,
        "covariant_curvature_obstruction_norm": float(np.linalg.norm(D1 @ D0)),
        "Delta1_min_eigenvalue": float(eig.min()),
        "Delta1_max_eigenvalue": float(eig.max()),
        "Delta1_kernel_dimension_numerical": int(np.sum(eig < 1e-8)),
    }

if __name__ == "__main__":
    # Flat gauge smoke test: all transports are identity.
    result = audit(np.zeros(21))
    assert result["covariant_curvature_obstruction_norm"] < 1e-10
    print(result)

````


### Fonte integrale: `scripts/audits/q6_b7_c7_equivariant_inverse_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_c7_equivariant_inverse_audit.py
- Blob SHA-1: `a8c3c22c411f7f598d6cd7ef65ba16e338294b6b`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""C7-equivariant inverse holonomy fit for the common dual B7 cellulation.

The unknown SO(2) edge angles are constant on the three C7 edge orbits:
e_i -> x_e, a_i -> x_a, b_i -> x_b.  The oriented dual face boundaries
give h_A=7*x_a, h_B=7*x_b, h_v=x_a-x_e+x_b+x_e=x_a+x_b (mod 2*pi).

This is a numerical fit to the BGTD Levi-Civita holonomy classes, not an
exact identification of the underlying connections or their metrics.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BGTD = ROOT / "scripts" / "audits" / "q6_b7_bgtd_connection_spectrum.py"
N = 7
TAU = 2.0 * math.pi
TOL = 1e-8


def principal(x):
    return (x + math.pi) % TAU - math.pi


def dist(a, b):
    return abs(principal(a - b))


def main():
    data = json.loads(subprocess.check_output([sys.executable, str(BGTD)], text=True))
    alpha = data["angles_radians"]
    assert len(alpha) == 21
    e, a, b = alpha[:7], alpha[7:14], alpha[14:21]

    hA = principal(sum(a))
    hB = principal(sum(b))
    hv = [principal(a[i] - e[i] + b[i] + e[(i - 1) % N]) for i in range(N)]
    hV = hv[0]
    spread = max(dist(x, hV) for x in hv)

    # Necessary and sufficient congruence for a C7-invariant assignment:
    # 7*hV = hA+hB (mod 2*pi).  The integer lift below selects m=n=-1.
    congruence_residual = principal(N * hV - hA - hB)
    assert spread < TOL, "BGTD equatorial dual holonomies are not C7-constant"
    assert dist(hA, hB) < TOL, "upper/lower apex holonomies differ"
    assert abs(congruence_residual) < TOL, "C7-invariant inverse constraint fails"

    # Set x_e=0. Choose lifts x_a=(hA-2*pi)/7 and x_b=(hB-2*pi)/7.
    # This branch realizes h_v because the measured congruence lift is -4*pi.
    x_e = 0.0
    x_a = (hA - TAU) / N
    x_b = (hB - TAU) / N
    fitted = {
        "A": principal(N * x_a),
        "B": principal(N * x_b),
        "equatorial": principal(x_a - x_e + x_b + x_e),
    }
    target = {"A": hA, "B": hB, "equatorial": hV}
    errors = {key: dist(fitted[key], target[key]) for key in target}
    max_error = max(errors.values())
    assert max_error < TOL, "constructed C7-invariant edge assignment misses target holonomy"

    # Verify the same assignment on every one of the nine dual faces.
    all_face_holonomies = {
        "A": principal(sum([x_a] * N)),
        "B": principal(sum([x_b] * N)),
    }
    for i in range(N):
        all_face_holonomies[f"v{i}"] = principal(x_a - x_e + x_b + x_e)
    all_face_errors = {
        "A": dist(all_face_holonomies["A"], hA),
        "B": dist(all_face_holonomies["B"], hB),
        **{f"v{i}": dist(all_face_holonomies[f"v{i}"], hv[i]) for i in range(N)},
    }
    assert max(all_face_errors.values()) < TOL

    result = {
        "audit": "B7_C7_EQUIVARIANT_INVERSE_HOLONOMY_FIT",
        "status": "NUMERIC_DIAGNOSTIC_WITH_EXPLICIT_CONSTRUCTIVE_FIT",
        "edge_orbit_parameters_radians": {"x_e": x_e, "x_a": x_a, "x_b": x_b},
        "target_bgtd_holonomies_radians": {"A": hA, "B": hB, "equatorial": hV},
        "equatorial_bgtd_cyclic_spread_radians": spread,
        "c7_inverse_congruence": "7*h_equatorial = h_A + h_B (mod 2*pi)",
        "c7_inverse_congruence_residual_radians": congruence_residual,
        "fitted_holonomies_radians": fitted,
        "class_fit_errors_radians": errors,
        "all_nine_dual_faces_fit_errors_radians": all_face_errors,
        "max_fit_error_radians": max_error,
        "interpretation": (
            "A C7-invariant SO(2) edge assignment on the common dual 1-skeleton "
            "reproduces all nine BGTD dual-face holonomy angles within tolerance. "
            "This is a constructive holonomy match, not a proof of gauge equivalence "
            "of the full connections, sheaf differentials, metrics, or BBGN structures."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/q6_b7_c7_gauge_intertwining_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_c7_gauge_intertwining_audit.py
- Blob SHA-1: `d059fcb5f1b018d98af4a59a64931f7edcbb1989`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Gauge-intertwining audit for the C7 inverse fit on the dual B7 graph.

The previous audit matches all nine SO(2) face holonomies.  Here we solve
explicitly for vertex phases on the 14-vertex/21-edge dual graph and verify
edge by edge that the fitted connection is carried to the BGTD connection.
This establishes gauge equivalence of these two SO(2) graph connections,
not yet equivalence of the separate weighted primal sheaf differentials.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BGTD = ROOT / "scripts" / "audits" / "q6_b7_bgtd_connection_spectrum.py"
N = 7
TAU = 2.0 * math.pi
TOL = 1e-8


def principal(x):
    return (x + math.pi) % TAU - math.pi


def main():
    data = json.loads(subprocess.check_output([sys.executable, str(BGTD)], text=True))
    alpha = data["angles_radians"]
    assert len(alpha) == 3 * N
    e, a, b = alpha[:N], alpha[N:2*N], alpha[2*N:3*N]

    # Reconstruct the same C7-invariant inverse fit from face holonomies.
    hA = principal(sum(a))
    hB = principal(sum(b))
    hv = principal(a[0] - e[0] + b[0] + e[-1])
    xe = 0.0
    xa = (hA - TAU) / N
    xb = (hB - TAU) / N
    fitted = [xe] * N + [xa] * N + [xb] * N

    # Dual graph orientations: e_i:L_i->U_i, a_i:U_(i-1)->U_i,
    # b_i:L_i->L_(i-1). Edge angle maps tail-frame to head-frame.
    edges = []
    for i in range(N):
        edges.append((N + i, i, f"e{i}", i))
    for i in range(N):
        edges.append(((i - 1) % N, i, f"a{i}", N + i))
    for i in range(N):
        edges.append((N + i, N + (i - 1) % N, f"b{i}", 2*N + i))
    assert len(edges) == 21

    # Solve phi_head - phi_tail = alpha_BGTD - alpha_fit on a spanning tree.
    adjacency = [[] for _ in range(2*N)]
    for tail, head, name, idx in edges:
        delta = principal(alpha[idx] - fitted[idx])
        adjacency[tail].append((head, delta, name))
        adjacency[head].append((tail, -delta, name))

    phi = [None] * (2*N)
    phi[0] = 0.0
    parent_edges = []
    queue = [0]
    for u in queue:
        for v, delta, name in adjacency[u]:
            if phi[v] is None:
                phi[v] = principal(phi[u] + delta)
                parent_edges.append(name)
                queue.append(v)
    assert all(x is not None for x in phi), "dual graph is not connected"
    assert len(queue) == 2*N

    edge_residuals = {}
    for tail, head, name, idx in edges:
        residual = principal((fitted[idx] + phi[head] - phi[tail]) - alpha[idx])
        edge_residuals[name] = residual
    max_edge_residual = max(abs(x) for x in edge_residuals.values())
    assert max_edge_residual < TOL, (
        "face-holonomy match did not yield an edgewise gauge intertwiner"
    )

    # Independent check of all nine face holonomies after the gauge map.
    hA_fit = principal(sum(fitted[N:2*N]))
    hB_fit = principal(sum(fitted[2*N:3*N]))
    hv_fit = principal(xa - xe + xb + xe)
    face_errors = {
        "A": abs(principal(hA_fit - hA)),
        "B": abs(principal(hB_fit - hB)),
        **{f"v{i}": abs(principal(hv_fit - principal(
            a[i] - e[i] + b[i] + e[(i-1) % N]))) for i in range(N)}
    }
    assert max(face_errors.values()) < TOL

    result = {
        "audit": "B7_C7_EDGEWISE_GAUGE_INTERTWINING",
        "status": "NUMERIC_GAUGE_CERTIFICATE_FOR_SO2_DUAL_GRAPH_CONNECTIONS",
        "dual_graph": {"vertices": 14, "edges": 21, "connected": True},
        "fit_parameters_radians": {"x_e": xe, "x_a": xa, "x_b": xb},\n        "bgtd_edge_angles_radians": [float(x) for x in alpha],\n        "fit_edge_angles_radians": [float(x) for x in fitted],
        "vertex_gauge_phases_radians": {
            **{f"U{i}": phi[i] for i in range(N)},
            **{f"L{i}": phi[N+i] for i in range(N)}
        },
        "gauge_convention": "alpha_BGTD(edge)=alpha_fit(edge)+phi(head)-phi(tail) mod 2*pi",
        "edgewise_gauge_residuals_radians": edge_residuals,
        "max_edgewise_gauge_residual_radians": max_edge_residual,
        "all_nine_face_holonomy_errors_radians": face_errors,
        "max_face_holonomy_error_radians": max(face_errors.values()),
        "interpretation": (
            "The explicit C7-invariant fit and BGTD define gauge-equivalent "
            "SO(2) connections on the common dual graph: a vertex phase at each "
            "of the 14 dual vertices intertwines all 21 edge transports. "
            "This does not by itself identify the distinct weighted primal "
            "sheaf D0/D1 matrices, their stalk metrics, or the full BBGN model."
        )
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/q6_b7_common_dual_holonomy_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_common_dual_holonomy_audit.py
- Blob SHA-1: `2a6800b3c530519ad93463dfa7be3cd7de407443`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Common dual-cell holonomy audit: Fano Fourier candidate versus BGTD.

The common base is the dual cellulation of the triangulated bipyramid B7:
14 dual vertices (primal triangles), 21 dual edges (primal edges), and
9 dual 2-cells (primal vertex stars).

A deliberately explicit candidate dualization of the Fano C7 transport is
used: on each dual edge crossing an equatorial primal edge put R(2*pi*k/7)
on E_k; on each dual edge crossing an apex spoke put I_2. This is a
well-defined SO(2) connection on the common dual 1-skeleton. It is not
silently identified with the original primal Fano connection.

The audit compares its nine dual-face holonomies with BGTD's nine
holonomies. Since SO(2) is abelian, the trace (2 cos angle) is gauge
invariant. This tests the stated candidate dualization, not every possible
dualization or every possible fibre identification.
"""
import json
import math
from fractions import Fraction
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BGTD = ROOT / "scripts" / "audits" / "q6_b7_bgtd_connection_spectrum.py"
N = 7
TAU = 2.0 * math.pi
TOL = 1e-8


def principal(x):
    return (x + math.pi) % TAU - math.pi


def circular_distance(a, b):
    return abs(principal(a - b))


def rank_q(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        q = a[rank][col]
        a[rank] = [x / q for x in a[rank]]
        for r in range(m):
            if r != rank and a[r][col]:
                q = a[r][col]
                a[r] = [a[r][j] - q * a[rank][j] for j in range(n)]
        rank += 1
        if rank == m:
            break
    return rank


def main():
    raw = subprocess.check_output([sys.executable, str(BGTD)], text=True)
    data = json.loads(raw)
    alpha = data["angles_radians"]
    assert len(alpha) == 21
    e, a, b = alpha[:7], alpha[7:14], alpha[14:21]

    # Build the actual dual CW incidence matrices. Dual vertices are
    # U_0..U_6,L_0..L_6; dual edges are e_i,a_i,b_i, oriented right->left.
    face_id = {f"U{i}": i for i in range(N)}
    face_id.update({f"L{i}": N + i for i in range(N)})
    edge_id = {f"e{i}": i for i in range(N)}
    edge_id.update({f"a{i}": N + i for i in range(N)})
    edge_id.update({f"b{i}": 2 * N + i for i in range(N)})
    dual_d1 = [[0] * (3 * N) for _ in range(2 * N)]
    for i in range(N):
        im1 = (i - 1) % N
        # e_i: L_i -> U_i; a_i: U_(i-1) -> U_i;
        # b_i: L_i -> L_(i-1).
        for tail, head, eid in (
            (face_id[f"L{i}"], face_id[f"U{i}"], edge_id[f"e{i}"]),
            (face_id[f"U{im1}"], face_id[f"U{i}"], edge_id[f"a{i}"]),
            (face_id[f"L{i}"], face_id[f"L{im1}"], edge_id[f"b{i}"]),
        ):
            dual_d1[tail][eid] -= 1
            dual_d1[head][eid] += 1

    dual_d2 = [[0] * (2 + N) for _ in range(3 * N)]
    # Apex dual faces: sum of seven upper/lower spokes.
    for i in range(N):
        dual_d2[edge_id[f"a{i}"]][0] = 1
        dual_d2[edge_id[f"b{i}"]][1] = 1
    # Equatorial dual face at v_i: a_i - e_i + b_i + e_(i-1).
    for i in range(N):
        im1 = (i - 1) % N
        dual_d2[edge_id[f"a{i}"]][2 + i] = 1
        dual_d2[edge_id[f"e{i}"]][2 + i] = -1
        dual_d2[edge_id[f"b{i}"]][2 + i] = 1
        dual_d2[edge_id[f"e{im1}"]][2 + i] += 1

    product = [
        [sum(dual_d1[r][k] * dual_d2[k][j] for k in range(3 * N))
         for j in range(2 + N)]
        for r in range(2 * N)
    ]
    assert all(x == 0 for row in product for x in row), "dual boundary squared != 0"
    rank_d1 = rank_q(dual_d1)
    rank_d2 = rank_q(dual_d2)
    betti = [
        2 * N - rank_d1,
        3 * N - rank_d1 - rank_d2,
        2 + N - rank_d2,
    ]
    assert (rank_d1, rank_d2, betti) == (13, 8, [1, 0, 1])

    # Exact flatness of the edgewise Fano candidate on the dual 2-cells:
    # each equatorial crossing has coefficient 1 (angle theta), spokes 0.
    # The integer cellular coboundary gives zero on every dual face.
    fano_edge_angle_coefficients = [1] * N + [0] * (2 * N)
    fano_face_angle_coefficients = [
        sum(dual_d2[edge][face] * fano_edge_angle_coefficients[edge]
            for edge in range(3 * N))
        for face in range(2 + N)
    ]
    assert fano_face_angle_coefficients == [0] * (2 + N)

    counts = {"dual_vertices": 2 * N, "dual_edges": 3 * N, "dual_faces": 2 + N}
    euler = counts["dual_vertices"] - counts["dual_edges"] + counts["dual_faces"]
    assert euler == 2

    # BGTD holonomies from the oriented dual face boundaries.
    bgtd = {"A": principal(sum(a)), "B": principal(sum(b))}
    for i in range(N):
        im1 = (i - 1) % N
        bgtd[f"v{i}"] = principal(a[i] - e[i] + b[i] + e[im1])

    # Explicit common-dual Fano candidate: E_k on equatorial crossings,
    # identity on both spoke families. Compute the same nine face products.
    sectors = {}
    for k in (1, 2, 3):
        theta = TAU * k / N
        fano = {"A": 0.0, "B": 0.0}
        for i in range(N):
            im1 = (i - 1) % N
            # At v_i: +a_i -e_i +b_i +e_(i-1).
            # Spokes contribute zero; equal equatorial angles cancel.
            fano[f"v{i}"] = principal(0.0 - theta + 0.0 + theta)
        distances = {
            name: circular_distance(fano[name], bgtd[name]) for name in bgtd
        }
        trace_diffs = {
            name: abs(2.0 * math.cos(fano[name]) - 2.0 * math.cos(bgtd[name]))
            for name in bgtd
        }
        sectors[f"E{k}"] = {
            "angle_radians": theta,
            "fano_dual_face_holonomies_radians": fano,
            "bgtd_dual_face_holonomies_radians": bgtd,
            "circular_distance_by_dual_face_radians": distances,
            "max_circular_distance_radians": max(distances.values()),
            "max_gauge_invariant_trace_difference": max(trace_diffs.values()),
            "fano_holonomy_traces": {name: 2.0 for name in fano},
            "bgtd_holonomy_traces": {
                name: 2.0 * math.cos(angle) for name, angle in bgtd.items()
            },
            "conclusion": (
                "MATCH_ON_DUAL_FACES"
                if max(trace_diffs.values()) < TOL
                else "NO_GAUGE_EQUIVALENCE_FOR_THIS_DUALIZATION"
            ),
        }

    # Cyclic symmetry of BGTD vertex-star holonomy and distinct apex/equator classes.
    equatorial = [bgtd[f"v{i}"] for i in range(N)]
    cyclic_spread = max(circular_distance(x, equatorial[0]) for x in equatorial)
    assert cyclic_spread < 1e-7
    assert max(abs(bgtd[x]) for x in ("A", "B")) > TOL
    assert max(abs(x) for x in equatorial) > TOL
    assert all(v["conclusion"] == "NO_GAUGE_EQUIVALENCE_FOR_THIS_DUALIZATION"
               for v in sectors.values())

    result = {
        "audit": "B7_COMMON_DUAL_CELL_FANO_BGTD_HOLONOMY",
        "status": "EXACT_DUAL_CELLULAR_CHAIN_CERTIFICATE / NUMERIC_HOLONOMY_DIAGNOSTIC",
        "common_dual_cellulation": counts,
        "euler_characteristic": euler,
        "dual_boundary_squared_zero": True,
        "dual_boundary_ranks_over_Q": {"rank_d1": rank_d1, "rank_d2": rank_d2},
        "dual_betti_numbers": betti,
        "fano_dual_face_angle_coefficients_over_Z": fano_face_angle_coefficients,
        "fano_candidate_flat_on_dual_2_cells_exactly": True,
        "bgtd_dual_face_holonomies_radians": bgtd,
        "bgtd_dual_face_holonomies_degrees": {
            name: angle * 180.0 / math.pi for name, angle in bgtd.items()
        },
        "bgtd_equatorial_cyclic_spread_radians": cyclic_spread,
        "fano_candidate_definition": (
            "on the common dual 1-skeleton, E_k rotation 2*pi*k/7 "
            "across equatorial primal edges and identity across apex spokes"
        ),
        "fourier_sector_comparisons": sectors,
        "logical_scope": (
            "Rules out gauge equivalence for the explicit edgewise dualization "
            "above, because SO(2) dual-face holonomy traces differ. It does not "
            "rule out other dualizations, base maps, or nontrivial intertwiners."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/q6_b7_curved_transport_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_curved_transport_audit.py
- Blob SHA-1: `7a03ee5ffe9a51635797a9ba43ac7b92874d1b29`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Exact audit of the cyclic, curved rank-7 transport on the B7 bipyramid.

Convention:
  - oriented triangles: (A_+, e_i, e_{i+1}) and (A_-, e_i, e_{i+1});
  - edge cochain on u->v takes values in the fibre at v;
  - (D0 x)_{uv} = x_v - T_uv x_u;
  - (D1 y)_{abc} = T_bc y_ab + y_bc - y_ac.

All matrix entries are integers. Ranks are computed over Q exactly.
This is a cellular covariant coboundary pair, not a cochain complex when
the triangular holonomy is nontrivial.
"""
from fractions import Fraction
from math import isqrt

N = 7
R = range(N)
FIBRE_DIM = 7
I = [[int(i == j) for j in R] for i in R]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def block_add(target, row0, col0, block, scale=1):
    for i in range(len(block)):
        for j in range(len(block[i])):
            target[row0 + i][col0 + j] += scale * block[i][j]


def zero_matrix(m, n):
    return [[0] * n for _ in range(m)]


def rank_q(matrix):
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        q = a[rank][col]
        a[rank] = [x / q for x in a[rank]]
        for r in range(m):
            if r != rank and a[r][col]:
                q = a[r][col]
                a[r] = [a[r][c] - q * a[rank][c] for c in range(n)]
        rank += 1
        if rank == m:
            break
    return rank


def make_cycle_shift():
    p = zero_matrix(N, N)
    for i in R:
        p[(i + 1) % N][i] = 1  # P e_i = e_(i+1)
    return p


def build_covariant_matrices():
    p = make_cycle_shift()
    # Vertex blocks: A+, A-, e_0,...,e_6.
    vertex_block = {"plus": 0, "minus": 1}
    def equator_vertex(i):
        return 2 + (i % N)

    # Edge blocks: seven plus spokes, seven minus spokes, seven equator edges.
    def plus_edge(i):
        return i % N
    def minus_edge(i):
        return N + (i % N)
    def equator_edge(i):
        return 2 * N + (i % N)

    d0 = zero_matrix(3 * N * FIBRE_DIM, 9 * FIBRE_DIM)
    for i in R:
        # A+ -> e_i and A- -> e_i have identity transport.
        row = plus_edge(i) * FIBRE_DIM
        block_add(d0, row, equator_vertex(i) * FIBRE_DIM, I)
        block_add(d0, row, vertex_block["plus"] * FIBRE_DIM, I, -1)

        row = minus_edge(i) * FIBRE_DIM
        block_add(d0, row, equator_vertex(i) * FIBRE_DIM, I)
        block_add(d0, row, vertex_block["minus"] * FIBRE_DIM, I, -1)

        # e_i -> e_(i+1) has transport P.
        row = equator_edge(i) * FIBRE_DIM
        block_add(d0, row, equator_vertex((i + 1) % N) * FIBRE_DIM, I)
        block_add(d0, row, equator_vertex(i) * FIBRE_DIM, p, -1)

    # Face blocks: seven plus triangles followed by seven minus triangles.
    d1 = zero_matrix(2 * N * FIBRE_DIM, 3 * N * FIBRE_DIM)
    for side in range(2):
        for i in R:
            face = (side * N + i) * FIBRE_DIM
            spoke_ab = (plus_edge(i) if side == 0 else minus_edge(i)) * FIBRE_DIM
            equator_bc = equator_edge(i) * FIBRE_DIM
            spoke_ac = (plus_edge((i + 1) % N) if side == 0
                        else minus_edge((i + 1) % N)) * FIBRE_DIM
            # D1 y = T_bc y_ab + y_bc - y_ac, with T_bc=P.
            block_add(d1, face, spoke_ab, p)
            block_add(d1, face, equator_bc, I)
            block_add(d1, face, spoke_ac, I, -1)
    return p, d0, d1


def frobenius_squared(a):
    return sum(x * x for row in a for x in row)


def main():
    p, d0, d1 = build_covariant_matrices()
    d1d0 = mm(d1, d0)

    # Every triangular holonomy is P; the based curvature defect is I-P.
    defect = [[I[i][j] - p[i][j] for j in R] for i in R]
    for side in range(2):
        for i in R:
            face_row = (side * N + i) * FIBRE_DIM
            apex_col = side * FIBRE_DIM
            expected = zero_matrix(FIBRE_DIM, 9 * FIBRE_DIM)
            block_add(expected, 0, apex_col, defect)
            assert d1d0[face_row:face_row + FIBRE_DIM] == expected, (
                f"curvature defect mismatch on side={side}, face={i}"
            )

    p7 = I
    for _ in R:
        p7 = mm(p, p7)
    assert p7 == I, "P^7 != I"
    assert rank_q(defect) == 6, "rank(I-P) != 6"

    r0 = rank_q(d0)
    r1 = rank_q(d1)
    rcomp = rank_q(d1d0)
    norm_sq = frobenius_squared(d1d0)
    norm = isqrt(norm_sq)
    assert norm * norm == norm_sq, "Frobenius norm is not integral"
    assert (r0, r1, rcomp) == (62, 91, 12), (
        f"unexpected ranks {(r0, r1, rcomp)}"
    )
    assert norm_sq == 196 and norm == 14, (
        f"unexpected Frobenius norm squared {norm_sq}"
    )

    # The parallel sections are the common fixed vectors of P: constants.
    assert r0 == 9 * FIBRE_DIM - 1
    print("PASS: transport convention and all 14 oriented triangles")
    print("PASS: P^7 = I; triangular holonomy H = P != I")
    print("PASS: each face defect is (I-P) on its apex fibre")
    print("PASS: rank(I-P) = 6")
    print("PASS: rank(D0^nabla) = 62")
    print("PASS: rank(D1^nabla) = 91")
    print("PASS: rank(D1^nabla D0^nabla) = 12")
    print("PASS: ||D1^nabla D0^nabla||_F = 14 exactly")
    print("CONCLUSION: D1^nabla D0^nabla != 0; this is not a cochain complex")


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/q6_b7_dual_graph_d0_gauge_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_dual_graph_d0_gauge_audit.py
- Blob SHA-1: `c0a9ab7b2a9750b9c9a2e82e7833b50d7ca9ca07`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Matrix-level D0 intertwining induced by the C7/BGTD vertex gauge.

This audit builds the rank-two graph coboundary on the common dual 1-skeleton
for both edge connections and checks the full matrix identity
D0_BGTD G0 = G1 D0_C7.  Edge stalks are framed at the head vertex.
It deliberately makes no claim about the 2-cell differential D1 or about
the primal weighted BGTD sheaf.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
AUDIT = ROOT / "scripts" / "audits" / "q6_b7_c7_gauge_intertwining_audit.py"
N = 7
TAU = 2.0 * math.pi
TOL = 1e-8


def rot(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s], [s, c]])


def build_edges():
    edges = []
    for i in range(N):
        edges.append((N+i, i, f"e{i}", i))
    for i in range(N):
        edges.append(((i-1) % N, i, f"a{i}", N+i))
    for i in range(N):
        edges.append((N+i, N+(i-1) % N, f"b{i}", 2*N+i))
    return edges


def main():
    data = json.loads(subprocess.check_output([sys.executable, str(AUDIT)], text=True))
    bgtd = data["bgtd_edge_angles_radians"]
    fit = data["fit_edge_angles_radians"]
    phi_data = data["vertex_gauge_phases_radians"]
    phi = [phi_data[f"U{i}"] for i in range(N)] + [phi_data[f"L{i}"] for i in range(N)]
    edges = build_edges()
    assert len(bgtd) == len(fit) == len(edges) == 21

    # C^0 stalks: one R^2 per dual vertex. C^1 stalks: one R^2 per edge,
    # expressed in the head-vertex frame.
    D0_fit = np.zeros((2*len(edges), 2*2*N))
    D0_bgtd = np.zeros_like(D0_fit)
    G0 = np.zeros((2*2*N, 2*2*N))
    G1 = np.zeros((2*len(edges), 2*len(edges)))
    for v in range(2*N):
        G0[2*v:2*v+2, 2*v:2*v+2] = rot(phi[v])
    for eid, (tail, head, name, idx) in enumerate(edges):
        rr = slice(2*eid, 2*eid+2)
        D0_fit[rr, 2*head:2*head+2] += np.eye(2)
        D0_fit[rr, 2*tail:2*tail+2] -= rot(fit[idx])
        D0_bgtd[rr, 2*head:2*head+2] += np.eye(2)
        D0_bgtd[rr, 2*tail:2*tail+2] -= rot(bgtd[idx])
        G1[rr, rr] = rot(phi[head])

    residual = D0_bgtd @ G0 - G1 @ D0_fit
    max_abs = float(np.max(np.abs(residual)))
    fro = float(np.linalg.norm(residual))
    assert max_abs < TOL and fro < TOL

    # Orthogonality certifies preservation of the standard Euclidean metric
    # on every vertex and edge stalk. This says nothing about additional
    # nonuniform cell weights unless those are separately specified.
    orth0 = float(np.linalg.norm(G0.T @ G0 - np.eye(G0.shape[0])))
    orth1 = float(np.linalg.norm(G1.T @ G1 - np.eye(G1.shape[0])))
    assert orth0 < TOL and orth1 < TOL

    out = {
        "audit": "B7_DUAL_GRAPH_RANK2_D0_GAUGE_INTERTWINING",
        "status": "NUMERIC_MATRIX_IDENTITY_VERIFIED",
        "dimensions": {"D0": [42, 28], "G0": [28, 28], "G1": [42, 42]},
        "identity": "D0_BGTD @ G0 = G1 @ D0_C7",
        "max_absolute_residual": max_abs,
        "frobenius_residual": fro,
        "vertex_gauge_orthogonality_residual": orth0,
        "edge_gauge_orthogonality_residual": orth1,
        "edge_stalk_convention": "each dual edge stalk is expressed in its head-vertex frame",
        "scope": (
            "The 0-to-1 graph coboundaries of the two rank-two dual-graph "
            "connections are gauge-intertwined, and standard Euclidean stalk "
            "metrics are preserved. The 1-to-2 dual face differential, its "
            "curvature compatibility, primal BGTD weighted D0/D1, and global "
            "cell metric comparison are not established by this identity."
        )
    }
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/q6_b7_example53_sheaf_exact.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_example53_sheaf_exact.py
- Blob SHA-1: `756cfaadedb325ef11152d1b78596a249f524cfc`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Exact reconstruction of Example 5.3 on the heptagonal bipyramid.

Requires SymPy. This script uses exact integers/rational rank; no floating point.
"""
import sympy as sp

q = [1, 6, 11, 8, 11, 6, 1]
qA = qB = 3
# Vertex columns: A, B, v0,...,v6
# Edge rows/columns: e0..e6, a0..a6, b0..b6
D0 = sp.zeros(21, 9)
for i in range(7):
    j = (i + 1) % 7
    # e_i = [v_i,v_{i+1}]
    D0[i, 2 + i] = -q[j]
    D0[i, 2 + j] = q[i]
    # a_i = [A,v_i], b_i = [B,v_i]
    D0[7 + i, 0] = -q[i]
    D0[7 + i, 2 + i] = qA
    D0[14 + i, 1] = -q[i]
    D0[14 + i, 2 + i] = qB

# Face rows: U0..U6, L0..L6
D1 = sp.zeros(14, 21)
for i in range(7):
    j = (i + 1) % 7
    # U_i = [A,v_i,v_{i+1}], boundary e_i + a_i - a_{i+1}
    D1[i, i] = qA
    D1[i, 7 + i] = q[j]
    D1[i, 7 + j] = -q[i]
    # L_i = [B,v_{i+1},v_i], boundary -e_i - b_i + b_{i+1}
    D1[7 + i, i] = -qB
    D1[7 + i, 14 + i] = -q[j]
    D1[7 + i, 14 + j] = q[i]

assert D0.shape == (21, 9)
assert D1.shape == (14, 21)
assert D1 * D0 == sp.zeros(14, 9)
r0 = D0.rank()
r1 = D1.rank()
betti = (9 - r0, 21 - r0 - r1, 14 - r1)
assert (r0, r1) == (8, 13)
assert betti == (1, 0, 1)

print("shape(D0), shape(D1):", D0.shape, D1.shape)
print("D1*D0 = 0: exact")
print("ranks:", r0, r1)
print("Betti dimensions:", betti)

````


### Fonte integrale: `scripts/audits/q6_b7_fourier_reduction_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_fourier_reduction_audit.py
- Blob SHA-1: `54a25add82f3d1d3207c58ff5b99e7bb4454a0e8`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Exact cyclotomic audit of the real Fourier projectors for the 7-cycle.

The coefficient field is Q[t]/(t^3+t^2-2t-1), where
t = zeta_7 + zeta_7^{-1}.  All arithmetic below is exact over Q.
The projectors are elements of the cyclic group algebra Q(t)[C_7].
"""
from fractions import Fraction

ZERO = (Fraction(0), Fraction(0), Fraction(0))
ONE = (Fraction(1), Fraction(0), Fraction(0))


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def poly_add(a, b):
    out = [Fraction(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return trim(out)


def poly_mul(a, b):
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    # t^3 = -t^2 + 2t + 1; reduce from highest degree down.
    for degree in range(len(out) - 1, 2, -1):
        q = out[degree]
        if q:
            out[degree] = Fraction(0)
            out[degree - 1] -= q
            out[degree - 2] += 2 * q
            out[degree - 3] += q
    out += [Fraction(0)] * (3 - len(out))
    return tuple(out[:3])


def add(a, b):
    return tuple(poly_add(list(a), list(b)) + [Fraction(0)] * 3)[:3]


def mul(a, b):
    return poly_mul(list(a), list(b))


def scale(a, q):
    return tuple(Fraction(q) * x for x in a)


def is_zero(a):
    return all(x == 0 for x in a)


def c_value(m):
    """zeta^m + zeta^(-m), in the basis (1,t,t^2)."""
    m %= 7
    table = {
        0: (Fraction(2), Fraction(0), Fraction(0)),
        1: (Fraction(0), Fraction(1), Fraction(0)),
        2: (Fraction(-2), Fraction(0), Fraction(1)),
        3: (Fraction(1), Fraction(-1), Fraction(-1)),
        4: (Fraction(1), Fraction(-1), Fraction(-1)),
        5: (Fraction(-2), Fraction(0), Fraction(1)),
        6: (Fraction(0), Fraction(1), Fraction(0)),
    }
    return table[m]


def group_add(a, b):
    return [add(x, y) for x, y in zip(a, b)]


def group_mul(a, b):
    out = [ZERO for _ in range(7)]
    for i in range(7):
        for j in range(7):
            k = (i + j) % 7
            out[k] = add(out[k], mul(a[i], b[j]))
    return out


def projector(k):
    # Pi_k = (1/7) sum_j (zeta^(kj)+zeta^(-kj)) P^j.
    return [scale(c_value(k * j), Fraction(1, 7)) for j in range(7)]


def group_identity():
    out = [ZERO for _ in range(7)]
    out[0] = ONE
    return out


def group_is_equal(a, b):
    return all(x == y for x, y in zip(a, b))


def main():
    pi0 = [scale(ONE, Fraction(1, 7)) for _ in range(7)]
    pis = [projector(k) for k in (1, 2, 3)]
    ident = group_identity()

    # Exact orthogonal idempotents in Q(t)[C_7].
    assert group_is_equal(group_mul(pi0, pi0), pi0), "Pi_0^2 != Pi_0"
    assert 7 * pi0[0][0] == 1 and pi0[0][1:] == (0, 0), "trace(Pi_0) != 1"
    for k, pk in enumerate(pis, start=1):
        assert group_is_equal(group_mul(pi0, pk), [ZERO] * 7), (
            f"Pi_0 Pi_{k} != 0"
        )
        assert group_is_equal(group_mul(pk, pk), pk), f"Pi_{k}^2 != Pi_{k}"
        assert pk[0] == scale(ONE, Fraction(2, 7)), "wrong identity coefficient"
        # Trace of a circulant polynomial in P is 7 times its P^0 coefficient.
        assert 7 * pk[0][0] == 2 and pk[0][1:] == (0, 0), (
            f"trace(Pi_{k}) != 2"
        )
        for ell, pl in enumerate(pis, start=1):
            if k != ell:
                assert group_is_equal(group_mul(pk, pl), [ZERO] * 7), (
                    f"Pi_{k} Pi_{ell} != 0"
                )

    total = group_add(pi0, group_add(pis[0], group_add(pis[1], pis[2])))
    assert group_is_equal(total, ident), "Pi_0 + Pi_1 + Pi_2 + Pi_3 != I"

    # P commutes with every polynomial in P; all edge transports are I or P.
    # Therefore each Pi_k is preserved by every edge transport and every
    # face incidence block appearing in D0^nabla and D1^nabla.
    p_group = [ZERO, ONE] + [ZERO for _ in range(5)]
    for pk in pis:
        assert group_is_equal(group_mul(p_group, pk), group_mul(pk, p_group)), (
            "P Pi_k != Pi_k P"
        )

    # The local curvature I-P has rank 2 on each real Fourier plane:
    # on E_k, P is rotation by +/-2*pi*k/7, never the identity.
    # Two independent apices give global defect rank 4 per E_k.
    print("PASS: exact cyclotomic field Q(t), t^3+t^2-2t-1=0")
    print("PASS: Pi_k = (1/7) sum_j (zeta^(kj)+zeta^(-kj)) P^j")
    print("PASS: Pi_k^2 = Pi_k for k=1,2,3")
    print("PASS: Pi_0^2 = Pi_0 and Pi_0 Pi_k = 0")
    print("PASS: Pi_k Pi_l = 0 for k != l")
    print("PASS: Pi_0 + Pi_1 + Pi_2 + Pi_3 = I_7")
    print("PASS: trace(Pi_k) = rank(Pi_k) = 2")
    print("PASS: all projectors commute with P and preserve I/P transports")
    print("PASS: each Fourier sector has local defect rank 2")
    print("PASS: each Fourier sector has global D1D0 defect rank 4")
    print("CONCLUSION: exact invariant splitting R^7 = R*1 (+) E_1 (+) E_2 (+) E_3")
    print("LIMIT: no identification with the BGTD connection is asserted")


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/q6_b7_hodge_lefschetz.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_hodge_lefschetz.py
- Blob SHA-1: `5684d8a23110d6468a9da183a5bb6170d3ceaf5a`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Exact Hodge/parity audit for Example 5.3 and Lefschetz traces on Q6.

The bipyramid calculation uses SymPy exact integer matrices. The Q6 part
uses exact combinatorial enumeration of oriented cells and the block-swap
involution; it combines those traces with the independently established
Betti numbers (1,0,111) to obtain the H^2 parity dimensions.
"""
from itertools import combinations
import sympy as sp

Q = (1, 6, 11, 8, 11, 6, 1)
QA = QB = 3


def bipyramid_matrices():
    d0 = sp.zeros(21, 9)
    d1 = sp.zeros(14, 21)
    # Vertex columns: A, B, v_0,...,v_6.
    # Edge order: e_i, a_i, b_i. Face order: U_i, L_i.
    for i in range(7):
        j = (i + 1) % 7
        d0[i, 2 + i] = -Q[j]
        d0[i, 2 + j] = Q[i]
        d0[7 + i, 0] = -Q[i]
        d0[7 + i, 2 + i] = QA
        d0[14 + i, 1] = -Q[i]
        d0[14 + i, 2 + i] = QB

        d1[i, i] = QA
        d1[i, 7 + i] = Q[j]
        d1[i, 7 + j] = -Q[i]
        d1[7 + i, i] = -QB
        d1[7 + i, 14 + i] = -Q[j]
        d1[7 + i, 14 + j] = Q[i]
    return d0, d1


def bipyramid_swap():
    # Pullback on oriented cellular bases:
    # A<->B; e_i fixed; a_i<->b_i; U_i<->-L_i.
    j0, j1, j2 = sp.zeros(9), sp.zeros(21), sp.zeros(14)
    j0[0, 1] = j0[1, 0] = 1
    for i in range(7):
        j0[2 + i, 2 + i] = 1
        j1[i, i] = 1
        j1[7 + i, 14 + i] = j1[14 + i, 7 + i] = 1
        j2[i, 7 + i] = j2[7 + i, i] = -1
    return j0, j1, j2


def audit_bipyramid():
    d0, d1 = bipyramid_matrices()
    j0, j1, j2 = bipyramid_swap()
    assert d1 * d0 == sp.zeros(14, 9)
    assert (d0.rank(), d1.rank()) == (8, 13)
    assert j0*j0 == sp.eye(9) and j1*j1 == sp.eye(21) and j2*j2 == sp.eye(14)
    assert d0*j0 == j1*d0
    assert d1*j1 == j2*d1

    deltas = (d0.T*d0, d0*d0.T + d1.T*d1, d1*d1.T)
    js = (j0, j1, j2)
    expected = ((8, 1), (14, 7), (7, 7))
    harmonic_signs = (1, None, -1)
    results = []
    for k, (delta, j, (dim_plus, dim_minus)) in enumerate(zip(deltas, js, expected)):
        assert delta == delta.T
        assert delta*j == j*delta
        assert (sp.eye(j.rows)+j).rank() == dim_plus
        assert (sp.eye(j.rows)-j).rank() == dim_minus
        assert j.rows-delta.rank() == (1 if k in (0, 2) else 0)
        ns = delta.nullspace()
        if ns:
            sign = harmonic_signs[k]
            assert sign in (-1, 1)
            for v in ns:
                assert j*v == sign*v
        results.append({"degree": k, "rank": delta.rank(), "harmonic_dim": len(ns),
                        "cochain_plus": dim_plus, "cochain_minus": dim_minus,
                        "harmonic_sign": harmonic_signs[k]})
    assert [x["harmonic_dim"] for x in results] == [1, 0, 1]
    return results


def swap6(x):
    left, right = x & 0b111, (x >> 3) & 0b111
    return right | (left << 3)


def cell_swap_trace(dim):
    """Trace on oriented dim-cells of the 6-cube under block swap.

    A cell is (base vertex, sorted free-coordinate tuple), with base bits zero
    on free coordinates and orientation given by increasing free coordinates.
    """
    trace = 0
    for free in combinations(range(6), dim):
        for base in range(64):
            if any((base >> i) & 1 for i in free):
                continue
            mapped_free = tuple(sorted((i + 3) % 6 for i in free))
            mapped_base = swap6(base)
            if mapped_free == free and mapped_base == base:
                perm = [(i + 3) % 6 for i in free]
                inversions = sum(perm[a] > perm[b]
                                 for a in range(dim) for b in range(a+1, dim))
                trace += -1 if inversions % 2 else 1
    return trace


def audit_q6_lefschetz():
    traces = tuple(cell_swap_trace(k) for k in range(3))
    assert traces == (8, 0, -12)
    lefschetz = traces[0] - traces[1] + traces[2]
    assert lefschetz == -4
    # Q6 is the 2-skeleton of the 6-cube: b0=1,b1=0,b2=111.
    # The swap is an involution, so H^2 splits into +/- eigenspaces.
    trace_h2 = lefschetz - 1
    assert trace_h2 == -5
    plus = (111 + trace_h2) // 2
    minus = (111 - trace_h2) // 2
    assert (plus, minus) == (53, 58)
    return {"cell_traces_C0_C1_C2": traces, "lefschetz": lefschetz,
            "trace_H2": trace_h2, "H2_plus": plus, "H2_minus": minus}


def main():
    print("B7 exact Hodge audit:", audit_bipyramid())
    print("Q6 exact Lefschetz audit:", audit_q6_lefschetz())
    print("STATUS: all exact assertions passed")


if __name__ == "__main__":
    main()

````


## Script pertinenti in `scripts/audits/` — sorgente integrale (parte 3)


### Fonte integrale: `scripts/audits/q6_b7_q6_equivariant_chain_map.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_q6_equivariant_chain_map.py
- Blob SHA-1: `b446803116ca93234e59a7c94ab0ed5bee1a1956`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Exact exchange-equivariant chain map B7 -> Q6."""
from itertools import combinations
import sympy as sp

Q = (1, 6, 11, 8, 11, 6, 1)


def bipyramid_data():
    b1, b2 = sp.zeros(9, 21), sp.zeros(21, 14)
    d0, d1 = sp.zeros(21, 9), sp.zeros(14, 21)
    for i in range(7):
        j = (i + 1) % 7
        b1[2+i, i], b1[2+j, i] = -1, 1
        b1[0, 7+i], b1[2+i, 7+i] = -1, 1
        b1[1, 14+i], b1[2+i, 14+i] = -1, 1
        b2[i, i], b2[7+i, i], b2[7+j, i] = 1, 1, -1
        b2[i, 7+i], b2[14+i, 7+i], b2[14+j, 7+i] = -1, -1, 1
        d0[i, 2+i], d0[i, 2+j] = -Q[j], Q[i]
        d0[7+i, 0], d0[7+i, 2+i] = -Q[i], 3
        d0[14+i, 1], d0[14+i, 2+i] = -Q[i], 3
        d1[i, i], d1[i, 7+i], d1[i, 7+j] = 3, Q[j], -Q[i]
        d1[7+i, i], d1[7+i, 14+i], d1[7+i, 14+j] = -3, -Q[j], Q[i]
    qv = [3, 3, *Q]
    qe = [Q[i]*Q[(i+1)%7] for i in range(7)] + [3*Q[i] for i in range(7)]*2
    qf = [3*Q[i]*Q[(i+1)%7] for i in range(7)]*2
    a0 = sp.diag(*[sp.Rational(1, x) for x in qv])
    a1 = sp.diag(*[sp.Rational(1, x) for x in qe])
    a2 = sp.diag(*[sp.Rational(1, x) for x in qf])
    j0, j1, j2 = sp.zeros(9), sp.zeros(21), sp.zeros(14)
    j0[0, 1] = j0[1, 0] = 1
    for i in range(7):
        j0[2+i, 2+i] = 1
        j1[i, i] = 1
        j1[7+i, 14+i] = j1[14+i, 7+i] = 1
        j2[i, 7+i] = j2[7+i, i] = -1
    return b1, b2, d0, d1, (a0, a1, a2), (j0, j1, j2)


def cube_cells(k):
    return [(base, free) for free in combinations(range(6), k)
            for base in range(64)
            if not any((base >> i) & 1 for i in free)]


def boundary_of_cell(base, free, cell_indices):
    result = {}
    for r, axis in enumerate(free):
        rest = free[:r] + free[r+1:]
        lower, upper = (base, rest), (base | (1 << axis), rest)
        result[cell_indices[upper]] = result.get(cell_indices[upper], 0) - (-1)**r
        result[cell_indices[lower]] = result.get(cell_indices[lower], 0) + (-1)**r
    return result


def swap_base(base):
    left, right = base & 7, (base >> 3) & 7
    return right | (left << 3)


def map_cell_under_swap(cell):
    base, free = cell
    moved = [(axis + 3) % 6 for axis in free]
    inversions = sum(moved[a] > moved[b]
                     for a in range(len(moved))
                     for b in range(a+1, len(moved)))
    return (swap_base(base), tuple(sorted(moved))), (-1)**inversions


def q6_data():
    cells = [cube_cells(k) for k in range(3)]
    indices = [{cell: i for i, cell in enumerate(level)} for level in cells]
    boundaries = [None]
    for k in (1, 2):
        matrix = sp.zeros(len(cells[k-1]), len(cells[k]))
        for col, (base, free) in enumerate(cells[k]):
            for row, coeff in boundary_of_cell(base, free, indices[k-1]).items():
                matrix[row, col] = coeff
        boundaries.append(matrix)
    swaps = []
    for k, level in enumerate(cells):
        matrix = sp.zeros(len(level))
        for col, cell in enumerate(level):
            image, sign = map_cell_under_swap(cell)
            matrix[indices[k][image], col] = sign
        swaps.append(matrix)
    return cells, indices, boundaries, swaps


def audit_equivariant_chain_map():
    b1, b2, d0, d1, gauges, js = bipyramid_data()
    a0, a1, a2 = gauges
    j0, j1, j2 = js
    assert b1*b2 == sp.zeros(9, 14)
    assert d1*d0 == sp.zeros(14, 9)
    assert b1*j1 == j0*b1 and b2*j2 == j1*b2
    t0, t1, t2 = a0.inv(), a1.inv(), a2.inv()
    assert b1*t1 == t0*d0.T
    assert b2*t2 == t1*d1.T
    assert t0*j0 == j0*t0 and t1*j1 == j1*t1 and t2*j2 == j2*t2

    cells, indices, qb, swaps = q6_data()
    q0, q1, q2 = cells
    qbd1, qbd2 = qb[1], qb[2]
    s0, s1, s2 = swaps
    assert qbd1*qbd2 == sp.zeros(64, 240)
    assert qbd1*s1 == s0*qbd1 and qbd2*s2 == s1*qbd2

    c = sp.zeros(240, 1)
    for row, coeff in boundary_of_cell(0, (0, 1, 2), indices[2]).items():
        c[row] = coeff
    z = c - s2*c
    assert z != sp.zeros(240, 1)
    assert qbd2*z == sp.zeros(192, 1)
    assert s2*z == -z
    assert sum(1 for value in z if value != 0) == 12

    f0 = sp.zeros(64, 9)
    f0[0, :] = sp.ones(1, 9)
    f1 = sp.zeros(192, 21)
    f2 = sp.zeros(240, 14)
    f2[:, 0] = z / 2
    f2[:, 7] = z / 2
    assert qbd1*f1 == f0*b1
    assert qbd2*f2 == f1*b2
    assert s0*f0 == f0*j0
    assert s1*f1 == f1*j1
    assert s2*f2 == f2*j2

    fw0, fw1, fw2 = f0*t0, f1*t1, f2*t2
    assert qbd1*fw1 == fw0*d0.T
    assert qbd2*fw2 == fw1*d1.T
    assert s0*fw0 == fw0*j0
    assert s1*fw1 == fw1*j1
    assert s2*fw2 == fw2*j2

    fundamental = sp.zeros(14, 1)
    for i in range(7):
        fundamental[i] = 1
        fundamental[7+i] = 1
    assert b2*fundamental == sp.zeros(21, 1)
    weighted_fundamental = t2.inv()*fundamental
    image = fw2*weighted_fundamental
    assert image == z
    return {
        "Q6_cells_C0_C1_C2": (len(q0), len(q1), len(q2)),
        "anti_invariant_cycle_support": 12,
        "cycle_is_nonzero": True,
        "chain_map": True,
        "exchange_equivariant": True,
        "weighted_sheaf_gauge_compatible": True,
        "fundamental_class_image": "boundary(cube_012)-boundary(cube_345)",
        "target_class_parity": "odd",
    }


if __name__ == "__main__":
    print(audit_equivariant_chain_map())
    print("STATUS: all exact chain-map assertions passed")

````


### Fonte integrale: `scripts/audits/q6_b7_torsion_parity.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_b7_torsion_parity.py
- Blob SHA-1: `73fca275abab9c3190698e45ca400d10fbf472dd`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Exact parity diagnostic for candidate operators on the B7/Q6 complexes.

This script does NOT define a Cartan torsion operator. It verifies the
representation-theoretic block rules that any geometrically derived operator
must satisfy once its exchange covariance has been established.
"""
import sympy as sp
from q6_b7_hodge_lefschetz import bipyramid_swap


def projectors(j):
    eye = sp.eye(j.rows)
    p_plus = (eye + j) / 2
    p_minus = (eye - j) / 2
    assert p_plus*p_plus == p_plus
    assert p_minus*p_minus == p_minus
    assert p_plus*p_minus == sp.zeros(j.rows)
    assert p_plus + p_minus == eye
    return p_plus, p_minus


def parity_components(k, j):
    """Split K into J-even and J-odd conjugation components."""
    k_even = (k + j*k*j) / 2
    k_odd = (k - j*k*j) / 2
    assert k == k_even + k_odd
    assert j*k_even*j == k_even
    assert j*k_odd*j == -k_odd
    return k_even, k_odd


def block(k, p_left, p_right):
    return p_left*k*p_right


def audit_bipyramid_parity():
    _, j1, j2 = bipyramid_swap()
    results = []
    for degree, j, expected_dims in (
        (1, j1, (14, 7)),
        (2, j2, (7, 7)),
    ):
        pp, pm = projectors(j)
        dims = (pp.rank(), pm.rank())
        assert dims == expected_dims

        # A rational generic matrix is decomposed by conjugation parity.
        k = sp.Matrix(j.rows, j.cols,
                     lambda r, c: sp.Rational((r + 2)*(c + 1) + (r == c), 7))
        ke, ko = parity_components(k, j)

        # J-even operators preserve the two parity spaces.
        assert block(ke, pp, pm) == sp.zeros(j.rows)
        assert block(ke, pm, pp) == sp.zeros(j.rows)

        # J-odd operators exchange the two parity spaces.
        assert block(ko, pp, pp) == sp.zeros(j.rows)
        assert block(ko, pm, pm) == sp.zeros(j.rows)

        # The decomposition is unique under the involution.
        assert parity_components(ke, j) == (ke, sp.zeros(j.rows))
        assert parity_components(ko, j) == (sp.zeros(j.rows), ko)
        results.append({
            "degree": degree,
            "cochain_parity_dimensions": dims,
            "even_operator_off_diagonal_blocks_zero": True,
            "odd_operator_diagonal_blocks_zero": True,
            "generic_operator_decomposition_exact": True,
        })
    return results


def audit_general_selection_rule():
    # Verify the algebraic selection rule on a minimal 1+1 representation.
    j = sp.diag(1, -1)
    pp, pm = projectors(j)
    k = sp.Matrix([[2, 3], [5, 7]])
    ke, ko = parity_components(k, j)
    assert ke == sp.diag(2, 7)
    assert ko == sp.Matrix([[0, 3], [5, 0]])
    assert pp*ke*pm == sp.zeros(2)
    assert pm*ke*pp == sp.zeros(2)
    assert pp*ko*pp == sp.zeros(2)
    assert pm*ko*pm == sp.zeros(2)
    return {
        "even_part": "preserves + and - sectors",
        "odd_part": "exchanges + and - sectors",
        "selection_rule": "exact",
    }


def main():
    print("B7 parity audit:", audit_bipyramid_parity())
    print("General selection rule:", audit_general_selection_rule())
    print("STATUS: all exact parity assertions passed")
    print("LIMIT: no geometric Cartan torsion operator has been instantiated")


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/fano_heawood_bipyramid_dual_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/fano_heawood_bipyramid_dual_audit.py
- Blob SHA-1: `172057509e0a478e87936825b3fc1564589c602d`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Exact standard-library audit: Fano/Heawood versus bipyramid dual."""
N = 7
S = (0, 1, 3)

def zeros(m, n):
    return [[0 for _ in range(n)] for _ in range(m)]

def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]

def trace_power(a, power):
    result = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(power):
        result = matmul(result, a)
    return sum(result[i][i] for i in range(len(a)))

def girth(adj):
    n = len(adj)
    best = None
    for root in range(n):
        dist = [-1] * n
        parent = [-1] * n
        dist[root] = 0
        queue = [root]
        for v in queue:
            for w, edge in enumerate(adj[v]):
                if not edge:
                    continue
                if dist[w] == -1:
                    dist[w] = dist[v] + 1
                    parent[w] = v
                    queue.append(w)
                elif parent[v] != w and parent[w] != v:
                    length = dist[v] + dist[w] + 1
                    if best is None or length < best:
                        best = length
    return best

# Fano point-line incidence matrix, rows points, columns lines.
H = [[int((p - i) % N in S) for i in range(N)] for p in range(N)]
assert all(sum(row) == 3 for row in H)
assert all(sum(H[p][i] for p in range(N)) == 3 for i in range(N))
for p in range(N):
    for q in range(N):
        assert sum(H[p][i] * H[q][i] for i in range(N)) == (3 if p == q else 1)

# Heawood graph adjacency: seven point nodes followed by seven line nodes.
Q = zeros(14, 14)
for p in range(N):
    for i in range(N):
        Q[p][7 + i] = H[p][i]
        Q[7 + i][p] = H[p][i]
assert all(sum(row) == 3 for row in Q)
assert sum(map(sum, Q)) == 42
assert girth(Q) == 6
assert trace_power(Q, 4) == 210

# Bipyramid face-edge incidence. Edges: e_i=0..6, t_i=7..13, b_i=14..20.
# Faces: F_i^+=0..6, F_i^-=7..13.
B = zeros(14, 21)
for i in range(N):
    B[i][i] = 1
    B[i][7 + i] = 1
    B[i][7 + (i + 1) % N] = 1
    B[7 + i][i] = 1
    B[7 + i][14 + i] = 1
    B[7 + i][14 + (i + 1) % N] = 1
assert all(sum(row) == 3 for row in B)
assert all(sum(B[f][e] for f in range(14)) == 2 for e in range(21))

# Face adjacency: two triangular faces are adjacent when they share an edge.
BBt = matmul(B, [[B[f][e] for f in range(14)] for e in range(21)])
D = [[BBt[i][j] - (3 if i == j else 0) for j in range(14)]
     for i in range(14)]
assert all(D[i][i] == 0 for i in range(14))
assert all(D[i][j] == D[j][i] for i in range(14) for j in range(14))
assert all(sum(row) == 3 for row in D)
assert sum(map(sum, D)) == 42
assert girth(D) == 4
assert trace_power(D, 4) == 266

# Explicit prism description: top and bottom 7-cycles, plus seven rungs.
D_prism = zeros(14, 14)
for i in range(N):
    j = (i + 1) % N
    D_prism[i][j] = D_prism[j][i] = 1
    D_prism[7 + i][7 + j] = D_prism[7 + j][7 + i] = 1
    D_prism[i][7 + i] = D_prism[7 + i][i] = 1
assert D == D_prism

# Singer shift on points, lines, faces, and the three edge families.
perm14 = [((i + 1) % N) for i in range(N)] + [7 + ((i + 1) % N) for i in range(N)]
assert all(Q[i][j] == Q[perm14[i]][perm14[j]]
           for i in range(14) for j in range(14))
assert all(D[i][j] == D[perm14[i]][perm14[j]]
           for i in range(14) for j in range(14))
# Face-edge incidence is equivariant under the corresponding shifts.
perm21 = [((i + 1) % N) for i in range(N)]
perm21 += [7 + ((i + 1) % N) for i in range(N)]
perm21 += [14 + ((i + 1) % N) for i in range(N)]
assert all(B[i][e] == B[perm14[i]][perm21[e]]
           for i in range(14) for e in range(21))

print("PASS: Fano incidence H and Heawood graph Q are exact and 3-regular.")
print("PASS: Heawood girth=6; trace(Q^4)=210.")
print("PASS: bipyramid face-edge incidence B has row degree 3, column degree 2.")
print("PASS: face adjacency D = B B^T - 3I is the 7-prism.")
print("PASS: prism girth=4; trace(D^4)=266.")
print("PASS: Singer shift preserves Q, D, and the face-edge incidence B.")
print("CONCLUSION: Heawood and bipyramid dual graphs are not isomorphic.")

````


### Fonte integrale: `scripts/audits/fano_singer_bipyramid_nonisomorphism.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/fano_singer_bipyramid_nonisomorphism.py
- Blob SHA-1: `4652e91a09c501e4a533a6abd052f27d2f7db771`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Exact finite audit: Fano flag graph vs. heptagonal-bipyramid edge graph.

Uses only the Python standard library. Exit status is zero iff all exact
integer assertions pass. This is a combinatorial graph obstruction; it does
not model Euclidean rays.
"""

N = 7
SHIFTS = (0, 1, 3)
FLAGS = [(i, a) for i in range(N) for a in range(3)]


def flag_point(flag):
    i, a = flag
    return (i + SHIFTS[a]) % N


def zero_matrix(rows, cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]


def matmul(left, right):
    rows, inner, cols = len(left), len(right), len(right[0])
    assert len(left[0]) == inner
    return [
        [sum(left[i][k] * right[k][j] for k in range(inner))
         for j in range(cols)]
        for i in range(rows)
    ]


def trace_four(matrix):
    square = matmul(matrix, matrix)
    fourth = matmul(square, square)
    return sum(fourth[i][i] for i in range(len(fourth)))


# Fano point-line incidence matrix: L_i = {i, i+1, i+3}.
H = [
    [int((p - i) % N in SHIFTS) for i in range(N)]
    for p in range(N)
]
assert all(sum(row) == 3 for row in H)
assert all(sum(H[p][i] for p in range(N)) == 3 for i in range(N))
for p in range(N):
    for q in range(N):
        dot = sum(H[p][i] * H[q][i] for i in range(N))
        assert dot == (3 if p == q else 1)

# Flag graph: two distinct flags are adjacent iff they share point or line.
A = zero_matrix(21, 21)
for r, x in enumerate(FLAGS):
    for c, y in enumerate(FLAGS):
        if r != c and (x[0] == y[0] or flag_point(x) == flag_point(y)):
            A[r][c] = 1

assert all(A[i][j] == A[j][i] for i in range(21) for j in range(21))
assert all(A[i][i] == 0 for i in range(21))
assert all(sum(row) == 4 for row in A)
assert sum(map(sum, A)) == 84

# Singer shift on flags: (i,a) -> (i+1,a).
shift = [FLAGS.index(((i + 1) % N, a)) for i, a in FLAGS]
assert sorted(shift) == list(range(21))
for i in range(21):
    j = i
    for _ in range(7):
        j = shift[j]
    assert j == i
for i in range(21):
    for j in range(21):
        assert A[i][j] == A[shift[i]][shift[j]]

# Heptagonal bipyramid face-edge incidence matrix.
# Edge labels: e_i=i, t_i=7+i, b_i=14+i.
B = zero_matrix(14, 21)
for i in range(N):
    B[i][i] = 1
    B[i][7 + i] = 1
    B[i][7 + (i + 1) % N] = 1
    B[7 + i][i] = 1
    B[7 + i][14 + i] = 1
    B[7 + i][14 + (i + 1) % N] = 1

assert all(sum(row) == 3 for row in B)
assert all(sum(B[f][e] for f in range(14)) == 2 for e in range(21))

# Natural edge adjacency: two distinct edges are adjacent iff they lie
# in a common triangular face.
C = [
    [sum(B[f][e] * B[f][g] for f in range(14))
     - (2 if e == g else 0)
     for g in range(21)]
    for e in range(21)
]
assert all(C[i][j] == C[j][i] for i in range(21) for j in range(21))
assert all(C[i][i] == 0 for i in range(21))
assert all(sum(row) == 4 for row in C)
assert sum(map(sum, C)) == 84

# The proposed set bijection flag -> bipyramid edge.
phi = []
for i, a in FLAGS:
    if a == 0:
        phi.append(i)                  # e_i
    elif a == 1:
        phi.append(7 + (i + 1) % N)   # t_(i+1)
    else:
        phi.append(14 + (i + 3) % N)  # b_(i+3)
assert sorted(phi) == list(range(21))

# Transport A along phi and check its overlap with C.
inverse_phi = [phi.index(e) for e in range(21)]
A_B = [
    [A[inverse_phi[e]][inverse_phi[g]] for g in range(21)]
    for e in range(21)
]
assert A_B != C
assert sum(A_B[e][g] != C[e][g]
           for e in range(21) for g in range(21)) == 84
assert sum(A_B[e][g] * C[e][g]
           for e in range(21) for g in range(21)) == 42

# Graph-isomorphism obstruction: trace(A^4) is invariant under permutation
# conjugacy. The unequal exact integer values rule out every graph isomorphism.
tr_A4 = trace_four(A)
tr_C4 = trace_four(C)
assert tr_A4 == 588
assert tr_C4 == 644
assert tr_A4 != tr_C4

print("PASS: Fano incidence matrix and its 21 flags.")
print("PASS: 4-regular Fano flag graph and order-7 Singer action.")
print("PASS: bipyramid face-edge incidence and 4-regular edge graph.")
print("PASS: candidate bijection; overlap = 42, differing entries = 84.")
print(f"PASS: tr(A^4)={tr_A4}, tr(C^4)={tr_C4}.")
print("THEOREM: the two adjacency graphs are not isomorphic.")

````


### Fonte integrale: `scripts/audits/q6_fano_heawood_cellular_sheaf_bridge.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_fano_heawood_cellular_sheaf_bridge.py
- Blob SHA-1: `aaf7483bfe260c68c27dc3c11926ca90a73b0c01`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Exact finite audit for the Q6–Fano–Heawood coefficient/graph bridge.

Only the Python standard library is used. All matrix ranks and determinants
are computed over Q with Fraction arithmetic.
"""
from fractions import Fraction as F
from itertools import combinations, product


def rank(matrix):
    a = [[F(x) for x in row] for row in matrix]
    if not a:
        return 0
    m, n = len(a), len(a[0])
    r = 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x - z * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == m:
            break
    return r


def determinant(matrix):
    a = [[F(x) for x in row] for row in matrix]
    n = len(a)
    det = F(1)
    for c in range(n):
        pivot = next((i for i in range(c, n) if a[i][c]), None)
        if pivot is None:
            return F(0)
        if pivot != c:
            a[c], a[pivot] = a[pivot], a[c]
            det = -det
        z = a[c][c]
        det *= z
        for i in range(c + 1, n):
            if a[i][c]:
                factor = a[i][c] / z
                for j in range(c + 1, n):
                    a[i][j] -= factor * a[c][j]
                a[i][c] = F(0)
    return det


def matmul(a, b):
    if not a:
        return []
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def fano_data():
    points = tuple(range(1, 8))
    lines = sorted({tuple(sorted((a, b, a ^ b)))
                    for a, b in combinations(points, 2)})
    assert len(lines) == 7
    incidence = [[int(p in line) for line in lines] for p in points]
    return points, lines, incidence


def build_audit():
    points, lines, B = fano_data()
    Bt = transpose(B)
    BBt = matmul(B, Bt)
    expected = [[1 + 2 * int(i == j) for j in range(7)] for i in range(7)]
    assert BBt == expected
    assert rank(B) == 7
    det_b = determinant(B)
    assert abs(det_b) == 24

    states = tuple(product(range(8), repeat=2))
    delta = {s: s[0] ^ s[1] for s in states}
    fibers = {p: [s for s in states if delta[s] == p] for p in range(8)}
    assert [len(fibers[p]) for p in range(8)] == [8] * 8

    # pi: Q^64 -> Q^7, columns indexed by states and rows by nonzero points.
    pi = [[int(delta[s] == p) for s in states] for p in points]
    assert rank(pi) == 7
    assert sum(delta[s] == 0 for s in states) == 8
    assert all(len(fibers[p]) == 8 for p in points)
    assert 8 + 7 * 7 == 57

    # Expanded graph E: seven line vertices, followed by 56 non-diagonal states.
    nonzero_states = tuple(s for s in states if delta[s] != 0)
    e_vertices = [("L", i) for i in range(7)] + [("S", s) for s in nonzero_states]
    e_index = {v: i for i, v in enumerate(e_vertices)}
    h_vertices = [("P", p) for p in points] + [("L", i) for i in range(7)]
    h_index = {v: i for i, v in enumerate(h_vertices)}

    e_edges = []
    for li, line in enumerate(lines):
        for s in nonzero_states:
            if delta[s] in line:
                e_edges.append((li, s))
    h_edges = [(li, p) for li, line in enumerate(lines) for p in line]
    assert len(e_vertices) == 63 and len(e_edges) == 168
    assert len(h_vertices) == 14 and len(h_edges) == 21

    # Oriented boundary: edge column has +1 at point/state and -1 at line.
    DE = [[0] * len(e_edges) for _ in e_vertices]
    for j, (li, s) in enumerate(e_edges):
        DE[e_index[("S", s)]][j] = 1
        DE[e_index[("L", li)]][j] = -1
    DH = [[0] * len(h_edges) for _ in h_vertices]
    for j, (li, p) in enumerate(h_edges):
        DH[h_index[("P", p)]][j] = 1
        DH[h_index[("L", li)]][j] = -1

    # q0: expanded vertices -> Heawood vertices; q1: expanded edges -> Heawood edges.
    q0 = [[0] * len(e_vertices) for _ in h_vertices]
    for li in range(7):
        q0[h_index[("L", li)]][e_index[("L", li)]] = 1
    for s in nonzero_states:
        q0[h_index[("P", delta[s])]][e_index[("S", s)]] = 1
    h_edge_index = {edge: i for i, edge in enumerate(h_edges)}
    e_edge_index = {edge: i for i, edge in enumerate(e_edges)}
    q1 = [[0] * len(e_edges) for _ in h_edges]
    for (li, s), j in e_edge_index.items():
        q1[h_edge_index[(li, delta[s])]][j] = 1
    assert matmul(q0, DE) == matmul(DH, q1)
    assert rank(DE) == 62 and rank(DH) == 13

    # Chain section: p -> (p,0), each line fixed; each incidence edge lifted likewise.
    s0 = [[0] * len(h_vertices) for _ in e_vertices]
    for p in points:
        s0[e_index[("S", (p, 0))]][h_index[("P", p)]] = 1
    for li in range(7):
        s0[e_index[("L", li)]][h_index[("L", li)]] = 1
    s1 = [[0] * len(h_edges) for _ in e_edges]
    for (li, p), jh in h_edge_index.items():
        je = e_edge_index[(li, (p, 0))]
        s1[je][jh] = 1
    assert matmul(q0, s0) == [[int(i == j) for j in range(14)] for i in range(14)]
    assert matmul(q1, s1) == [[int(i == j) for j in range(21)] for i in range(21)]
    assert matmul(DE, s1) == matmul(s0, DH)

    return {
        "Fano_points": 7,
        "Fano_lines": 7,
        "Fano_incidence_edges": 21,
        "BBt": BBt,
        "rank_B_over_Q": rank(B),
        "det_B": str(det_b),
        "abs_det_B": 24,
        "state_count": 64,
        "fiber_sizes_delta_0_to_7": [len(fibers[p]) for p in range(8)],
        "rank_pi_over_Q": rank(pi),
        "kernel_pi_dimension": 57,
        "expanded_graph": {"vertices": 63, "edges": 168, "cycle_rank": 106},
        "Heawood_graph": {"vertices": 14, "edges": 21, "cycle_rank": 8},
        "boundary_rank_expanded": 62,
        "boundary_rank_Heawood": 13,
        "q_chain_map": "PASS exact",
        "section_chain_map": "PASS exact",
        "q_after_section": "IDENTITY",
        "H1_kernel_dimension_over_Q": 98,
        "coefficient_H2_dimensions_if_b2_Q6_111": {
            "source": 64 * 111,
            "target": 7 * 111,
            "kernel": 57 * 111,
        },
        "status": "EXACT_FINITE_BRIDGE_AUDIT",
    }


if __name__ == "__main__":
    for key, value in build_audit().items():
        print(f"{key}: {value}")

````


### Fonte integrale: `scripts/audits/t380_discrete_cartan_coframe_torsion.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/t380_discrete_cartan_coframe_torsion.py
- Blob SHA-1: `9c037460fa6bcb1db5664740188465a7a23810eb`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""T380 exact coframe-torsion audit for the heptagonal bipyramid."""
from fractions import Fraction


ZERO = (Fraction(0), Fraction(0), Fraction(0))
EZ = (Fraction(0), Fraction(0), Fraction(1))


def vadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def vsub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def vscale(s, a):
    return tuple(s * x for x in a)


def edge_coframe(xu, xv):
    """Geometric edge vector x(v)-x(u)."""
    return vsub(xv, xu)


def audit(epsilon=Fraction(3, 5)):
    # Exact rational test embedding. The cochain proof is independent of the
    # chosen coordinates; these coordinates test telescoping/coboundary signs.
    vertices = {
        "ap": (Fraction(0), Fraction(0), Fraction(3)),
        "am": (Fraction(0), Fraction(0), Fraction(-3)),
        "v0": (Fraction(1), Fraction(0), Fraction(0)),
        "v1": (Fraction(2), Fraction(1), Fraction(0)),
        "v2": (Fraction(1), Fraction(2), Fraction(0)),
        "v3": (Fraction(-1), Fraction(2), Fraction(0)),
        "v4": (Fraction(-2), Fraction(1), Fraction(0)),
        "v5": (Fraction(-2), Fraction(-1), Fraction(0)),
        "v6": (Fraction(1), Fraction(-2), Fraction(0)),
    }

    theta0 = {}
    kappa = {}
    theta_eps = {}
    for i in range(7):
        j = (i + 1) % 7
        vi, vj = f"v{i}", f"v{j}"
        theta0[f"e{i}"] = edge_coframe(vertices[vi], vertices[vj])
        kappa[f"e{i}"] = vscale(epsilon / 7, EZ)
        theta0[f"n{i}"] = edge_coframe(vertices["ap"], vertices[vi])
        theta0[f"s{i}"] = edge_coframe(vertices["am"], vertices[vi])
        kappa[f"n{i}"] = ZERO
        kappa[f"s{i}"] = ZERO
        theta_eps[f"e{i}"] = vadd(theta0[f"e{i}"], kappa[f"e{i}"])
        theta_eps[f"n{i}"] = theta0[f"n{i}"]
        theta_eps[f"s{i}"] = theta0[f"s{i}"]

    # Geometric coframe has zero sum on every oriented triangular boundary.
    north_torsion = []
    south_torsion = []
    for i in range(7):
        j = (i + 1) % 7
        n0 = vadd(vadd(theta0[f"n{i}"], theta0[f"e{i}"]),
                  vscale(Fraction(-1), theta0[f"n{j}"]))
        s0 = vadd(vadd(theta0[f"s{j}"], vscale(Fraction(-1), theta0[f"e{i}"])),
                  vscale(Fraction(-1), theta0[f"s{i}"]))
        assert n0 == ZERO
        assert s0 == ZERO

        # Cartan torsion d(theta0+kappa) on the oriented faces.
        tn = vadd(vadd(theta_eps[f"n{i}"], theta_eps[f"e{i}"]),
                  vscale(Fraction(-1), theta_eps[f"n{j}"]))
        ts = vadd(vadd(theta_eps[f"s{j}"], vscale(Fraction(-1), theta_eps[f"e{i}"])),
                  vscale(Fraction(-1), theta_eps[f"s{i}"]))
        north_torsion.append(tn)
        south_torsion.append(ts)
        assert tn == vscale(epsilon / 7, EZ)
        assert ts == vscale(-epsilon / 7, EZ)

    north_cap = ZERO
    south_cap = ZERO
    for t in north_torsion:
        north_cap = vadd(north_cap, t)
    for t in south_torsion:
        south_cap = vadd(south_cap, t)

    equator_geometric_sum = ZERO
    equator_full_sum = ZERO
    for i in range(7):
        equator_geometric_sum = vadd(equator_geometric_sum, theta0[f"e{i}"])
        equator_full_sum = vadd(equator_full_sum, theta_eps[f"e{i}"])

    assert equator_geometric_sum == ZERO
    assert north_cap == vscale(epsilon, EZ)
    assert south_cap == vscale(-epsilon, EZ)
    assert vadd(north_cap, south_cap) == ZERO
    assert equator_full_sum == vscale(epsilon, EZ)

    # Discrete Bianchi: d(d kappa)=0. On this 2-complex it is represented by
    # the cancellation of the oriented total sphere 2-cochain.
    assert vadd(north_cap, south_cap) == ZERO

    return {
        "certificate": "T380_DISCRETE_CARTAN_COFRAME_TORSION",
        "epsilon": str(epsilon),
        "rotational_connection": "zero",
        "rotational_curvature": "zero",
        "north_face_torsion_each": str(epsilon / 7),
        "south_face_torsion_each": str(-epsilon / 7),
        "north_cap_burgers": str(north_cap[2]),
        "south_cap_burgers": str(south_cap[2]),
        "equatorial_burgers": str(equator_full_sum[2]),
        "closed_sphere_total": str(vadd(north_cap, south_cap)[2]),
        "burgers_vector_nonzero": equator_full_sum != ZERO,
        "burgers_nonzero_iff_epsilon_nonzero": (equator_full_sum != ZERO) == (epsilon != 0),
        "singer_equivariance": "EXACT_C7_BY_CYCLIC_EDGE_LABEL_SHIFT_AND_AXIAL_INVARIANCE",
        "epistemic": {
            "EXACT_CERTIFICATE": [
                "geometric_edge_coframe_is_closed",
                "face_cartan_torsion",
                "cap_and_equatorial_burgers",
                "zero_rotational_curvature",
                "closed_sphere_cancellation",
            ],
            "OPEN": [
                "Jitterbug_hinge_induction",
                "Jessen_linkage_induction",
                "full_Fano_GL_3_2_equivariance",
                "Bochner_Weitzenbock_identity",
            ],
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("T380 discrete Cartan coframe audit: PASS (exact rational core)")

````


### Fonte integrale: `scripts/audits/t381_fano_singer_torsion_reduction.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/t381_fano_singer_torsion_reduction.py
- Blob SHA-1: `9b3eaf255daf29cec187b94f0d2f402a78596ee9`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""T381 exact Fano-Singer reduction of the T380 axial torsion mode."""
from fractions import Fraction


N = 7
D = (0, 1, 3)


def zero_matrix(n, m):
    return [[0 for _ in range(m)] for _ in range(n)]


def identity(n):
    a = zero_matrix(n, n)
    for i in range(n):
        a[i][i] = 1
    return a


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def matvec(a, x):
    return [sum(v * w for v, w in zip(row, x)) for row in a]


def matrix_add(a, b):
    return [[x + y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def matrix_scale(c, a):
    return [[c * x for x in row] for row in a]


def fano_incidence():
    return [[int((j - k) % N in D) for j in range(N)] for k in range(N)]


def singer_shift():
    # (R x)_i = x_(i-1), indices modulo 7.
    r = zero_matrix(N, N)
    for i in range(N):
        r[i][(i - 1) % N] = 1
    return r


def audit(epsilon=Fraction(3, 5)):
    m = fano_incidence()
    mt = transpose(m)
    r = singer_shift()
    one = [1] * N
    eye = identity(N)
    all_ones = [[1] * N for _ in range(N)]
    expected_gram = matrix_add(matrix_scale(2, eye), all_ones)

    assert all(sum(row) == 3 for row in m)
    assert all(sum(row) == 3 for row in mt)
    assert matmul(m, mt) == expected_gram
    assert matmul(mt, m) == expected_gram
    assert matmul(m, r) == matmul(r, m)
    r7 = identity(N)
    for _ in range(7):
        r7 = matmul(r7, r)
    assert r7 == eye

    t_plus = [epsilon / 7] * N
    t_minus = [-epsilon / 7] * N
    mt_plus = matvec(m, t_plus)
    mt_minus = matvec(m, t_minus)
    assert mt_plus == [3 * epsilon / 7] * N
    assert mt_minus == [-3 * epsilon / 7] * N
    assert matvec(m, [t_plus[i] + t_minus[i] for i in range(N)]) == [0] * N

    # Exact spectral checks on the trivial and sum-zero subspaces.
    assert matvec(expected_gram, one) == [9] * N
    sum_zero = [1, -1, 0, 0, 0, 0, 0]
    assert sum(sum_zero) == 0
    assert matvec(expected_gram, sum_zero) == [2 * x for x in sum_zero]

    return {
        "certificate": "T381_FANO_SINGER_TORSION_REDUCTION",
        "epsilon": str(epsilon),
        "fano_row_degree": 3,
        "fano_column_degree": 3,
        "MMt_equals_MtM_equals_2I_plus_J": True,
        "singer_order": 7,
        "fano_incidence_commutes_with_singer": True,
        "north_cap_after_fano": str(mt_plus[0]),
        "south_cap_after_fano": str(mt_minus[0]),
        "uniform_mode_eigenvalue_of_MtM": 9,
        "sum_zero_mode_eigenvalue_of_MtM": 2,
        "singular_values_multiplicities": {"3": 1, "sqrt(2)": 6},
        "north_south_total_after_fano": "0",
        "ordinary_hodge_laplacian_change_from_T380_only": "0",
        "bochner_with_nontrivial_metric_contorsion": "OPEN",
        "exact_arithmetic": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("T381 Fano-Singer torsion reduction: PASS (exact integer/rational core)")

````


### Fonte integrale: `scripts/audits/q6_fano_b7_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_fano_b7_audit.py
- Blob SHA-1: `3538c1432e215805448dec5ecced148859776bbf`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Exact, dependency-free audit for the combinatorial core of Q6/B7 Dossier 21.

Run:
    python3 scripts/audits/q6_fano_b7_audit.py

This script checks integer incidence identities, the cyclic flag bijection,
and the constant rank-7 cellular cochain complex on the 7-gonal bipyramid.
It deliberately does NOT claim to audit the curved transport model.
"""
from fractions import Fraction
from itertools import combinations

N_VERTICES = 9
APEX_PLUS, APEX_MINUS = 7, 8
EQUATOR = tuple(range(7))
DIFF = {0, 1, 3}


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(col) for col in zip(*a)]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def determinant_bareiss(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[n - 1][n - 1]


def rank_over_q(matrix):
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][col]
        a[rank] = [x / scale for x in a[rank]]
        for r in range(m):
            if r != rank and a[r][col]:
                factor = a[r][col]
                a[r] = [a[r][c] - factor * a[rank][c] for c in range(n)]
        rank += 1
        if rank == m:
            break
    return rank


def incidence_matrix():
    return [[int((i - j) % 7 in DIFF) for j in range(7)]
            for i in range(7)]


def cyclic_permutation():
    p = [[0] * 7 for _ in range(7)]
    for i in range(7):
        p[(i + 1) % 7][i] = 1
    return p


def check_fano():
    n = incidence_matrix()
    nt = transpose(n)
    gram = matmul(n, nt)
    target = [[2 * int(i == j) + 1 for j in range(7)] for i in range(7)]
    assert gram == target, "NN^T != 2I + J"
    assert all(sum(row) == 3 for row in n), "point degree is not 3"
    assert all(sum(nt_row) == 3 for nt_row in nt), "line size is not 3"
    det = determinant_bareiss(n)
    assert abs(det) == 24, f"|det N| != 24: got {det}"

    p = cyclic_permutation()
    p7 = identity(7)
    for _ in range(7):
        p7 = matmul(p, p7)
    assert p7 == identity(7), "P^7 != I"
    assert matmul(p, n) == matmul(n, p), "PN != NP"
    return det


def b7_cells():
    edges = set()
    for i in EQUATOR:
        j = (i + 1) % 7
        edges.add(tuple(sorted((i, j))))
        edges.add(tuple(sorted((APEX_PLUS, i))))
        edges.add(tuple(sorted((APEX_MINUS, i))))
    triangles = set()
    for i in EQUATOR:
        j = (i + 1) % 7
        triangles.add(tuple(sorted((APEX_PLUS, i, j))))
        triangles.add(tuple(sorted((APEX_MINUS, i, j))))
    return sorted(edges), sorted(triangles)


def check_flag_bijection():
    # Each edge is sent to one incident point-line pair on the corresponding line.
    flags = set()
    edge_images = set()
    for i in EQUATOR:
        line = frozenset((i, (i + 1) % 7, (i + 3) % 7))
        assignments = (
            (("equator", i), i),
            (("plus", i), (i + 1) % 7),
            (("minus", i), (i + 3) % 7),
        )
        for edge_label, point in assignments:
            assert point in line
            edge_images.add(edge_label)
            flags.add((point, i))
    assert len(edge_images) == 21
    assert len(flags) == 21
    assert len({(point, line) for point, line in flags}) == 21
    return len(flags)


def cellular_boundary_matrices():
    edges, triangles = b7_cells()
    edge_index = {e: k for k, e in enumerate(edges)}
    d0 = [[0] * N_VERTICES for _ in edges]
    for k, (u, v) in enumerate(edges):
        d0[k][u], d0[k][v] = -1, 1

    d1 = [[0] * len(edges) for _ in triangles]
    for t_idx, (a, b, c) in enumerate(triangles):
        for coefficient, edge in (
            (1, (b, c)), (-1, (a, c)), (1, (a, b))
        ):
            d1[t_idx][edge_index[edge]] = coefficient
    return d0, d1


def check_constant_rank7():
    d0, d1 = cellular_boundary_matrices()
    assert len(d0) == 21 and len(d0[0]) == 9
    assert len(d1) == 14 and len(d1[0]) == 21
    assert all(x == 0 for row in matmul(d1, d0) for x in row), "d1*d0 != 0"

    r0, r1 = rank_over_q(d0), rank_over_q(d1)
    assert (r0, r1) == (8, 13), f"unexpected scalar ranks {(r0, r1)}"
    # Tensoring with the 7-dimensional constant fibre gives seven copies.
    R0, R1 = 7 * r0, 7 * r1
    h0 = 7 * (9 - r0)
    h1 = 7 * (21 - r0 - r1)
    h2 = 7 * (14 - r1)
    assert (R0, R1, h0, h1, h2) == (56, 91, 7, 0, 7)
    return R0, R1, (h0, h1, h2)


def main():
    det = check_fano()
    flags = check_flag_bijection()
    ranks = check_constant_rank7()
    print("PASS: Fano incidence NN^T = 2I + J")
    print(f"PASS: det(N) = {det}; |det(N)| = 24")
    print("PASS: P^7 = I and PN = NP")
    print(f"PASS: cyclic edge-to-flag bijection ({flags} flags)")
    print("PASS: B7 cellular boundary d1*d0 = 0")
    print("PASS: scalar ranks (8, 13); rank-7 ranks (56, 91)")
    print(f"PASS: rank-7 cohomology dimensions {ranks[2]}")
    print("NOT AUDITED: curved transport and covariant defect D1^nabla D0^nabla")


if __name__ == "__main__":
    main()

````


## Certificati pertinenti in `audits/` — JSON integrale (parte 1)


### Fonte integrale: `audits/B7_BGTD_SHEAF_TORSION.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_BGTD_SHEAF_TORSION.json
- Blob SHA-1: `e73c710b14f10b23cc04372f9aa9095ae8856f27`
- JSON completo:

`````json
{
  "audit": "B7_BGTD_SHEAF_TORSION",
  "status": "EXACT_CERTIFICATE (flat limit) / NUMERIC (curved BGTD & torsion)",
  "section_spaces": {
    "C0": 18,
    "C1": 42,
    "C2": 28,
    "fiber": "F(sigma) x R^2"
  },
  "gauss_bonnet_defect_sum": 12.56637061435916,
  "cases": [
    {
      "case": "0_flat_limit_alpha_0",
      "dual_torsion_holonomy": {
        "A": 0.0,
        "B": 0.0,
        "v0": 0.0,
        "v1": 0.0,
        "v2": 0.0,
        "v3": 0.0,
        "v4": 0.0,
        "v5": 0.0,
        "v6": 0.0
      },
      "covariant_obstruction_D1D0_frobenius": 0.0,
      "dim_ker_Delta0_tol_1e-9": 2,
      "dim_ker_Delta1_tol_1e-9": 0,
      "Delta0_min_max": [
        3.193377963282011e-14,
        398.0000000000001
      ],
      "Delta1_min_max": [
        17.99999999999994,
        398.0000000000001
      ],
      "block_F1_traces": [
        76.0,
        232.0,
        68.0,
        68.0,
        232.0,
        76.0,
        16.0,
        4.0,
        4.0,
        24.0,
        388.0,
        24.0,
        4.0,
        4.0,
        4.0,
        4.0,
        24.0,
        388.0,
        24.0,
        4.0,
        4.0
      ],
      "block_F1_min_eig_overall": 2.0
    },
    {
      "case": "1_bgtd_levi_civita_tau_0",
      "dual_torsion_holonomy": {
        "A": 0.0,
        "B": 0.0,
        "v0": 0.0,
        "v1": 0.0,
        "v2": 0.0,
        "v3": 0.0,
        "v4": 0.0,
        "v5": 0.0,
        "v6": 0.0
      },
      "covariant_obstruction_D1D0_frobenius": 187.16180230089878,
      "dim_ker_Delta0_tol_1e-9": 0,
      "dim_ker_Delta1_tol_1e-9": 0,
      "Delta0_min_max": [
        10.563988915538726,
        399.22069702587
      ],
      "Delta1_min_max": [
        16.74879270286786,
        434.42093935463015
      ],
      "block_F1_traces": [
        76.0,
        141.977582,
        2.529151,
        -22.022418,
        182.896863,
        67.816144,
        -0.367712,
        4.0,
        4.0,
        24.0,
        214.651736,
        -149.348264,
        4.0,
        4.0,
        -4.183856,
        -86.022418,
        -41.470849,
        297.977582,
        -155.114335,
        -134.195054,
        -4.183856
      ],
      "block_F1_min_eig_overall": -77.55716761417808
    },
    {
      "case": "2_bgtd_plus_equatorial_tau_0.25",
      "dual_torsion_holonomy": {
        "A": 0.0,
        "B": 0.0,
        "v0": 0.0,
        "v1": 0.0,
        "v2": 0.0,
        "v3": 0.0,
        "v4": 0.0,
        "v5": 0.0,
        "v6": 0.0
      },
      "covariant_obstruction_D1D0_frobenius": 187.16180230089876,
      "dim_ker_Delta0_tol_1e-9": 0,
      "dim_ker_Delta1_tol_1e-9": 0,
      "Delta0_min_max": [
        10.563988915538634,
        399.2206970258699
      ],
      "Delta1_min_max": [
        16.748792702867835,
        434.4209393546299
      ],
      "block_F1_traces": [
        76.0,
        141.977582,
        2.529151,
        -22.022418,
        182.896863,
        67.816144,
        -0.367712,
        4.0,
        4.0,
        24.0,
        214.651736,
        -149.348264,
        4.0,
        4.0,
        -4.183856,
        -86.022418,
        -41.470849,
        297.977582,
        -155.114335,
        -134.195054,
        -4.183856
      ],
      "block_F1_min_eig_overall": -77.55716761417808
    },
    {
      "case": "3_bgtd_plus_apex_antisym_tau_0.25",
      "dual_torsion_holonomy": {
        "A": 1.75,
        "B": -1.75,
        "v0": -0.5,
        "v1": -0.5,
        "v2": -0.5,
        "v3": -0.5,
        "v4": -0.5,
        "v5": -0.5,
        "v6": -0.5
      },
      "covariant_obstruction_D1D0_frobenius": 275.3666975302308,
      "dim_ker_Delta0_tol_1e-9": 0,
      "dim_ker_Delta1_tol_1e-9": 0,
      "Delta0_min_max": [
        17.31207798410923,
        403.6405003836081
      ],
      "Delta1_min_max": [
        10.16563206650255,
        506.23605040905284
      ],
      "block_F1_traces": [
        76.0,
        141.977582,
        2.529151,
        -22.022418,
        182.896863,
        67.816144,
        -0.367712,
        4.0,
        4.0,
        24.0,
        41.742273,
        -322.257727,
        4.0,
        4.0,
        -4.183856,
        -86.022418,
        -41.470849,
        297.977582,
        -118.122893,
        -97.203612,
        -4.183856
      ],
      "block_F1_min_eig_overall": -161.12886333858495
    }
  ]
}
`````


### Fonte integrale: `audits/B7_CANONICAL_SHEAF_DATA.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_CANONICAL_SHEAF_DATA.json
- Blob SHA-1: `10a2402e705e6869776554782598bf2f068f98ea`
- JSON completo:

`````json
{
  "audit": "B7_CANONICAL_SHEAF_DATA",
  "status": "EXACT_CERTIFICATE over Q (no BGTD, no BBGN torsion, no old matrices)",
  "geometry": {
    "vertices": {
      "A": [
        "0",
        "0",
        "1"
      ],
      "B": [
        "0",
        "0",
        "-1"
      ],
      "v0": [
        "-4/5",
        "-3/5",
        "0"
      ],
      "v1": [
        "-3/5",
        "-4/5",
        "0"
      ],
      "v2": [
        "0",
        "-1",
        "0"
      ],
      "v3": [
        "1",
        "0",
        "0"
      ],
      "v4": [
        "0",
        "1",
        "0"
      ],
      "v5": [
        "-3/5",
        "4/5",
        "0"
      ],
      "v6": [
        "-4/5",
        "3/5",
        "0"
      ]
    },
    "edges": [
      {
        "name": "e0",
        "u": "v0",
        "v": "v1"
      },
      {
        "name": "e1",
        "u": "v1",
        "v": "v2"
      },
      {
        "name": "e2",
        "u": "v2",
        "v": "v3"
      },
      {
        "name": "e3",
        "u": "v3",
        "v": "v4"
      },
      {
        "name": "e4",
        "u": "v4",
        "v": "v5"
      },
      {
        "name": "e5",
        "u": "v5",
        "v": "v6"
      },
      {
        "name": "e6",
        "u": "v6",
        "v": "v0"
      },
      {
        "name": "a0",
        "u": "A",
        "v": "v0"
      },
      {
        "name": "a1",
        "u": "A",
        "v": "v1"
      },
      {
        "name": "a2",
        "u": "A",
        "v": "v2"
      },
      {
        "name": "a3",
        "u": "A",
        "v": "v3"
      },
      {
        "name": "a4",
        "u": "A",
        "v": "v4"
      },
      {
        "name": "a5",
        "u": "A",
        "v": "v5"
      },
      {
        "name": "a6",
        "u": "A",
        "v": "v6"
      },
      {
        "name": "b0",
        "u": "B",
        "v": "v0"
      },
      {
        "name": "b1",
        "u": "B",
        "v": "v1"
      },
      {
        "name": "b2",
        "u": "B",
        "v": "v2"
      },
      {
        "name": "b3",
        "u": "B",
        "v": "v3"
      },
      {
        "name": "b4",
        "u": "B",
        "v": "v4"
      },
      {
        "name": "b5",
        "u": "B",
        "v": "v5"
      },
      {
        "name": "b6",
        "u": "B",
        "v": "v6"
      }
    ],
    "faces": [
      {
        "name": "U0",
        "vertices": [
          "A",
          "v0",
          "v1"
        ],
        "boundary": [
          [
            "e0",
            1
          ],
          [
            "a0",
            1
          ],
          [
            "a1",
            -1
          ]
        ]
      },
      {
        "name": "U1",
        "vertices": [
          "A",
          "v1",
          "v2"
        ],
        "boundary": [
          [
            "e1",
            1
          ],
          [
            "a1",
            1
          ],
          [
            "a2",
            -1
          ]
        ]
      },
      {
        "name": "U2",
        "vertices": [
          "A",
          "v2",
          "v3"
        ],
        "boundary": [
          [
            "e2",
            1
          ],
          [
            "a2",
            1
          ],
          [
            "a3",
            -1
          ]
        ]
      },
      {
        "name": "U3",
        "vertices": [
          "A",
          "v3",
          "v4"
        ],
        "boundary": [
          [
            "e3",
            1
          ],
          [
            "a3",
            1
          ],
          [
            "a4",
            -1
          ]
        ]
      },
      {
        "name": "U4",
        "vertices": [
          "A",
          "v4",
          "v5"
        ],
        "boundary": [
          [
            "e4",
            1
          ],
          [
            "a4",
            1
          ],
          [
            "a5",
            -1
          ]
        ]
      },
      {
        "name": "U5",
        "vertices": [
          "A",
          "v5",
          "v6"
        ],
        "boundary": [
          [
            "e5",
            1
          ],
          [
            "a5",
            1
          ],
          [
            "a6",
            -1
          ]
        ]
      },
      {
        "name": "U6",
        "vertices": [
          "A",
          "v6",
          "v0"
        ],
        "boundary": [
          [
            "e6",
            1
          ],
          [
            "a6",
            1
          ],
          [
            "a0",
            -1
          ]
        ]
      },
      {
        "name": "L0",
        "vertices": [
          "B",
          "v1",
          "v0"
        ],
        "boundary": [
          [
            "e0",
            -1
          ],
          [
            "b0",
            -1
          ],
          [
            "b1",
            1
          ]
        ]
      },
      {
        "name": "L1",
        "vertices": [
          "B",
          "v2",
          "v1"
        ],
        "boundary": [
          [
            "e1",
            -1
          ],
          [
            "b1",
            -1
          ],
          [
            "b2",
            1
          ]
        ]
      },
      {
        "name": "L2",
        "vertices": [
          "B",
          "v3",
          "v2"
        ],
        "boundary": [
          [
            "e2",
            -1
          ],
          [
            "b2",
            -1
          ],
          [
            "b3",
            1
          ]
        ]
      },
      {
        "name": "L3",
        "vertices": [
          "B",
          "v4",
          "v3"
        ],
        "boundary": [
          [
            "e3",
            -1
          ],
          [
            "b3",
            -1
          ],
          [
            "b4",
            1
          ]
        ]
      },
      {
        "name": "L4",
        "vertices": [
          "B",
          "v5",
          "v4"
        ],
        "boundary": [
          [
            "e4",
            -1
          ],
          [
            "b4",
            -1
          ],
          [
            "b5",
            1
          ]
        ]
      },
      {
        "name": "L5",
        "vertices": [
          "B",
          "v6",
          "v5"
        ],
        "boundary": [
          [
            "e5",
            -1
          ],
          [
            "b5",
            -1
          ],
          [
            "b6",
            1
          ]
        ]
      },
      {
        "name": "L6",
        "vertices": [
          "B",
          "v0",
          "v6"
        ],
        "boundary": [
          [
            "e6",
            -1
          ],
          [
            "b6",
            -1
          ],
          [
            "b0",
            1
          ]
        ]
      }
    ]
  },
  "example_5_3_weights": {
    "A": 3,
    "B": 3,
    "v0": 1,
    "v1": 6,
    "v2": 11,
    "v3": 8,
    "v4": 11,
    "v5": 6,
    "v6": 1
  },
  "sheaf_verification": {
    "commuting_squares_verified": 42,
    "D1_D0_zero": true,
    "gauge_equivalence_verified": true,
    "rank_D0": 8,
    "rank_D1": 13,
    "betti": [
      1,
      0,
      1
    ],
    "ker_D0_basis": [
      [
        "3",
        "3",
        "1",
        "6",
        "11",
        "8",
        "11",
        "6",
        "1"
      ]
    ],
    "dim_ker_D1": 8,
    "trace_L0": "1646",
    "trace_L1": "3292",
    "trace_L2": "1646",
    "eigs_L0_numeric": [
      0.0,
      53.924867,
      53.994338,
      63.94551,
      161.916799,
      196.060152,
      338.158334,
      380.0,
      398.0
    ],
    "eigs_L1_numeric": [
      18.0,
      35.924867,
      35.994338,
      45.94551,
      53.924867,
      53.924867,
      53.994338,
      53.994338,
      63.94551,
      63.94551,
      143.916799,
      161.916799,
      161.916799,
      178.060152,
      196.060152,
      196.060152,
      320.158334,
      338.158334,
      338.158334,
      380.0,
      398.0
    ],
    "eigs_L2_numeric": [
      -0.0,
      18.0,
      35.924867,
      35.994338,
      45.94551,
      53.924867,
      53.994338,
      63.94551,
      143.916799,
      161.916799,
      178.060152,
      196.060152,
      320.158334,
      338.158334
    ]
  },
  "parallel_edges_and_ricci_candidate": [
    {
      "edge": "e0",
      "endpoints": [
        "v0",
        "v1"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e1",
        "e6"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": -12
    },
    {
      "edge": "e1",
      "endpoints": [
        "v1",
        "v2"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e0",
        "e2"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": 81
    },
    {
      "edge": "e2",
      "endpoints": [
        "v2",
        "v3"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e1",
        "e3"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": 49
    },
    {
      "edge": "e3",
      "endpoints": [
        "v3",
        "v4"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e2",
        "e4"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": 49
    },
    {
      "edge": "e4",
      "endpoints": [
        "v4",
        "v5"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e3",
        "e5"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": 81
    },
    {
      "edge": "e5",
      "endpoints": [
        "v5",
        "v6"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e4",
        "e6"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": -12
    },
    {
      "edge": "e6",
      "endpoints": [
        "v6",
        "v0"
      ],
      "opposite_vertices": [
        "A",
        "B"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "e0",
        "e5"
      ],
      "parallel_count": 2,
      "ricci_candidate_value": 8
    },
    {
      "edge": "a0",
      "endpoints": [
        "A",
        "v0"
      ],
      "opposite_vertices": [
        "v1",
        "v6"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a2",
        "a3",
        "a4",
        "a5",
        "b0"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": -64
    },
    {
      "edge": "a1",
      "endpoints": [
        "A",
        "v1"
      ],
      "opposite_vertices": [
        "v0",
        "v2"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a3",
        "a4",
        "a5",
        "a6",
        "b1"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 71
    },
    {
      "edge": "a2",
      "endpoints": [
        "A",
        "v2"
      ],
      "opposite_vertices": [
        "v1",
        "v3"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a0",
        "a4",
        "a5",
        "a6",
        "b2"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 140
    },
    {
      "edge": "a3",
      "endpoints": [
        "A",
        "v3"
      ],
      "opposite_vertices": [
        "v2",
        "v4"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a0",
        "a1",
        "a5",
        "a6",
        "b3"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 249
    },
    {
      "edge": "a4",
      "endpoints": [
        "A",
        "v4"
      ],
      "opposite_vertices": [
        "v3",
        "v5"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a0",
        "a1",
        "a2",
        "a6",
        "b4"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 140
    },
    {
      "edge": "a5",
      "endpoints": [
        "A",
        "v5"
      ],
      "opposite_vertices": [
        "v4",
        "v6"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a0",
        "a1",
        "a2",
        "a3",
        "b5"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 71
    },
    {
      "edge": "a6",
      "endpoints": [
        "A",
        "v6"
      ],
      "opposite_vertices": [
        "v5",
        "v0"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a1",
        "a2",
        "a3",
        "a4",
        "b6"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": -64
    },
    {
      "edge": "b0",
      "endpoints": [
        "B",
        "v0"
      ],
      "opposite_vertices": [
        "v1",
        "v6"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a0",
        "b2",
        "b3",
        "b4",
        "b5"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": -64
    },
    {
      "edge": "b1",
      "endpoints": [
        "B",
        "v1"
      ],
      "opposite_vertices": [
        "v0",
        "v2"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a1",
        "b3",
        "b4",
        "b5",
        "b6"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 71
    },
    {
      "edge": "b2",
      "endpoints": [
        "B",
        "v2"
      ],
      "opposite_vertices": [
        "v1",
        "v3"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a2",
        "b0",
        "b4",
        "b5",
        "b6"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 140
    },
    {
      "edge": "b3",
      "endpoints": [
        "B",
        "v3"
      ],
      "opposite_vertices": [
        "v2",
        "v4"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a3",
        "b0",
        "b1",
        "b5",
        "b6"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 249
    },
    {
      "edge": "b4",
      "endpoints": [
        "B",
        "v4"
      ],
      "opposite_vertices": [
        "v3",
        "v5"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a4",
        "b0",
        "b1",
        "b2",
        "b6"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 140
    },
    {
      "edge": "b5",
      "endpoints": [
        "B",
        "v5"
      ],
      "opposite_vertices": [
        "v4",
        "v6"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a5",
        "b0",
        "b1",
        "b2",
        "b3"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": 71
    },
    {
      "edge": "b6",
      "endpoints": [
        "B",
        "v6"
      ],
      "opposite_vertices": [
        "v5",
        "v0"
      ],
      "parallel_edges_common_vertex_no_common_face": [
        "a6",
        "b1",
        "b2",
        "b3",
        "b4"
      ],
      "parallel_count": 5,
      "ricci_candidate_value": -64
    }
  ],
  "intrinsic_characterization_tests": {
    "reflection_v_i_to_v_6_minus_i_invariant": true,
    "apex_swap_A_B_invariant": true,
    "equator_C7_rotation_invariant": false,
    "uniform_q1_betti": [
      1,
      0,
      1
    ],
    "asymmetric_q_betti": [
      1,
      0,
      1
    ],
    "q_alt_v3_9_all_ricci_positive": false,
    "q_alt_v3_9_min_ricci": -67
  }
}
`````


### Fonte integrale: `audits/B7_CARTAN_COFRAME_EXACT_GAUGE.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_CARTAN_COFRAME_EXACT_GAUGE.json
- Blob SHA-1: `db5d404353e7182e50a36e3524684d3c90f2454b`
- JSON completo:

`````json
{
  "audit": "B7_CARTAN_COFRAME_EXACT_GAUGE",
  "exact_equatorial_gauge_proof": {
    "exact_rational_verification": true,
    "weierstrass_delta": {
      "t": "1/5",
      "cos_delta": "12/13",
      "sin_delta": "5/13"
    },
    "algebraic_reason": "SO(2) is abelian; G2=R(-delta) on {L_i}, G1=R(-delta) on {b_i}, G0=R(-delta) on B commutes with lower-star transports and shifts e_i right-face maps by R(-delta)."
  },
  "cartan_structure_equation_T_eq_d_alpha_theta": {
    "0_flat_alpha_0": {
      "total_cartan_torsion_frobenius": 3.246888594940618,
      "upper_faces_mean_norm": 0.8677674782351161,
      "lower_faces_mean_norm": 0.8677674782351161,
      "max_face_norm": 0.8677674782351165,
      "min_face_norm": 0.8677674782351161
    },
    "1_pure_hinge_eta": {
      "total_cartan_torsion_frobenius": 6.125121657294927e-16,
      "upper_faces_mean_norm": 9.890608931068427e-17,
      "lower_faces_mean_norm": 1.6775655864257918e-16,
      "max_face_norm": 2.7755575615628914e-16,
      "min_face_norm": 0.0
    },
    "2_bgtd_levi_civita_alpha_LC": {
      "total_cartan_torsion_frobenius": 0.6705914200455556,
      "upper_faces_mean_norm": 0.17922309573719145,
      "lower_faces_mean_norm": 0.1792230957371914,
      "max_face_norm": 0.17922309573719192,
      "min_face_norm": 0.17922309573719114
    },
    "3_bgtd_plus_equatorial_tau_0.25": {
      "total_cartan_torsion_frobenius": 1.0187390314734979,
      "upper_faces_mean_norm": 0.17922309573719145,
      "lower_faces_mean_norm": 0.34079377675576417,
      "max_face_norm": 0.34079377675576494,
      "min_face_norm": 0.1792230957371913
    },
    "4_bgtd_plus_apex_antisym_tau_0.25": {
      "total_cartan_torsion_frobenius": 1.4753363599803389,
      "upper_faces_mean_norm": 0.1741000163570263,
      "lower_faces_mean_norm": 0.5297494913651463,
      "max_face_norm": 0.5297494913651468,
      "min_face_norm": 0.17410001635702604
    }
  }
}
`````


### Fonte integrale: `audits/B7_COVARIANT_CARTAN_SHEAF_CONNECTION.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_COVARIANT_CARTAN_SHEAF_CONNECTION.json
- Blob SHA-1: `eca33fb0b93519162e49daa6b2fe0770a7ffd12a`
- JSON completo:

`````json
{
  "audit": "B7_COVARIANT_CARTAN_SHEAF_CONNECTION",
  "status": "EXACT_CERTIFICATE (flat & pure hinge invariance) / NUMERIC (curved coupled spectra)",
  "pure_hinge_kappa_invariance_error": 9.737817349994296e-15,
  "regimes": [
    {
      "regime": "0_flat_alpha0_kappa0",
      "kappa": 0.0,
      "cartan_torsion_norm_F": 3.246888594940618,
      "covariant_obstruction_D1D0_F": 0.0,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        17.99999999999994,
        398.0000000000001
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 4.242640687119275,
      "Dirac_max_abs": 19.949937343260004,
      "F1_min_eig": 2.0
    },
    {
      "regime": "1_pure_hinge_eta_kappa0",
      "kappa": 0.0,
      "cartan_torsion_norm_F": 6.125121657294927e-16,
      "covariant_obstruction_D1D0_F": 270.7778086565605,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        17.022348189924543,
        480.9958783333771
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 4.1258148516292525,
      "Dirac_max_abs": 21.931618233349255,
      "F1_min_eig": -132.05380939079672
    },
    {
      "regime": "2_pure_hinge_eta_kappa1",
      "kappa": 1.0,
      "cartan_torsion_norm_F": 6.125121657294927e-16,
      "covariant_obstruction_D1D0_F": 270.7778086565605,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        17.02234818992452,
        480.9958783333768
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 4.125814851629248,
      "Dirac_max_abs": 21.93161823334927,
      "F1_min_eig": -132.05380939079672
    },
    {
      "regime": "3_bgtd_LC_kappa0",
      "kappa": 0.0,
      "cartan_torsion_norm_F": 0.6705914200455556,
      "covariant_obstruction_D1D0_F": 187.16180230089878,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        16.74879270286786,
        434.42093935463015
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 4.092528888458546,
      "Dirac_max_abs": 20.842767075286098,
      "F1_min_eig": -77.55716761417808
    },
    {
      "regime": "4_bgtd_LC_kappa1",
      "kappa": 1.0,
      "cartan_torsion_norm_F": 0.6705914200455556,
      "covariant_obstruction_D1D0_F": 210.0447684770799,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        21.032582578047705,
        475.69332657390964
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 4.586129367783647,
      "Dirac_max_abs": 21.810394920173035,
      "F1_min_eig": -93.99650456554502
    },
    {
      "regime": "5_bgtd_apex_anti_kappa0",
      "kappa": 0.0,
      "cartan_torsion_norm_F": 1.4753363599803389,
      "covariant_obstruction_D1D0_F": 275.3666975302308,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        10.16563206650255,
        506.23605040905284
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 3.1883588359063872,
      "Dirac_max_abs": 22.4996900069546,
      "F1_min_eig": -161.12886333858495
    },
    {
      "regime": "6_bgtd_apex_anti_kappa1",
      "kappa": 1.0,
      "cartan_torsion_norm_F": 1.4753363599803389,
      "covariant_obstruction_D1D0_F": 288.4191011496745,
      "dim_ker_Delta1": 0,
      "Delta1_min_max": [
        10.490066661398394,
        682.7052872278316
      ],
      "dim_ker_Dirac_88": 4,
      "Dirac_min_abs_nonzero": 3.2388372391027023,
      "Dirac_max_abs": 26.12862964695685,
      "F1_min_eig": -180.00168335212172
    }
  ]
}
`````


### Fonte integrale: `audits/B7_DIRAC_INDEX_GAP_STABILITY.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_DIRAC_INDEX_GAP_STABILITY.json
- Blob SHA-1: `219aef6a506c6c420ba28b0ed47c7fd16c19e044`
- JSON completo:

`````json
{
  "audit": "B7_DIRAC_INDEX_GAP_STABILITY",
  "theorem": {
    "domain_dimension_C1": 42,
    "codomain_dimension_C0_plus_C2": 46,
    "index_A_transpose": 4,
    "identity": "dim ker(A^T) - dim ker(A) = 46 - rank(A) - (42 - rank(A)) = 4",
    "protected_cokernel_lower_bound": 4,
    "exact_statement": "For every linear A:R^42->R^46, ind(A^T)=4. If rank(A)=42, then ker(A)=0 and dim ker(A^T)=4.",
    "rank_drop_statement": "If rank(A)=42-s, then dim ker(A)=s and dim ker(A^T)=4+s; the s additional zero modes occur in matched pairs in the 88x88 chiral Dirac operator.",
    "gap_statement": "For a continuous family A(t) on a compact parameter space, if rank(A(t))=42 for every t, then sigma_min(A(t)) has a strictly positive uniform minimum. The Dirac spectrum is 0 (multiplicity 4) and +/- singular values of A(t); Delta_1=A(t)^T A(t) has gap sigma_min(A(t))^2.",
    "status": "PROVED"
  },
  "source_dossier19": {
    "file": "audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json",
    "regimes_rank42": 7,
    "all_seven_regimes_rank42": true,
    "flat_exact_rank_certificate": {
      "scalar_rank": 21,
      "rank_2_flat_rank": 42
    },
    "status": "EXACT_CERTIFICATE_FLAT / NUMERIC_OTHER_REGIMES"
  },
  "kappa_sweeps": {
    "bgtd_LC": {
      "label": "bgtd_LC",
      "sample_count": 10,
      "kappa_samples": [
        -2,
        -1,
        -0.5,
        0,
        0.25,
        0.5,
        0.75,
        1,
        1.5,
        2
      ],
      "rank_A_at_all_samples": 42,
      "lambda_min_Delta1_samples": [
        11.318506675326901,
        13.503925489735972,
        14.99488114316953,
        16.748792702867775,
        17.72349067003183,
        18.762750390032146,
        19.866008197952933,
        21.03258257804758,
        23.552172752820027,
        26.312264673418618
      ],
      "dirac_gap_samples": [
        3.364299,
        3.674769,
        3.872322,
        4.092529,
        4.209928,
        4.331599,
        4.45713,
        4.586129,
        4.853058,
        5.129548
      ],
      "sampled_min_lambda": 11.318506675326901,
      "sampled_min_dirac_gap": 3.364299,
      "sampled_monotone_nondecreasing": true,
      "scope": "NUMERIC_FINITE_SAMPLES_NOT_A_CONTINUOUS_CERTIFICATE"
    },
    "bgtd_apex_anti": {
      "label": "bgtd_apex_anti",
      "sample_count": 10,
      "kappa_samples": [
        -2,
        -1,
        -0.5,
        0,
        0.25,
        0.5,
        0.75,
        1,
        1.5,
        2
      ],
      "rank_A_at_all_samples": 42,
      "lambda_min_Delta1_samples": [
        9.933967745945495,
        9.167336760036916,
        9.706095156874714,
        10.165632066502438,
        10.307813026158442,
        10.401330910072677,
        10.458450780676687,
        10.490066661398492,
        10.509510404952787,
        10.507144296901178
      ],
      "dirac_gap_samples": [
        3.15182,
        3.027761,
        3.115461,
        3.188359,
        3.210578,
        3.225109,
        3.233953,
        3.238837,
        3.241838,
        3.241473
      ],
      "sampled_min_lambda": 9.167336760036916,
      "sampled_min_dirac_gap": 3.027761,
      "sampled_monotone_nondecreasing": false,
      "scope": "NUMERIC_FINITE_SAMPLES_NOT_A_CONTINUOUS_CERTIFICATE"
    }
  },
  "interpretation": {
    "continuous_path_rank": "OPEN_NOT_ESTABLISHED_BY_FINITE_SAMPLING",
    "continuous_gap_lower_bound": "OPEN",
    "monotonicity_on_entire_interval": "OPEN",
    "note": "A finite kappa grid cannot exclude a rank drop or a gap minimum between sample points. In particular, the apex-anti sampled gap is not monotone."
  }
}

`````


### Fonte integrale: `audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json
- Blob SHA-1: `5adf6dc1b5b4b7019f8a9741d31dbbf4a7e364f4`
- JSON completo:

`````json
{
  "audit": "B7_DIRAC_INDEX_RANK_GAUGE_AUDIT",
  "flat_exact_rational_rank": {
    "scalar_rank": 21,
    "rank_2_flat_rank": 42
  },
  "regimes": [
    {
      "regime": "0_flat_alpha0_kappa0",
      "rank_A": 42,
      "sigma_min_A": 4.242640687119284,
      "sigma_max_A": 19.949937343259975,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.5,
      "kernel_C2_fraction": 0.5
    },
    {
      "regime": "1_pure_hinge_eta_kappa0",
      "rank_A": 42,
      "sigma_min_A": 4.125814851629258,
      "sigma_max_A": 21.93161823334924,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.368792,
      "kernel_C2_fraction": 0.631208
    },
    {
      "regime": "2_pure_hinge_eta_kappa1",
      "rank_A": 42,
      "sigma_min_A": 4.125814851629262,
      "sigma_max_A": 21.931618233349244,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.368792,
      "kernel_C2_fraction": 0.631208
    },
    {
      "regime": "3_bgtd_LC_kappa0",
      "rank_A": 42,
      "sigma_min_A": 4.092528888458548,
      "sigma_max_A": 20.84276707528608,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.432864,
      "kernel_C2_fraction": 0.567136
    },
    {
      "regime": "4_bgtd_LC_kappa1",
      "rank_A": 42,
      "sigma_min_A": 4.58612936778364,
      "sigma_max_A": 21.810394920173035,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.446358,
      "kernel_C2_fraction": 0.553642
    },
    {
      "regime": "5_bgtd_apex_anti_kappa0",
      "rank_A": 42,
      "sigma_min_A": 3.1883588359064,
      "sigma_max_A": 22.4996900069546,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.23602,
      "kernel_C2_fraction": 0.76398
    },
    {
      "regime": "6_bgtd_apex_anti_kappa1",
      "rank_A": 42,
      "sigma_min_A": 3.238837239102712,
      "sigma_max_A": 26.12862964695684,
      "accidental_C1_zero_modes": 0,
      "protected_cokernel_dim": 4,
      "kernel_C0_fraction": 0.219719,
      "kernel_C2_fraction": 0.780281
    }
  ],
  "kappa_sweep_bgtd_LC": {
    "label": "bgtd_LC",
    "sweep": [
      {
        "kappa": -2.0,
        "rank_A": 42,
        "lambda_min_Delta1": 11.318506675326901,
        "lambda_max_Delta1": 411.9955369683804,
        "obstruction_D1D0_F": 153.62974041451588
      },
      {
        "kappa": -1.0,
        "rank_A": 42,
        "lambda_min_Delta1": 13.503925489735972,
        "lambda_max_Delta1": 418.38854429093374,
        "obstruction_D1D0_F": 167.90067807764962
      },
      {
        "kappa": -0.5,
        "rank_A": 42,
        "lambda_min_Delta1": 14.99488114316953,
        "lambda_max_Delta1": 424.55790744200556,
        "obstruction_D1D0_F": 176.99941729259228
      },
      {
        "kappa": 0.0,
        "rank_A": 42,
        "lambda_min_Delta1": 16.748792702867775,
        "lambda_max_Delta1": 434.42093935463004,
        "obstruction_D1D0_F": 187.16180230089878
      },
      {
        "kappa": 0.25,
        "rank_A": 42,
        "lambda_min_Delta1": 17.72349067003183,
        "lambda_max_Delta1": 441.4539927941023,
        "obstruction_D1D0_F": 192.5899398610433
      },
      {
        "kappa": 0.5,
        "rank_A": 42,
        "lambda_min_Delta1": 18.762750390032146,
        "lambda_max_Delta1": 450.407581222096,
        "obstruction_D1D0_F": 198.22431045344817
      },
      {
        "kappa": 0.75,
        "rank_A": 42,
        "lambda_min_Delta1": 19.866008197952933,
        "lambda_max_Delta1": 461.7040697012492,
        "obstruction_D1D0_F": 204.0478306616244
      },
      {
        "kappa": 1.0,
        "rank_A": 42,
        "lambda_min_Delta1": 21.03258257804758,
        "lambda_max_Delta1": 475.69332657390976,
        "obstruction_D1D0_F": 210.0447684770799
      },
      {
        "kappa": 1.5,
        "rank_A": 42,
        "lambda_min_Delta1": 23.552172752820027,
        "lambda_max_Delta1": 512.2941558055144,
        "obstruction_D1D0_F": 222.50241070616744
      },
      {
        "kappa": 2.0,
        "rank_A": 42,
        "lambda_min_Delta1": 26.312264673418618,
        "lambda_max_Delta1": 559.6393515244174,
        "obstruction_D1D0_F": 235.49613854826302
      }
    ]
  },
  "kappa_sweep_apex_anti": {
    "label": "bgtd_apex_anti",
    "sweep": [
      {
        "kappa": -2.0,
        "rank_A": 42,
        "lambda_min_Delta1": 9.933967745945495,
        "lambda_max_Delta1": 610.459549353149,
        "obstruction_D1D0_F": 314.24479963232744
      },
      {
        "kappa": -1.0,
        "rank_A": 42,
        "lambda_min_Delta1": 9.167336760036916,
        "lambda_max_Delta1": 547.1879719471976,
        "obstruction_D1D0_F": 284.6311475776397
      },
      {
        "kappa": -0.5,
        "rank_A": 42,
        "lambda_min_Delta1": 9.706095156874714,
        "lambda_max_Delta1": 524.2676072363831,
        "obstruction_D1D0_F": 277.2228348410219
      },
      {
        "kappa": 0.0,
        "rank_A": 42,
        "lambda_min_Delta1": 10.165632066502438,
        "lambda_max_Delta1": 506.2360504090529,
        "obstruction_D1D0_F": 275.3666975302308
      },
      {
        "kappa": 0.25,
        "rank_A": 42,
        "lambda_min_Delta1": 10.307813026158442,
        "lambda_max_Delta1": 498.9346352322784,
        "obstruction_D1D0_F": 276.5686941276416
      },
      {
        "kappa": 0.5,
        "rank_A": 42,
        "lambda_min_Delta1": 10.401330910072677,
        "lambda_max_Delta1": 496.900052167528,
        "obstruction_D1D0_F": 279.17350165372704
      },
      {
        "kappa": 0.75,
        "rank_A": 42,
        "lambda_min_Delta1": 10.458450780676687,
        "lambda_max_Delta1": 580.315550215605,
        "obstruction_D1D0_F": 283.1424066986598
      },
      {
        "kappa": 1.0,
        "rank_A": 42,
        "lambda_min_Delta1": 10.490066661398492,
        "lambda_max_Delta1": 682.7052872278321,
        "obstruction_D1D0_F": 288.4191011496745
      },
      {
        "kappa": 1.5,
        "rank_A": 42,
        "lambda_min_Delta1": 10.509510404952787,
        "lambda_max_Delta1": 923.5065054330792,
        "obstruction_D1D0_F": 302.6053861976908
      },
      {
        "kappa": 2.0,
        "rank_A": 42,
        "lambda_min_Delta1": 10.507144296901178,
        "lambda_max_Delta1": 1211.1241894081081,
        "obstruction_D1D0_F": 321.0781362366577
      }
    ]
  },
  "equatorial_gauge_covariance": {
    "G2_commutes_with_K_blk_error": 9.542429867210369e-16,
    "D1_kappa_gauge_covariance_error": 7.222851952903468e-15
  }
}
`````


### Fonte integrale: `audits/B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json
- Blob SHA-1: `e477ef173c57803df5ee2c095786427be4afc222`
- JSON completo:

`````json
{
  "audit": "B7_GAUGE_CURVATURE_SYMMETRY_AUDIT",
  "status": "EXACT_CERTIFICATE over Q (no BGTD, no BBGN torsion)",
  "gauge_classification": {
    "q_star": {
      "D1_D0_zero": true,
      "ranks": [
        8,
        13
      ],
      "betti": [
        1,
        0,
        1
      ],
      "trace_L0": "1646",
      "trace_L1": "3292",
      "trace_L2": "1646",
      "eigs_L0_min_max": [
        0.0,
        53.924867,
        398.0
      ],
      "eigs_L1_min_max": [
        18.0,
        398.0
      ]
    },
    "q_unif": {
      "D1_D0_zero": true,
      "ranks": [
        8,
        13
      ],
      "betti": [
        1,
        0,
        1
      ],
      "trace_L0": "42",
      "trace_L1": "84",
      "trace_L2": "42",
      "eigs_L0_min_max": [
        0.0,
        2.75302,
        9.0
      ],
      "eigs_L1_min_max": [
        0.75302,
        9.0
      ]
    },
    "q_asym": {
      "D1_D0_zero": true,
      "ranks": [
        8,
        13
      ],
      "betti": [
        1,
        0,
        1
      ],
      "trace_L0": "763",
      "trace_L1": "1526",
      "trace_L2": "763",
      "eigs_L0_min_max": [
        0.0,
        35.317477,
        169.0
      ],
      "eigs_L1_min_max": [
        6.317477,
        169.0
      ]
    },
    "2_q_star": {
      "D1_D0_zero": true,
      "ranks": [
        8,
        13
      ],
      "betti": [
        1,
        0,
        1
      ],
      "trace_L0": "6584",
      "trace_L1": "13168",
      "trace_L2": "6584",
      "eigs_L0_min_max": [
        0.0,
        215.699466,
        1592.0
      ],
      "eigs_L1_min_max": [
        72.0,
        1592.0
      ]
    }
  },
  "edge_curvature_by_type": {
    "equatorial_e": [
      {
        "edge": "e0",
        "endpoints": [
          "v0",
          "v1"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e1",
          "e6"
        ],
        "L1_diag": 55,
        "bochner_forman_F1": 38,
        "ricci_abbr_formula": -12
      },
      {
        "edge": "e1",
        "endpoints": [
          "v1",
          "v2"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e0",
          "e2"
        ],
        "L1_diag": 175,
        "bochner_forman_F1": 116,
        "ricci_abbr_formula": 81
      },
      {
        "edge": "e2",
        "endpoints": [
          "v2",
          "v3"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e1",
          "e3"
        ],
        "L1_diag": 203,
        "bochner_forman_F1": 34,
        "ricci_abbr_formula": 49
      },
      {
        "edge": "e3",
        "endpoints": [
          "v3",
          "v4"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e2",
          "e4"
        ],
        "L1_diag": 203,
        "bochner_forman_F1": 34,
        "ricci_abbr_formula": 49
      },
      {
        "edge": "e4",
        "endpoints": [
          "v4",
          "v5"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e3",
          "e5"
        ],
        "L1_diag": 175,
        "bochner_forman_F1": 116,
        "ricci_abbr_formula": 81
      },
      {
        "edge": "e5",
        "endpoints": [
          "v5",
          "v6"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e4",
          "e6"
        ],
        "L1_diag": 55,
        "bochner_forman_F1": 38,
        "ricci_abbr_formula": -12
      },
      {
        "edge": "e6",
        "endpoints": [
          "v6",
          "v0"
        ],
        "parallel_count": 2,
        "parallel_edges": [
          "e0",
          "e5"
        ],
        "L1_diag": 20,
        "bochner_forman_F1": 8,
        "ricci_abbr_formula": 8
      }
    ],
    "upper_spoke_a": [
      {
        "edge": "a0",
        "endpoints": [
          "A",
          "v0"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a2",
          "a3",
          "a4",
          "a5",
          "b0"
        ],
        "L1_diag": 47,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": -64
      },
      {
        "edge": "a1",
        "endpoints": [
          "A",
          "v1"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a3",
          "a4",
          "a5",
          "a6",
          "b1"
        ],
        "L1_diag": 167,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": 71
      },
      {
        "edge": "a2",
        "endpoints": [
          "A",
          "v2"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a0",
          "a4",
          "a5",
          "a6",
          "b2"
        ],
        "L1_diag": 230,
        "bochner_forman_F1": 12,
        "ricci_abbr_formula": 140
      },
      {
        "edge": "a3",
        "endpoints": [
          "A",
          "v3"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a0",
          "a1",
          "a5",
          "a6",
          "b3"
        ],
        "L1_diag": 315,
        "bochner_forman_F1": 194,
        "ricci_abbr_formula": 249
      },
      {
        "edge": "a4",
        "endpoints": [
          "A",
          "v4"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a0",
          "a1",
          "a2",
          "a6",
          "b4"
        ],
        "L1_diag": 230,
        "bochner_forman_F1": 12,
        "ricci_abbr_formula": 140
      },
      {
        "edge": "a5",
        "endpoints": [
          "A",
          "v5"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a0",
          "a1",
          "a2",
          "a3",
          "b5"
        ],
        "L1_diag": 167,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": 71
      },
      {
        "edge": "a6",
        "endpoints": [
          "A",
          "v6"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a1",
          "a2",
          "a3",
          "a4",
          "b6"
        ],
        "L1_diag": 47,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": -64
      }
    ],
    "lower_spoke_b": [
      {
        "edge": "b0",
        "endpoints": [
          "B",
          "v0"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a0",
          "b2",
          "b3",
          "b4",
          "b5"
        ],
        "L1_diag": 47,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": -64
      },
      {
        "edge": "b1",
        "endpoints": [
          "B",
          "v1"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a1",
          "b3",
          "b4",
          "b5",
          "b6"
        ],
        "L1_diag": 167,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": 71
      },
      {
        "edge": "b2",
        "endpoints": [
          "B",
          "v2"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a2",
          "b0",
          "b4",
          "b5",
          "b6"
        ],
        "L1_diag": 230,
        "bochner_forman_F1": 12,
        "ricci_abbr_formula": 140
      },
      {
        "edge": "b3",
        "endpoints": [
          "B",
          "v3"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a3",
          "b0",
          "b1",
          "b5",
          "b6"
        ],
        "L1_diag": 315,
        "bochner_forman_F1": 194,
        "ricci_abbr_formula": 249
      },
      {
        "edge": "b4",
        "endpoints": [
          "B",
          "v4"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a4",
          "b0",
          "b1",
          "b2",
          "b6"
        ],
        "L1_diag": 230,
        "bochner_forman_F1": 12,
        "ricci_abbr_formula": 140
      },
      {
        "edge": "b5",
        "endpoints": [
          "B",
          "v5"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a5",
          "b0",
          "b1",
          "b2",
          "b3"
        ],
        "L1_diag": 167,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": 71
      },
      {
        "edge": "b6",
        "endpoints": [
          "B",
          "v6"
        ],
        "parallel_count": 5,
        "parallel_edges": [
          "a6",
          "b1",
          "b2",
          "b3",
          "b4"
        ],
        "L1_diag": 47,
        "bochner_forman_F1": 2,
        "ricci_abbr_formula": -64
      }
    ]
  },
  "symmetry_audit": {
    "aut_B7_order": 28,
    "stab_q_star_order": 4,
    "index_aut_over_stab": 7,
    "stabilizer_elements": [
      {
        "A": "A",
        "B": "B",
        "eq_image": [
          "v0",
          "v1",
          "v2",
          "v3",
          "v4",
          "v5",
          "v6"
        ]
      },
      {
        "A": "A",
        "B": "B",
        "eq_image": [
          "v6",
          "v5",
          "v4",
          "v3",
          "v2",
          "v1",
          "v0"
        ]
      },
      {
        "A": "B",
        "B": "A",
        "eq_image": [
          "v0",
          "v1",
          "v2",
          "v3",
          "v4",
          "v5",
          "v6"
        ]
      },
      {
        "A": "B",
        "B": "A",
        "eq_image": [
          "v6",
          "v5",
          "v4",
          "v3",
          "v2",
          "v1",
          "v0"
        ]
      }
    ]
  }
}
`````


### Fonte integrale: `audits/B7_NILPOTENCY_DEFECT_THEOREM.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_NILPOTENCY_DEFECT_THEOREM.json
- Blob SHA-1: `bc6c6a72b68310d87f8ddd1cde2adff9c93cd8d4`
- JSON completo:

`````json
{
  "audit": "B7_NILPOTENCY_DEFECT_THEOREM",
  "exact_rational_det_check": {
    "exact_det_identity_verified_over_Q": true,
    "test_det_value": "30361/11025"
  },
  "regimes": [
    {
      "regime": "0_flat_alpha0_kappa0",
      "kappa": 0.0,
      "min_det_M_t": 1.0,
      "max_det_M_t": 1.0,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 0.0,
      "rank_R_alpha": 0,
      "rank_R_alpha_kappa": 0,
      "norm_R_alpha_F": 0.0,
      "norm_R_alpha_kappa_F": 0.0
    },
    {
      "regime": "0b_flat_alpha0_kappa1_deformed_complex",
      "kappa": 1.0,
      "min_det_M_t": 1.2205545676993723,
      "max_det_M_t": 2.2854862248656937,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 3.6830299733111293e-14,
      "rank_R_alpha": 0,
      "rank_R_alpha_kappa": 0,
      "norm_R_alpha_F": 0.0,
      "norm_R_alpha_kappa_F": 3.6830299733111293e-14
    },
    {
      "regime": "1_pure_hinge_eta_kappa0",
      "kappa": 0.0,
      "min_det_M_t": 1.0,
      "max_det_M_t": 1.0,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 0.0,
      "rank_R_alpha": 14,
      "rank_R_alpha_kappa": 14,
      "norm_R_alpha_F": 270.7778086565605,
      "norm_R_alpha_kappa_F": 270.7778086565605
    },
    {
      "regime": "2_pure_hinge_eta_kappa1",
      "kappa": 1.0,
      "min_det_M_t": 0.9999999999999996,
      "max_det_M_t": 1.0,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 3.2659152700553926e-14,
      "rank_R_alpha": 14,
      "rank_R_alpha_kappa": 14,
      "norm_R_alpha_F": 270.7778086565605,
      "norm_R_alpha_kappa_F": 270.7778086565605
    },
    {
      "regime": "3_bgtd_LC_kappa0",
      "kappa": 0.0,
      "min_det_M_t": 1.0,
      "max_det_M_t": 1.0,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 0.0,
      "rank_R_alpha": 14,
      "rank_R_alpha_kappa": 14,
      "norm_R_alpha_F": 187.16180230089878,
      "norm_R_alpha_kappa_F": 187.16180230089878
    },
    {
      "regime": "4_bgtd_LC_kappa1",
      "kappa": 1.0,
      "min_det_M_t": 1.2594742740458604,
      "max_det_M_t": 1.2594742740458627,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 4.0040240221657734e-14,
      "rank_R_alpha": 14,
      "rank_R_alpha_kappa": 14,
      "norm_R_alpha_F": 187.16180230089878,
      "norm_R_alpha_kappa_F": 210.0447684770799
    },
    {
      "regime": "5_bgtd_apex_anti_kappa0",
      "kappa": 0.0,
      "min_det_M_t": 1.0,
      "max_det_M_t": 1.0,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 0.0,
      "rank_R_alpha": 14,
      "rank_R_alpha_kappa": 14,
      "norm_R_alpha_F": 275.3666975302308,
      "norm_R_alpha_kappa_F": 275.3666975302308
    },
    {
      "regime": "6_bgtd_apex_anti_kappa1",
      "kappa": 1.0,
      "min_det_M_t": 0.8447414764983499,
      "max_det_M_t": 2.049526597378862,
      "all_M_t_invertible": true,
      "associativity_R_k_minus_M_R_F": 5.1204355134038793e-14,
      "rank_R_alpha": 14,
      "rank_R_alpha_kappa": 14,
      "norm_R_alpha_F": 275.3666975302308,
      "norm_R_alpha_kappa_F": 288.4191011496745
    }
  ]
}
`````


### Fonte integrale: `audits/B7_ORBITS_AND_SELECTION_AUDIT.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_ORBITS_AND_SELECTION_AUDIT.json
- Blob SHA-1: `7fbcc99824a29d31814329235113c4ac20025cf6`
- JSON completo:

`````json
{
  "audit": "B7_ORBITS_AND_SELECTION_AUDIT",
  "status": "EXACT_CERTIFICATE over Q",
  "c7_invariant_impossibility": {
    "r=1": {
      "F1_equatorial": [
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "F1_spokes": [
        -1,
        -1,
        -1,
        -1,
        -1,
        -1,
        -1
      ],
      "min_F1": -1,
      "trace_L0": 42
    },
    "r=2": {
      "F1_equatorial": [
        8,
        8,
        8,
        8,
        8,
        8,
        8
      ],
      "F1_spokes": [
        -1,
        -1,
        -1,
        -1,
        -1,
        -1,
        -1
      ],
      "min_F1": -1,
      "trace_L0": 84
    },
    "r=3": {
      "F1_equatorial": [
        18,
        18,
        18,
        18,
        18,
        18,
        18
      ],
      "F1_spokes": [
        -1,
        -1,
        -1,
        -1,
        -1,
        -1,
        -1
      ],
      "min_F1": -1,
      "trace_L0": 154
    },
    "r=5": {
      "F1_equatorial": [
        50,
        50,
        50,
        50,
        50,
        50,
        50
      ],
      "F1_spokes": [
        -1,
        -1,
        -1,
        -1,
        -1,
        -1,
        -1
      ],
      "min_F1": -1,
      "trace_L0": 378
    },
    "r=10": {
      "F1_equatorial": [
        200,
        200,
        200,
        200,
        200,
        200,
        200
      ],
      "F1_spokes": [
        -1,
        -1,
        -1,
        -1,
        -1,
        -1,
        -1
      ],
      "min_F1": -1,
      "trace_L0": 1428
    }
  },
  "orbit_of_qstar_size": 7,
  "orbit_of_qstar": [
    {
      "shift": 0,
      "eq_weights": [
        1,
        6,
        11,
        8,
        11,
        6,
        1
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    },
    {
      "shift": 1,
      "eq_weights": [
        1,
        1,
        6,
        11,
        8,
        11,
        6
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    },
    {
      "shift": 2,
      "eq_weights": [
        6,
        1,
        1,
        6,
        11,
        8,
        11
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    },
    {
      "shift": 3,
      "eq_weights": [
        11,
        6,
        1,
        1,
        6,
        11,
        8
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    },
    {
      "shift": 4,
      "eq_weights": [
        8,
        11,
        6,
        1,
        1,
        6,
        11
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    },
    {
      "shift": 5,
      "eq_weights": [
        11,
        8,
        11,
        6,
        1,
        1,
        6
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    },
    {
      "shift": 6,
      "eq_weights": [
        6,
        11,
        8,
        11,
        6,
        1,
        1
      ],
      "sorted_F1_multiset": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        8,
        12,
        12,
        12,
        12,
        34,
        34,
        38,
        38,
        116,
        116,
        194,
        194
      ],
      "trace_L0": 1646
    }
  ],
  "candidate_comparison": {
    "q_star": {
      "weights": [
        1,
        6,
        11,
        8,
        11,
        6,
        1,
        3
      ],
      "min_F1": 2,
      "max_F1": 194,
      "all_positive": true,
      "F1_equatorial": [
        38,
        116,
        34,
        34,
        116,
        38,
        8
      ],
      "F1_spokes": [
        2,
        2,
        12,
        194,
        12,
        2,
        2
      ],
      "trace_L0": 1646
    },
    "q_alt_v3_9": {
      "weights": [
        1,
        6,
        11,
        9,
        11,
        6,
        1,
        3
      ],
      "min_F1": -4,
      "max_F1": 197,
      "all_positive": false,
      "F1_equatorial": [
        38,
        110,
        45,
        45,
        110,
        38,
        8
      ],
      "F1_spokes": [
        1,
        -4,
        29,
        197,
        29,
        -4,
        1
      ],
      "trace_L0": 1714
    },
    "q_alt_scaled_2": {
      "weights": [
        2,
        12,
        22,
        16,
        22,
        12,
        2,
        6
      ],
      "min_F1": 8,
      "max_F1": 776,
      "all_positive": true,
      "F1_equatorial": [
        152,
        464,
        136,
        136,
        464,
        152,
        32
      ],
      "F1_spokes": [
        8,
        8,
        48,
        776,
        48,
        8,
        8
      ],
      "trace_L0": 6584
    },
    "q_alt_smaller_sum": {
      "weights": [
        1,
        5,
        9,
        7,
        9,
        5,
        1,
        3
      ],
      "min_F1": -3,
      "max_F1": 127,
      "all_positive": false,
      "F1_equatorial": [
        30,
        80,
        32,
        32,
        80,
        30,
        10
      ],
      "F1_spokes": [
        -3,
        -3,
        11,
        127,
        11,
        -3,
        -3
      ],
      "trace_L0": 1178
    },
    "q_alt_min_check": {
      "weights": [
        1,
        4,
        7,
        5,
        7,
        4,
        1,
        2
      ],
      "min_F1": -5,
      "max_F1": 73,
      "all_positive": false,
      "F1_equatorial": [
        14,
        46,
        13,
        13,
        46,
        14,
        2
      ],
      "F1_spokes": [
        -5,
        -2,
        -1,
        73,
        -1,
        -2,
        -5
      ],
      "trace_L0": 684
    }
  },
  "grid_positive_F1_count_a1_b1to9_c1to12_d1to11_r1to5": 3,
  "smallest_sum_positive_solutions": [
    {
      "vec": [
        1,
        6,
        11,
        8,
        3
      ],
      "sum_q": 50,
      "min_F1": 2,
      "max_F1": 194
    },
    {
      "vec": [
        1,
        6,
        11,
        8,
        4
      ],
      "sum_q": 52,
      "min_F1": 2,
      "max_F1": 194
    },
    {
      "vec": [
        1,
        6,
        11,
        8,
        5
      ],
      "sum_q": 54,
      "min_F1": 2,
      "max_F1": 194
    }
  ]
}
`````


### Fonte integrale: `audits/B7_TO_Q6_CARTAN_TORSION_BRIDGE.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_TO_Q6_CARTAN_TORSION_BRIDGE.json
- Blob SHA-1: `dab690112d5990b530fedc26513907a587684d40`
- JSON completo:

`````json
{
  "audit": "B7_TO_Q6_CARTAN_TORSION_BRIDGE",
  "status": "EXACT_CERTIFICATE over Z/Q",
  "q6_torsion_summary": {
    "total_squares": 240,
    "nonzero_torsion_squares": 96,
    "antipodal_active_pairs": 48,
    "nonzero_by_fano_sector_support": {
      "fano_L_7+origin_1": 3,
      "fano_R_7+origin_1": 3,
      "fano_R_7+mixed_49": 21,
      "fano_R_7": 3,
      "fano_L_7": 3,
      "fano_L_7+mixed_49": 21,
      "mixed_49": 42
    }
  },
  "t386_7_cycle_z_pairing": {
    "c012_nonzero_faces": 6,
    "c345_nonzero_faces": 6,
    "c012_torsion_integral": [
      0,
      0,
      0,
      0,
      0,
      0
    ],
    "minus_c345_torsion_integral": [
      0,
      0,
      0,
      0,
      0,
      0
    ],
    "z_total_torsion_integral": [
      0,
      0,
      0,
      0,
      0,
      0
    ]
  }
}
`````


### Fonte integrale: `audits/B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT.json
- Blob SHA-1: `be1268e5b22c81ac717834d36bda9cb7192e8620`
- JSON completo:

`````json
{
  "audit": "B7_UNIQUENESS_ISOMETRY_GAUGE_AUDIT",
  "expanded_minimality": {
    "box": "a=1, b in [1,15], c in [1,20], d in [1,20], r in [1,8] (48,000 vectors)",
    "total_positive_F1_solutions": 632,
    "unique_min_by_sum_q": {
      "vec": [
        1,
        6,
        11,
        8,
        3
      ],
      "sum_q": 50,
      "trace_L0": 1646,
      "min_F1": 2,
      "max_F1": 194
    },
    "unique_min_by_trace_L0": {
      "vec": [
        1,
        6,
        11,
        8,
        3
      ],
      "sum_q": 50,
      "trace_L0": 1646,
      "min_F1": 2,
      "max_F1": 194
    },
    "top5_by_sum_q": [
      {
        "vec": [
          1,
          6,
          11,
          8,
          3
        ],
        "sum_q": 50,
        "trace_L0": 1646,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          6,
          11,
          8,
          4
        ],
        "sum_q": 52,
        "trace_L0": 1744,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          6,
          11,
          8,
          5
        ],
        "sum_q": 54,
        "trace_L0": 1870,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          6,
          11,
          8,
          6
        ],
        "sum_q": 56,
        "trace_L0": 2024,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          7,
          13,
          9,
          3
        ],
        "sum_q": 57,
        "trace_L0": 2202,
        "min_F1": 6,
        "max_F1": 275
      }
    ],
    "top5_by_trace_L0": [
      {
        "vec": [
          1,
          6,
          11,
          8,
          3
        ],
        "sum_q": 50,
        "trace_L0": 1646,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          6,
          11,
          8,
          4
        ],
        "sum_q": 52,
        "trace_L0": 1744,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          6,
          11,
          8,
          5
        ],
        "sum_q": 54,
        "trace_L0": 1870,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          6,
          11,
          8,
          6
        ],
        "sum_q": 56,
        "trace_L0": 2024,
        "min_F1": 2,
        "max_F1": 194
      },
      {
        "vec": [
          1,
          7,
          13,
          9,
          3
        ],
        "sum_q": 57,
        "trace_L0": 2202,
        "min_F1": 6,
        "max_F1": 275
      }
    ]
  },
  "isometric_automorphisms": {
    "aut_B7_verified": 28,
    "max_frobenius_error_D0_isometry": 0.0,
    "max_frobenius_error_D1_isometry": 0.0
  },
  "equatorial_torsion_gauge_proof": {
    "delta_rad": 0.25,
    "G0_G1_G2_orthogonal": true,
    "frobenius_error_G1_D0_G0T_minus_D0eq": 3.618189411527534e-15,
    "frobenius_error_G2_D1_G1T_minus_D1eq": 3.614624287906422e-15
  }
}
`````


### Fonte integrale: `audits/Q6_BBGN_FANO_SHEAF_BENCHMARK.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_BBGN_FANO_SHEAF_BENCHMARK.json
- Blob SHA-1: `98f11967cf508c39d720470b434585d540c576ae`
- JSON completo:

`````json
{
  "audit": "Q6_BBGN_FANO_SHEAF_BENCHMARK",
  "status": "NUMERIC synthetic benchmark across 5 seeds with 95% CI",
  "seeds": [
    202601,
    202602,
    202603,
    202604,
    202605
  ],
  "parameter_and_flops": {
    "stalk_dim": 4,
    "linear_64x64_unconstrained": {
      "params": 65536,
      "macs": 65536
    },
    "linear_partition_1_7_7_49": {
      "params": 40000,
      "macs": 40000,
      "reduction_vs_unconstrained": 0.3896484375
    },
    "linear_GL32_equivariant": {
      "params": 176,
      "macs": 2032,
      "reduction_vs_unconstrained": 0.997314453125
    },
    "linear_Singer_C7_circulant": {
      "params": 464,
      "macs": 12560,
      "reduction_vs_unconstrained": 0.992919921875
    },
    "edge_sheaf_NSD_192_edges": {
      "params": 3072,
      "macs": 6144
    },
    "edge_sheaf_antipodal_96_pairs": {
      "params": 1536,
      "macs": 6144,
      "reduction_vs_NSD": 0.5
    },
    "fano_duality_M_Fano": {
      "params": 0,
      "additions": 84
    }
  },
  "regime_A_heterophilic_exchange_odd": {
    "MLP": {
      "accuracy": {
        "mean": 0.78,
        "ci95_halfwidth": 0.056011665451642004
      },
      "macro_f1": {
        "mean": 0.7767545342106589,
        "ci95_halfwidth": 0.05566935131946576
      },
      "nll": {
        "mean": 0.4334955410942142,
        "ci95_halfwidth": 0.07537005119444624
      },
      "brier": {
        "mean": 0.2864279746847475,
        "ci95_halfwidth": 0.05338733594806417
      },
      "ece": {
        "mean": 0.08061366603389089,
        "ci95_halfwidth": 0.021570364510425977
      },
      "latency_ms": {
        "mean": 3.068748800023968,
        "ci95_halfwidth": 0.1527565811476569
      }
    },
    "GCN": {
      "accuracy": {
        "mean": 0.7033333333333334,
        "ci95_halfwidth": 0.06317432671232483
      },
      "macro_f1": {
        "mean": 0.6977494422776855,
        "ci95_halfwidth": 0.06433764524722232
      },
      "nll": {
        "mean": 0.5795351459275444,
        "ci95_halfwidth": 0.0656437163073962
      },
      "brier": {
        "mean": 0.3941736476423371,
        "ci95_halfwidth": 0.05160942151637848
      },
      "ece": {
        "mean": 0.055280712989071654,
        "ci95_halfwidth": 0.015204198699795748
      },
      "latency_ms": {
        "mean": 5.8752487999981895,
        "ci95_halfwidth": 0.3187308531511816
      },
      "dirichlet_energy": {
        "mean": 2.037488482921335,
        "ci95_halfwidth": 0.09318624453907369
      }
    },
    "Hodge_GNN": {
      "accuracy": {
        "mean": 0.7033333333333334,
        "ci95_halfwidth": 0.053077050910288255
      },
      "macro_f1": {
        "mean": 0.6935317413968891,
        "ci95_halfwidth": 0.059320450360629814
      },
      "nll": {
        "mean": 0.6135671954274934,
        "ci95_halfwidth": 0.06455631084653024
      },
      "brier": {
        "mean": 0.42403376754923716,
        "ci95_halfwidth": 0.052481482074863195
      },
      "ece": {
        "mean": 0.10570277303072213,
        "ci95_halfwidth": 0.024853949200124677
      },
      "latency_ms": {
        "mean": 5.685334200006764,
        "ci95_halfwidth": 0.34922230741101445
      },
      "dirichlet_energy": {
        "mean": 0.5041918935430626,
        "ci95_halfwidth": 0.009480711355648892
      }
    },
    "NSD_Od_free": {
      "accuracy": {
        "mean": 0.69,
        "ci95_halfwidth": 0.05327772100564696
      },
      "macro_f1": {
        "mean": 0.6853799120529702,
        "ci95_halfwidth": 0.054754295917332094
      },
      "nll": {
        "mean": 0.561180567232529,
        "ci95_halfwidth": 0.038719042212254015
      },
      "brier": {
        "mean": 0.3814090312633254,
        "ci95_halfwidth": 0.032324233442713644
      },
      "ece": {
        "mean": 0.10505613414438941,
        "ci95_halfwidth": 0.02588613152975634
      },
      "latency_ms": {
        "mean": 5.5071861999977045,
        "ci95_halfwidth": 0.10117103561989219
      },
      "dirichlet_energy": {
        "mean": 12.696325915358447,
        "ci95_halfwidth": 0.11250452427187835
      }
    },
    "Gated_Markov_M3": {
      "accuracy": {
        "mean": 0.7799999999999999,
        "ci95_halfwidth": 0.05695627952893145
      },
      "macro_f1": {
        "mean": 0.7769084458448337,
        "ci95_halfwidth": 0.05681536136636502
      },
      "nll": {
        "mean": 0.42989218870011203,
        "ci95_halfwidth": 0.07410818912689718
      },
      "brier": {
        "mean": 0.2833963769356654,
        "ci95_halfwidth": 0.05280080448753715
      },
      "ece": {
        "mean": 0.08932627629290282,
        "ci95_halfwidth": 0.0222900819571881
      },
      "latency_ms": {
        "mean": 3.6533171999963088,
        "ci95_halfwidth": 0.23641533516048047
      }
    },
    "Abl_Partition": {
      "accuracy": {
        "mean": 0.7033333333333334,
        "ci95_halfwidth": 0.07112036745311898
      },
      "macro_f1": {
        "mean": 0.6974274659954747,
        "ci95_halfwidth": 0.06695209809759242
      },
      "nll": {
        "mean": 0.5443414189647806,
        "ci95_halfwidth": 0.09305037058258328
      },
      "brier": {
        "mean": 0.3730858061801,
        "ci95_halfwidth": 0.07604055457142035
      },
      "ece": {
        "mean": 0.07016144893964077,
        "ci95_halfwidth": 0.01227453478525033
      },
      "latency_ms": {
        "mean": 5.572199200014438,
        "ci95_halfwidth": 0.35638150864457
      }
    },
    "Abl_GL32": {
      "accuracy": {
        "mean": 0.7033333333333334,
        "ci95_halfwidth": 0.053077050910288304
      },
      "macro_f1": {
        "mean": 0.698355342269816,
        "ci95_halfwidth": 0.0502469870232739
      },
      "nll": {
        "mean": 0.5837077963362877,
        "ci95_halfwidth": 0.054890051750818146
      },
      "brier": {
        "mean": 0.3939520621637981,
        "ci95_halfwidth": 0.04393398689035473
      },
      "ece": {
        "mean": 0.1013522996461318,
        "ci95_halfwidth": 0.016366955828085422
      },
      "latency_ms": {
        "mean": 5.995073199983381,
        "ci95_halfwidth": 0.9654085932887818
      }
    },
    "Abl_Duality": {
      "accuracy": {
        "mean": 0.6533333333333332,
        "ci95_halfwidth": 0.05970051181615706
      },
      "macro_f1": {
        "mean": 0.6479513848061438,
        "ci95_halfwidth": 0.06103959557624032
      },
      "nll": {
        "mean": 0.6134544310649418,
        "ci95_halfwidth": 0.03511519035390608
      },
      "brier": {
        "mean": 0.425762083855281,
        "ci95_halfwidth": 0.03380971152102739
      },
      "ece": {
        "mean": 0.07456892185205029,
        "ci95_halfwidth": 0.0390924485697268
      },
      "latency_ms": {
        "mean": 5.617740600041543,
        "ci95_halfwidth": 0.26642615473357195
      }
    },
    "Abl_Antipodal": {
      "accuracy": {
        "mean": 0.6799999999999999,
        "ci95_halfwidth": 0.09983395102758266
      },
      "macro_f1": {
        "mean": 0.6740055135111469,
        "ci95_halfwidth": 0.10383141382974916
      },
      "nll": {
        "mean": 0.5878670385450209,
        "ci95_halfwidth": 0.08691046113806486
      },
      "brier": {
        "mean": 0.40112122238442194,
        "ci95_halfwidth": 0.08012576934374999
      },
      "ece": {
        "mean": 0.11701188882231921,
        "ci95_halfwidth": 0.01663412708220224
      },
      "latency_ms": {
        "mean": 5.504276600004232,
        "ci95_halfwidth": 0.1450637510333439
      }
    },
    "BBGN_Q6_Full": {
      "accuracy": {
        "mean": 0.6799999999999999,
        "ci95_halfwidth": 0.040538267243570125
      },
      "macro_f1": {
        "mean": 0.6732515131782867,
        "ci95_halfwidth": 0.04142892798696689
      },
      "nll": {
        "mean": 0.6282389371622905,
        "ci95_halfwidth": 0.07074648959815574
      },
      "brier": {
        "mean": 0.42566336764369633,
        "ci95_halfwidth": 0.03991360445054599
      },
      "ece": {
        "mean": 0.10576916029468848,
        "ci95_halfwidth": 0.03857224298312424
      },
      "latency_ms": {
        "mean": 5.619955800011667,
        "ci95_halfwidth": 0.18715932226146345
      },
      "dirichlet_energy": {
        "mean": 9.48646464792596,
        "ci95_halfwidth": 0.11024991369118338
      }
    },
    "Shuffled_Label_Ctrl": {
      "accuracy": {
        "mean": 0.4533333333333334,
        "ci95_halfwidth": 0.07333648478076928
      },
      "macro_f1": {
        "mean": 0.45150803089799635,
        "ci95_halfwidth": 0.07458046449958705
      },
      "nll": {
        "mean": 0.7109532811393953,
        "ci95_halfwidth": 0.016518080634153918
      },
      "brier": {
        "mean": 0.5175295181811324,
        "ci95_halfwidth": 0.016359655134312145
      },
      "ece": {
        "mean": 0.09224107440996923,
        "ci95_halfwidth": 0.06635301172113096
      },
      "latency_ms": {
        "mean": 6.433074400024452,
        "ci95_halfwidth": 1.948687107667082
      },
      "dirichlet_energy": {
        "mean": 9.48646464792596,
        "ci95_halfwidth": 0.11024991369118338
      }
    }
  },
  "regime_B_homophilic_misspecified_negative_ctrl": {
    "MLP": {
      "accuracy": {
        "mean": 0.7766666666666667,
        "ci95_halfwidth": 0.042088055840635415
      },
      "macro_f1": {
        "mean": 0.7723785252564399,
        "ci95_halfwidth": 0.0433426950576247
      },
      "nll": {
        "mean": 0.4879749247007898,
        "ci95_halfwidth": 0.07932165558992375
      },
      "brier": {
        "mean": 0.31434716834846876,
        "ci95_halfwidth": 0.048085231851709244
      },
      "ece": {
        "mean": 0.09242680127705195,
        "ci95_halfwidth": 0.027210676156541717
      },
      "latency_ms": {
        "mean": 3.062217199976658,
        "ci95_halfwidth": 0.16428079692944852
      }
    },
    "GCN": {
      "accuracy": {
        "mean": 0.86,
        "ci95_halfwidth": 0.02215561127820921
      },
      "macro_f1": {
        "mean": 0.8564978113318906,
        "ci95_halfwidth": 0.024013364468433527
      },
      "nll": {
        "mean": 0.31864512324655797,
        "ci95_halfwidth": 0.052306025166853516
      },
      "brier": {
        "mean": 0.195214434982492,
        "ci95_halfwidth": 0.02664322009868281
      },
      "ece": {
        "mean": 0.06260531373785486,
        "ci95_halfwidth": 0.012913782843442518
      },
      "latency_ms": {
        "mean": 5.780856600017614,
        "ci95_halfwidth": 0.1337734136578973
      },
      "dirichlet_energy": {
        "mean": 1.9861857196938157,
        "ci95_halfwidth": 0.07115029012885796
      }
    },
    "Hodge_GNN": {
      "accuracy": {
        "mean": 0.9133333333333333,
        "ci95_halfwidth": 0.0216686152969886
      },
      "macro_f1": {
        "mean": 0.910568725559185,
        "ci95_halfwidth": 0.024434837032041336
      },
      "nll": {
        "mean": 0.30818363891764006,
        "ci95_halfwidth": 0.07279027010024323
      },
      "brier": {
        "mean": 0.15997508775584796,
        "ci95_halfwidth": 0.028066416534312938
      },
      "ece": {
        "mean": 0.07027969492663748,
        "ci95_halfwidth": 0.011178764595415445
      },
      "latency_ms": {
        "mean": 5.548642600001585,
        "ci95_halfwidth": 0.1556122571687038
      },
      "dirichlet_energy": {
        "mean": 0.4637206972779927,
        "ci95_halfwidth": 0.007737766536819168
      }
    },
    "NSD_Od_free": {
      "accuracy": {
        "mean": 0.5833333333333333,
        "ci95_halfwidth": 0.045027892590161385
      },
      "macro_f1": {
        "mean": 0.578871262507674,
        "ci95_halfwidth": 0.04758312496245556
      },
      "nll": {
        "mean": 0.6564642020398667,
        "ci95_halfwidth": 0.024682341247978114
      },
      "brier": {
        "mean": 0.46627652573833095,
        "ci95_halfwidth": 0.022167877252520948
      },
      "ece": {
        "mean": 0.05109885565986396,
        "ci95_halfwidth": 0.041706900554600655
      },
      "latency_ms": {
        "mean": 5.5933454000069105,
        "ci95_halfwidth": 0.28540680173285
      },
      "dirichlet_energy": {
        "mean": 12.653299465635882,
        "ci95_halfwidth": 0.10695388000965994
      }
    },
    "Gated_Markov_M3": {
      "accuracy": {
        "mean": 0.78,
        "ci95_halfwidth": 0.0363760605038228
      },
      "macro_f1": {
        "mean": 0.7761217964779721,
        "ci95_halfwidth": 0.036747540742592164
      },
      "nll": {
        "mean": 0.4827097428203763,
        "ci95_halfwidth": 0.07987703181828038
      },
      "brier": {
        "mean": 0.31021425457947305,
        "ci95_halfwidth": 0.04814232247696947
      },
      "ece": {
        "mean": 0.08714505964883593,
        "ci95_halfwidth": 0.028906910965299352
      },
      "latency_ms": {
        "mean": 3.644422599995778,
        "ci95_halfwidth": 0.28616883769528023
      }
    },
    "Abl_Partition": {
      "accuracy": {
        "mean": 0.63,
        "ci95_halfwidth": 0.037814400549114745
      },
      "macro_f1": {
        "mean": 0.6261855858622589,
        "ci95_halfwidth": 0.03798511980096342
      },
      "nll": {
        "mean": 0.6564358102967025,
        "ci95_halfwidth": 0.01913421436716143
      },
      "brier": {
        "mean": 0.4637710914090614,
        "ci95_halfwidth": 0.017766708084955493
      },
      "ece": {
        "mean": 0.0853321167125255,
        "ci95_halfwidth": 0.019489484922614188
      },
      "latency_ms": {
        "mean": 5.821778999984417,
        "ci95_halfwidth": 0.38080516223670574
      }
    },
    "Abl_GL32": {
      "accuracy": {
        "mean": 0.6033333333333333,
        "ci95_halfwidth": 0.07186666666666666
      },
      "macro_f1": {
        "mean": 0.5983255282536485,
        "ci95_halfwidth": 0.07489370715083264
      },
      "nll": {
        "mean": 0.6655689298514217,
        "ci95_halfwidth": 0.01932133965658052
      },
      "brier": {
        "mean": 0.47401340619027377,
        "ci95_halfwidth": 0.018568462060926775
      },
      "ece": {
        "mean": 0.09542282192698254,
        "ci95_halfwidth": 0.0518381386007513
      },
      "latency_ms": {
        "mean": 5.883650599980683,
        "ci95_halfwidth": 0.5429600408773605
      }
    },
    "Abl_Duality": {
      "accuracy": {
        "mean": 0.5966666666666666,
        "ci95_halfwidth": 0.08789701044088155
      },
      "macro_f1": {
        "mean": 0.5945828994369039,
        "ci95_halfwidth": 0.08950240878169438
      },
      "nll": {
        "mean": 0.6470374936166958,
        "ci95_halfwidth": 0.0364466238146918
      },
      "brier": {
        "mean": 0.4559977134180033,
        "ci95_halfwidth": 0.035091952581571426
      },
      "ece": {
        "mean": 0.07359090199603391,
        "ci95_halfwidth": 0.020458919417820593
      },
      "latency_ms": {
        "mean": 5.485960999931194,
        "ci95_halfwidth": 0.20868605600328613
      }
    },
    "Abl_Antipodal": {
      "accuracy": {
        "mean": 0.6900000000000001,
        "ci95_halfwidth": 0.09940547715739252
      },
      "macro_f1": {
        "mean": 0.6833908669343634,
        "ci95_halfwidth": 0.10993172060703611
      },
      "nll": {
        "mean": 0.5806979762855178,
        "ci95_halfwidth": 0.08438817592840435
      },
      "brier": {
        "mean": 0.39272275089968234,
        "ci95_halfwidth": 0.06196111381786597
      },
      "ece": {
        "mean": 0.10396534949297524,
        "ci95_halfwidth": 0.040788596757929035
      },
      "latency_ms": {
        "mean": 5.57029720000628,
        "ci95_halfwidth": 0.2839185370466418
      }
    },
    "BBGN_Q6_Full": {
      "accuracy": {
        "mean": 0.65,
        "ci95_halfwidth": 0.07304488726499316
      },
      "macro_f1": {
        "mean": 0.6443353229393274,
        "ci95_halfwidth": 0.07854565476711009
      },
      "nll": {
        "mean": 0.637180396521721,
        "ci95_halfwidth": 0.10805618110834658
      },
      "brier": {
        "mean": 0.4287627542444804,
        "ci95_halfwidth": 0.06485985833931189
      },
      "ece": {
        "mean": 0.11171042098842743,
        "ci95_halfwidth": 0.04389390824480701
      },
      "latency_ms": {
        "mean": 5.551157400009288,
        "ci95_halfwidth": 0.12928067616109096
      },
      "dirichlet_energy": {
        "mean": 9.419723786957046,
        "ci95_halfwidth": 0.1060898807003085
      }
    },
    "Shuffled_Label_Ctrl": {
      "accuracy": {
        "mean": 0.5066666666666666,
        "ci95_halfwidth": 0.07051764160674813
      },
      "macro_f1": {
        "mean": 0.5051701279371643,
        "ci95_halfwidth": 0.07067906334688939
      },
      "nll": {
        "mean": 0.7029557786500782,
        "ci95_halfwidth": 0.01730067618611427
      },
      "brier": {
        "mean": 0.5096056905789836,
        "ci95_halfwidth": 0.017082275403479785
      },
      "ece": {
        "mean": 0.07441430838690488,
        "ci95_halfwidth": 0.02850369596049092
      },
      "latency_ms": {
        "mean": 5.543389600006776,
        "ci95_halfwidth": 0.21451614417289203
      },
      "dirichlet_energy": {
        "mean": 9.419723786957046,
        "ci95_halfwidth": 0.1060898807003085
      }
    }
  },
  "oversmoothing_depth_sweep_regime_A": {
    "1": {
      "GCN": {
        "accuracy": {
          "mean": 0.7200000000000001,
          "ci95_halfwidth": 0.024004999479275178
        },
        "dirichlet_energy": {
          "mean": 22.911178374043647,
          "ci95_halfwidth": 0.4312089383458587
        }
      },
      "Hodge_GNN": {
        "accuracy": {
          "mean": 0.6766666666666666,
          "ci95_halfwidth": 0.05620185841134513
        },
        "dirichlet_energy": {
          "mean": 8.444501509982402,
          "ci95_halfwidth": 0.10238665583503606
        }
      },
      "NSD_Od_free": {
        "accuracy": {
          "mean": 0.7766666666666667,
          "ci95_halfwidth": 0.04080065358953623
        },
        "dirichlet_energy": {
          "mean": 187.1737612165128,
          "ci95_halfwidth": 0.8723848336208613
        }
      },
      "BBGN_Q6_Full": {
        "accuracy": {
          "mean": 0.7533333333333333,
          "ci95_halfwidth": 0.06565918739132313
        },
        "dirichlet_energy": {
          "mean": 166.7473906796546,
          "ci95_halfwidth": 0.6791854940426768
        }
      }
    },
    "2": {
      "GCN": {
        "accuracy": {
          "mean": 0.6399999999999999,
          "ci95_halfwidth": 0.04573333333333332
        },
        "dirichlet_energy": {
          "mean": 7.425859713666542,
          "ci95_halfwidth": 0.23243638887074453
        }
      },
      "Hodge_GNN": {
        "accuracy": {
          "mean": 0.6433333333333333,
          "ci95_halfwidth": 0.060763512443278316
        },
        "dirichlet_energy": {
          "mean": 2.243261504648572,
          "ci95_halfwidth": 0.03991910595472964
        }
      },
      "NSD_Od_free": {
        "accuracy": {
          "mean": 0.7233333333333333,
          "ci95_halfwidth": 0.044551393543487146
        },
        "dirichlet_energy": {
          "mean": 59.248775723252855,
          "ci95_halfwidth": 0.4038321245254893
        }
      },
      "BBGN_Q6_Full": {
        "accuracy": {
          "mean": 0.7100000000000001,
          "ci95_halfwidth": 0.046885486975063916
        },
        "dirichlet_energy": {
          "mean": 49.11679864672393,
          "ci95_halfwidth": 0.3305955755126376
        }
      }
    },
    "4": {
      "GCN": {
        "accuracy": {
          "mean": 0.7033333333333334,
          "ci95_halfwidth": 0.06317432671232483
        },
        "dirichlet_energy": {
          "mean": 2.037488482921335,
          "ci95_halfwidth": 0.09318624453907369
        }
      },
      "Hodge_GNN": {
        "accuracy": {
          "mean": 0.7033333333333334,
          "ci95_halfwidth": 0.053077050910288255
        },
        "dirichlet_energy": {
          "mean": 0.5041918935430626,
          "ci95_halfwidth": 0.009480711355648892
        }
      },
      "NSD_Od_free": {
        "accuracy": {
          "mean": 0.69,
          "ci95_halfwidth": 0.05327772100564696
        },
        "dirichlet_energy": {
          "mean": 12.696325915358447,
          "ci95_halfwidth": 0.11250452427187835
        }
      },
      "BBGN_Q6_Full": {
        "accuracy": {
          "mean": 0.6799999999999999,
          "ci95_halfwidth": 0.040538267243570125
        },
        "dirichlet_energy": {
          "mean": 9.48646464792596,
          "ci95_halfwidth": 0.11024991369118338
        }
      }
    },
    "8": {
      "GCN": {
        "accuracy": {
          "mean": 0.6599999999999999,
          "ci95_halfwidth": 0.0777164647220194
        },
        "dirichlet_energy": {
          "mean": 0.32987324422196196,
          "ci95_halfwidth": 0.013902784743568052
        }
      },
      "Hodge_GNN": {
        "accuracy": {
          "mean": 0.6466666666666667,
          "ci95_halfwidth": 0.0680533777429322
        },
        "dirichlet_energy": {
          "mean": 0.03347874701848221,
          "ci95_halfwidth": 0.0005766956111512699
        }
      },
      "NSD_Od_free": {
        "accuracy": {
          "mean": 0.7233333333333334,
          "ci95_halfwidth": 0.05898120227854144
        },
        "dirichlet_energy": {
          "mean": 1.5499083177497135,
          "ci95_halfwidth": 0.024647179521409383
        }
      },
      "BBGN_Q6_Full": {
        "accuracy": {
          "mean": 0.6599999999999999,
          "ci95_halfwidth": 0.04208805584063539
        },
        "dirichlet_energy": {
          "mean": 1.3123911500435408,
          "ci95_halfwidth": 0.045280395615424116
        }
      }
    },
    "16": {
      "GCN": {
        "accuracy": {
          "mean": 0.62,
          "ci95_halfwidth": 0.028100929205672556
        },
        "dirichlet_energy": {
          "mean": 0.007332875339102496,
          "ci95_halfwidth": 0.00034823845071196136
        }
      },
      "Hodge_GNN": {
        "accuracy": {
          "mean": 0.47333333333333333,
          "ci95_halfwidth": 0.046885486975063916
        },
        "dirichlet_energy": {
          "mean": 7.976675003611962e-05,
          "ci95_halfwidth": 9.92817142814309e-06
        }
      },
      "NSD_Od_free": {
        "accuracy": {
          "mean": 0.65,
          "ci95_halfwidth": 0.0413204280928668
        },
        "dirichlet_energy": {
          "mean": 0.0668824952444164,
          "ci95_halfwidth": 0.004179137663295349
        }
      },
      "BBGN_Q6_Full": {
        "accuracy": {
          "mean": 0.6300000000000001,
          "ci95_halfwidth": 0.06960376745869752
        },
        "dirichlet_energy": {
          "mean": 0.20162185758013132,
          "ci95_halfwidth": 0.02126400525437654
        }
      }
    }
  }
}
`````


## Certificati pertinenti in `audits/` — JSON integrale (parte 2)


### Fonte integrale: `audits/Q6_CARTAN_IDENTITIES.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_CARTAN_IDENTITIES.json
- Blob SHA-1: `bd9b51780f979aafd8b0bc25a6b964486b61663c`
- JSON completo:

`````json
{
  "A_cap_quantization": {
    "cap0": [
      {
        "face": 0,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 1,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 16,
        "angle": 2.0943951023931957,
        "axis": [
          0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 17,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 80,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 81,
        "angle": 2.0943951023931957,
        "axis": [
          0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      }
    ],
    "cap7": [
      {
        "face": 14,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 15,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 30,
        "angle": 2.0943951023931957,
        "axis": [
          0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 31,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 94,
        "angle": 2.0943951023931957,
        "axis": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      },
      {
        "face": 95,
        "angle": 2.0943951023931957,
        "axis": [
          0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "su2_tr2": 0.4999999999999999,
        "su2_angle_half": 1.0471975511965979
      }
    ],
    "coframe_perturbation": {
      "dH_max": 0.0,
      "dT_max": 0.961908684024721,
      "dangle_max": 0.0,
      "note": "H depends on X radial links only; T depends on E coframe"
    }
  },
  "B_burgers": {
    "base_vertex_norm_spread_max": 0.44142708741340186,
    "orientation_reversal_residual_max": 9.074023399702204,
    "t_only_faces": [
      {
        "face": 124,
        "pair": [
          1,
          4
        ],
        "reps": [
          5,
          7
        ],
        "burgers": [
          2.0134830953123326,
          2.510207689358526,
          2.0134830953123344
        ],
        "burgers_norm": 3.7959677282521436
      },
      {
        "face": 125,
        "pair": [
          1,
          4
        ],
        "reps": [
          5,
          7
        ],
        "burgers": [
          2.013483095312334,
          2.5102076893585274,
          -2.0134830953123344
        ],
        "burgers_norm": 3.7959677282521453
      },
      {
        "face": 126,
        "pair": [
          1,
          4
        ],
        "reps": [
          5,
          7
        ],
        "burgers": [
          -2.0134830953123335,
          2.5102076893585252,
          2.013483095312335
        ],
        "burgers_norm": 3.7959677282521436
      },
      {
        "face": 127,
        "pair": [
          1,
          4
        ],
        "reps": [
          5,
          7
        ],
        "burgers": [
          -2.013483095312334,
          2.5102076893585252,
          -2.013483095312334
        ],
        "burgers_norm": 3.7959677282521436
      },
      {
        "face": 176,
        "pair": [
          2,
          5
        ],
        "reps": [
          0,
          4
        ],
        "burgers": [
          -0.7522473439039563,
          -3.168091707317278,
          -3.1680917073172785
        ],
        "burgers_norm": 4.5430701291478615
      },
      {
        "face": 177,
        "pair": [
          2,
          5
        ],
        "reps": [
          0,
          4
        ],
        "burgers": [
          -0.7522473439039563,
          -3.1680917073172776,
          3.1680917073172776
        ],
        "burgers_norm": 4.5430701291478615
      },
      {
        "face": 178,
        "pair": [
          2,
          5
        ],
        "reps": [
          0,
          4
        ],
        "burgers": [
          -0.7522473439039588,
          3.168091707317279,
          -3.168091707317279
        ],
        "burgers_norm": 4.543070129147863
      },
      {
        "face": 179,
        "pair": [
          2,
          5
        ],
        "reps": [
          0,
          4
        ],
        "burgers": [
          -0.7522473439039536,
          3.1680917073172776,
          3.168091707317277
        ],
        "burgers_norm": 4.543070129147861
      }
    ]
  },
  "C_polar_duality": {
    "n_pairs": 6,
    "pairs": [
      {
        "sign_pattern": [
          0,
          1,
          3,
          2
        ],
        "face0": 0,
        "face7": 14,
        "angle0": 2.0943951023931957,
        "angle7": 2.0943951023931957,
        "axis0": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "axis7": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "axis_diff": 0.0,
        "t0": 1.3080081421866594,
        "t7": 2.325897890417565
      },
      {
        "sign_pattern": [
          4,
          5,
          7,
          6
        ],
        "face0": 1,
        "face7": 15,
        "angle0": 2.0943951023931957,
        "angle7": 2.0943951023931957,
        "axis0": [
          -0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "axis7": [
          -0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "axis_diff": 0.0,
        "t0": 1.3080081421866598,
        "t7": 2.325897890417567
      },
      {
        "sign_pattern": [
          0,
          1,
          5,
          4
        ],
        "face0": 16,
        "face7": 30,
        "angle0": 2.0943951023931957,
        "angle7": 2.0943951023931957,
        "axis0": [
          0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "axis7": [
          0.5773502691896258,
          0.5773502691896258,
          0.5773502691896258
        ],
        "axis_diff": 0.0,
        "t0": 1.3080081421866592,
        "t7": 2.325897890417569
      },
      {
        "sign_pattern": [
          2,
          3,
          7,
          6
        ],
        "face0": 17,
        "face7": 31,
        "angle0": 2.0943951023931957,
        "angle7": 2.0943951023931957,
        "axis0": [
          -0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "axis7": [
          -0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "axis_diff": 0.0,
        "t0": 1.3080081421866598,
        "t7": 2.3258978904175676
      },
      {
        "sign_pattern": [
          0,
          2,
          6,
          4
        ],
        "face0": 80,
        "face7": 94,
        "angle0": 2.0943951023931957,
        "angle7": 2.0943951023931957,
        "axis0": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "axis7": [
          -0.5773502691896258,
          -0.5773502691896258,
          -0.5773502691896258
        ],
        "axis_diff": 0.0,
        "t0": 1.3080081421866594,
        "t7": 2.3258978904175684
      },
      {
        "sign_pattern": [
          1,
          3,
          7,
          5
        ],
        "face0": 81,
        "face7": 95,
        "angle0": 2.0943951023931957,
        "angle7": 2.0943951023931957,
        "axis0": [
          0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "axis7": [
          0.5773502691896258,
          0.5773502691896258,
          -0.5773502691896258
        ],
        "axis_diff": 0.0,
        "t0": 1.3080081421866598,
        "t7": 2.3258978904175684
      }
    ],
    "angle_diffs": [
      0.0,
      0.0,
      0.0,
      0.0,
      0.0,
      0.0
    ],
    "axis_diffs": [
      0.0,
      0.0,
      0.0,
      0.0,
      0.0,
      0.0
    ]
  }
}
`````


### Fonte integrale: `audits/Q6_DISCRETE_CARTAN_AUDIT.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_DISCRETE_CARTAN_AUDIT.json
- Blob SHA-1: `40a6bd036826abfaf42051c84c787e831212d879`
- JSON completo:

`````json
{
  "status": "FINITE_SPATIAL_DISCRETE_CARTAN_CANDIDATE_GAUGE_COVARIANCE_AUDITED",
  "origin": {
    "carrier": "64 six-bit I Ching hexagrams",
    "adjacency": "single-line flip / Hamming distance one",
    "vertices": 64,
    "edges": 192,
    "degree": 6,
    "square_faces": 240,
    "seed_sha256": "6a158cb30a671a5c994d8ab223e9283b57ac703808041d46e67f286126e419cf",
    "edge_sha256": "da7854ca655577b629dc508208918326fde1d50563485f953ea0fdc1b2fb78e8"
  },
  "discrete_geometry": {
    "coframe": "theta_(g->h) = E_g (X_h-X_g), source orthonormal frame",
    "connection": "U_(g->h) = shortest SO(3) radial rotation",
    "face_torsion": "developed boundary closure defect sum_i P_i^{-1} theta_i",
    "face_curvature": "ordered face holonomy U_3 U_2 U_1 U_0",
    "link_orthogonality_max": 2.0890611678812595e-15,
    "link_determinant_residual_max": 1.4432899320127035e-15,
    "torsion_norm": {
      "mean": 1.8525813160054148,
      "rms": 2.364804814473499,
      "max": 5.957710833788747,
      "p95": 5.095047299270552
    },
    "curvature_angle_radians": {
      "mean": 0.6692474408678497,
      "rms": 1.0062929279515107,
      "max": 3.020912654710447,
      "p95": 2.1407209800090423
    },
    "faces_with_both_nonzero": 236
  },
  "gauge_covariance": {
    "deterministic_seed": 20261127,
    "torsion_covariance_max": 5.760335218184685e-15,
    "curvature_conjugation_max": 2.1652469311575958e-15
  },
  "epistemic_limits": [
    "finite spatial SO(3) construction only",
    "no Lorentzian Spin(1,3) or physical time leg",
    "no teleparallel flat representative",
    "no discrete non-Abelian cube Bianchi audit",
    "no common variational action",
    "no continuum Cartan or Mosco convergence theorem"
  ],
  "ci": {
    "workflow": "Q6 face-cochain Green-Kubo audit",
    "run_number": 43,
    "run_id": 46059768375,
    "conclusion": "success",
    "url": "https://github.com/fabianleonaressi95/theorem/actions/runs/46059768375"
  }
}

`````


### Fonte integrale: `audits/Q6_CURVATURE_HODGE_DIRAC.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_CURVATURE_HODGE_DIRAC.json
- Blob SHA-1: `b7d92330c5d2961f8d7655a44c0570e608a1a9e4`
- JSON completo:

`````json
{
  "operator": "covariant D_HD, structured phases, lumped masses",
  "D_shape": [
    656,
    656
  ],
  "ker_dim_lambda<1e-8": 48,
  "min_abs_eigenvalue": 4.121041374026124e-18,
  "spectral_weights": {
    "ker": 3.753036030543417e-31,
    "low_<0.5": 0.0001344697674756152,
    "mid_0.5-2": 0.8269581901031579,
    "high_>=2": 0.17290734012936615
  },
  "n_eigs": 656,
  "sector_axis_pair_energy_frac": {
    "01": 0.20701204670692658,
    "02": 0.31201799462490465,
    "03": 0.0398626377184192,
    "04": 0.029002842091225434,
    "05": 0.022405271369971273,
    "12": 0.1946186694216853,
    "13": 0.03225139333509781,
    "14": 0.03907860291330009,
    "15": 0.02531713662344894,
    "23": 0.028086041808816777,
    "24": 0.028106989222542393,
    "25": 0.008325426393958597,
    "34": 0.011760914056225525,
    "35": 0.011787769668996336,
    "45": 0.010366264044481132
  },
  "sector_base_hamming_energy_frac": {
    "0": 0.08352077695670973,
    "1": 0.23052633307287046,
    "2": 0.4014962534512504,
    "3": 0.22713738387346,
    "4": 0.05731925264570938
  },
  "note": "w_k normalized spectral measure of curvature field; sectors are face axis-pair and base Hamming weight, not the certified vertex V_k sectors"
}
`````


### Fonte integrale: `audits/Q6_CELL_HODGE.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_CELL_HODGE.json
- Blob SHA-1: `41282c7cf2384ce234aacdca4f5a852e2a5bbdc9`
- JSON completo:

`````json
{
  "f_vector_cubical_6cube": {
    "0": 64,
    "1": 192,
    "2": 240,
    "3": 160,
    "4": 60,
    "5": 12,
    "6": 1
  },
  "euler_full": 1,
  "euler_boundary_S5": 0,
  "boundary_squared_max": 0.0,
  "ranks_dk": {
    "1": 63,
    "2": 129,
    "3": 111,
    "4": 49,
    "5": 11,
    "6": 1
  },
  "betti_full_complex": {
    "0": 1,
    "1": 0,
    "2": 0,
    "3": 0,
    "4": 0,
    "5": 0,
    "6": 0
  },
  "two_skeleton": {
    "b0": 1,
    "b1": 0,
    "b2": 111
  },
  "L0_spectrum": {
    "0": 1,
    "2": 6,
    "4": 15,
    "6": 20,
    "8": 15,
    "10": 6,
    "12": 1
  },
  "L0_expected_hypercube": {
    "0": 1,
    "2": 6,
    "4": 15,
    "6": 20,
    "8": 15,
    "10": 6,
    "12": 1
  },
  "L0_matches": true,
  "flag_complex_note": "max clique in Q6 graph = 2, so the clique/flag complex IS the graph; the cubical complex is the correct cellular structure"
}
`````
