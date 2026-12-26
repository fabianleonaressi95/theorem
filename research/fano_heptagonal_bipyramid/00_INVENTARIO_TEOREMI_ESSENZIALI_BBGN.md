# Inventario dei teoremi indispensabili per il programma BBGN

**Destinatario operativo:** Alessio Borgi  
**Repository:** `fabianleonaressi95/theorem`  
**Branch di lavoro:** `research/bbgn-essential-theorem-inventory`  
**Ambito:** geometria affine, piano di Fano, bipiramide eptagonale, Q6, Heawood, trasferimento Hodge e connessione discreta BBGN.

## 1. Risultato della ricognizione

La ricognizione dei dossier pertinenti individua **20 risultati centrali** da conoscere per orientarsi nel programma. Non sono 20 teoremi tutti dello stesso tipo: alcuni sono teoremi algebrici, altri costruzioni combinatorie esatte o certificati di algebra lineare razionale. Per questo l'inventario mantiene separati enunciato, livello epistemico e limiti.

Sono inoltre individuati:
- **2 risultati di supporto** per il ramo Császár/operatori;
- **2 risultati di contesto** per i collegamenti con forme cubiche e Davenport–Heilbronn;
- **4 dossier di problemi aperti** che impediscono di confondere i ponti già costruiti con una identificazione geometrica o fisica completa.

Il conteggio riguarda i risultati selezionati per il percorso BBGN, non il numero totale di file o di lemmi del repository.

## 2. I 20 risultati centrali

### A. Fano, bipiramide e incidenza

| ID | Risultato da conoscere | Riferimento | Stato e limite |
|---:|---|---|---|
| 1 | Codifica dei sette punti e delle sette rette di Fano tramite il ciclo di Singer; rette (L_i=\{p_i,p_{i+1},p_{i+3}\}). | [T364](fano_heptagonal_bipyramid/T364_bipyramid_fano_incidence.md), [README](fano_heptagonal_bipyramid/README.md) | **EXACT_COMBINATORIAL**. Le rette di Fano non sono le facce della bipiramide. |
| 2 | Corrispondenza faccia–retta: le due facce sopra ciascun lato equatoriale sono associate alla stessa retta di Fano. | [T364](fano_heptagonal_bipyramid/T364_bipyramid_fano_incidence.md) | Suriezione 14→7 con fibre di cardinalità 2; non è una mappa simpliciale. |
| 3 | Operatore integrale di piegatura dei 14 generatori di faccia sui 7 generatori di retta, con equivarianza Singer e scambio nord–sud. | [T365 Singer face-line](fano_heptagonal_bipyramid/T365_singer_face_line_operator.md) | **EXACT_CERTIFICATE**. È una mappa di moduli liberi, non un chain map dei complessi originali. |
| 4 | Operatore dalle 1-cochain della bipiramide a coordinate indicizzate dalle rette di Fano, fattorizzato come differenza ciclica del contrasto dei due sistemi di raggi. | [T365 bipyramid operator](fano_heptagonal_bipyramid/T365_bipyramid_fano_operator.md) | Rango esatto 6 e nucleo di dimensione 15; non coincide con la matrice d'incidenza Fano 7×7. |
| 5 | Chain map dal grafo d'incidenza faccia–spigolo della bipiramide al grafo di Levi/Heawood. | [T366](fano_heptagonal_bipyramid/T366_bipyramid_fano_incidence_chain_map.md) | Identità di bordo verificata esattamente; non è un chain map fra le superfici simpliciali originali. |
| 6 | Rango 1 della mappa indotta su (H_1) e kernel razionale di dimensione 7. | [T366](fano_heptagonal_bipyramid/T366_bipyramid_fano_incidence_chain_map.md) | Certificato razionale esatto; la mappa non è un isomorfismo omologico. |
| 7 | Rappresentazione del ciclo di Singer sui due (H_1), con caratteri e decomposizione del kernel. | [T367](fano_heptagonal_bipyramid/T367_singer_homology_representation.md) | **EXACT_CERTIFICATE** per i grafi d'incidenza; non riguarda (H_1) della superficie bipiramidale. |
| 8 | Matrici intere esplicite dell'azione di Singer in basi di cicli fondamentali e matrice 8×8 della mappa indotta. | [T368](fano_heptagonal_bipyramid/T368_explicit_singer_h1.md) | **EXACT_CERTIFICATE**; rango 1 e base esplicita del kernel. |

### B. Quoziente Q6, Fano e Heawood

