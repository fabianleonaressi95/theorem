# Crosswalk D3–D4: Minkowski, golden cut-and-project e Q6

**Data:** 2026-12-15  
**Funzione:** indice di raccordo e controllo delle dipendenze; non ripete né sostituisce le schede già integrate.  
**Stato:** risultati finiti esistenti identificati; ponte dinamico/continuum ancora aperto.

## 1. Correzione terminologica essenziale

Nel repository la parola **Minkowski** è usata in almeno due sensi distinti:

1. **Immersione di Minkowski di un campo numerico:** mappa reale ottenuta dalle immersioni archimedee di un campo, ad esempio (\mathbb Q(\zeta_{30})\hookrightarrow\mathbb R^8\). È il senso usato nel certificato ciclotomico C5/C6 della PR #1373.
2. **Spazio-tempo di Minkowski:** spazio affine quadridimensionale con metrica lorentziana, ad esempio (\eta=\operatorname{diag}(1,-1,-1,-1)\). È il senso relativistico sviluppato nelle schede T163 e T169.

I due usi non sono intercambiabili. Una immersione di Minkowski di un campo numerico non introduce di per sé tempo fisico, causalità o segnatura lorentziana.

Anche **cut-and-project** ha due livelli da non confondere:
- la decomposizione ortogonale finita (\mathbb R^6=E_\parallel\oplus E_\perp) applicata ai 64 vertici Q6;
- un model set infinito ottenuto da un reticolo, una finestra interna e le condizioni standard di irriducibilità/iniettività e regolarità.

Il primo è già costruito per Q6; il secondo richiede le proprie ipotesi e non è dimostrato dalla sola enumerazione dei 64 stati.

## 2. Mappa dei risultati già presenti nel repository

| Riferimento | Risultato già formalizzato | Limite esplicito |
|---|---|---|
| T129 | Frame aureo esatto (6D\to3D_\parallel\oplus3D_\perp), mappa di forma calibrata | Calibrazione fisica e limite di raffinamento OPEN |
| T161 | Finestra interna come proiezione del cubo centrato; zonotopo/triacontaedro rombico con 32 vertici, 60 spigoli, 30 facce | Isomorfismo IVM/FCC non provato; ponte lorentziano condizionale |
| T163 | Selezione di una direzione interna (\hat c=(1,1,2)/\sqrt6), frame (4\times6), metrica (\eta=\mathrm{diag}(1,-1,-1,-1)), 60 4-celle e 1440 4-simplessi | Il complesso è ramificato, non una 4-varietà |
| T169 | Link globali (SL(2,\mathbb C)), trasporto (SO^+(1,3)), torsione/curvatura sulle 240 facce e identità di Bianchi sui 160 cubi | Nessuna azione variazionale o limite continuo; persiste l'ostruzione di varietà |
| T113-G | Teorema di isotropia per tensori simmetrici invarianti sotto gruppi con azione appropriata | L'isotropia del modello completo dipende dalla simmetria effettiva di reticolo, finestra e interazioni |
| PR #1373 | Certificati Q6 (6D\to3D+3D) e azioni ciclotomiche C5/C6 su modulo di rango 8 | Il modulo ciclotomico di rango 8 non è il modulo booleano Q6 di rango 6; nessuna mappa ai 49 modi |

