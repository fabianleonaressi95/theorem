# Dal discreto alla percezione, all'informazione e alla dinamica
## Narrazione unificante e programma di verifica — dossier per la presentazione

**Versione:** 1.0 — 15 dicembre 2026  
**Collegamenti principali:** PR #1354–#1377; dossier `research/vesica_spacetime_audit/10–26`; specifiche dinamiche Q6 citate in §9.  
**Classificazione:** sintesi scientifica con risultati esatti, certificati numericamente, condizionali e aperti esplicitamente separati.

---

## 0. Tesi in breve

La ricerca studia come una struttura discreta possa rappresentare aspetti selezionati di un fenomeno continuo senza confondere la rappresentazione con il fenomeno rappresentato.

Il filo conduttore non è l'uguaglianza di cardinalità, né una somiglianza visiva fra figure. È una successione di mappe esplicite: codifica, proiezione, ricostruzione, campionamento, trasporto e, infine, evoluzione. A ogni passaggio si chiede quali relazioni e invarianti siano conservati, quale nucleo venga introdotto e quale perdita sia inevitabile.

Il caso della visione binoculare fornisce il primo banco di prova: una geometria continua di due osservatori e di una scena viene ricostruita mediante triangolazione, filtrata dalle risposte dei coni e campionata in una struttura combinatoria di 64 stati. La decomposizione di Q6 in (1+7_L+7_R+49) offre una grammatica esatta per distinguere riferimento, contributo del primo canale, contributo del secondo canale e interazione.

Il risultato non è che Q6 contenga tutta la luce o riproduca il cervello. La conclusione sostenibile è più precisa: **nel modello costruito, Q6 è un supporto finito per il trasporto di informazione geometrica e combinatoria della visione; non è una codifica integrale dello spettro luminoso.**

Il problema del pallone estende la domanda dalla rappresentazione di una configurazione alla rappresentazione della sua evoluzione. È il primo test dinamico: non prova in anticipo che Q6 sia una teoria della fisica, ma permette di misurare se la struttura discreta riesca a seguire una traiettoria reale preservando, entro un errore controllato, le leggi e gli invarianti del modello continuo.

## 1. Principio guida: continuità strutturale e bilancio informativo

> **Principio di continuità strutturale e perdita informativa.** Una struttura discreta può rappresentare una struttura continua soltanto attraverso operatori espliciti di codifica, proiezione e ricostruzione. La validità del passaggio non dipende dalla coincidenza delle cardinalità, ma dalla conservazione delle relazioni rilevanti, dalla compatibilità delle simmetrie e dalla controllabilità dei nuclei degli operatori. Ogni trasformazione dichiara quali invarianti conserva, quali informazioni perde e quali proprietà restano non dimostrate.

Per una mappa lineare (A:V\to W), il bilancio elementare è
[
\dim V=\operatorname{rank}A+\dim\ker A.
]
Questa identità non misura da sola la qualità percettiva o fisica di una rappresentazione; obbliga però a rendere esplicito ciò che non può essere ricostruito dal dato trasformato.

Nel seguito distinguiamo quattro esiti, che non sono intercambiabili:

1. **Conservazione esatta:** un'identità algebrica o combinatoria vale per costruzione o per prova.
2. **Approssimazione numerica:** un test finito produce un errore misurato, non un teorema universale.
3. **Perdita informativa o di risoluzione:** il passaggio identifica dati diversi o elimina dettagli.
4. **Gap di rappresentazione:** non è ancora stata costruita una codifica compatibile con l'operazione che si vorrebbe rappresentare.

La disciplina epistemica è parte del risultato: un modello esatto resta esatto *nel proprio dominio*; non diventa automaticamente una legge biologica o fisica.

## 2. Livello I — Fondamenti: la simmetria organizza gli stati

### 2.1 Il sistema a due trigrammi

Sia (T=\mathbb F_2^3), con otto elementi, e sia
[
Q_6=T_L\times T_R\cong\{0,1\}^6.
]
Lo spazio delle configurazioni ha 64 stati. Le due copie di (T) rappresentano due fattori ordinati, indicati con (L) e (R); non sono ancora, per il solo fatto della notazione, due occhi biologici.

Su (T) si possono considerare strutture differenti:
- la legge di gruppo additiva, con gruppo di automorfismi (GL(3,2)), di ordine 168;
- la metrica di Hamming, con gruppo di automorfismi (B_3\cong\mathbb Z_2^3\rtimes S_3), di ordine 48;
- la struttura arricchita che le considera entrambe, la cui intersezione di simmetrie è (S_3), di ordine 6.

Questi gruppi non vanno identificati: descrivono invarianti diversi. In particolare, la decomposizione ANOVA non è una conseguenza generica dell'intersezione dei gruppi; è canonica per la struttura prodotto (T_L\times T_R) con misura uniforme.

### 2.2 La decomposizione ANOVA

Scrivendo (\mathbb C[T]=\mathbf 1\oplus V), con (\dim V=7), si ottiene
[
\mathbb C[T_L\times T_R]
=\mathbf 1\oplus V_L\oplus V_R\oplus(V_L\otimes V_R),
\]
e quindi
[
\boxed{64=1+7_L+7_R+49.}
]

