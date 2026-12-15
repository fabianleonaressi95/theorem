# D0–D6 — Registro epistemico e crosswalk delle evidenze

**Avvertenza:** questo documento registra il perimetro delle affermazioni e gli audit da consultare. Le PR aperte non sono assunte come già integrate nel branch `main`; i numeri riportati nelle loro descrizioni sono risultati dichiarati nei rispettivi branch e vanno verificati sul commit/artefatto prima di essere citati come baseline consolidata.

## 1. Regole di status

- **PROVED:** prova matematica con ipotesi e convenzioni.
- **EXACT_CERTIFICATE:** verifica finita esatta, riproducibile.
- **NUMERIC:** output numerico con parametri, tolleranze e protocollo.
- **CONDITIONAL:** risultato valido solo sotto ipotesi esplicite.
- **MODELLO DA VERIFICARE:** modello proposto o implementato senza validazione adeguata.
- **OPEN:** domanda non risolta.
- **BLOCKED:** dati o prerequisiti mancanti.

Gli status si assegnano alle singole affermazioni, non ai capitoli interi.

## 2. Baseline concettuale

| Affermazione | Stato | Limite |
|---|---|---|
| (T=\mathbb F_2^3), (Q6=T_L\times T_R), cardinalità 64 | EXACT_CERTIFICATE | definizione combinatoria |
| (64=1+7+7+49) rispetto a (0,0) | EXACT_CERTIFICATE | non è automaticamente una decomposizione irriducibile |
| i 49 stati misti appartengono alla partizione | EXACT_CERTIFICATE | non interpretarli come 49 modi indipendenti senza ulteriore struttura |
| (64=1+6+15+20+15+6+1) | EXACT_CERTIFICATE | decomposizione distinta, da non confondere con ANOVA |
| D5 descrive la fisica della luce | established physics / scope note | ogni modello applicativo deve dichiarare regime e condizioni |
| D6 trasforma segnali ottici in immagini/osservazioni | CONDITIONAL | dipende dal modello ottico, anatomico e percettivo |
| (Phi) codifica osservazioni in Q6 | NUMERIC per configurazioni testate | non è legge universale né dinamica predittiva |
| Q6 predice la dinamica fisica | OPEN | codifica e matrice di transizione descrittiva non bastano |

## 3. Evidenze recenti da mantenere separate

Le seguenti PR sono aperte nella fotografia del repository consultata il 2026-12-15. Le loro descrizioni costituiscono una mappa delle evidenze in lavorazione, non un'affermazione che siano già state fuse nel branch principale.

### #1384 — correzione mappa zona→T

Descrizione: correzione della codifica delle quattro bande orizzontali e del segno verticale; viene riportata esplorazione di 32/64 stati e una misura informativa su un ensemble sintetico.  
**Uso nell'architettura:** candidata evidenza per D6→D4.  
**Limite:** la validità è circoscritta a mappa, ensemble e modello dichiarati; non equivale a fisiologia Panum.

### #1385 — informazione mutua binoculare

Descrizione: canale (S\to Z=(z_L,z_R)\in T\times T), con risultati informativi e bootstrap.  
**Uso:** D4–D6, informazione del canale.  
**Limite:** MI/capacità del canale non equivale a prestazione dell'osservatore umano; leggere il report e la sua versione aggiornata prima di riportare numeri.

### #1386 — audit del testo

Descrizione: controllo claim-by-claim e correzione degli status.  
**Uso:** fonte per mantenere allineate note e risultati.  
**Limite:** la nota di audit va consultata nel branch PR; non copiare lo status senza verificare il claim esatto.

### #1387 — dinamica continua del pallone B0–B4

Descrizione: modello ODE progressivo con gravità, drag, Magnus, spin e urto.  
**Uso:** dinamica fisica dell'oggetto, collegabile a D3/D5/D6 e al tempo.  
**Limite:** una ODE continua validata non dimostra che Q6 sia un modello predittivo della traiettoria.

### #1388 — NO-GO circoscritto sulla legge di gruppo

Descrizione: nessuna azione regolare compatibile con la partizione ANOVA e con il fissaggio del singleton di riferimento.  
**Uso:** D4, vincolo sulla codifica gruppale.  
**Limite:** non è un'impossibilità generale per tutte le codifiche non regolari o mappe equivarianti.

### #1389 — ideal observer parziale

Descrizione: stima informativa sulla disparità nel canale Q6.  
**Uso:** D6→D4 e informazione percettiva.  
**Limite:** observer parziale; non dimostra un limite umano universale né sostituisce un dataset psicofisico.

### #1390 — ponte dinamica→Q6

Descrizione: mappa osservativa da traiettoria a sequenza di stati Q6; la predizione è dichiarata OPEN.  
**Uso:** distingue codifica di traiettoria e previsione temporale.  
**Limite:** copertura e risoluzione limitate; transizioni descrittive non sono una legge di evoluzione.