Riferimenti sorgente:
- [T129 — Q6 cut-and-project shape map](../../theorems/T129-q6-cut-project-purcell-shape-map.md)
- [T161 — Q6 golden zonotope e lift lorentziano](../../theorems/T161-q6-ivm-rhombic-triacontahedron-lorentzian-spin-lift.md)
- [T163 — Q6 Lorentzian 4-complex](../../theorems/T163-q6-golden-cut-project-lorentzian-4complex.md)
- [T169 — Lorentzian (SL(2,\mathbb C)) Cartan links](../../theorems/T169-q6-lorentzian-sl2c-cartan-links.md)
- [T113-G — cut-and-project symmetry/isotropy](../../theorems/T113G-cut-project-symmetry-rank-two-isotropy.md)
- [PR #1373 — Minkowski cut-and-project icosaedrale Q6: 6D → 3D + 3D](https://github.com/fabianleonaressi95/theorem/pull/1373)
- [Sintesi RGS 4D–6D–3D, Cartan e teleparallelismo](../../research/RGS_4D6D3D_RC_TELEPARALLEL_CUT_PROJECT_SYNTHESIS_2026-11-27.md)

## 3. Cosa ha già una certificazione e cosa no

### 3.1 Frame aureo 6D

Con (\varphi=(1+\sqrt5)/2) e (\varphi'=(1-\sqrt5)/2), il frame di T129/T161 costruisce due 3-piani ortogonali. Per la convenzione documentata:
- 64 vertici Q6;
- 192 spigoli;
- lunghezza proiettata (\sqrt2) per ogni spigolo in entrambi i settori;
- ricostruzione (6D\) da (3D_\parallel+3D_\perp);
- finestra (W=P_\perp([-1/2,1/2]^6)), con involucro zonotopico a 32 vertici.

Le identità di ortogonalità e ricostruzione discendono dalle matrici normalizzate. I controlli implementativi usano aritmetica floating-point con tolleranze; la classificazione del documento sorgente distingue le identità algebriche dai residui numerici.

### 3.2 Il passaggio 6D→4D non sceglie il tempo dalla fisica

T163 sceglie una direzione interna tramite una regola riproducibile di non degenerazione: (c=(1,1,2)). La mette come prima coordinata e assegna esplicitamente la segnatura lorentziana. È una costruzione finita ben definita, ma la scelta è una **gauge/ansatz geometrica**, non una derivazione di un tempo fisico privilegiato da equazioni di campo o da un osservabile torsionale.

T169 costruisce poi una connessione discreta (SL(2,\mathbb C)) sulle 192 connessioni orientate. Il suo risultato è più forte di un semplice disegno lorentziano, ma rimane sul carrier ramificato di T163.

### 3.3 Ostacolo topologico globale

Nel 4-scheletro cubico di Q6:
- 60 celle coordinate 4D;
- 160 facce coordinate 3D;
- ogni 3-faccia è incidente a 3 celle 4D.

Per una 4-varietà PL senza bordo, una faccia di codimensione uno deve avere il link locale compatibile con una varietà (nel caso interno, incidenza bilaterale). Il conteggio a tre incidenze segnala la ramificazione. La triangolazione conforme di Freudenthal non rimuove questa ostruzione.

Quindi non si deve descrivere il carrier T163/T169 come uno spazio-tempo liscio o come una 4-varietà già ottenuta. Serve una risoluzione/gluing/quotient dimostrato e compatibile con le connessioni.

## 4. Il ramo ciclotomico C5/C6 è distinto

PR #1373 contiene anche un certificato integrale sul modulo (\mathbb Z[\zeta_{30}]), di rango (\varphi(30)=8):
- (G_5=C^6), ordine 5;
- (G_6=C^5), ordine 6;
- le due azioni commutano e il prodotto ha ordine 30;
- la loro immersione reale è in (\mathbb R^8=\mathbb R^2\oplus\mathbb R^6).

Questo risultato è **EXACT_CERTIFICATE** per le identità matriciali intere sul modulo ciclotomico; i residui dell'immersione reale sono **NUMERIC**. Non costituisce una rappresentazione già costruita sul modulo booleano Q6 di rango 6, né sul settore misto di dimensione 49. Inoltre la decomposizione (2+6) ciclotomica è distinta dalla decomposizione aurea (3+3).

## 5. Relazione con D0–D6

Il raccordo coerente con l'architettura è:

- **D3:** geometria spaziale euclidea (E_\parallel\cong\mathbb R^3), quando è assegnato il prodotto interno;
- **D4:** costruzione lorentziana finita T163/T169, con la riserva che il carrier non è ancora una 4-varietà;
- **D5:** campi propaganti definiti su una geometria spazio-temporale adeguata; l'ottica geometrica può associare raggi a geodetiche nulle sotto le sue ipotesi, ma non è una conseguenza della sola proiezione Q6;
- **D6:** operatore osservativo/di misura che campiona e codifica; non coincide con la proiezione interna del cut-and-project.

Il cut-and-project aureo fornisce qui una geometria fisica/interna e una finestra. Non dimostra da solo propagazione luminosa, misura o decoder Q6.

## 6. Prossimi problemi non duplicativi

L'attività nuova dovrebbe concentrarsi sui raccordi ancora aperti, non riscrivere il frame aureo:

1. **Risoluzione della ramificazione T163:** costruire un complesso risolto o un thickening PL e dimostrare la compatibilità dei link, delle facce e della connessione T169.
2. **Origine del tempo:** sostituire la selezione geometrica (c=(1,1,2)) con una regola derivata da un osservabile indipendente, ad esempio il trace torsionale già previsto nella sintesi RGS, e testare stabilità rispetto a gauge, base e permutazioni.
3. **Cut-and-project dinamico:** definire (W_t), il reticolo o un campo evolutivo, e provare covarianza rispetto alla foliazione scelta; non chiamare dinamica una famiglia statica di finestre.
4. **Ponte 49:** costruire una mappa equivarante dal settore (U_L^0\otimes U_R^0) verso funzioni o dati sulla finestra interna, con kernel, immagine e rango esatti. Non identificare 49 con le tre coordinate interne.
5. **D5/D6:** specificare campo, propagatore, sensore e operatore di campionamento; poi confrontare la ricostruzione con baseline e test indipendenti.

## 7. Registro epistemico

| Risultato | Stato corretto |
|---|---|
| Golden frame (6D\to3D+3D), ortogonalità e ricostruzione | **EXACT** (identità algebriche) |
| 64 vertici, 192 spigoli, proiezioni di lunghezza (\sqrt2) | **EXACT** per il carrier finito e la convenzione fissata |
| Finestra cubica proiettata / zonotopo 32-60-30 | **EXACT** come costruzione geometrica finita |
| Model set infinito e proprietà di patch/diffrazione | **CONDITIONAL** sulle ipotesi del cut-and-project |
| Frame Lorentziano T163 | **EXACT finite construction**, ma scelta temporale **MODEL/GAUGE** |
| Connessione (SL(2,\mathbb C)), torsione/curvatura T169 | **NUMERICALLY AUDITED finite construction** |
| Carrier come 4-varietà lorentziana | **OPEN / attualmente ostacolato** |
| Tempo fisico derivato da torsione | **OPEN** |
| Limite continuo/azioni di campo/Sakharov | **OPEN** |
| Mappa del settore 49 alla finestra | **OPEN** |
| C5×C6 sul modulo ciclotomico rango 8 | **EXACT_CERTIFICATE** |
| Trasferimento di C5×C6 al Q6 booleano e ai 49 modi | **OPEN** |

## 8. Sintesi

Il lavoro precedente ha già realizzato molto più di una proposta generica: esiste una catena concreta **T129 → T161 → T163 → T169**, dal frame aureo 6D alla connessione lorentziana discreta. PR #1373 ha inoltre separato e certificato il ramo ciclotomico C5/C6.

La questione scientifica ora non è ripetere Minkowski o cut-and-project in generale. È risolvere la ramificazione del 4-complex, derivare fisicamente la direzione temporale, e costruire i ponti mancanti verso i 49 modi e verso D5/D6. Nessuno di questi passaggi va dichiarato dimostrato prima dei relativi certificati.


## 9. Topologia: T166–T170 e il percorso di varietà già costruito

La ramificazione non è più soltanto un conteggio di incidenze. È stata dimostrata con due ostruzioni indipendenti.

### 9.1 Ostruzione locale — T166

Per il 4-scheletro cubico grezzo (K=I^6_{(4)}), il link di ogni vertice è
\[
\operatorname{Lk}_K(v)=(\Delta^5)^{(3)},\qquad
(f_0,f_1,f_2,f_3)=(6,15,20,15),
\]
con
\[
H_3(\operatorname{Lk}_K(v);\mathbb Z)\cong\mathbb Z^5.
\]
Non è né (S^3) né una 3-ball; quindi il carrier grezzo non è una 4-varietà PL. Il risultato è riprodotto con eliminazione esatta su Q in scripts/audit_q6_vertex_link_t166.py.

### 9.2 Ostruzione globale — T170

Per lo stesso (K), i ranghi delle mappe di bordo sono
\[
(\operatorname{rk}\partial_1,\ldots,\operatorname{rk}\partial_5)
=(63,129,111,49,11).
\]
Poiché (C_5(K)=0), segue
\[
H_4(K;\mathbb Z)\cong\mathbb Z^{11},
\qquad
(H_0,\ldots,H_4)=(\mathbb Z,0,0,0,\mathbb Z^{11}).
\]
Una varietà compatta connessa di dimensione 4 ha rango di (H_4) al più uno. Pertanto nessuna 4-varietà compatta connessa può avere il tipo di omotopia del 4-scheletro grezzo. Non basta riparare i link preservando il tipo di omotopia.

### 9.3 Alternativa già costruita — T167 e T168

T167 costruisce un 4D handlebody liscio compatto con bordo, con handle counts
\[
(h_0,h_1,h_2)=(1,129,240),
\]
il cui spine ha il tipo di omotopia del quadrato 2-scheletro (Q_6^{(2)}):
\[
H_1=0,\qquad H_2\cong\mathbb Z^{111},\qquad \chi=112.
\]
T168 rende deterministici l'albero BFS, i 129 generatori e le 240 parole di attacco. Le parole determinano le classi di omotopia delle curve, ma non le loro immersioni né le 240 framings intere. La costruzione di un framing canonico resta aperta.

È quindi un vero carrier di varietà per i dati 64/192/240, ma non conserva ancora le 160 facce cubiche 3D e le 60 celle 4D del carrier originale.

Un secondo oggetto, distinto, è il 3D handlebody di genere 129 e il suo doppio PL descritto in docs/Q6_PL_HANDLEBODY_DOUBLE_THEOREM.md. Esso contiene un core che è la 3-suddivisione del grafo Q6, ma non è una risoluzione 4D del complesso T163. Non confondere:
- il 4D handlebody T167 con spine Q6^(2);
- il 3D handlebody e il suo doppio PL;
- il 4D cubical skeleton I^6_(4), che resta non-manifold.

Riferimenti: [T166](../../theorems/T166-q6-vertex-link-pl-obstruction.md), [T167](../../theorems/T167-q6-square-complex-4d-handlebody-thickening.md), [T168](../../theorems/T168-q6-deterministic-square-attaching-words.md), [T170](../../theorems/T170-q6-4skeleton-homological-manifold-obstruction.md).

## 10. Gli altri ponti già esistenti: Q6, 49 modi, due fogli e campionamento

### 10.1 I 49 modi non sono H3 né ker d3

T201 confronta il settore misto V11 di dimensione 49 con ker d3, anch'esso di dimensione 49. Dimostra che non sono lo stesso modulo: condividono soltanto un costituente irriducibile di dimensione 6, con twist di segno della permutazione. L'intertwiner esplicito ha rango esattamente 6. Quindi non è lecito usare la coincidenza dimensionale per identificare la finestra interna 3D, il settore misto e i cicli 3-dimensionali.

### 10.2 Due fogli e grading

T173/T174 forniscono risultati finiti sullo spettro, l'intertwining antipodale e la covarianza gauge del due-scheletrone Q6. Il grading (-1)^k è un fatto sul modello discreto; non è automaticamente chiralità fisica. T176 formula il gruppoide PSU–Anti-Twin e le equazioni Euler–Cartan come programma OPEN: interfaccia, azione, matching e condizioni al throat devono ancora essere specificati.

### 10.3 Cut-and-project decorato e finestra

T209 mostra che alcune decomposizioni razionali 3+3 rispettano simmetrie diverse e che le finestre naturali testate non selezionano esattamente i 20 stati equatoriali. Il documento Q6_DECORATED_QUASIPERIODIC_CUT_PROJECT_2026-12-08.md definisce un altro modello a pendenza irrazionale tan(theta)=sqrt(2), con decorazioni Q6 e una nuvola finita; la diffrazione del model set infinito resta condizionale e la convergenza numerica va verificata. Queste costruzioni non sono la proiezione aurea icosaedrale di T129/T161.

### 10.4 D5 e D6

D5 va collegato ai campi e ai trasporti sul carrier spazio-temporale, mentre D6 è l'operatore di misura/campionamento. Il benchmark lorentziano PSU del dicembre 2026 costruisce già normali nulle da piani tangenti in un tetrade comune e verifica il caso Minkowski piatto con trasporto identità e difetto di chiusura nullo. Non è ancora un benchmark Kerr o una soluzione PSU curva.

Riferimenti: [T201](../../theorems/T201-q6-kernel-mixed-identification.md), [T173](../../theorems/T173-q6-vertex-sector-spectral-theorem.md), [T176](../../theorems/T176-q6-two-sheet-configuration-geometry.md), [T209](../../theorems/T209-q6-cut-project-psu.md), [benchmark normali lorentziane](../../research/PSU_LORENTZIAN_Q6_NORMAL_FRAMES_2026-12-08.md).

## 11. Prossimo lavoro: un solo ramo principale, con gate espliciti

La priorità topologica più coerente è **estendere T167**, non riparare il 4-scheletro grezzo e non riscrivere il cut-and-project.

### Gate H1 — framing geometrico dei 240 2-handle

Input: le 240 parole esatte di T168 e un embedding esplicito del grafo Q6 nella frontiera del 1-handlebody. Output richiesto:
- 240 curve disgiunte effettivamente costruite in una triangolazione dichiarata di ∂H1;
- framing interi indotti da una normale/sezione geometrica specificata;
- certificato che ogni curva rappresenta la parola assegnata;
- matrice di linking e omologia della frontiera dopo gli attacchi.

Non è accettabile assegnare framing zero senza derivarlo dall'embedding.

### Gate H2 — 3-handle e 4-handle

Costruire le sfere di attacco per i 160 strati 3D e specificare quali combinazioni di essi diventano dipendenti dopo le 240 relazioni 2D. Poi determinare quali 4-handle sono ammissibili. Il risultato deve preservare le incidenze dichiarate o spiegare esattamente quali vengono sostituite.

### Gate H3 — trasporto di Cartan e spin

Solo sul nuovo carrier di varietà:
- trasportare i dati T164/T165/T169;
- definire coframe e connessione su celle e interfacce;
- verificare cocicli, inverse-link, orientabilità e struttura spin;
- distinguere torsione e curvatura, senza identificare la chiusura di faccia con una forma di Cartan continua senza un teorema di raffinamento.

### Gate H4 — D5/D6 e limite continuo

Specificare campo, propagatore, sensore e operatore di campionamento. Confrontare la ricostruzione con griglia regolare e baseline cut-and-project. Per un limite continuo occorrono una famiglia di raffinamenti, mappe di confronto e convergenza degli operatori/energie; una singola nuvola finita non basta.

**Decisione epistemica:** T166 e T170 sono no-go esatti per il carrier grezzo e per ogni risoluzione che ne conservi il tipo di omotopia; T167 è una costruzione di varietà esistente per il solo square spine; H1–H4 sono problemi OPEN. Nessuna dinamica PSU–Anti-Twin o gravità indotta viene dichiarata chiusa.


## 12. H1 — perché le parole non determinano i framing

Il nuovo documento [H1_GEOMETRIC_ATTACHING_CURVES_AND_FRAMING.md](H1_GEOMETRIC_ATTACHING_CURVES_AND_FRAMING.md) formalizza un punto essenziale di T168: le 240 parole determinano classi di omotopia libera, non embedding né framing. Per una curva orientata in una 3-varietà orientata, le classi di framing formano un torsore di \(\mathbb Z\); per 240 componenti, dopo aver fissato il link, il torsore è \(\mathbb Z^{240}\). Non esiste quindi un vettore canonico di 240 interi ricavabile dalle sole parole.

Il documento specifica i dati necessari per un framing riproducibile: atlante dei manici, triangolazione della frontiera, 240 edge-path con read-back delle parole, trivializzazione normale di riferimento, push-off, matrice di linking e audit integrale. Un framing potrà essere detto canonico **rispetto all'atlante pubblicato**, non intrinseco alle sole combinazioni Q6.

**H1 resta OPEN:** questa formalizzazione non spaccia l'esistenza per una costruzione delle curve.


## 13. H1 refinement — linking is not automatic

The H1 audit also records that (Y=\\partial H^{(1)}\\cong\\#^{129}(S^1\\times S^2)) has (H_1(Y;\\mathbb Z)\\cong\\mathbb Z^{129}). Consequently, the usual integer linking number is not automatically defined for every pair of attaching components: a component representing a nonzero homology class is not the boundary of an integral 2-chain in (Y). Any claimed 240-by-240 linking matrix must state the surgery stage, coefficient system, covering, or bounding-chain choices that make its entries well-defined.

The exact status remains: T168 supplies words; general position supplies existence of disjoint representatives; the explicit triangulated link, reference parallelization, 240 winding integers, and post-surgery homology are still **OPEN**.
