# D0–D6 — Crosswalk documentale e audit del repository

**Stato:** inventario iniziale basato sulle descrizioni PR disponibili il 2026-12-15; non sostituisce la verifica dei file e dei commit dei singoli branch.  
**Dipendenza architetturale:** PR #1394.

## 1. Scopo

Collegare il corpus esistente ai domini D0–D6 senza duplicare risultati e senza trasformare la vicinanza tematica in una relazione dimostrata. Ogni elemento è assegnato a un dominio primario e, quando necessario, a domini secondari.

**Regola di tracciabilità:** PR description ≠ artefatto verificato; artefatto verificato ≠ risultato generalizzato; risultato numerico ≠ teorema.

## 2. Crosswalk dei filoni e delle PR

| ID/PR | Artefatto o tema dichiarato | Dominio primario | Domini secondari | Uso consentito / limite |
|---|---|---|---|---|
| #1337 | Fondamenti dal punto alla sfera, Vesica, scale auree, Q6 | D0 | D1–D4 | Quadro fondativo; link continuo↔Q6 resta OPEN |
| #1339 | Catalogo teoremi, geometria sferica, stereo, FEEC | D2 | D3–D6 | Indice di strumenti; verificare ipotesi di ogni teorema |
| #1340 | Campionamento retinico, binocularità, Fourier/Zernike, FEEC | D6 | D4–D5 | Ponte interdisciplinare; non identifica codifica biologica e Q6 |
| #1341 | Correzioni binoculari e sintesi | D6 | D2–D4 | Usare le correzioni: retina=proiezione, matching+calibrazione, horopter ideale |
| #1342 | Partizione Q6 1+7+7+49 | D4 | D0 | Esatta come partizione; irriducibilità dipende dall'azione |
| #1343 | Matrici Q6, ranghi e certificati integrali | D4 | D2 | Certificati riferiti al complesso e alle convenzioni dichiarate |
| #1346 | Geometria binoculare, convergenza, Vieth–Müller, fusione | D6 | D2–D3 | Esattezza nel modello pinhole simmetrico; fisiologia e percezione restano separate |
| #1347 | Dinamica del pallone, drag, Magnus, urto | D3 | D5 | Modello continuo; non prova previsione Q6 |
| #1348 | Fibonacci–Zeckendorf e Q6 | D1 | D4 | I conteggi non costruiscono una mappa canonica; link resta CONDITIONAL/OPEN |
| #1382 | Mappa zone→T=F₂³ | D6 | D4 | Biezione per costruzione; stabilità dipende da rumore e soglie |
| #1383 | Transducer, ideal observer, Hodge, Panum | D4 | D6 | Risultati separati: Hodge per complesso, observer parziale, Panum condizionale |
| #1384 | Correzione mappa zona→T e stati binoculari | D6 | D4 | 32/64 stati esplorati nel setup; tassi Panum sintetici non monotoni |
| #1385 | Informazione mutua binoculare | D4 | D6 | MI del canale sotto ensemble/modello; non prestazione umana |
| #1386 | Audit claim-by-claim della sintesi | trasversale | D0–D6 | Fonte di controllo status; non sostituisce gli artefatti originali |
| #1387 | ODE B0–B4 del pallone | D3 | D5 | Dinamica continua verificata nel setup; nessuna legge Q6 implicata |
| #1388 | NO-GO per legge di gruppo regolare settore-preservante | D4 | — | Risultato circoscritto alle ipotesi espresse |
| #1389 | Ideal observer parziale | D6 | D4 | Informazione misurata; confronto con esseri umani ancora OPEN |
| #1390 | Traiettoria→sequenza Q6 | D3 | D4, D6 | Codifica dimostrata nel setup; predizione OPEN |
| #1391 | Pinhole vs globo sferico | D6 | D3 | Due modelli geometrici semplificati; non fisiologia completa |
| #1392 | Raffinamento multiscala φ/ψ e previsione | D4 | D1, D3 | Evidenza negativa circoscritta: raffinamento non batte persistenza nel protocollo testato |
| #1393 | Stato aumentato con velocità/spin/storia | D4 | D3 | Evidenza negativa circoscritta: scarsità di ricorrenza; testare Δq/regimi/eventi |

## 3. Mappa dei file specifici dichiarati nelle PR recenti

I seguenti percorsi sono riportati nelle descrizioni delle PR e costituiscono gli obiettivi prioritari di una successiva verifica diretta del contenuto.