### #1391 — pinhole vs globo oculare sferico

Descrizione: confronto geometrico circoscritto fra modello pinhole e un'approssimazione di globo sferico, a soglie e traiettorie fissate.  
**Uso:** D3→D6.  
**Limite:** non è un modello oculare completo; l'accordo fra due modelli semplificati non valida la fisiologia.

### #1392 — raffinamento multiscala e predizione

Descrizione: test di soglie derivate da rapporti aurei/superaurei; la descrizione PR riferisce che il raffinamento non migliora la previsione rispetto alla persistenza e può peggiorarla per sparsità.  
**Uso:** D1–D4 e D4 dinamico; risultato negativo da conservare.  
**Limite:** circoscritto a livelli, soglie, traiettorie e protocollo testati; non è un NO-GO generale per ogni raffinamento.

### #1393 — stato aumentato

Descrizione: test di aggiunta di direzione di velocità, bande di velocità/spin e storia; la descrizione PR riferisce che l'aumento di stato testato non supera la baseline di persistenza e identifica scarsità di ricorrenza.  
**Uso:** D4 dinamico.  
**Limite:** non prova che ogni stato aumentato fallisca; motiva la ricerca di codifica delle variazioni, regimi ricorrenti o eventi.

## 4. Conseguenze architetturali dei risultati negativi

1. Non chiamare «legge dinamica Q6» la sola sequenza codificata.
2. Tenere distinti stato, variazione (Delta q), evento e regime.
3. Non assumere che più zone o più variabili migliorino la predizione: la sparsità può peggiorare la stima.
4. Usare baseline esplicite, inclusa persistenza, e valutazione su traiettorie indipendenti.
5. Mantenere separati geometria dell'occhio, ottica, fisiologia e quantizzazione.
6. Non usare il fallimento di un modello sintetico come conclusione universale sul sistema visivo.

## 5. Crosswalk dei capitoli

| Nota | Evidenze/documenti da collegare | Stato di redazione |
|---|---|---|
| D0 | definizioni di punto, riferimento, metrica | da consolidare |
| D1 | cerchio, π, poligoni, successioni | collegare a fonti e dimostrazioni |
| D2 | Vesica, intersezioni, geometria piana | formule euclidee formalizzabili |
| D3 | sfera, sezioni, curvatura, occhio come geometria | separare geometria e anatomia |
| D4 | Q6, partizione, complessi, simmetrie, codifica | mantenere 49 e gli status per azione |
| D5 | Maxwell, ottica fisica, luce-materia | bibliografia primaria da completare |
| D6 | pinhole, globo, retina, binocularità, Panum | separare simulazioni da dati psicofisici |

## 6. Bibliografia e mappa della letteratura

La rassegna disciplinare estesa è in [`D0_D6_LITERATURE_REVIEW.md`](D0_D6_LITERATURE_REVIEW.md). Copre D0–D6, informazione, dinamica, Fibonacci/Zeckendorf, frattali e contesto Bach–Escher–Gödel. La lista seguente resta una selezione minima e non sostituisce la mappa estesa.

## 7. Bibliografia minima da completare

Questa è una lista di riferimenti-base da verificare e completare con edizioni e pagine prima della versione editoriale:

- J. D. Jackson, *Classical Electrodynamics* — elettromagnetismo classico.
- M. Born e E. Wolf, *Principles of Optics* — ottica e formazione delle immagini.
- R. S. Berns, *Billmeyer and Saltzman's Principles of Color Technology* — colorimetria e risposta spettrale.
- D. A. Atchison e G. Smith, *Optics of the Human Eye* — ottica oculare.
- I. P. Howard e B. J. Rogers, *Seeing in Depth* — visione binoculare e stereopsi.
- D. H. Hubel, *Eye, Brain, and Vision* — basi neurofisiologiche della visione.
- C. E. Shannon, “A Mathematical Theory of Communication” (1948) — teoria dell'informazione.
- A. T. White, *Graphs, Groups and Surfaces* — strutture combinatorie e topologiche (riferimento introduttivo da integrare secondo il capitolo).
- J. Stillwell, *Elements of Algebra* — algebra lineare e strutture finite (integrare con testi specifici su gruppi finiti e rappresentazioni).

I riferimenti non sostituiscono le fonti primarie per ogni teorema o risultato sperimentale.


## 8. D4 — audit cubicale e Hodge finita

La specifica e il programma riproducibile sono mantenuti in [Q6_CUBICAL_HODGE_AUDIT.md](Q6_CUBICAL_HODGE_AUDIT.md) e [audit_q6_cubical_hodge.py](../scripts/audit_q6_cubical_hodge.py).