I quattro sottospazi sono rispettivamente:
- (1): componente media, o riferimento;
- (7_L): effetto principale del fattore sinistro;
- (7_R): effetto principale del fattore destro;
- (49): interazione non additiva fra i due fattori.

I proiettori ANOVA sono ortogonali, idempotenti e indipendenti dalla scelta di una base dei sottospazi a media nulla. L'azione di (GL(3,2)_L\times GL(3,2)_R) ha orbite di taglia (1,7,7,49), coincidenti con questa partizione.

**Precisazione importante.** La partizione è canonica rispetto al prodotto e alla misura uniforme. Non è corretto dire che sia l'unica partizione compatibile con qualunque simmetria possibile, né che (1+7+7+49) sia una decomposizione irriducibile sotto ogni gruppo. La raffinazione sotto (GL(3,2)) produce, per ciascun 7, una componente (1+6).

### 2.3 I settori sono anche canali di accoppiamento

La matrice di accoppiamento dei settori mostra che il prodotto puntuale ha regole di selezione esatte. In particolare,
[
7_L\times7_R\longrightarrow49
]
è il canale puramente misto; il prodotto (49\times49) può invece alimentare tutti e quattro i settori. La decomposizione non è dunque soltanto una suddivisione statica: specifica come le componenti possono interagire.

Sul complesso cubico, con 64 vertici, 192 archi e 240 facce quadrate, i coboundary (d_0,d_1) soddisfano (d_1d_0=0). Il trasporto di (d_0) preserva esattamente la graduatoria fra effetti puri e misti nelle convenzioni testate. Per (d_1), i risultati distinguono le facce LL, RR e LR: le facce miste ricevono contributi misti, mentre contributi puri si cancellano nei casi considerati.

**Esito del livello I:** la grammatica combinatoria e i suoi canali di accoppiamento sono certificati. La loro interpretazione percettiva o fisica richiede mappe ulteriori.

**Documenti sorgente:** `10_teorema_strutturato.md`, `11_matrice_accoppiamento_settori.md`, `12_trasporto_feec_sezioni.md`.

## 3. Livello II — Geometria dell'osservazione: due proiezioni ricostruiscono lo spazio

### 3.1 Dalla configurazione alla disparità

La geometria binoculare parte da due centri di osservazione (E_L,E_R), separati da una baseline, e da una scena tridimensionale. Ogni occhio produce una proiezione; la corrispondenza fra i due raggi permette la triangolazione.

Il cerchio di Vieth–Müller è il luogo geometrico ideale di disparità nulla per la configurazione considerata. L'area di Panum è invece una banda di tolleranza intorno alla corrispondenza ideale: non è il luogo a disparità nulla e non va disegnata o descritta come se lo fosse.

Nel test geometrico fissato, l'errore di disparità sull'arco frontale dell'orottero è dell'ordine della precisione numerica; la triangolazione inversa ricostruisce punti di prova con errore massimo riportato dell'ordine di (10^{-14}). Questi sono certificati numerici della costruzione e della convenzione geometrica adottata, non misure di prestazione biologica.

### 3.2 Il modello a operatori

Si rappresentano le due immagini come
[
I_L=H_L E,\qquad I_R=H_R E,
]
e una ricostruzione lineare come
[
E_{\rm rec}=R_LI_L+R_RI_R
=(R_LH_L+R_RH_R)E.
]
La condizione ideale
[
R_LH_L+R_RH_R=I
]
è un'identità di ricostruzione nel modello. Non dimostra che il sistema nervoso implementi esattamente quegli operatori.

La letteratura richiede tre qualificazioni:
- i pesi di fusione possono dipendere dal contrasto locale;
- in conflitto possono comparire soppressione e non-linearità;
- il matching binoculare è un problema di compatibilità/ottimizzazione, non una semplice somma di immagini.

La somma pesata è quindi un modello di primo ordine per il regime di fusione, da non estendere senza verifica a rivalry o a condizioni fuori dalla banda di Panum.

### 3.3 Il ramo bicircolare e la Vesica

La geometria della Vesica Piscis e quella di Vieth–Müller appartengono a un programma geometrico comune, ma sono oggetti diversi: la prima è una regione d'intersezione di dischi; il secondo è un luogo di corrispondenza binoculare. La sequenza scientificamente giustificata è:
[
\text{geometria binoculare}
\to\text{triangolazione}
\to\text{operatori ottici}
\to\text{campionamento}
\to\text{struttura discreta}.
]
Vesica, Eisenstein e geometrie ciclotomiche costituiscono un ramo geometrico-algebrico parallelo; un loro collegamento con Q6 va dimostrato mediante mappe, non postulato per somiglianza.

**Esito del livello II:** la geometria ideale e la triangolazione sono verificate nel modello; l'identificazione con il processo biologico resta un'ipotesi da testare.

**Documenti sorgente:** `13_architettura_vieth_muller.md`, `20_validazione_modello_ottico.md`.

## 4. Livello III — Luce, coni e informazione: la proiezione non è invertibile

### 4.1 Quattro spettri da non confondere