| ID | Risultato da conoscere | Riferimento | Stato e limite |
|---:|---|---|---|
| 9 | Quoziente lineare \\(\Delta(x,y)=x+y\\) da \\(\mathbb F_2^3\times\mathbb F_2^3\\) a \\(\mathbb F_2^3\\), con kernel diagonale di cardinalità 8 e sette fibre non nulle di cardinalità 8. | [Fano–Q6 README](fano_heptagonal_bipyramid/README.md) | Esatto ed equivarante per l'azione diagonale di (GL(3,2)); non equivarante per l'intero prodotto indipendente e non preserva automaticamente l'adiacenza cubica. |
| 10 | Chain map cubica fra gli scheletri 2-dimensionali di Q6 e Q3, con degenerazioni e sezione coordinata (y=0). | [Fano–Q6 README](fano_heptagonal_bipyramid/README.md), [T354](fano_heptagonal_bipyramid/T354_split_hodge_transfer.md) | Identità di bordo in gradi 1 e 2; non è una copertura né una equivalenza omotopica. |
| 11 | Trasferimento dei coefficienti da \\(\mathbb Q^{64}\\) ai moduli di punti e rette Fano mediante morfismi di fasci cellulari costanti su Q6. | [Q6–Fano–Heawood bridge](../q6_heptagonal_bipyramid/Q6_FANO_HEAWOOD_CELLULAR_SHEAF_BRIDGE_2026-12-25.md) | Costruzione algebrica esatta e suriettività coomologica; non è un chain map diretto Q6→Heawood. |
| 12 | Chain map split-surjective dal grafo espanso a 63 vertici al grafo di Heawood, con sezione esplicita. | [Q6–Fano–Heawood bridge](../q6_heptagonal_bipyramid/Q6_FANO_HEAWOOD_CELLULAR_SHEAF_BRIDGE_2026-12-25.md) | Rango omologico e kernel esatti; il kernel di dimensione 98 è distinto dal kernel dei coefficienti di dimensione 57. |
| 13 | Quoziente minimo BGN che conserva l'osservazione Fano e permette all'operatore (K) di discendere. | [Minimal Fano extension](../q6_heptagonal_bipyramid/BGN_MINIMAL_FANO_EXTENSION_2026-12-25.md) | Minimalità dimostrata algebricamente; dimensione 21 e kernel 43 da certificato razionale esatto. L'interpretazione fisica resta aperta. |

### C. Trasferimento Hodge e limiti di località

| ID | Risultato da conoscere | Riferimento | Stato e limite |
|---:|---|---|---|
| 14 | Costruzione di un prodotto interno adattato positivo che rende il pullback Q3→Q6 un'isometria e produce l'intertwining esatto dei Laplaciani di Hodge. | [T354](fano_heptagonal_bipyramid/T354_split_hodge_transfer.md) | Teorema algebrico; la metrica è generalmente non diagonale e dipende dalla sezione. Non trasferisce automaticamente la geometria Fano o la curvatura. |
| 15 | Impossibilità di una metrica strettamente diagonale nella base cubica standard per la coppia fissa pullback/sezione. | [T355](fano_heptagonal_bipyramid/T355_diagonal_metric_obstruction.md) | Ostruzione esatta per quella coppia; non è un'impossibilità per ogni metrica o ogni trasferimento. |
| 16 | Limite inferiore sulle dimensioni dei blocchi per ogni metrica positiva block-diagonal compatibile con la stessa identità di aggiunzione. | [T356](fano_heptagonal_bipyramid/T356_block_locality_lower_bound.md) | Fibre indivisibili; taglie minime 8, 16, 32 nei gradi 0, 1, 2. |
| 17 | Modello locale risolto che conserva esplicitamente tutte le variabili delle fibre, comprese le 48 piazze degeneri. | [T357](fano_heptagonal_bipyramid/T357_fibre_resolved_local_model.md) | Supporto di bordo a un passo e identità di catena certificate; non produce una metrica ridotta locale né un intertwining Hodge aggiuntivo. |
| 18 | Operatore efficace di Schur esatto dopo eliminazione dei 56 vertici non appartenenti alla sezione Q3. | [T358](fano_heptagonal_bipyramid/T358_schur_effective_operator.md) | Complemento di Schur razionale e spettro Walsh esatto; l'eliminazione genera accoppiamenti a lunga distanza. |

### D. Suscettibilità, olonomia e torsione discreta

| ID | Risultato da conoscere | Riferimento | Stato e limite |
|---:|---|---|---|
| 19 | Legge di suscettibilità baricentrica globale e locale per i landmark delle facce della bipiramide regolare. | [T378](fano_heptagonal_bipyramid/T378_barycentric_gradient_susceptibility.md) | Identità analitica esatta nel modello euclideo dichiarato; non identifica bipiramide, Fano e Heawood. |
| 20 | Prototipo di olonomia affine ciclica e costruzione di coframe/contorsione discreta con riduzione Fano–Singer del modo assiale. | [T379](fano_heptagonal_bipyramid/T379_jitterbug_jessen_affine_holonomy.md), [T380](fano_heptagonal_bipyramid/T380_discrete_cartan_coframe_torsion.md), [T381](fano_heptagonal_bipyramid/T381_fano_singer_torsion_reduction.md) | Tre passaggi distinti: olonomia affine, torsione Cartan discreta, riduzione d'incidenza. La derivazione da Jessen/Jitterbug e una formula Bochner–Weitzenböck sensibile alla torsione restano aperte. |

**Nota sul conteggio:** il punto 20 raggruppa una catena di tre risultati consecutivi, T379–T381. Se si contano i singoli risultati/documenti anziché i blocchi concettuali, il nucleo comprende **22 documenti/risultati**: i primi 19 più T379, T380 e T381 separatamente.