| Percorso dichiarato | PR | Dominio | Verifica da eseguire |
|---|---|---|---|
| `audits/ZONE_TO_T_BRIDGE.json` | #1382 | D6→D4 | riprodurre mappa, copertura e rumore |
| `research/vesica_spacetime_audit/28_mappa_zona_T.md` | #1382 | D6→D4 | controllare definizioni e convenzioni |
| `audits/ZONE_MAP_CORRECTION.json` | #1384 | D6→D4 | verificare 32/64 e statistiche di stimolo |
| `audits/BINOCULAR_MI.json` | #1385 | D4↔D6 | verificare ensemble, stimatore, bootstrap e interpretazione |
| `research/vesica_spacetime_audit/31_mi_binoculare.md` | #1385 | D4↔D6 | controllare claim e limiti |
| `audits/BALL_DYNAMICS.json` | #1387 | D3 | ricalcolo ODE e parametri fisici |
| `audits/IDEAL_OBSERVER.json` | #1389 | D6 | decision task, loss e modello del rumore |
| `audits/Q6_DYNAMICS_BRIDGE.json` | #1390 | D3→D6→D4 | copertura, risoluzione e separazione codifica/previsione |
| `audits/EYE_GEOMETRY_Q6.json` | #1391 | D3→D6 | riprodurre confronto e limiti del globo sferico |
| `audits/Q6_MULTISCALE.json` | #1392 | D1→D4 | baseline persistenza, transizioni e sparsità |
| `research/vesica_spacetime_audit/37_multiscala_e_predizione.md` | #1392 | D1→D4 | controllare protocollo A/B e metriche |
| `audits/Q6_AUGMENTED_STATE.json` | #1393 | D3→D4 | ricorrenza, conteggio visite e baseline |
| `research/vesica_spacetime_audit/38_stato_aumentato.md` | #1393 | D3→D4 | verificare conclusione e condizioni |

## 4. Priorità D5–D6: catena luce → visione → codifica

La catena va scomposta in operatori indipendenti:

| Passo | Operatore | Input→output | Letteratura di riferimento | Evidenza richiesta |
|---|---|---|---|---|
| 1 | emissione/illuminazione | sorgente + scena→campo incidente | Maxwell; Jackson; Born–Wolf | condizioni di sorgente e ambiente |
| 2 | interazione materiale | campo incidente→campo riflesso/trasmesso | Born–Wolf; Goodman | BRDF/BTDF o modello materiale |
| 3 | trasporto ottico | campo uscente→pupilla/raggi | radiometria; ottica geometrica | geometria, radiance e unità |
| 4 | ottica oculare | raggi→immagine retinica | Atchison–Smith | cornea, cristallino, pupilla, aberrazioni |
| 5 | fototrasduzione | immagine spettrale→risposte recettoriali | fisiologia visiva; CIE per fotometria/colorimetria | sensibilità spettrale, rumore, adattamento |
| 6 | codifica retinocorticale | risposte→rappresentazioni neurali | Hubel; Howard–Rogers | dati neurofisiologici/psicofisici |
| 7 | corrispondenza binoculare | due immagini→disparità e matching | Howard–Rogers; Hartley–Zisserman | calibrazione, matching e geometria |
| 8 | fusione e profondità | disparità→percezione/stima | Howard–Rogers; letteratura Panum | curve psicometriche e area fusiva |
| 9 | quantizzazione Q6 | osservazioni→(T_L,T_R) | definizione Q6 + Shannon | funzione Φ, soglie preregistrate, copertura |
| 10 | previsione | storia/stato/eventi→futuro | Hyndman–Athanasopoulos; Cover–Thomas | hold-out indipendente e baseline |

**Vincolo:** nessuna singola fonte copre tutti i passaggi. Una corrispondenza geometrica non dimostra un meccanismo retinocorticale; un valore di mutual information non dimostra accuratezza percettiva o previsione.

## 5. Matrice delle discipline e dei ponti

| Disciplina | D primario | Ponti possibili | Oggetto rigoroso da trasferire |
|---|---|---|---|
| Geometria euclidea/affine | D0–D3 | D0↔D1↔D2↔D3 | incidenza, metrica, trasformazioni |
| Geometria proiettiva | D3/D6 | D3→D6 | camera, omografie, geometria epipolare |
| Algebra lineare e finita | D4 | D1/D2↔D4 | vettori, operatori, decomposizioni |
| Teoria dei gruppi | D4 | D2/D3↔D4 | azioni, orbite, stabilizzatori, rappresentazioni |
| Grafi e topologia discreta | D4 | D2/D3↔D4 | incidenza, boundary, omologia, spettro |
| FEEC e analisi numerica | D4 | D2/D3↔D4 | complessi di cochain, commuting, stabilità |
| Meccanica | D3 | D3→D4 | traiettorie continue, eventi e stati osservati |
| Elettromagnetismo | D5 | D3→D5 | campi, energia, condizioni al contorno |
| Ottica e colorimetria | D5 | D5→D6 | radiance, PSF, risposta spettrale |
| Fisiologia visiva | D6 | D5→D6 | trasduzione, retina, circuiti e adattamento |
| Psicofisica | D6 | D6↔D4 | soglie, discriminazione, fusione, decisione |
| Teoria dell'informazione | trasversale | D5/D6↔D4 | entropia, MI, canali e rumore |
| Statistica e previsione | trasversale | D4 nel tempo | generalizzazione, baseline, incertezza |
| Musica/arte/logica | contesto | D1/D2/D4/D6 | strutture formali e analogie da non promuovere a prove |