La catena distingue:
1. spettro elettromagnetico (L(\lambda));
2. campo ottico/radiativo (L(\lambda,x,\theta,t));
3. spettro matematico di un operatore;
4. coefficienti modali, per esempio coefficienti di Zernike.

Sono oggetti diversi. Si collegano tramite operatori, non tramite identificazione terminologica.

Il modello costruito segue schematicamente
[
L(\lambda,x,\theta,t)
\xrightarrow{\mathcal O}
(c_L,c_R)
\xrightarrow{\mathcal B}
(I_L,I_R)
\xrightarrow{\mathcal S}
Q_6.
]
Il primo passaggio comprime il contenuto spettrale nelle risposte dei coni; il secondo costruisce coordinate/proiezioni retiniche; il terzo campiona le configurazioni in stati discreti.

### 4.2 Metamerismo e rango

Nell'audit spettrale, la griglia spettrale discretizzata ha 81 dimensioni e la matrice di sensibilità LMS ha rango 3. Per il teorema rango-nullità,
[
\dim\ker A=81-3=78.
]
Sono stati costruiti due spettri distinti con risposte LMS identiche: il metamerismo è quindi esatto nel modello discreto considerato.

La formulazione corretta non è che «nessuna informazione raggiunge le immagini». Le immagini possono conservare informazione cromatica, spaziale e geometrica derivata dalle risposte dei coni. Ciò che non può essere ricostruito univocamente è lo spettro originario: più spettri distinti appartengono alla stessa classe di equivalenza LMS.

**Limite del modello:** le funzioni di sensibilità usate nell'audit sono un'approssimazione parametrica discretizzata (lognormali con picchi dichiarati nel documento sorgente), non una sostituzione automatica delle curve standard di sensibilità dei coni. Il rango 3 e il kernel 78 sono esatti per quella matrice e quella griglia; la generalizzazione biologica richiede un audit con primarie e condizioni sperimentali appropriate.

### 4.3 Immagini, disparità e campionamento

È essenziale mantenere distinti i due canali retinici fino alla stima della disparità: una media prematura può cancellare proprio l'informazione differenziale utile alla profondità. La riduzione a zone è una quantizzazione geometrica, non una nuova misura spettrale.

**Esito del livello III:** la compressione spettrale è strutturale nel modello tricromatico discretizzato; il contenuto geometrico/binoculare può proseguire nella catena anche quando lo spettro sorgente non è più ricostruibile.

**Documenti sorgente:** `21_spettro_luce_q6.md`, `25_informazione_spettrale.md`.

## 5. Livello IV — Selezione e codifica: dalle zone ciclopiche a Q6

### 5.1 Il conflitto fra quantizzazione e fusione

L'esperimento di campionamento ottimale ha messo in luce un punto metodologico: la migliore quantizzazione statistica non coincide necessariamente con la migliore rappresentazione della corrispondenza binoculare.

La regola k-means migliora la popolazione del settore (7_L), ma nel test iniziale abbassa la corrispondenza delle zone vicino all'orottero. La regola ciclopica riformula il problema: le zone sono definite nel sistema di coordinate medio dei due occhi e poi riportate ai due canali tramite la corrispondenza.

Nel test della PR #1374:
- il match delle zone vicino all'orottero è 1.000 per costruzione;
- il valore di confronto della regola indipendente è circa 0.361;
- il costo (J_{\rm quant}) aumenta di circa il 7.7%.

Il valore 1.000 non è una scoperta statistica indipendente dalla definizione: deriva dalla scelta di coordinate comuni. Il risultato empirico da approfondire è la stabilità della regola sotto perturbazioni, rumore, eccentricità e variazioni della scena, insieme alla compatibilità con una banda di Panum non uniforme.

### 5.2 La mappa zona–Q6 e il suo limite

Una prima mappa assegna a ciascun occhio una zona fra otto etichette e identifica la coppia ((z_L,z_R)) con uno stato di (T_L\times T_R). Questo rende accessibili i 64 stati e dà un'interpretazione operativa ai settori:
- riferimento comune;
- deviazione del solo canale L;
- deviazione del solo canale R;
- interazione fra i due canali.

Ma la mappa non è ancora canonica. La regola ciclopica risolve la coerenza di coordinate, non determina da sola un'identificazione algebrica privilegiata fra le otto zone e gli elementi di (T=\mathbb F_2^3). **La mappa zona→T resta da fissare e giustificare.**

### 5.3 Zeckendorf: il NO-GO è circoscritto

Il conteggio (F_6=8) rende naturale considerare stringhe di Fibonacci senza 1 consecutivi per etichettare le otto zone. Tuttavia, l'uguaglianza di cardinalità non dimostra compatibilità con la legge di gruppo.

Gli audit precedenti hanno distinto:
- codifica value-based, che può degenerare in una semplice numerazione posizionale;
- codifica iniettiva non tautologica delle coppie;
- compatibilità con XOR e con la struttura di gruppo di (\mathbb F_2^3).

La PR #1375 dà un NO-GO per l'operazione e la codifica value-based testate: l'influenza di una modifica locale si propaga fino a sei posizioni nell'output e il riporto non è uniformemente limitato nel modello di addizione considerato. Non è un teorema d'impossibilità per ogni codifica alternativa o per ogni automa finito.

