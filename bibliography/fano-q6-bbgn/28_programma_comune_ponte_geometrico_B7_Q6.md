# Dossier 28 — Programma comune Baldi–Borgi–Guadagnuolo–Naressi
## Ponte geometrico B7–Q6, fascio, Fano, Cartan, Hodge e operatori

**Scopo.** Questo dossier riunisce il materiale precedente B7 e Q6 in un fascicolo autonomo. Fornisce la storia matematica essenziale, i riferimenti puntuali ai teoremi del repository e un programma di ricerca condiviso. Il ponte B7–Q6 è un obiettivo di ricerca, non un'equivalenza già dimostrata.

Repository: [fabianleonaressi95/theorem](https://github.com/fabianleonaressi95/theorem)  
PR #1983: aperta e non mergiata  
Dossier precedenti: [bibliography/fano-q6-bbgn](https://github.com/fabianleonaressi95/theorem/tree/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn)  
Teoremi: [theorems/](https://github.com/fabianleonaressi95/theorem/tree/docs/fano-q6-bbgn-dossier-completion/theorems)

---

## A. I due oggetti da mettere in relazione

### A1. B7: bipiramide eptagonale con fascio

B7 ha 9 vertici, 21 spigoli e 14 facce. Il primo modello è un fascio scalare con pesi positivi e complesso cellulare; in seguito è stata introdotta una fibra reale bidimensionale con trasporto SO(2), una connessione discreta e un coframe per definire la torsione Cartan. I tre livelli non sono intercambiabili.

Dati del modello scalare auditato:
\[
D_1D_0=0,\quad \operatorname{rank}D_0=8,\quad
\operatorname{rank}D_1=13,\quad (b_0,b_1,b_2)=(1,0,1).
\]
La scelta campione dei pesi \(q^*=(1,6,11,8,11,6,1;3,3)\) è stata selezionata in una griglia finita; non è dimostrata come scelta intrinseca unica sul cono di tutti i pesi positivi.

Nel modello vettoriale:
\[
\dim(C^0,C^1,C^2)=(18,42,28).
\]
Il difetto covariante \(D_1^\alpha D_0^\alpha\) misura la curvatura della connessione e può essere non nullo. La torsione di Cartan è invece
\[
T^\alpha=d^\alpha\theta.
\]
Il caso \(T^\eta=0\) insieme a \(D_1^\eta D_0^\eta\ne0\) mostra concretamente che torsione e curvatura non sono la stessa quantità.

### A2. Q6: 2-scheletro cubico e fibre esterne

Q6 è il grafo del 6-cubo con 64 vertici e 192 spigoli; il carrier cellulare impiegato nei dossier è il suo 2-scheletro con 240 quadrati. Il cubo completo ha in aggiunta celle di dimensione 3–6. Per il 2-scheletro:
\[
(b_0,b_1,b_2)=(1,0,111),\qquad \chi=112.
\]
La graduazione delle funzioni sui vertici è
\[
\mathbb R^{64}=1\oplus7\oplus7\oplus49.
\]
Il modello BBGN di torsione usa inoltre
\[
H_\tau=\tau(e_{012}-e_{345}),\qquad
K_T=\varepsilon(H_\tau)+\varepsilon(H_\tau)^*
\]
su \(\Lambda^*(\mathbb R^6)\), con rango 28 e nucleo 36 per il caso normalizzato \(\tau=1\). Questa è una struttura algebrica su una fibra esterna di dimensione 64; non è la coomologia cellulare del carrier.

---

## B. Ricostruzione integrata dei dossier precedenti

### B1. Dossier 1–6: fondazioni combinatorie e modello B7

La prima sequenza ha fissato il fascio intrinseco su B7, la scelta campione dei pesi, il Laplaciano, il criterio di dominanza diagonale Bochner–Forman e le simmetrie del poliedro. I ranghi e i Betti del complesso scalare sono invarianti sotto le scelte positive di peso considerate; spettri, tracce e curvatura dipendono invece dai pesi. La scansione su una griglia di parametri seleziona q* in quel campione, non prova unicità globale. L'orbita del peso e la covarianza delle matrici sotto automorfismi sono state verificate nel modello combinatorio.

### B2. Dossier 7–14: connessione, BGTD e Cartan su B7

La seconda sequenza estende il fascio scalare a una fibra \(\mathbb R^2\) con gruppo SO(2), confronta connessione piatta, Levi-Civita discreta e deformazioni di gauge, quindi introduce un coframe. La torsione Cartan è \(T^\alpha=d^\alpha\theta\); i valori riportati sono numerici tranne le identità di gauge razionali esplicitamente certificate. La gauge equatoriale razionale usa \(\cos\delta=12/13\), \(\sin\delta=5/13\). La torsione nulla del puro hinge non elimina il difetto covariante della connessione: il prodotto \(D_1^\alpha D_0^\alpha\) è la curvatura covariante.

### B3. Dossier 15–17: torsione quadratica, K_T e stabilità su Q6

Il ciclo \(z=c_{012}-c_{345}\) è chiuso e scambiato con segno opposto. Il pairing lineare con \(db\) si annulla per Stokes discreto, mentre l'energia quadratica di torsione sul ciclo è positiva. Il Gram è riportato come \(2I_6\). L'operatore esterno \(K_T\) è autoaggiunto e scambio-odd, con rango 28 e nucleo 36; il polinomio minimo riportato è
\[
K_T(K_T^2-I)(K_T^2-2I)=0.
\]
La stabilità del rango per perturbazioni generiche non implica stabilità del polinomio minimo: le condizioni di simmetria e bilanciamento dei coefficienti devono essere verificate separatamente.

### B4. Dossier 18–21: connessione covariante B7, indice, nilpotenza e fibratura Fano

Il dossier 18 definisce un operatore Dirac–Hodge–Cartan deformato dalla torsione su B7; il dossier 19 analizza l'indice e il rango; il dossier 20 dimostra l'identità
\[
D_1^{\alpha,\kappa}D_0^\alpha
=M_{\alpha,\kappa}D_1^\alpha D_0^\alpha;
\]
il dossier 21 tratta stabilità dell'indice e del gap e costruisce la proposta di fibratura Fano su B7. Le conclusioni sul gap continuo restano aperte senza certificazione su tutto l'intervallo. La costruzione Fano richiede ancora una mappa esplicita con definizione di fibre e verifica di commutatività.

### B5. Dossier 22–24: deformazioni di Kaniadakis

Nel repository i numeri 22, 23 e 24 erano già stati assegnati a tre dossier sulle deformazioni di Kaniadakis: deformazione spettrale su B7, deformazione polare di un operatore rettangolare e deformazione polare della coppia di operatori. Sono dossier distinti e conservano i loro numeri. Il presente programma comune è pertanto numerato 28, dopo il dossier comparativo 25 e i programmi individuali 26–27.

### B6. Dossier 25: confronto dei difetti di curvatura Fano/BGTD

Il confronto B7–Q6 ha lo scopo di capire quali strutture siano omologhe e quali soltanto analoghe:
- B7: connessione SO(2), coframe su 14 facce, torsione Cartan e difetto covariante;
- Q6: carrier cubico, trasporti e coframe a valori in \(\mathbb R^6\), 240 quadrati e settore di torsione exchange-odd;
- Fano: struttura d'incidenza a 7 punti e 7 rette, da collegare ai settori rep/sign con una mappa esplicita.

Il conteggio delle celle, l'uguaglianza di dimensioni o la somiglianza di formule non bastano a produrre un'equivalenza di fasci o di complessi.

---

## C. Teoremi del repository: guida di lettura

Questa tabella è il punto d'ingresso operativo: ogni collaboratore può partire dal teorema indicato, controllare le ipotesi e seguire gli script e i dati citati nel relativo file.

| Teorema | Contenuto e ruolo nel progetto |
|---|---|
| [T114 — Gauge-covariant cubical Dirac–Kähler](../../theorems/T114-q6-gauge-covariant-cubical-dirac-kaehler.md) | Teorema finito di covarianza del cobordo cubico con link SU(2); il quadrato del differenziale covariante registra la curvatura. |
| [T190 — Discrete Cartan (R,T) on Q6](../../theorems/T190-q6-discrete-cartan-rt.md) | Audit SO(3) della separazione tra curvatura e torsione per settori del carrier Q6; numericamente verificato, con caveat sul limite continuo. |
| [T197 — Q6 cubical complex and Hodge](../../theorems/T197-q6-cubical-complex-hodge.md) | Identifica esattamente il carrier come 2-scheletro cubico e fissa i Betti (1,0,111). |
| [T198 — Q6 bulk-boundary Hodge](../../theorems/T198-q6-bulk-boundary-hodge.md) | Riferimento per il rapporto tra topologia del 2-scheletro e complesso bulk/relativo. |
| [T199 — Q6 symmetry representation](../../theorems/T199-q6-symmetry-representation.md) | Verifica il gruppo B3 del point set e l'invarianza della graduazione 1+7+7+49, precisando che non è una decomposizione in irriducibili. |
| [T200 — Q6 positivity and spectrum](../../theorems/T200-q6-positivity-spectral.md) | Spettro esatto del Laplaciano e positività settoriale; il settore misto ha costo energetico doppio. |
| [T201 — kernel/mixed identification](../../theorems/T201-q6-kernel-mixed-identification.md) | Esclude l'identificazione ingenua dei due spazi di dimensione 49 e isola il costituente comune di dimensione 6 twistato. |
| [T202 — Q6 cup product](../../theorems/T202-q6-cup-product.md) | Mostra che l'algebra cup del 2-scheletro è banale nei gradi positivi. |

**Uso corretto dei teoremi.** T114 e T190 sono precedenti Q6 e non prove dirette dei risultati B7. T197–T202 riguardano il carrier Q6 e vincolano la sua topologia, simmetrie e algebra. Le prove specifiche B7 si trovano nei dossier e negli audit B7; non si deve attribuire loro lo status di teoremi del repository se non esiste un file di prova corrispondente.

---

## D. Programma comune di ricerca

### D1. Costruire una categoria comune

Definire una categoria di complessi cellulari con:
- carrier e orientazioni;
- fascio di fibre e gruppo di struttura;
- cochain groups e mappe di cobordo;
- connessione discreta e trasporto;
- coframe e torsione;
- curvatura come difetto del quadrato del differenziale covariante;
- inner products e Laplaciani.

Un morfismo B7→Q6 dovrà specificare mappe in ogni grado e dimostrare i diagrammi di compatibilità. Se si propone una fibratura, definire base, fibra, proiezione e trivializzazioni.

### D2. Fano e geometria proiettiva orientata

Fissare la matrice d'incidenza del piano di Fano con 7 punti e 7 rette. Definire la relazione tra:
1. punti e rette Fano;
2. i due settori a 7 elementi di Q6;
3. la partizione 1+7+7+49;
4. la bipiramide B7 e le sue fibre.

Verificare esattamente rango, kernel, immagini, simmetrie e commutatività. Non confondere l'azione \(GL(3,2)\) con il gruppo delle isometrie euclidee del point set.

### D3. Trasporto, curvatura e torsione

Per entrambi i carrier, usare notazioni uniformi:
\[
R^\alpha=D_1^\alpha D_0^\alpha,\qquad
T^\alpha=d^\alpha\theta.
\]
Il primo è il difetto covariante/curvatura quando si usa una connessione; il secondo è la torsione del coframe. Dimostrare separatamente la covarianza di gauge, le identità di Bianchi disponibili e la trasformazione dei due oggetti. Se un operatore è una deformazione \(M D_1\), analizzare l'invertibilità di M prima di concludere qualcosa sulla nilpotenza.

### D4. Hodge, Dirac e stabilità

Confrontare:
- il complesso cellulare ordinario;
- il complesso con coefficienti in un fascio piatto;
- il differenziale covariante curvo;
- l'operatore autoaggiunto Dirac–Hodge costruito dai blocchi;
- l'operatore BBGN su algebra esterna.

Per ciascuno dichiarare dominio, codominio, adjoint, kernel, rango e status di \(D^2\). L'indice dimensionale non basta per dedurre il kernel esatto; il gap uniforme richiede una prova sul dominio continuo dei parametri.

---

## E. Ruoli scientifici proposti e risultati attesi

**Borgi — Q6, geometria proiettiva e reti neurali**
- verificare T197–T202 e la compatibilità della graduazione Fano/rep/sign;
- progettare un intertwiner canonico per il canale comune di dimensione 6 di T201, se geometricamente giustificato;
- proporre e testare una rete neurale geometrica anisotropa con equivarianza dichiarata.

**Guadagnuolo — B7, fascio e Bochner–Weitzenböck**
- ricostruire l'Example 5.3 a partire dalla fonte;
- validare la definizione dei pesi, dei cobordi e del Laplaciano;
- dimostrare le ipotesi esatte di positività e distinguere curvatura da torsione.

**Lavoro comune**
- costruire ostruzioni/morfismi espliciti B7↔Q6;
- formalizzare la fibratura Fano;
- decidere se il ponte sia un'equivalenza, una corrispondenza parziale o soltanto una compatibilità di invarianti.

## F. Registro degli status

| Affermazione | Status da mantenere |
|---|---|
| Topologia del 2-scheletro Q6 e Betti (1,0,111) | PROVED / EXACT_CERTIFICATE secondo il certificato cubico |
| Decomposizione Q6 1+7+7+49 come grading invariante | PROVED nel modello d'azione specificato |
| Identificazione del 49 misto con \(\ker d_3\) | FALSA; T201 trova soltanto un costituente comune twistato di dimensione 6 |
| Spettro settoriale e fattore 2 | EXACT_CERTIFICATE per le matrici intere dichiarate |
| Separazione Cartan Q6 SO(3) | NUMERIC |
| Torsione Cartan B7 e spettri/gap curvi | NUMERIC salvo identità esatte indicate |
| Mappa completa Fano→Q6 e ponte B7→Q6 | OPEN |
| Equivalenza dei complessi/fasci B7 e Q6 | OPEN |
| Limite continuo e interpretazione fisica/neuroscientifica | OPEN |

## G. Allegato di orientamento per la lettura dei dossier

Il materiale precedente è stato ricomposto qui per aree: dossier 1–14 (fondazioni e fascio B7), 15–17 (torsione quadratica e algebra esterna Q6), 18–21 (connessione covariante, indice, nilpotenza e Fano), 22–24 (deformazioni di Kaniadakis, numerazione storica mantenuta), 25 (confronto dei difetti). I dossier 26 e 27 contengono le versioni individuali per Borgi e Guadagnuolo. Per i certificati completi consultare i corrispondenti script e JSON nel repository. Questa ricostruzione è autonoma e tecnica, ma non pretende di essere una copia letterale di ogni file storico.



## Appendici documentali integrali e riferimenti di verifica

Questa è la raccolta comune di riferimento: i dossier numerati, gli script e i certificati JSON pertinenti sono copiati integralmente nei tre archivi seguenti. Ogni singolo oggetto riporta percorso sorgente, URL GitHub e SHA del blob originale.

- [Dossier numerati 01–25, copia integrale](29_materiali_integrali_dossier_01_25.md): tutti i 27 file numerati presenti nella cartella sorgente (incluse le due voci numerate 13 e le due voci numerate 21).
- [Script pertinenti di scripts/audits, copia integrale](30_materiali_integrali_scripts_audits.md): 91 file sorgente selezionati per Fano, geometria proiettiva, B7/BGTD/Cartan, Q6/BBGN/KT, Hodge/Dirac e ponti correlati.
- [Certificati JSON di audits, copia integrale](31_materiali_integrali_audits_json.md): 46 JSON selezionati per gli stessi filoni, inclusi i risultati B7, Q6, KT, Hodge/Dirac, Fano e i benchmark binoculari/neurogeometrici.

### Teoremi del repository da usare come mappa
- [T114 — Q6 gauge-covariant cubical Dirac–Kähler](../../theorems/T114-q6-gauge-covariant-cubical-dirac-kaehler.md)
- [T190 — Q6 discrete Cartan](../../theorems/T190-q6-discrete-cartan-rt.md)
- [T197 — Q6 cubical complex and Hodge](../../theorems/T197-q6-cubical-complex-hodge.md)
- [T198 — bulk–boundary Hodge](../../theorems/T198-q6-bulk-boundary-hodge.md)
- [T199 — symmetry representation](../../theorems/T199-q6-symmetry-representation.md)
- [T200 — positivity and spectral gap](../../theorems/T200-q6-positivity-spectral.md)
- [T201 — kernel/mixed-sector identification](../../theorems/T201-q6-kernel-mixed-identification.md)
- [T202 — cup product](../../theorems/T202-q6-cup-product.md)

La gerarchia di lettura è: definizioni e incidenza → certificati esatti → audit numerici/benchmark → interpretazioni. La commutatività completa Fano–Q6 e l'equivalenza globale dei trasporti restano questioni aperte finché non compare un certificato specifico.


# Appendice integrale comune — ponte B7 / BGTD / Cartan / Q6 / Fano

Questa appendice incorpora integralmente le fonti primarie che documentano il ponte fra i due programmi. Non sostituisce le appendici specifiche già inserite nei dossier 26 e 27: raccoglie qui i testi che servono per verificare la costruzione comune. Ogni oggetto è accompagnato dal percorso sorgente, URL e SHA del blob originale.

## Dossier numerati pertinenti — testo integrale


### Fonte integrale: `bibliography/fano-q6-bbgn/01_indice_lettura_e_schede.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/01_indice_lettura_e_schede.md
- Blob SHA-1: `c538f59d89530f3d5e50d7c3c7bce3d6e5db3ecf`
- Trascrizione integrale:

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
- Trascrizione integrale:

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
- Trascrizione integrale:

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


### Fonte integrale: `bibliography/fano-q6-bbgn/10_fascio_B7_connessione_BGTD_torsione.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/10_fascio_B7_connessione_BGTD_torsione.md
- Blob SHA-1: `40764b1bae2e538d8e174d1ade13b027caa4a95d`
- Trascrizione integrale:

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


### Fonte integrale: `bibliography/fano-q6-bbgn/13_coframe_equazione_cartan_e_gauge_esatto_B7.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/13_coframe_equazione_cartan_e_gauge_esatto_B7.md
- Blob SHA-1: `12c32311300361b1e3c232cf97bf7062a340a2c6`
- Trascrizione integrale:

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
- Trascrizione integrale:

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
- Trascrizione integrale:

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
- Trascrizione integrale:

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
- Trascrizione integrale:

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


### Fonte integrale: `bibliography/fano-q6-bbgn/18_connessione_covariante_fascio_B7_torsione_Cartan.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/18_connessione_covariante_fascio_B7_torsione_Cartan.md
- Blob SHA-1: `817cd66fa76bbddbeb26bb8b011fdd1cbeb27a3f`
- Trascrizione integrale:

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


### Fonte integrale: `bibliography/fano-q6-bbgn/21_q6_fibratura_fano_b7.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/21_q6_fibratura_fano_b7.md
- Blob SHA-1: `5b6cfe361956d350b03a08e1b9d5950303f817af`
- Trascrizione integrale:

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


### Fonte integrale: `bibliography/fano-q6-bbgn/21_stabilita_indice_gap_dirac_B7.md`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/bibliography/fano-q6-bbgn/21_stabilita_indice_gap_dirac_B7.md
- Blob SHA-1: `2462dd3046545cba9563757b24c85f0928df2f4c`
- Trascrizione integrale:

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
- Trascrizione integrale:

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