| Affermazione | Stato | Precisazione |
|---|---|---|
| Celle del 3-scheletro: (64, 192, 240, 160) | PROVED per costruzione | Non è il complesso cubicale completo |
| Betti del 3-scheletro: (1, 0, 0, 49) | PROVED | Derivazione topologica e rango atteso |
| Hodge finita con prodotto interno euclideo | PROVED | Teorema finito-dimensionale, non convergenza continua |
| Controlli matriciali esatti H1–H4 | EXACT_CERTIFICATE | GitHub Actions run #49604039223: job exact-cubical-hodge PASS; codice script invariato dopo il run |
| Isomorfismo lineare esplicito tra i due spazi 49 via RREF | EXACT_CERTIFICATE | Mappa costruita; non canonica |
| Equivarianza sotto `S3 x S3` per permutazione coordinate | NO-GO circoscritto | Caratteri 21 e -15 per identità × trasposizione |
| Convergenza a una geometria Riemanniana continua | OPEN | Richiede famiglia di raffinamenti e teorema di convergenza |

Il workflow dedicato è [q6-cubical-hodge-audit.yml](../.github/workflows/q6-cubical-hodge-audit.yml). Il run #49604039223 certifica la prima versione dell'audit; la versione estesa con mappa RREF e test dei caratteri è stata eseguita con successo nel run #49605124951.


## 9. D4 — mappa esplicita fra i due spazi di dimensione 49

L'audit cubicale ora costruisce un isomorfismo lineare esatto
`V_mixed -> H^3` mediante una base del nucleo di `partial_3` calcolata in forma RREF su `Q`. La corrispondenza è **NON CANONICA**: dipende dall'ordinamento lessicografico degli stati e delle celle cubicali. La verifica esatta controlla che ciascuno dei 49 vettori della base appartenga a `ker(partial_3)`.

È stato inoltre dimostrato un NO-GO circoscritto per l'equivarianza rispetto all'azione naturale di `S3 x S3` per permutazione separata delle coordinate dei due fattori:
- per identità sul primo fattore e una trasposizione sul secondo, il carattere dei 49 stati misti vale 21;
- le tracce sulle catene cubicali sono `(32,64,32,-16)`, da cui il carattere di `H3` vale `-15`;
- i caratteri differenti escludono un isomorfismo equivarante per questa specifica azione.

Il test del programma esamina tutti i 36 elementi di `S3 x S3` e conta 15 discrepanze. Questo non esclude un isomorfismo lineare non equivarante e non decide l'equivarianza rispetto a gruppi diversi, inclusa un'eventuale azione di `GL(3,2) x GL(3,2)` da definire separatamente.

| Affermazione | Stato |
|---|---|
| Isomorfismo lineare esplicito tra i due spazi 49 via RREF | EXACT_CERTIFICATE — non canonico |
| Isomorfismo equivarante sotto `S3 x S3` per permutazione coordinate | NO-GO circoscritto |
| Corrispondenza naturale/geometrica fra i due spazi | OPEN |
| Equivarianza rispetto a `GL(3,2) x GL(3,2)` | OPEN / azione da definire |
| Nuovo run CI per la versione estesa dello script | EXACT_CERTIFICATE — run #49605124951 SUCCESS |


## 10. D4 — simmetria ciclica diagonale dei due 49

È stata costruita una struttura di simmetria comune più piccola di quella esclusa dal NO-GO precedente: il gruppo ciclico diagonale C3, che ruota simultaneamente le tre coordinate di ciascun fattore F2^3.

Per i tre elementi di C3, le tracce sul modulo dei 49 stati misti e su H3 sono entrambe (49, 1, 1). La semisemplicità delle rappresentazioni di un gruppo finito su Q implica l'isomorfismo dei moduli.

In più, lo script costruisce l'intertwiner mediante la proiezione di Reynolds
A = (1/3) sum_g M(g) A0 P(g)^(-1),
con A0 = diag(1,...,49), e verifica esattamente:
- M A = A P;
- rank_Q(A) = 49;
- gli operatori di entrambi i moduli hanno ordine 3.

La mappa è quindi C3-equivarante e invertibile, ma dipende dalle basi lessicografiche e dal seme dichiarato. Non è ancora una corrispondenza intrinseca indipendente da ogni scelta.

| Affermazione | Stato |
|---|---|
| Equivalenza dei caratteri per il C3 diagonale | PROVED |
| Intertwiner razionale esplicito, rango 49 | EXACT_CERTIFICATE — run #49606427079 SUCCESS |
| Equivarianza completa sotto S3 x S3 | NO-GO circoscritto già certificato |
| Equivarianza sotto GL(3,2) x GL(3,2) | OPEN |
| Canonicità indipendente dalle basi e dal seme | OPEN |