La domanda aperta corretta è: esiste una codifica delle otto zone per cui l'azione o l'operazione desiderata sia riconoscibile da un trasduttore finito e, simultaneamente, i settori ANOVA siano rispettati?

**Esito del livello IV:** la coerenza ciclopica è ottenuta per costruzione nel test; stabilità generale, codifica canonica zona→T e trasduttore finito alternativo restano OPEN.

**Documenti sorgente:** `18_mappa_campionamento_q6.md`, `23_campionamento_ottimale.md`, `24_zeckendorf_automaton.md`, con antecedenti `14_mappa_zeckendorf.md` e `19_zeckendorf_nontautologico.md`.

## 6. Livello V — Trasporto Hodge/FEEC: quando la geometria discreta conserva i settori

La struttura Q6 può essere studiata come complesso cubico, non soltanto come grafo. Con (D_0:C^0\to C^1) e (D_1:C^1\to C^2), la relazione (D_1D_0=0) esprime la chiusura del complesso.

L'audit anisotropo confronta masse e pesi:
- pesi uniformi;
- pesi fattorizzati per il fattore cui appartiene la direzione dell'arco;
- pesi generici dipendenti da tutte le coordinate.

Nel modello testato, le prime due famiglie preservano la decomposizione settoriale al livello del Laplaciano su 0-forme; i pesi generici introducono leakage misurabile dell'ordine di alcuni punti percentuali. Il massimo leakage riportato è circa (3.08\times10^{-2}), contro residui numerici dell'ordine di (10^{-17}) per il caso fattorizzato.

La conclusione non è che «l'anisotropia preserva sempre Q6». È più precisa: **l'anisotropia strutturata per fattore preserva i settori nel modello e nell'operatore auditati; l'anisotropia generica può mescolarli.**

Restano aperti:
- Hodge completo per (k\geq1) nelle masse e convenzioni generali;
- matrici di massa non diagonali;
- compatibilità generale dei codifferenziali;
- convergenza al continuo con ipotesi geometriche e stime di errore.

**Esito del livello V:** trasporto anisotropo su 0-forme certificato nel modello dichiarato; FEEC completo e convergenza restano problemi aperti.

