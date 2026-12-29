# Dossier 23 — Programma di ricostruzione per Francesco Maria Guadagnuolo: B7, fascio e Bochner–Weitzenböck

**Destinatario:** Francesco Maria Guadagnuolo  
**Punto di partenza:** Example 5.3 della costruzione Bochner–Weitzenböck indicata dall'autore  
**Stato:** programma di verifica; le estensioni BBGN non sono attribuite all'Example 5.3.

## 1. Obiettivo

Ricostruire in forma autosufficiente la costruzione originale su B7, identificare le ipotesi che producono la positività/curvatura dichiarata e stabilire quali proprietà sopravvivono a gauge e deformazioni della connessione.

La prima fase deve essere fedele alla fonte: trascrivere definizioni, orientazioni, pesi, operatori e convenzioni dell'Example 5.3 con riferimenti puntuali. Non sostituire una definizione originale con una variante numericamente conveniente.

## 2. Modello combinatorio

La bipiramide eptagonale B7 ha 9 vertici, 21 spigoli e 14 facce triangolari; la caratteristica di Eulero è 9−21+14=2. Il complesso cellulare orientato deve specificare matrici D0,D1 e convenzioni coerenti. Per il cobordo ordinario D1D0=0. Con connessioni covarianti, la composizione può invece misurare la curvatura e non va chiamata automaticamente cobordo del cobordo di un complesso.

## 3. Separare originale ed estensioni BBGN

### 3.1 Costruzione originale da verificare

Ricostruire:
- definizione del fascio q_v e relativi spazi;
- pesi locali e condizioni di positività;
- operatori di cobordo e prodotti interni;
- Laplaciano e operatore Bochner–Weitzenböck;
- ipotesi geometriche e combinatorie;
- significato esatto della positività e conseguenze coomologiche.

Ogni formula deve avere pagina/equazione della fonte originale. Se la fonte non è disponibile o non determina univocamente una convenzione, segnalarlo come problema aperto.

### 3.2 Estensioni successive nel programma BBGN

Le analisi successive hanno considerato pesi razionali positivi su B7, audit di curvatura di tipo Forman, connessione a fibre bidimensionali con gruppo SO(2), coframe discreta e torsione di Cartan, deformazione torsionale dell'operatore di cobordo e blocco Dirac–Hodge–Cartan A_{α,κ} in M_{46×42}(R).

Questi sono sviluppi del programma BBGN: devono essere confrontati con la costruzione originale, non presentati come contenuti già presenti nell'Example 5.3.

## 4. Problemi matematici

### G23.1 — Audit filologico e matematico dell'Example 5.3

Produrre una tabella con formula originale, definizione normalizzata, dimensioni degli spazi, ipotesi necessarie, risultato dichiarato, verifica indipendente ed eventuali discrepanze.

**Deliverable:** trascrizione controllata con riferimenti di pagina, equazione e definizioni.

### G23.2 — Fascio e dipendenza dai pesi

Determinare quali proprietà sono invarianti rispetto a riscalamenti/gauge e quali dipendono dalla scelta di q. Distinguere rango dei cobordi, dimensioni di coomologia, spettro dei Laplaciani, curvatura locale e positività di un residuo di tipo Bochner–Forman.

La positività non va dedotta dalla sola positività dei pesi: occorrono condizioni esatte sull'operatore.

**Deliverable:** proposizione di invarianza di gauge e caratterizzazione delle quantità non invarianti.

### G23.3 — Identità Bochner–Weitzenböck

Derivare l'identità operatore per operatore, specificando spazio delle cochain, prodotto interno, aggiunto, Laplaciano, termine di energia/connessione, termine di curvatura ed eventuale termine di torsione.

Se la formula vale solo sotto ipotesi aggiuntive, dichiararle. Se la costruzione è combinatoria di tipo Forman e non una formula differenziale classica, mantenere la distinzione.

**Deliverable:** identità esatta e conseguenza precisa sulla positività.

### G23.4 — Connessione, curvatura e torsione di Cartan

Per una connessione discreta α distinguere R^α=D1^αD0^α dalla torsione di Cartan T^α=d^αθ. Il Dossier 20 riporta T^η=0 con R^η≠0, mentre nel regime piatto la torsione della coframe può essere non nulla con R^0=0. Le quantità non sono intercambiabili.

**Deliverable:** interpretazione geometrica delle due ostruzioni e verifica delle leggi di trasformazione.

### G23.5 — Positività e stabilità

Determinare condizioni necessarie/sufficienti per positività del residuo di curvatura scelto, positività del Laplaciano, assenza di modi zero non protetti e stabilità del gap sotto deformazioni.

Non confondere positività di una matrice, positività di un residuo locale e positività di un operatore di Bochner.

## 5. Dati BBGN da sottoporre a verifica

Nel programma attuale sono riportati:
- D1D0=0 per il complesso scalare non connesso;
- ranghi scalari (8,13) e Betti (1,0,1);
- per il blocco con fibre bidimensionali, dimensioni C0=18, C1=42, C2=28;
- blocco rettangolare A di dimensioni 46×42, rango 42 certificato esattamente nel limite piatto e verificato numericamente negli altri regimi;
- indice finito-dimensionale 46−42=4;
- difetto covariante D1^αD0^α non nullo nei regimi curvi riportati.

Sono dati da riprodurre e controllare, non sostituti della dimostrazione della costruzione originale.

## 6. Questioni aperte

1. Corrispondenza precisa tra notazioni dell'Example 5.3 e notazioni BBGN.
2. Caratterizzazione analitica completa dei pesi che assicurano positività.
3. Derivazione di un'identità Bochner–Weitzenböck esatta per la connessione a fibre SO(2).
4. Certificazione continua del rango e del gap nei regimi non piatti.
5. Relazione, se esiste, tra fascio originale e successiva torsione di Cartan.

## 7. Criteri di accettazione e richiesta

La fonte originale deve essere citata con riferimenti verificabili; definizioni e convenzioni devono essere fedeli; le identità dimostrate e i casi numerici distinti; codice e dati riproducibili.

**Richiesta a Guadagnuolo:** verificare anzitutto la fedeltà della ricostruzione dell'Example 5.3, correggere eventuali discrepanze e indicare quali ipotesi sono necessarie per la positività. In seguito, valutare se l'estensione a connessioni SO(2) e torsione di Cartan conserva una struttura Bochner–Weitzenböck dimostrabile.
