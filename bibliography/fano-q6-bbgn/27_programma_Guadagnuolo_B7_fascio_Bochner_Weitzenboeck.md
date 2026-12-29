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