**Documenti sorgente:** `17_trasporto_anisotropo.md`, `22_hodge_anisotropo_massa.md`, `12_trasporto_feec_sezioni.md).

## 7. La matrice di tracciabilità: che cosa passa e che cosa si perde

La PR #1377 ha costruito un audit trasversale delle conclusioni delle PR #1367–#1376 e ha distinto esplicitamente tre fenomeni.

| Passaggio | Conservato nel modello | Perdita o limite | Natura |
|---|---|---|---|
| Spettro → LMS | 3 coordinate coniche | kernel metamerico di dimensione 78 su griglia 81D | perdita d'informazione |
| LMS → immagini | informazione cromatica derivata + posizione | spettro sorgente non ricostruibile univocamente | non-iniettività |
| Immagini → disparità | relazioni geometriche fra i due canali | dettagli non rappresentati dal matching | perdita di risoluzione/modello |
| Disparità → zone ciclopiche | coerenza delle coordinate | quantizzazione in 8 zone | perdita di risoluzione |
| Zone → Q6 | struttura prodotto e settori | mappa canonica zona→T non fissata | gap di rappresentazione |
| Q6 → Zeckendorf | possibilità di codifica discreta | NO-GO per la codifica value-based testata | non-automaticità circoscritta |
| Q6 → continuo | operatori discreti e identità di complesso | stime uniformi e limite di raffinamento | convergenza aperta |

I controlli incrociati registrati in `audits/TRACEABILITY_MATRIX.json` riportano:
- rango conico 3 e nullità attesa 78 su 81;
- collisione metamerica esatta nel modello;
- match ciclopico 1.000 contro circa 0.361 e rapporto di costo di quantizzazione circa 1.077;
- leakage Hodge fattorizzato dell'ordine di (10^{-16}), contro circa (3.1\times10^{-2}) nel caso generico;
- propagazione Zeckendorf massima pari a sei posizioni nel test;
- campionamento di 63/64 stati nella scena casuale usata dall'audit trasversale.

L'ultimo dato va letto con cautela: 63/64 è il risultato di quella scena e di quel campionamento, non una prova di suriettività generale. Una precedente prova di campionamento su un diverso insieme di punti riportava tutti i 64 stati. I due risultati non sono contraddittori: cambiano il campione e la procedura; nessuno dei due sostituisce una dimostrazione analitica della copertura.

**Proposizione centrale sostenibile:**

> Q6 è un modello finito di trasporto dell'informazione geometrica e combinatoria della visione, con una decomposizione dei canali (1+7_L+7_R+49). Non è una codifica integrale dello spettro luminoso e la sua identificazione con il sistema visivo biologico resta un'ipotesi da sottoporre a verifica.

**Documento sorgente:** `26_tracciabilita_trasversale.md` e `audits/TRACEABILITY_MATRIX.json`.

## 8. Il problema del pallone: dalla configurazione all'evoluzione

### 8.1 Perché il pallone è un test utile

Finora la catena ha descritto principalmente configurazioni: una scena, due proiezioni, una disparità, una zona, uno stato Q6. Ma un fenomeno fisico è anche una traiettoria nel tempo.

Il pallone è un benchmark utile perché:
- la posizione e la velocità sono misurabili;
- la traiettoria è continua e osservabile;
- gravità, resistenza aerodinamica ed effetto Magnus hanno modelli quantitativi;
- un eventuale urto produce un salto di quantità di moto;
- esistono casi limite e dati sperimentali con cui confrontare le previsioni.

Non basta che una sequenza di etichette Q6 assomigli a una traiettoria. La codifica deve permettere di ricostruire osservabili fisiche e quantificare l'errore.

### 8.2 Modello continuo di riferimento

Per un pallone di massa (m), posizione (r(t)) e velocità (v(t)=\dot r(t)), il modello traslazionale di base è
[
m\ddot r
=mg+F_D(v_{\rm rel})+F_M(v_{\rm rel},\omega)+F_{\rm ext}.
]
Qui (g) è il vettore accelerazione gravitazionale, (v_{\rm rel}=v-v_{\rm aria}) è la velocità rispetto all'aria, (omega) è la velocità angolare e (F_{\rm ext}) raccoglie eventuali altre forze dichiarate.

Una parametrizzazione usuale della resistenza è
[
F_D=-\frac12\rho C_D A\,|v_{\rm rel}|v_{\rm rel},
]
dove (\rho) è la densità dell'aria, (A) l'area frontale e (C_D) il coefficiente di resistenza, che può dipendere dal numero di Reynolds e dal regime del flusso.

Per il Magnus si può scrivere
[
F_M=\frac12\rho A C_L(Re,S)|v_{\rm rel}|^2\,\hat n_M,
\qquad
\hat n_M=
\frac{\omega\times v_{\rm rel}}
{|\omega\times v_{\rm rel}|},
]
quando il prodotto vettoriale è non nullo. (C_L) dipende dal regime aerodinamico e dal parametro di spin (S); la formula è un modello fenomenologico, non una costante universale. La direzione del Magnus è perpendicolare sia all'asse di rotazione sia alla velocità relativa.

Per descrivere lo spin serve anche un bilancio rotazionale:
[
\dot L=\tau_{\rm aero}+\tau_{\rm ext},
\qquad L=I\omega
]
nel caso di corpo rigido con tensore d'inerzia (I) costante. Un modello più completo può includere la dipendenza dei coefficienti dalla cucitura, dalla rugosità e dall'orientazione del pallone.

### 8.3 Urto e impulso

Un calcio, un rimbalzo o una collisione non vanno modellati come una forza regolare infinita campionata grossolanamente. Si introduce un impulso (J):
[
p^+-p^-=J,
\qquad
v^+-v^- = \frac{J}{m}
]
per massa costante. Il segno (+) e (-) indica gli stati immediatamente dopo e prima dell'urto. Il modello d'impatto deve specificare la legge di restituzione, l'attrito e l'eventuale impulso angolare.

### 8.4 Due tempi, due strutture

La proposta distingue due assi che non vanno confusi:

**Tempo orizzontale — evoluzione**
[
Q_0\longrightarrow Q_1\longrightarrow\cdots\longrightarrow Q_t.
]
È la successione degli stati discreti associati a finestre temporali o istanti di osservazione. Il passaggio deve dipendere da un'evoluzione fisica stimata, non da una transizione arbitraria fra etichette.

**Struttura verticale — accoppiamento simultaneo**
[
M_t=a(t)b(t)^T.
]
Questa è una rappresentazione di rango uno di un accoppiamento fra due fattori. È utile come caso base, ma non descrive in generale una matrice arbitraria: se i dati hanno rango maggiore, occorre una decomposizione a più componenti o una struttura ANOVA completa. Nel caso Q6, la scomposizione (1+7_L+7_R+49) separa media, effetti principali e interazione; il settore 49 non deve essere eliminato per forzare un modello di rango uno.

I due assi possono essere organizzati in un campo (M_t) di osservabili settoriali: l'evoluzione aggiorna il tempo (t), mentre la decomposizione ANOVA descrive le relazioni simultanee all'interno di ciascuna finestra.

### 8.5 Che cosa dovrebbe codificare Q6

La prima scelta sperimentale non è «mappare il pallone sui 64 vertici» senza criteri. È definire uno stato osservabile continuo, per esempio
[
x(t)=
(r(t),v(t),\omega(t),\text{parametri aerodinamici}),
]
e poi dichiarare un encoder
[
E_\Delta:x(t)\mapsto q_t\in Q_6
]
che dipenda da scale, soglie, normalizzazione e risoluzione (\Delta).

Se si vogliono conservare sei bit, occorre spiegare quali sei osservabili o combinazioni adimensionali vengono quantizzate e perché. Una sola configurazione a 64 stati non può contenere senza perdita tutte le variabili reali di posizione, velocità, spin e parametri. La ricostruzione sarà necessariamente approssimata, oppure richiederà una sequenza temporale, più canali o una gerarchia di scale.

La proposta più prudente è usare Q6 come **alfabeto locale di configurazioni** e non come spazio di fase completo. Le quantità continue restano associate agli stati come coordinate, intensità o coefficienti; i 64 stati descrivono una classe finita di configurazioni/relazioni.

### 8.6 Invarianti: il vero criterio di successo

Per una traiettoria balistica senza drag né Magnus:
- la quantità di moto cambia secondo l'impulso gravitazionale;
- l'energia meccanica si conserva se il campo gravitazionale è statico e conservativo;
- il momento angolare rispetto a un punto fisso si conserva se il momento torcente totale rispetto a quel punto è nullo.

Con drag, l'energia meccanica diminuisce e la quantità di moto non è conservata per il sottosistema pallone; con Magnus, la forza può deviare la traiettoria e, nel modello ideale in cui è perpendicolare alla velocità, non compie lavoro istantaneo sulla traslazione. La presenza di spin e coppie aerodinamiche richiede il bilancio rotazionale.

Di conseguenza non si deve chiedere a Q6 di «conservare tutto» indiscriminatamente. Il test deve verificare:
1. conservazione dell'energia nel caso conservativo di controllo;
2. bilancio corretto della quantità di moto con forze esterne;
3. bilancio del momento angolare includendo le coppie;
4. dissipazione coerente quando è attivo il drag;
5. salto impulsivo corretto durante l'urto;
6. convergenza delle osservabili ricostruite al raffinarsi della quantizzazione e del passo temporale.

Un integratore numerico generico può introdurre drift anche se il modello continuo ha un invariante. Perciò il confronto deve separare errore del modello, errore d'integrazione e errore dell'encoder Q6. Nel caso conservativo sono preferibili integratori geometrici/simplessi; nei sistemi dissipativi si devono monitorare energia e bilanci, senza imporre una falsa conservazione.

### 8.7 Protocollo minimo del benchmark

Il programma può essere organizzato in cinque esperimenti progressivi:

| Test | Modello | Cosa deve verificare |
|---|---|---|
| B0 — balistico | gravità, senza drag né spin | parabola e invarianti di controllo |
| B1 — drag | gravità + resistenza | dissipazione e dipendenza da (v_{rel}) |
| B2 — Magnus | gravità + drag + spin fissato | curvatura laterale e direzione del lift |
| B3 — spin dinamico | coppie aerodinamiche | bilancio del momento angolare |
| B4 — impatto | impulso e restituzione | salto (p^+-p^-=J) e continuità a tratti |

Per ciascun test si confrontano:
- soluzione di riferimento continua o ad alta precisione;
- discretizzazione temporale;
- codifica Q6 e decodifica;
- errori su (r,v,\omega), energia e momenti;
- stabilità al variare delle soglie dell'encoder;
- leakage fra i settori (1,7_L,7_R,49).

Il benchmark deve includere ablation: Q6 senza settore misto, Q6 con settore 49, codifica non strutturata a 64 etichette e rappresentazione continua di riferimento. Se la rimozione del settore 49 peggiora la ricostruzione delle interazioni o la predizione della curvatura, avremo una misura del suo ruolo; se non la peggiora, non si dovrà attribuirgli una necessità che i dati non mostrano.

### 8.8 Osservabilità: il pallone e la visione

La domanda «il pallone che curva per Magnus è la stessa struttura che codifica la visione binoculare?» va scomposta.

La risposta non può essere un'identità fisica immediata. Sono due problemi differenti:
- nella visione, due canali osservativi ricostruiscono una geometria;
- nel pallone, un sistema dinamico evolve sotto forze e coppie.

Il possibile punto comune è formale: entrambi producono osservabili accoppiate, che possono essere proiettate in canali e organizzate in una decomposizione prodotto. Per dimostrarlo occorre costruire un encoder/decoder e verificare equivarianza, bilanci e stabilità. La condivisione della struttura (T_L\times T_R) sarebbe una scelta di rappresentazione da giustificare, non una prova che i due fenomeni siano fisicamente identici.

**Stato del problema del pallone:** OPEN. Esiste una formulazione di benchmark e un modello continuo di riferimento; non è ancora dimostrato che Q6 codifichi la dinamica del pallone né che preservi gli invarianti.

## 9. Collegamento con le infrastrutture dinamiche Q6 già presenti

Il repository contiene già programmi dinamici distinti, da riutilizzare senza confonderli con il benchmark aerodinamico.

### 9.1 Q6 cubico come complesso spaziale

La specifica di higher-order network dynamics fissa:
- (C^0\cong\mathbb R^{64}), (C^1\cong\mathbb R^{192}), (C^2\cong\mathbb R^{240});
- (D_0,D_1) con (D_1D_0=0);
- rango (D_0=63), rango (D_1=129);
- distinzione fra Laplaciano sui vertici, Laplaciano Hodge completo su 1-cochain e Laplaciano upper.

Questa è un'infrastruttura combinatoria utile per segnali e flussi su vertici, archi e facce. Non è, da sola, una dinamica aerodinamica né una discretizzazione dello spazio fisico tridimensionale.

### 9.2 Dinamica gauge a tempo continuo

Il dossier GSH-03 introduce un potenziale sui vertici (\phi(t)), un potenziale sugli archi (A(t)), e campi
[
E=\dot A-D_0\phi,\qquad B=D_1A.
]
La trasformazione di gauge temporale lascia invarianti (E) e (B), usando (D_1D_0=0). Il modello ha spazio discreto e tempo continuo; il settore trasverso ha dimensione 129 nel caso metrico unitario.

Questo dimostra che il repository possiede già un esempio di dinamica su Q6 con vincoli e modi normali finiti. **Non dimostra** che la dinamica gauge e quella del pallone siano la stessa teoria. Offre piuttosto un precedente metodologico: dichiarare variabili, simmetrie, vincoli, equazioni e osservabili, quindi testare gli invarianti.

### 9.3 Che cosa trasferire e che cosa no

Da queste infrastrutture si possono trasferire:
- il formalismo dei cochain e delle incidenze;
- la distinzione fra vincoli esatti e dinamica;
- la diagnostica Hodge e la misura di leakage;
- la disciplina di audit riproducibile.

Non si possono trasferire automaticamente:
- una metrica fisica dello spazio del pallone;
- coefficienti (C_D,C_L);
- un tempo di scala o una velocità fisica;
- una dispersione o una legge di conservazione non derivata per il nuovo modello.

**Documenti repository da consultare:** `research/Q6_HIGHER_ORDER_NETWORK_DYNAMICS_PROGRAM.md`, `research/GSH_Q6_TIME_DEPENDENT_GAUGE_DYNAMICS_2026-12-04.md`, `docs/Q6_LATTICE_DYNAMIC_MONITORING_SPEC.md`.

## 10. Ramo geometrico-algebrico: Eisenstein, pentagono e Minkowski

Il ramo ciclotomico contribuisce alla narrazione come studio della compatibilità delle simmetrie, ma non va presentato come ponte già completato verso Q6.

L'ostruzione cristallografica mostra che la simmetria pentagonale (C_5) non può agire come simmetria rotazionale di un reticolo periodico bidimensionale ordinario; il reticolo di Eisenstein ha unità (C_6). La via corretta è passare a una rappresentazione in dimensione superiore e a un cut-and-project quasicristallino.

Il documento su (\mathbb Q(\zeta_{15})) costruisce un carrier ciclotomico di rango 8 e embedding di Minkowski in (\mathbb C^4), ma dichiara esplicitamente che finestra, scelta del piano fisico, modello quasiperiodico e mappa verso i 64 stati Q6 restano da costruire. Non si deve confondere questa costruzione con una tassellazione di Penrose già realizzata o con una mappa Q6 già certificata.

Questo ramo rafforza il principio generale: simmetrie incompatibili in una rappresentazione possono essere ospitate in uno spazio più grande, ma il passaggio richiede una mappa esplicita e un controllo del reticolo, della finestra e delle proiezioni.

**Documenti sorgente:** `15_ostruzione_eisenstein_pentagono.md`, `16_zeta15_minkowski.md`.

## 11. Stato epistemologico complessivo

| Area | Stato corretto | Confine della conclusione |
|---|---|---|
| (T=\mathbb F_2^3), gruppi e Q6 | **EXACT / PROVED** | per le strutture algebriche e metriche dichiarate |
| ANOVA (1+7+7+49) | **EXACT / PROVED** | prodotto e misura uniforme |
| Accoppiamento settoriale | **EXACT_CERTIFICATE** | prodotto puntuale e proiettori auditati |
| (d_0,d_1) e complesso cubico | **EXACT_CERTIFICATE** | incidenze e gradi testati |
| Vieth–Müller e triangolazione | **EXACT / NUMERIC** | geometria ideale e campioni del modello |
| Fusione operatoriale | **CONDITIONAL** | modello lineare/primo ordine, regime di fusione |
| Metamerismo 78/81 | **EXACT_CERTIFICATE** | matrice LMS discretizzata adottata |
| Zone ciclopiche | **NUMERIC + BY CONSTRUCTION** | match perfetto per definizione; stabilità generale OPEN |
| Mappa zona→T canonica | **OPEN** | scelta algebrica privilegiata non dimostrata |
| Zeckendorf value-based | **NO-GO circoscritto** | codifica e operazione testate |
| Codifica alternativa e automa | **OPEN** | non esclusa in generale |
| Hodge anisotropo su 0-forme | **EXACT_CERTIFICATE nel modello** | masse/pesi dichiarati |
| Hodge completo (k\geq1) | **OPEN / CONDITIONAL** | operatori e masse più generali |
| Convergenza al continuo | **OPEN** | servono famiglia di mesh, mappe e stime |
| Dinamica del pallone in Q6 | **OPEN** | encoder, decoder, invarianti e benchmark da costruire |
| Q6 come modello biologico della visione | **HYPOTHESIS / OPEN** | richiede confronto sperimentale |
| Q6 come linguaggio generale della dinamica fisica | **HYPOTHESIS / OPEN** | non segue dai risultati percettivi |

## 12. La narrazione per la presentazione a Baldi

La presentazione può essere raccontata come una dimostrazione progressiva in sei movimenti.

**Primo movimento — organizzare.** Non si parte da 64 etichette arbitrarie. Si parte da due fattori a otto stati e dalla loro struttura prodotto. Le simmetrie distinguono ciò che è algebrico da ciò che è metrico; l'ANOVA fornisce la decomposizione canonica (1+7+7+49).

**Secondo movimento — osservare.** Due occhi non forniscono due copie complete del mondo: forniscono due proiezioni. L'orottero identifica la corrispondenza ideale, Panum la tolleranza, la triangolazione ricostruisce la profondità. Gli operatori rendono esplicito il passaggio dalle immagini alla geometria.

**Terzo movimento — perdere e conservare.** La luce non passa intatta ai coni. Il metamerismo mostra il nucleo dell'operatore spettrale. Le immagini conservano informazione cromatica e spaziale derivata, ma non permettono di risalire univocamente allo spettro originario.

**Quarto movimento — selezionare.** Il campionamento non deve ottimizzare soltanto la densità dei dati: deve rispettare la geometria della fusione. Le coordinate ciclopiche costruiscono la coerenza fra i due canali, pagando un costo di quantizzazione misurato. La codifica delle zone in Q6 resta da rendere canonica.

**Quinto movimento — trasportare.** La struttura discreta non è soltanto una tabella di stati: il complesso cubico e gli operatori Hodge/FEEC trasportano alcune separazioni settoriali. L'anisotropia deve rispettare la fattorizzazione; quella generica può introdurre leakage.

**Sesto movimento — evolvere.** Il pallone introduce il tempo fisico. La domanda non è più soltanto «quale configurazione rappresenta questo dato?», ma «la rappresentazione discreta può seguire l'evoluzione e rispettare i bilanci?». Il benchmark aerodinamico stabilirà se Q6 sia utile anche per la dinamica, oppure se la sua efficacia resti circoscritta alla rappresentazione geometrico-percettiva.

### Formula conclusiva

> La realtà osservabile viene ricostruita attraverso trasformazioni successive fra strutture continue e discrete. La simmetria organizza gli stati possibili; l'accoppiamento definisce le relazioni; la proiezione produce osservazioni; la triangolazione ricostruisce la geometria; il campionamento seleziona configurazioni; l'analisi dei nuclei quantifica l'informazione perduta; gli operatori discreti verificano quali strutture vengono trasportate. Il passo successivo è dinamico: stabilire se la stessa grammatica discreta possa rappresentare l'evoluzione di un sistema fisico misurabile, a partire dal problema del pallone.

## 13. Roadmap operativa successiva

1. **Stabilizzare il dossier percettivo.** Consolidare le fonti e gli audit #1354–#1377 in una bibliografia e in una tabella di dipendenze; uniformare le etichette di stato.
2. **Fissare la codifica ciclopica.** Definire le otto zone, la corrispondenza zona→(\mathbb F_2^3), le simmetrie ammesse e una prova di stabilità sotto perturbazioni.
3. **Esplorare automi alternativi.** Separare riconoscimento delle zone, transduzione e preservazione della legge di gruppo; non riaprire il caso value-based già falsificato.
4. **Chiudere il trasporto FEEC.** Estendere l'audit a (k\geq1), masse non diagonali e stime di convergenza.
5. **Costruire il benchmark del pallone.** Prima B0 balistico, poi drag, Magnus, spin dinamico e impatto. Pubblicare encoder/decoder, dataset, parametri, integratore, invarianti e test di raffinamento.
6. **Confrontare le due catene.** Solo dopo aver definito i rispettivi encoder, verificare se la stessa struttura di settori e gli stessi operatori di trasporto sono utili sia alla catena percettiva sia al benchmark dinamico.

Il criterio di successo non è che ogni fenomeno venga ricondotto a Q6. È che ogni collegamento proposto sia esplicito, riproducibile, falsificabile e accompagnato da un bilancio delle informazioni e degli invarianti.

---

## Riferimenti interni essenziali

- `10_teorema_strutturato.md` — simmetrie e decomposizione ANOVA.
- `11_matrice_accoppiamento_settori.md` — regole di selezione.
- `12_trasporto_feec_sezioni.md` — trasporto del complesso.
- `13_architettura_vieth_muller.md` — geometria binoculare e architettura della presentazione.
- `15_ostruzione_eisenstein_pentagono.md`, `16_zeta15_minkowski.md` — ramo ciclotomico.
- `17_trasporto_anisotropo.md`, `22_hodge_anisotropo_massa.md` — trasporto Hodge.
- `18_mappa_campionamento_q6.md`, `23_campionamento_ottimale.md` — campionamento e zone ciclopiche.
- `21_spettro_luce_q6.md`, `25_informazione_spettrale.md` — catena ottica e metamerismo.
- `24_zeckendorf_automaton.md` — NO-GO circoscritto e alternative.
- `26_tracciabilita_trasversale.md`, `audits/TRACEABILITY_MATRIX.json` — audit incrociato.
- `research/Q6_HIGHER_ORDER_NETWORK_DYNAMICS_PROGRAM.md` — programma dinamico su complessi cubici.
- `research/GSH_Q6_TIME_DEPENDENT_GAUGE_DYNAMICS_2026-12-04.md` — esempio di dinamica gauge a tempo continuo su Q6.
