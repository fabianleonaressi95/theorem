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
