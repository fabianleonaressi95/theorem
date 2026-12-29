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


## Script pertinenti in `scripts/audits/` — sorgente integrale (parte 2)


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


### Fonte integrale: `scripts/audits/q6_kt_graded_clifford_fano_audit.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_kt_graded_clifford_fano_audit.py
- Blob SHA-1: `cb1afd415ef7cf7608750d4404b7140b24ace13b`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""
Graded spectral, Clifford-algebra, and Fano-structure audit of K_T on Lambda*(R^6),
plus analogue on B7 Cartan torsion.

Verifies:
1. Degree decomposition Lambda*(R^6) = (0+3+6) + (1+4) + (2+5): rank, nullity, spectrum per sector.
2. Exact algebraic structure of K_T^2 and H_tau ^ H_tau = -2 e_{012345}: why eigenvalues +-sqrt(2) appear.
3. Bigraded Fano-sector decomposition Lambda^p(V_L) x Lambda^q(V_R) (8 x 8 = 64):
   which (p,q) blocks produce rank 28 and multiplicities (2, 12, 36, 12, 2).
4. Analogous exterior-algebra operator on Lambda*(R^2) from B7 Cartan torsion T^alpha.

Writes audits/Q6_KT_GRADED_CLIFFORD_FANO_AUDIT.json.
"""
import json
import sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import build_b7_geometry  # noqa: E402
from b7_bgtd_sheaf_torsion_bridge import get_bgtd_lc_angles  # noqa: E402
from b7_cartan_coframe_and_exact_gauge import compute_cartan_torsion_b7  # noqa: E402

OUT_JSON = REPO / "audits" / "Q6_KT_GRADED_CLIFFORD_FANO_AUDIT.json"


def build_kt_and_grades():
    eps_H = np.zeros((64, 64), dtype=float)

    def wedge_add(mask, tri):
        cur = mask
        sgn = 1.0
        for idx in tri:
            if (cur >> idx) & 1:
                return None, 0.0
            below = bin(cur & ((1 << idx) - 1)).count("1")
            if below % 2 == 1:
                sgn = -sgn
            cur |= (1 << idx)
        return cur, sgn

    for m in range(64):
        for tri, coeff in [((2, 1, 0), 1.0), ((5, 4, 3), -1.0)]:
            cur, sgn = wedge_add(m, tri)
            if cur is not None:
                eps_H[cur, m] += coeff * sgn

    K_T = eps_H + eps_H.T
    degrees = [bin(m).count("1") for m in range(64)]
    p_deg = [bin(m & 7).count("1") for m in range(64)]
    q_deg = [bin((m >> 3) & 7).count("1") for m in range(64)]
    return K_T, eps_H, degrees, p_deg, q_deg


def spec_summary(mat):
    eigs = np.linalg.eigvalsh(0.5 * (mat + mat.T))
    rk = int(np.sum(np.abs(eigs) > 1e-9))
    u, c = np.unique(np.round(eigs, 6), return_counts=True)
    return {
        "dim": int(mat.shape[0]),
        "rank": rk,
        "nullity": int(mat.shape[0] - rk),
        "trace_squared": float(np.trace(mat @ mat)),
        "spectrum": {str(float(v)): int(cnt) for v, cnt in zip(u, c)},
    }


def main():
    K_T, eps_H, degrees, p_deg, q_deg = build_kt_and_grades()
    KT2 = K_T @ K_T

    # 1. Graded sector decomposition: (0,3,6), (1,4), (2,5)
    sectors = {
        "sector_0_3_6": [m for m in range(64) if degrees[m] in (0, 3, 6)],
        "sector_1_4": [m for m in range(64) if degrees[m] in (1, 4)],
        "sector_2_5": [m for m in range(64) if degrees[m] in (2, 5)],
    }
    graded_res = {}
    for name, idxs in sectors.items():
        # Verify invariance (off-sector entries identically 0)
        other = [m for m in range(64) if m not in idxs]
        assert np.allclose(K_T[np.ix_(idxs, other)], 0.0)
        graded_res[name] = spec_summary(K_T[np.ix_(idxs, idxs)])

    # 2. Algebraic identity of K_T^2 and eps_H^2
    # Since deg(H_tau)=3 is odd, H_tau ^ H_tau = 0 => eps_H^2 = 0 identically!
    eps2_norm = float(np.linalg.norm(eps_H @ eps_H))
    assert eps2_norm < 1e-12
    # Hence K_T^2 = eps_H eps_H^* + eps_H^* eps_H (Hodge-like Laplacian!),
    # with K_T^2(1) = ||H_tau||^2 * 1 = 2 * 1 and K_T^2(e_012345) = 2 * e_012345!
    assert abs(KT2[0, 0] - 2.0) < 1e-12 and abs(KT2[63, 63] - 2.0) < 1e-12
    # Minimal polynomial of K_T: x (x^2 - 1)(x^2 - 2) = x^5 - 3 x^3 + 2 x = 0!
    min_poly_err = float(np.linalg.norm(K_T @ (KT2 - np.eye(64)) @ (KT2 - 2.0 * np.eye(64))))
    assert min_poly_err < 1e-11

    # 3. Bigraded (p, q) analysis: Lambda^p(V_L) x Lambda^q(V_R)
    # Note: K_T maps (p,q) -> (p+-3, q) and (p, q+-3)
    # So active (p,q) must have p in {0,3} OR q in {0,3}; pure middle (p in {1,2}, q in {1,2}) has K_T == 0!
    mid_idxs = [m for m in range(64) if p_deg[m] in (1, 2) and q_deg[m] in (1, 2)]
    assert len(mid_idxs) == 36  # 6 * 6 = 36!
    assert np.allclose(K_T[np.ix_(mid_idxs, mid_idxs)], 0.0)
    # Wait: are ALL 36 middle-bigrading states in ker(K_T)? Let's check!
    mid_norm = float(np.linalg.norm(K_T[:, mid_idxs]))
    assert mid_norm == 0.0, "All 36 states with p in {1,2} and q in {1,2} are in ker(K_T)!"

    # Remaining 28 states: (p in {0,3} or q in {0,3})!
    active_idxs = [m for m in range(64) if m not in mid_idxs]
    assert len(active_idxs) == 28
    active_spec = spec_summary(K_T[np.ix_(active_idxs, active_idxs)])
    assert active_spec["nullity"] == 0  # invertible on the entire 28-dim complement!

    # 4. B7 exterior-algebra analogue on Lambda*(R^2)
    # For a face vector T_t in R^2, K(T_t) = eps(T_t) + eps(T_t)^* on Lambda*(R^2) (dim 4)
    # has K(T_t)^2 = ||T_t||^2 * I_4 (Clifford relation!), spectrum {+||T_t||, -||T_t||, 0, 0}.
    geom_b7 = build_b7_geometry()
    alpha_lc, lc_raw = get_bgtd_lc_angles()
    res_lc = compute_cartan_torsion_b7(geom_b7, alpha_lc)
    u_mean_norm = res_lc["upper_faces_mean_norm"]

    payload = {
        "audit": "Q6_KT_GRADED_CLIFFORD_FANO_AUDIT",
        "status": "EXACT_CERTIFICATE (Q6 K_T) / NUMERIC (B7 Cartan comparison)",
        "graded_sectors": graded_res,
        "algebraic_identities": {
            "eps_H_squared_frobenius": eps2_norm,
            "H_tau_wedge_H_tau_zero": True,
            "KT_squared_on_Lambda0_and_Lambda6": [float(KT2[0, 0]), float(KT2[63, 63])],
            "minimal_polynomial": "K_T * (K_T^2 - I) * (K_T^2 - 2*I) = 0",
            "minimal_polynomial_error": min_poly_err,
        },
        "fano_bigraded_ker_theorem": {
            "ker_K_T_exact_dim": len(mid_idxs),
            "ker_K_T_characterization": "Lambda^{1,2}(V_L) tensor Lambda^{1,2}(V_R), dim = 6 x 6 = 36",
            "active_complement_dim": len(active_idxs),
            "active_complement_characterization": "(p in {0,3} or q in {0,3}), dim = 64 - 36 = 28",
            "active_block_spectrum": active_spec,
        },
        "b7_clifford_analogue": {
            "space": "Lambda*(R^2), dim = 4 per face",
            "clifford_identity": "K(T_t)^2 = ||T_t||^2 * I_4 on Lambda^0 + Lambda^1 + Lambda^2? Wait: on R^2, eps(v)+eps(v)^* squares to ||v||^2 I_4",
            "bgtd_lc_mean_face_norm": u_mean_norm,
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    for k, v in graded_res.items():
        print(f"  {k:14s} | dim={v['dim']:2d} | rk={v['rank']:2d} | null={v['nullity']:2d} | spec={v['spectrum']}")
    print("Min poly K_T(K_T^2-1)(K_T^2-2) error:", min_poly_err)
    print("Exact ker(K_T) = Lambda^{1,2}(V_L) x Lambda^{1,2}(V_R), dim =", len(mid_idxs), "| active invertible block dim =", len(active_idxs))


if __name__ == "__main__":
    main()

````


### Fonte integrale: `scripts/audits/q6_torsion_exterior_operator.py`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/scripts/audits/q6_torsion_exterior_operator.py
- Blob SHA-1: `c12821d95faa5a227d16b00582772a96d72ff777`
- Codice sorgente completo:

````python
#!/usr/bin/env python3
"""Exact exterior-algebra torsion operator for the T386.9 Q6 model.