## 3. Risultati di supporto: non inclusi nei 20 centrali

| Riferimento | Perché leggerlo | Perché non è nel nucleo obbligatorio |
|---|---|---|
| [T360](fano_heptagonal_bipyramid/T360_cyclic_fano_csaszar.md) | Due sistemi ciclici di Fano e triangolazione toroidale di Császár a 7 vertici. | È un ramo topologico distinto: \\(\chi=0\\), mentre la bipiramide ha \\(\chi=2\\). |
| [T361](fano_heptagonal_bipyramid/T361_operator_bridge.md) | Operatori e simmetrie su otto stati, sette etichette Fano e quattordici facce di Császár. | Ponte di operatori finiti, non realizzazione geometrica Jessen/Jitterbug. |

## 4. Risultati di contesto: non presentarli come ponti già dimostrati

| Riferimento | Contenuto | Limite da ricordare |
|---|---|---|
| [T362](fano_heptagonal_bipyramid/T362_davenport_heilbronn_bridge.md) | Riduzione modulo 2 delle forme cubiche binarie e confronto di moduli. | Non dimostra il teorema asintotico di Davenport–Heilbronn né un'identificazione aritmetica con Fano/Császár. |
| [T363 cubic intertwiners](fano_heptagonal_bipyramid/T363_cubic_fano_intertwiners.md) | Spazi di intertwiner per l'embedding specificato di (S_3). | Gli intertwiner vedono solo costituenti banali; non danno un'identificazione non banale universale. |
| [T363 automorphisms](fano_heptagonal_bipyramid/T363_csaszar_automorphism_group.md) | Gruppo completo di automorfismi della triangolazione di Császár, ordine 42. | Non va identificato con (GL(3,2)), di ordine 168. |

## 5. Problemi aperti che determinano il confine del lavoro

1. **Q6–bipiramide come mappe di complessi:** manca una mappa cellulare/simpliciale canonica con matrici (f_0,f_1,f_2) e identità di bordo verificate. Riferimento: [Q6 to bipyramid comparison](../q6_heptagonal_bipyramid/Q6_TO_BIPYRAMID_CELLULAR_COMPARISON.md).
2. **Hodge Fano/Heawood:** il trasferimento di coefficienti e il chain map fra grafi sono due gambe distinte; non costituiscono un intertwining Hodge diretto fra Q6 e Heawood.
3. **Curvatura:** i risultati di trasferimento Hodge T354–T358 non dimostrano le disuguaglianze Bochner–Weitzenböck di una connessione non banale. Per T381, l'operatore Hodge scalare resta invariato perché il modello cambia il coframe ma non (d), gli inner product o la connessione rotazionale.
4. **Jessen/Jitterbug:** T379–T380 definiscono modelli discreti espliciti, ma la loro derivazione da una realizzazione geometrica o da una cinematica di cerniere non è dimostrata.

## 6. Ordine di lettura consigliato ad Alessio Borgi

1. [README Fano–bipiramide–Q6](fano_heptagonal_bipyramid/README.md)
2. T364 → T365 (entrambi) → T366 → T367 → T368.
3. [Q6–Fano–Heawood bridge](../q6_heptagonal_bipyramid/Q6_FANO_HEAWOOD_CELLULAR_SHEAF_BRIDGE_2026-12-25.md) e [Minimal Fano extension](../q6_heptagonal_bipyramid/BGN_MINIMAL_FANO_EXTENSION_2026-12-25.md).
4. T354 → T355 → T356 → T357 → T358.
5. T378 → T379 → T380 → T381.
6. Solo dopo: T360 → T361 → T362 → T363.

## 7. Protocollo di verifica prima di citare un risultato

Per ogni voce, Borgi dovrebbe controllare:
- il documento matematico e il suo enunciato preciso;
- lo script che costruisce le matrici o la struttura combinatoria;
- il test corrispondente;
- la riproducibilità dal repository root;
- l'eventuale CI/commit che certifica l'esecuzione.

Questo inventario è una ricognizione documentale di `main`: non dichiara che in questa modifica siano stati rieseguiti tutti i test. Le etichette **PROVED**, **EXACT_CERTIFICATE**, **NUMERIC**, **CONDITIONAL** e **OPEN** vanno mantenute nel paper e nelle comunicazioni, senza promuovere un certificato computazionale a teorema geometrico.

## 8. Sintesi per l'orientamento

Per iniziare, Alessio non deve leggere centinaia di file: deve padroneggiare il nucleo dei **20 blocchi centrali (22 risultati/documenti se separati)**, tenendo distinti:
- la corrispondenza faccia–retta;
- il chain map fra grafi d'incidenza;
- il quoziente affine Q6→Fano;
- il trasferimento di coefficienti cellulari;
- il trasferimento Hodge Q6/Q3;
- la connessione discreta e la torsione.

Sono costruzioni compatibili in alcuni passaggi, ma non sono un'unica identificazione globale già dimostrata.
