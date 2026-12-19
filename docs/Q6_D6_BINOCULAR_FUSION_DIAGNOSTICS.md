# Q6–D6: diagnostica sintetica della fusione binoculare

**Stato: NUMERIC su stress test sintetico controllato. Nessuna validazione psicofisica o fisiologica.**

## Domanda
La decomposizione Bochner–Weitzenböck fornisce descrittori distinti per disaccordo geometrico, trasporto sferico, residuo della sheaf e termine locale di Forman?

## Disegno
1.800 trial (600 per regime), con rumore angolare indipendente. Le etichette sono bande artificiali della magnitudine della disparità latente:
- `fusion_like`: 0–0,025 rad;
- `fusible_disparity_like`: 0,045–0,095 rad;
- `nonfusion_like`: 0,145–0,215 rad.

Non sono soglie di Panum, classi cliniche o stime da soggetti umani. Servono solo a perturbare il modello in modo controllato. Le 12 restrizioni condivise sono calibrate sul training split del benchmark sintetico precedente; la regolarizzazione è scelta sulla validation. I trial di stress non entrano nella stima.

## Quantità
- Disparità geodetica: angolo tra i due raggi.
- Distorsione di trasporto: norma della differenza tra coordinate di disparità nel frame sorgente e dopo il trasporto al frame Q6.
- Residuo sheaf: (x^T L x), con (L=\delta^T\delta).
- Forman: (x^T F x), con (A=B+F), più la somma assoluta dei contributi locali a blocchi.

L'AUC non-fusione-vs-altri è descrittiva rispetto a etichette definite dalle bande latenti; l'AUC della disparità è attesa per costruzione e non costituisce evidenza indipendente.

## Controllo e limiti
Il controllo sferico ortogonale deve avere (F=0) per il Laplaciano di grado zero considerato. Una sheaf appresa non ortogonale può avere (F\ne0). Forman è una quantità combinatoria dell'operatore, non curvatura oculare.

La partizione (64=1+7+7+49) è preservata. Nessun significato fisiologico è assegnato ai 49 stati misti. Fusione, disparità fusionabile e non-fusione cliniche restano **OPEN**: richiedono dati psicofisici indipendenti e soglie definite sperimentalmente.

## Test condizionale dell'informazione incrementale di Forman

L'audit esteso aggiunge un test predittivo distinto dall'AUC di classificazione dei regimi. Poiché le etichette dei regimi sono definite proprio da bande della disparità latente, classificare tali etichette non può stabilire che Forman contenga informazione indipendente dalla geometria.

Per evitare questa circolarità, il test predice la **magnitudine latente esatta** generata per ogni trial, non l'etichetta del regime. Il predittore geodetico è una misura rumorosa (mediana degli angoli osservati); si confrontano modelli annidati:
1. sola disparità geodetica;
2. geodetica + distorsione di trasporto;
3. geodetica + trasporto + residuo sheaf (riferimento senza Forman);
4. riferimento + Forman firmata;
5. riferimento + Forman assoluta locale;
6. riferimento + entrambe le rappresentazioni Forman.

Lo split è stratificato 60/20/20 per regime. Standardizzazione e stima sono limitate al training; la regolarizzazione ridge è scelta sulla validation; il test rimane intatto. Le differenze di MAE tra modelli con Forman e riferimento sono accompagnate da intervalli bootstrap appaiati al 95% (2.000 repliche).

Questa è una verifica dell'informazione incrementale **nel generatore sintetico specificato**. Un miglioramento non dimostrerebbe un segnale fisiologico; l'assenza di miglioramento non escluderebbe utilità in dati reali. I trial restano sintetici e le bande non sono soglie psicofisiche.
\n