## 6. Conseguenze specifiche delle PR #1392 e #1393

Le descrizioni dei due audit impongono una modifica del programma:

- Non usare più «aumentare le soglie» come strategia predittiva implicita.
- Non presumere che aggiungere variabili allo stato aumenti l'informazione predittiva.
- Separare configurazione (q_t), variazione (Delta q_t), evento e regime.
- Testare prima la ricorrenza del processo e la densità delle transizioni.
- Confrontare ogni candidato con persistenza e con il modello fisico continuo.
- Conservare i risultati negativi e i rispettivi ambiti: non sono un NO-GO universale per Q6.
- Mantenere i 49 stati misti nella codifica; la scarsa occupazione osservata in una traiettoria è un limite di campionamento, non una licenza per rimuoverli.

## 7. Ordine operativo consigliato

1. **Inventario diretto:** recuperare gli artefatti citati in tabella dai branch delle PR e annotare commit SHA, hash e stato merge.
2. **Claim extraction:** estrarre da ogni nota gli enunciati atomici e assegnare ID stabili.
3. **Bibliografia puntuale:** associare a ogni claim una fonte primaria, pagina/sezione e ipotesi.
4. **Operator audit:** collegare claim e fonti agli operatori del registro D0–D6.
5. **Reproduction audit:** verificare script, JSON e test; non basarsi soltanto sulle descrizioni PR.
6. **Gap analysis:** marcare ciò che manca come OPEN o BLOCKED.
7. **Synthesis:** aggiornare matrice, registro epistemico e note solo dopo i passaggi precedenti.

## 8. Criterio di completamento

Il crosswalk è pronto per revisione quando:
- ogni artefatto ha un percorso e un commit verificati;
- ogni claim ha uno status e una fonte o un certificato;
- ogni ponte D_i→D_j ha dominio, codominio e perdita informativa;
- i risultati negativi #1392–#1393 sono conservati;
- i 49 stati misti restano espliciti;
- nessuna analogia è presentata come prova;
- D5 e D6 sono collegati da una catena fisica e fisiologica a più passaggi, non da una singola freccia indistinta.


## 9. Audit diretto degli artefatti (2026-12-15)

La verifica statica dei file e degli script nei branch #1384–#1393 è documentata in [`D0_D6_REPRODUCTION_AUDIT_2026-12-15.md`](D0_D6_REPRODUCTION_AUDIT_2026-12-15.md). Non è un rerun runtime. Sono emerse tre correzioni prioritarie:
- #1385: marginale errata nella MI condizionata al settore e controllo della chain rule con tolleranza permissiva; il claim quantitativo sul settore 49 è BLOCKED.
- #1392: denominatore della copertura multiscala fisso a 64, test eye-swap non dimostrato e costruzione L2 da verificare.
- #1393: cardinalità S2 implementata pari a 1024, non 2048; la visita unica di ogni stato non è certificata dal JSON.

Restano validi come risultati circoscritti: il NO-GO di #1388 sotto le ipotesi dichiarate, la definizione osservativa di Φ in #1390 e il mancato superamento della persistenza nei protocolli #1392–#1393. Gli status quantitativi coinvolti non vanno promossi prima delle riparazioni e dei rerun.


## 10. Stato dopo le riparazioni #1385 / #1392 / #1393

Le tre PR sono state aggiornate direttamente sui rispettivi branch; il dettaglio dei ricalcoli e dei limiti è nell'addendum di `D0_D6_REPRODUCTION_AUDIT_2026-12-15.md`.

- **#1385:** marginale condizionale ora pesata coerentemente; chain-rule residual ≈ 1.3e-15 bit. `I(S;Z|C=49)=2.768` bit, ma il contributo pesato è 2.168 bit (71.8% del totale), non 94%.
- **#1392:** L2 ridefinito come raffinamento annidato completo da 1024 stati; coperture 5/64, 7/256, 10/1024; eye-swap su B scambia 7_L/7_R esattamente. Markov non supera persistenza.
- **#1393:** S2 ora include q, direzione, velocità e spin (8192 stati); S3 è q_t con ottanti di velocità corrente/precedente (4096). Gli stati ripetuti sono presenti: la diagnosi corretta è copertura molto bassa, non «ogni stato una sola volta».

I numeri aggiornati sono ricalcolati indipendentemente in Python riproducendo formule e parametri. Non sono ancora un rerun dei file nel runtime del repository: i commit aggiornati non mostrano check-run associati. Gli status restano NUMERIC e circoscritti; la superiorità predittiva Q6 resta OPEN.