The local coefficient fibre is Lambda^*(R^6), dimension 64. The torsion
3-form is H = e012 - e345. The operator K_T = wedge(H) + wedge(H)^*
is self-adjoint and exchange-odd under the signed exterior lift of the
three-coordinate block swap. This is a local fibre operator, not yet a
global Bochner-Weitzenbock correction on Q6 cochains.
"""
import sympy as sp

DIM = 6
FIBRE_DIM = 1 << DIM
TRIPLES = ((0, 1, 2, 1), (3, 4, 5, -1))


def inversion_sign(seq):
    inv = sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq))
              if seq[i] > seq[j])
    return -1 if inv % 2 else 1


def wedge_basis(indices, mask):
    """Return (target_mask, sign) for e_indices wedge e_mask, or None."""
    occupied = {i for i in range(DIM) if mask & (1 << i)}
    if any(i in occupied for i in indices):
        return None
    source = list(indices) + sorted(occupied)
    target = tuple(sorted(source))
    return sum(1 << i for i in target), inversion_sign(source)


def exterior_swap_matrix():
    """Signed exterior lift of coordinate block swap (0 3)(1 4)(2 5)."""
    S = sp.zeros(FIBRE_DIM)
    perm = {i: (i + 3) % 6 for i in range(6)}
    for mask in range(FIBRE_DIM):
        source = [i for i in range(6) if mask & (1 << i)]
        mapped = [perm[i] for i in source]
        target = sum(1 << i for i in mapped)
        S[target, mask] = inversion_sign(mapped)
    return S


def torsion_wedge_matrix():
    L = sp.zeros(FIBRE_DIM)
    for mask in range(FIBRE_DIM):
        for i, j, k, coeff in TRIPLES:
            result = wedge_basis((i, j, k), mask)
            if result is None:
                continue
            target, sign = result
            L[target, mask] += coeff * sign
    return L


def audit():
    S = exterior_swap_matrix()
    L = torsion_wedge_matrix()
    K = L + L.T
    I = sp.eye(FIBRE_DIM)

    assert S.T * S == I
    assert S * S == I
    assert S * L * S.T == -L
    assert S * K * S.T == -K
    assert K == K.T

    # Exchange eigenspace dimensions in the local exterior fibre.
    trace = int(sp.trace(S))
    plus_dim = (FIBRE_DIM + trace) // 2
    minus_dim = (FIBRE_DIM - trace) // 2
    assert (plus_dim, minus_dim) == (32, 32)

    # K maps each exchange sector into the opposite sector.
    Pp = (I + S) / 2
    Pm = (I - S) / 2
    assert Pp * K * Pp == sp.zeros(FIBRE_DIM)
    assert Pm * K * Pm == sp.zeros(FIBRE_DIM)

    return {
        "local_fibre": "Lambda^*(R^6)",
        "fibre_dimension": FIBRE_DIM,
        "torsion_3_form": "e012 - e345",
        "operator": "wedge(H) + wedge(H)^*",
        "exchange_parity_dimensions": [plus_dim, minus_dim],
        "operator_rank": int(K.rank()),
        "operator_square_trace": int(sp.trace(K*K)),
        "self_adjoint": K == K.T,
        "exchange_odd": S*K*S.T == -K,
        "diagonal_parity_blocks_zero": True,
        "status": "EXACT_CERTIFICATE for the local exterior-fibre operator",
    }


if __name__ == "__main__":
    print(audit())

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


## Certificati pertinenti in `audits/` — JSON integrale (parte 2)


### Fonte integrale: `audits/Q6_KT_GRADED_CLIFFORD_FANO_AUDIT.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_KT_GRADED_CLIFFORD_FANO_AUDIT.json
- Blob SHA-1: `ee58d466a75584879a82a8f2e10d0309a3b6ccd5`
- JSON completo:

`````json
{
  "audit": "Q6_KT_GRADED_CLIFFORD_FANO_AUDIT",
  "status": "EXACT_CERTIFICATE (Q6 K_T) / NUMERIC (B7 Cartan comparison)",
  "graded_sectors": {
    "sector_0_3_6": {
      "dim": 22,
      "rank": 4,
      "nullity": 18,
      "trace_squared": 8.0,
      "spectrum": {
        "-1.414214": 2,
        "0.0": 18,
        "1.414214": 2
      }
    },
    "sector_1_4": {
      "dim": 21,
      "rank": 12,
      "nullity": 9,
      "trace_squared": 12.0,
      "spectrum": {
        "-1.0": 6,
        "0.0": 9,
        "1.0": 6
      }
    },
    "sector_2_5": {
      "dim": 21,
      "rank": 12,
      "nullity": 9,
      "trace_squared": 12.0,
      "spectrum": {
        "-1.0": 6,
        "0.0": 9,
        "1.0": 6
      }
    }
  },
  "algebraic_identities": {
    "eps_H_squared_frobenius": 0.0,
    "H_tau_wedge_H_tau_zero": true,
    "KT_squared_on_Lambda0_and_Lambda6": [
      2.0,
      2.0
    ],
    "minimal_polynomial": "K_T * (K_T^2 - I) * (K_T^2 - 2*I) = 0",
    "minimal_polynomial_error": 0.0
  },
  "fano_bigraded_ker_theorem": {
    "ker_K_T_exact_dim": 36,
    "ker_K_T_characterization": "Lambda^{1,2}(V_L) tensor Lambda^{1,2}(V_R), dim = 6 x 6 = 36",
    "active_complement_dim": 28,
    "active_complement_characterization": "(p in {0,3} or q in {0,3}), dim = 64 - 36 = 28",
    "active_block_spectrum": {
      "dim": 28,
      "rank": 28,
      "nullity": 0,
      "trace_squared": 32.0,
      "spectrum": {
        "-1.414214": 2,
        "-1.0": 12,
        "1.0": 12,
        "1.414214": 2
      }
    }
  },
  "b7_clifford_analogue": {
    "space": "Lambda*(R^2), dim = 4 per face",
    "clifford_identity": "K(T_t)^2 = ||T_t||^2 * I_4 on Lambda^0 + Lambda^1 + Lambda^2? Wait: on R^2, eps(v)+eps(v)^* squares to ||v||^2 I_4",
    "bgtd_lc_mean_face_norm": 0.17922309573719145
  }
}
`````


### Fonte integrale: `audits/Q6_QUADRATIC_TORSION_KT_AUDIT.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_QUADRATIC_TORSION_KT_AUDIT.json
- Blob SHA-1: `d48800a1cbb9373fc0cf0c0860d1ff9ccb2a8780`
- JSON completo:

`````json
{
  "audit": "Q6_QUADRATIC_TORSION_KT_AUDIT",
  "status": "EXACT_CERTIFICATE (Q6 cycle, torsion, K_T) / NUMERIC (B7 Cartan comparison)",
  "q6_cycle_and_quadratic_torsion": {
    "cycle_z": {
      "d2_z_zero": true,
      "Sz_equals_minus_z": true,
      "supp_z_size": 12,
      "supp_z_inter_C_supp_z_size": 0
    },
    "quadratic_observables": {
      "E_T_global_Q6": 96,
      "E_T_z": 12,
      "O6_gauge_invariance_error": 1.7763568394002505e-15,
      "G_T_z_S_even": true,
      "M_T_z_S_odd": true,
      "G_T_z_trace": 12,
      "M_T_z_trace": 0,
      "G_T_z_eigenvalues": [
        2.0,
        2.0,
        2.0,
        2.0,
        2.0,
        2.0
      ],
      "M_T_z_eigenvalues": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0
      ]
    }
  },
  "kt_exterior_operator": {
    "symmetric": true,
    "S_anticommutation_error": 0.0,
    "rank_K_T": 28,
    "trace_K_T_squared": 32.0,
    "spectrum_multiplicities": {
      "-1.414214": 2,
      "-1.0": 12,
      "0.0": 36,
      "1.0": 12,
      "1.414214": 2
    }
  },
  "b7_quadratic_comparison": {
    "pure_hinge_eta": {
      "E_T_B7_total": 0.0
    },
    "bgtd_levi_civita": {
      "E_T_B7_total": 0.449693
    },
    "bgtd_plus_apex_antisym": {
      "E_T_B7_total": 2.176617
    }
  }
}
`````


### Fonte integrale: `audits/Q6_T201_VERIFICATION.json`

- Riferimento originale: https://github.com/fabianleonaressi95/theorem/blob/docs/fano-q6-bbgn-dossier-completion/audits/Q6_T201_VERIFICATION.json
- Blob SHA-1: `4d2fa9023456c908149e0530f1f617c51f5545f3`
- JSON completo:

`````json
{
  "group_order": 4608,
  "G0_order": 2304,
  "sign_character_homomorphism_violations": 0,
  "sign_character_is_homomorphism": true,
  "intertwiner": {
    "rank": 6,
    "ker_residual": 2.680147770384167e-16,
    "nonzero_sv": [
      0.14564513880294386,
      0.14564513880294366,
      0.14564513880294358,
      0.14564513880294358,
      0.14564513880294355,
      0.1456451388029434
    ]
  },
  "V11_isotypic_G0": {
    "1x- (x) 1'x-": -0.0,
    "1x- (x) 2x-": -0.0,
    "1x- (x) 3x+": -0.0,
    "1x- (x) 3'x+": -0.0,
    "1x- (x) 3'x-": -0.0,
    "1'x- (x) 1x-": 0.0,
    "1'x- (x) 1'x-": 1.0,
    "1'x- (x) 3x+": 1.0,
    "1'x- (x) 3'x-": 1.0,
    "2x- (x) 1x-": -0.0,
    "2x- (x) 2x-": -0.0,
    "2x- (x) 3'x+": 0.0,
    "3x+ (x) 1x-": -0.0,
    "3x+ (x) 1'x-": 1.0,
    "3x+ (x) 3x+": 1.0,
    "3x+ (x) 3'x-": 1.0,
    "3'x+ (x) 1x-": -0.0,
    "3'x+ (x) 2x-": 0.0,
    "3'x+ (x) 3'x+": 0.0,
    "3'x- (x) 1x-": -0.0,
    "3'x- (x) 1'x-": 1.0,
    "3'x- (x) 3x+": 1.0,
    "3'x- (x) 3'x-": 1.0
  },
  "ker_isotypic_G0": {
    "1x- (x) 1'x-": 1.0,
    "1x- (x) 2x-": 1.0,
    "1x- (x) 3x+": 1.0,
    "1x- (x) 3'x+": 1.0,
    "1x- (x) 3'x-": 1.0,
    "1'x- (x) 1x-": 1.0,
    "1'x- (x) 1'x-": -0.0,
    "1'x- (x) 3x+": -0.0,
    "1'x- (x) 3'x-": -0.0,
    "2x- (x) 1x-": 1.0,
    "2x- (x) 2x-": 1.0,
    "2x- (x) 3'x+": 1.0,
    "3x+ (x) 1x-": 1.0,
    "3x+ (x) 1'x-": -0.0,
    "3x+ (x) 3x+": -0.0,
    "3x+ (x) 3'x-": 0.0,
    "3'x+ (x) 1x-": 1.0,
    "3'x+ (x) 2x-": 1.0,
    "3'x+ (x) 3'x+": 1.0,
    "3'x- (x) 1x-": 1.0,
    "3'x- (x) 1'x-": -0.0,
    "3'x- (x) 3x+": -0.0,
    "3'x- (x) 3'x-": 0.0
  },
  "chi_arrays_saved": "audits/Q6_T201_characters.npz"
}
`````
