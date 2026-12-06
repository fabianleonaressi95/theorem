# Dossier scientifico di presentazione
## Risultati matematici verificati, programma sui monopoli magnetici e rete di interlocuzione scientifica

**Responsabile:** Fabian Leo Naressi — ricercatore indipendente  
**Programma:** RGS–PRISM–Q6 / QLG  
**Data di aggiornamento:** 6 dicembre 2026

Repository principale: https://github.com/fabianleonaressi95/theorem  
Monografia di riferimento: https://zenodo.org/records/24874186  
Proposta specifica sui monopoli: [DIRAC_MONOPOLE_Q6_RESEARCH_PROPOSAL_IT.md](DIRAC_MONOPOLE_Q6_RESEARCH_PROPOSAL_IT.md)  
Audit della tesi di Pietro Scapolo: [SCAPOLO_DIRAC_STRING_THESIS_AUDIT.md](SCAPOLO_DIRAC_STRING_THESIS_AUDIT.md)

---

## 1. Scopo del documento

Questo dossier presenta in modo verificabile:

1. i risultati matematici e computazionali già ottenuti nel programma RGS–PRISM–Q6;
2. il loro effettivo grado di validazione;
3. il modo in cui tali risultati possono sostenere un programma di ricerca sui monopoli magnetici, sulla stringa di Dirac e sulla coomologia integrale discreta;
4. i professori e ricercatori già contattati, distinguendo le disponibilità esplicite dalle semplici comunicazioni inviate e dai riscontri negativi o circoscritti.

Il progetto non sostiene di aver scoperto un monopolo magnetico fisico, né di aver derivato una nuova legge elettromagnetica. Il contributo già disponibile è matematico e computazionale: complessi discreti finiti, operatori di incidenza, identità cochain, risultati spettrali esatti e procedure di verifica riproducibili. La questione fisica/topologica ancora da affrontare è se e in quali condizioni queste strutture possano rappresentare classi di Chern e cariche magnetiche quantizzate.

## 2. Risultati matematici già ottenuti

### 2.1 Complesso discreto Q6 e identità di coomologia

È stata costruita e analizzata una struttura combinatoria Q6 a 64 vertici, 192 archi e 240 quadrati. Le matrici di incidenza del complesso sono:

- (D_0\in\mathbb Z^{192\times64}), operatore discreto sui vertici;
- (D_1\in\mathbb Z^{240\times192}), operatore discreto sugli archi.

L’identità fondamentale verificata esattamente è

\[
D_1D_0=0.
\]

Questa identità non è un controllo approssimato: discende dalla struttura di incidenza e formalizza il fatto che il cobordo applicato due volte è nullo. Essa costituisce la base algebrica per sviluppare un modello di campi discreti, curvature e vincoli di gauge.

Per il 2-scheletro sono stati inoltre determinati i ranghi e i numeri di Betti: \(\operatorname{rank}D_0=63\), \(\operatorname{rank}D_1=129\), rango ciclico \(129\), e numeri di Betti \((b_0,b_1,b_2)=(1,0,111)\). In particolare, il secondo gruppo di omologia reale ha rango 111 per il 2-scheletro considerato. È essenziale distinguere il 2-scheletro dal cubo completo: il completamento con tutte le celle di dimensione superiore cambia la topologia e rende il cubo completo contrattile. Per la ricerca sui monopoli sarà quindi necessario specificare esplicitamente il complesso, il sottocomplesso rimosso o relativo, oppure la superficie discreta chiusa sulla quale si valuta la classe di flusso.

**Stato:** identità algebrica esatta; struttura combinatoria verificata; interpretazione come modello fisico di gauge ancora da costruire.

### 2.2 Spettro esatto dell’operatore Q6

Per l’operatore

\[
K=D_1^{\mathsf T}D_1
\]

è stato ottenuto e verificato lo spettro esatto, con autovalori interi e molteplicità determinate dalla costruzione combinatoria. È stata inoltre dimostrata la relazione di fattorizzazione

\[
S_K=\frac{S}{12},
\]

nel quadro operatoriale documentato nel repository: la relazione deriva dalla struttura del proiettore coesatto e non da un adattamento numerico dei valori spettrali.

Un problema distinto — il meccanismo che dovrebbe spiegare il valore del covolume quadratico \(192^2\) dell’immagine del proiettore — resta aperto e non viene presentato come teorema.

**Stato:** spettro esatto e fattorizzazione dimostrata; interpretazione del covolume ancora aperta.

### 2.3 Spettro del Laplaciano di bandiera H3

È stato preparato il certificato dello spettro esatto del Laplaciano di bandiera H3 e dell’operatore quadratico associato, su una matrice di dimensione \(120\times120\). La costruzione di gruppo usa tre generatori involutivi.

Il lavoro è documentato nella PR #1039:

https://github.com/fabianleonaressi95/theorem/pull/1039

Il risultato è rilevante perché fornisce un esempio concreto di passaggio da una struttura di simmetria finita a un operatore discreto il cui spettro può essere trattato esattamente, senza affidarsi a una sola diagonalizzazione numerica in virgola mobile.

**Stato:** certificazione spettrale esatta documentata nella PR; non viene qui attribuita alcuna conseguenza fisica non dimostrata.

### 2.4 Geometria spettrale dello spazio di Poincaré (S^3/2I)

È stata ricostruita la serie di Molien corretta per il gruppo icosaedrale binario (2I):

\[
M(t)=\frac{1+t^{30}}{(1-t^{12})(1-t^{20})}
=\frac{1-t^{60}}{(1-t^{12})(1-t^{20})(1-t^{30})}.
\]

I gradi fondamentali degli invarianti sono 12, 20 e 30, con una relazione al grado 60. Per il Laplaciano scalare sulla sfera unitaria (S^3), gli autovalori sono

\[
\lambda_\ell=\ell(\ell+2).
\]

Se (a_\ell=[t^\ell]M(t)), la molteplicità sul quoziente è

\[
r_\ell=(\ell+1)a_\ell.
\]

Ne segue che il primo autovalore scalare positivo ammesso sul quoziente è \(168\), con molteplicità \(13\).

Questo risultato fornisce dati spettrali esatti e indipendenti per lo studio delle simmetrie icosaedrali. Non dimostra, da solo, una derivazione della costante di struttura fine né una corrispondenza automatica fra i gradi invarianti 12, 20, 30 e gli esponenti 2, 3, 5 presenti in alcune formule di risonanza.

**Stato:** risultato matematico esatto; collegamento con la costante di struttura fine ancora da dimostrare.

### 2.5 Raffinamenti Whitney e compatibilità discreta

Sono state costruite mappe di prolungamento Whitney annidate per raffinamenti con rapporto intero tra i livelli. I controlli documentati mostrano:

- il passaggio (1\to2) riproduce il costruttore precedente;
- il passaggio (2\to4) soddisfa esattamente, a livello algebrico, la relazione di commutazione prevista;
- le isometrie di massa risultano verificate con residui dell’ordine di (2\times10^{-16});
- il passaggio (2\to3) non è annidato nella costruzione adottata, perché il rapporto dei livelli non è intero.

È stato inoltre formalizzato un lemma sui difetti dei prolungamenti e sono stati eseguiti test numerici dedicati. Questi risultati non equivalgono a una dimostrazione generale di convergenza di Mosco per geometrie curve: compattezza uniforme e convergenza completa nel caso curvo restano questioni da risolvere.

**Stato:** identità di commutazione e isometrie verificate per i casi annidati documentati; convergenza generale nel caso curvo aperta.

### 2.6 Risultati di calcolo riproducibile e benchmark fisici controllati

Nel ramo di lavoro sulla fisica matematica sono stati eseguiti benchmark separati per il trasporto della polarizzazione in geometria di Kerr e per il monopolo di Michel nella regione asintotica.

Nel benchmark di polarizzazione di Kerr sono stati controllati numericamente i vincoli cinematici e di base di polarizzazione: norma del quadrivettore d’onda, ortogonalità tra onda e polarizzazione e ortonormalità della base di schermo hanno residui massimi rispettivamente dell’ordine di (10^{-8}). Il modello usa una sorgente emissiva prescritta e non è una simulazione GRMHD autoconsistente.

Nel benchmark asintotico di Michel, le espressioni del campo soddisfano i controlli locali di force-free, (E\cdot B=0) e dominanza magnetica (B^2-E^2>0), sulla griglia campionata. Si tratta di una soluzione monopolo di Michel in spazio asintoticamente piatto, con la velocità angolare parametrizzata tramite lo spin di Kerr: non è una soluzione globale di Blandford–Znajek in Kerr e non include la soluzione completa dell’equazione di Grad–Shafranov.

Questi benchmark dimostrano la capacità di costruire e verificare modelli controllati; non costituiscono una prova osservativa di monopoli magnetici.

## 3. Collegamento tecnico con il programma sui monopoli

Il programma sui monopoli parte da una distinzione fondamentale: il monopolo di Dirac è descritto da un fibrato principale (U(1)) non banale, mentre la stringa di Dirac dipende dalla scelta di una carta o di una rappresentazione del potenziale. La formulazione di Wu–Yang consente di descrivere il campo mediante potenziali locali regolari su due carte.

Fissando la convenzione

\[
\mathbf B=g_m\frac{\hat r}{r^2},\qquad
F=g_m\sin\theta\,d\theta\wedge d\phi,
\]

si ha

\[
\int_{S^2}F=4\pi g_m.
\]

I potenziali sulle carte nord e sud sono

\[
A_N=g_m(1-\cos\theta)d\phi,\qquad
A_S=-g_m(1+\cos\theta)d\phi.
\]

La funzione di transizione sul sovrapposto deve essere ben definita come elemento di (U(1)). Con carica elettrica minima (q_{\min}), la condizione di integrità del primo numero di Chern è

\[
c_1=\frac{q_{\min}}{2\pi}\int_{S^2}F
=2q_{\min}g_m\in\mathbb Z.
\]

Il risultato Q6 utile a questo programma non è una pretesa identificazione immediata del monopolo con una configurazione a 64 stati. È la disponibilità di un complesso finito con operatori di cobordo espliciti, identità esatte e strumenti spettrali già testati. Il lavoro da svolgere è tradurre il dato continuo del fibrato (U(1)) in dati discreti **integrali**, costruire cocicli a valori interi o transizioni (U(1)), definire una superficie discreta chiusa e verificare la classe di coomologia corrispondente.

La sola identità reale (D_1D_0=0), o la sola chiusura di una 2-forma discreta, non basta a dimostrare la quantizzazione magnetica. Occorrono la struttura integrale, la classe di coomologia appropriata e la normalizzazione fisica della carica.

### Obiettivi verificabili del progetto

1. Ricostruire la normalizzazione Dirac–Wu–Yang e confrontarla con la tesi di Scapolo, segnalando e verificando ogni discrepanza tipografica o convenzionale.
2. Definire un complesso cellulare integrale e una superficie discreta chiusa che possa rappresentare la sfera di misura.
3. Calcolare (H^2(X;\mathbb Z)), inclusi eventuali contributi di torsione, e identificare le classi ammissibili.
4. Costruire cocicli e funzioni di transizione discrete e verificare l’invarianza rispetto a raffinamenti compatibili.
5. Stabilire se Q6 supporti una classe di Chern non banale nel complesso effettivamente scelto. Un esito negativo sarebbe un risultato matematico utile, non un fallimento da nascondere.

## 4. Interlocutori scientifici: disponibilità documentata

La tabella seguente distingue le risposte effettivamente ricevute dalle semplici email inviate. La disponibilità è riferita al tema per cui è stata espressa e non deve essere interpretata come adesione automatica al progetto sui monopoli.

### 4.1 Disponibilità o collaborazione esplicitamente manifestata

| Ricercatore | Affiliazione / ambito | Riscontro documentato | Stato corretto |
|---|---|---|---|
| **Stergios Pellis** | University of Ioannina; funzioni di Pellis, Golden Spheres Resonance, geometria e spettri | Ha risposto in modo articolato alle questioni matematiche, ha definito interessante l’intersezione con RGS–PSU–PRISM, ha richiesto note tecniche e dichiarato di essere lieto di proseguire lo scambio e, se possibile, organizzare una videoconferenza. Nella corrispondenza successiva ha espresso apprezzamento per il dossier e interesse per una collaborazione scientifica seria. | **Collaborazione scientifica già avviata sul piano della corrispondenza; disponibilità esplicita a proseguire.** Non attribuire a Pellis un’approvazione dei risultati fisici o del progetto monopoli senza una valutazione specifica. |
| **Marco Morandotti** | Politecnico di Torino, Dipartimento di Scienze Matematiche; calcolo delle variazioni, deformazioni e difetti | Ha risposto proponendo un incontro Zoom di 45–60 minuti per sabato 21 novembre 2026 alle 14:00; l’incontro è stato confermato per email. | **Disponibilità esplicita e appuntamento concordato.** La corrispondenza consultata documenta la fissazione dell’incontro, non il suo esito né una collaborazione formalizzata. |
| **Heike Bielek** | In2Infinity / Da Vinci School; geometria e Jitterbug esteso | Ha scritto: “I’ll be open to have a conversation with you” e ha aggiunto che Colin Power potrebbe eventualmente partecipare. Ha chiesto di concordare data e orario; il successivo messaggio ha proposto di organizzare il confronto tenendo conto del fuso orario con lo Sri Lanka. | **Disponibilità esplicita a una conversazione; data non ancora fissata nella corrispondenza verificata.** |
| **Sharon Hammes-Schiffer** | Princeton University, Department of Chemistry; chimica teorica e PCET | Dopo aver richiesto informazioni sull’affiliazione, ha effettivamente condiviso un archivio di dati per il sistema Y730/Y731 di E. coli RNR: dati WHAM, codice di ripesatura ZPE, differenze energetiche DFT/NEO-DFT, coordinate di reazione e valori energetici. | **Collaborazione documentale concreta su un progetto distinto di chimica computazionale.** È stato fornito un dataset; non risulta una disponibilità specifica sul progetto monopoli. |

### 4.2 Contatti scientifici recenti: riscontro non ancora documentato

Le seguenti persone sono state contattate con quesiti tecnici specifici. Le email risultano inviate, ma nella corrispondenza verificata al 6 dicembre 2026 non è presente una risposta che autorizzi a dichiararle disponibili:

| Ricercatore | Affiliazione / competenza | Tema sottoposto |
|---|---|---|
| **Douglas N. Arnold** | University of Minnesota; FEEC e analisi numerica | Geometria tridimensionale e meccanica della rete di cuciture del pallone da calcio; modello shell–rete e formulazione variazionale. |
| **Anil N. Hirani** | University of Illinois Urbana-Champaign; discrete exterior calculus | Complesso delle cuciture, operatori di incidenza e distinzione tra topologia intrinseca e immersione nello spazio. |
| **Ari Stern** | Washington University in St. Louis; FEEC e discretizzazioni structure-preserving | Modello discreto della rete di cuciture e proprietà geometriche/meccaniche. |
| **Robert Connelly** | Cornell University; rigidità e flessibilità dei poliedri | Condizioni di compatibilità e rigidità per trasformazioni geometriche di configurazioni poliedriche. |
| **Marcos Craizer** | PUC-Rio; geometria differenziale affine e discreta | Deformazioni discrete, corrispondenze tra vertici e vincoli geometrici. |
| **Gökhan Kiper** | İzmir Institute of Technology; meccanismi e cinematica poliedrica | Realizzabilità e cinematica delle configurazioni Jitterbug. Ha risposto suggerendo riferimenti bibliografici, ma ha precisato di non comprendere il quadro Q6 così come presentato. |

Questi contatti sono pertinenti a rami matematici del programma più ampio. Non vanno presentati come membri di un gruppo di ricerca né come collaboratori già acquisiti.

### 4.3 Riscontri ricevuti ma non classificabili come disponibilità

| Ricercatore | Riscontro |
|---|---|
| **Andrea Moiola** — Università di Pavia | Ha fornito osservazioni tecniche e riferimenti su DG, mesh generali e FEEC, ma ha giudicato inizialmente troppo vaga la formulazione del quesito. È un riscontro scientifico utile, non una disponibilità a collaborare. |
| **Ralf Hiptmair** — ETH Zürich | Ha risposto che il tema della convergenza di Mosco curva era fuori dalla sua competenza principale; in una comunicazione successiva ha indicato di essere in pensione. |
| **Ragnar Winther** — University of Oslo | Ha risposto di essere in pensione. |
| **Valeria Chiadò Piat** — Politecnico di Torino | Sono documentate interlocuzioni su un altro ramo del programma, ma non una risposta positiva o un appuntamento verificabile nel materiale qui consultato. |
| **Luca Lussardi** — Politecnico di Torino | È documentata una precedente corrispondenza; non viene qui attribuita una disponibilità specifica senza un riscontro esplicito verificato. |
| **Alessandro Lucantonio** — Aarhus University | Risulta un contatto email sul programma di meccanica computazionale; non viene qui attribuita una disponibilità specifica senza risposta positiva documentata. |

### 4.4 Contatti da non dichiarare ancora acquisiti per il progetto sui monopoli

**Pietro Scapolo** è l’autore della tesi *La stringa di Dirac è reale? / Is the monopole Dirac string real?*, Università di Padova, anno accademico 2023/2024, relatore Dmitri Sorokin. La tesi è stata individuata e sottoposta ad audit preliminare. Nella corrispondenza consultata non risulta ancora un contatto diretto con Scapolo né con Sorokin per questo progetto. Sono quindi interlocutori potenziali, non collaboratori già disponibili.

Riferimenti:
- Tesi: https://thesis.unipd.it/handle/20.500.12608/64687
- Profilo: https://www.epicx-lab.com/pietro-scapolo.html

## 5. Organizzazione proposta della collaborazione

La proposta è di mantenere il lavoro circoscritto, verificabile e suddiviso in pacchetti:

- **WP1 — Audit continuo:** convenzioni, potenziali locali, funzione di transizione, flusso e numero di Chern.
- **WP2 — Modello integrale discreto:** coomologia cellulare a coefficienti interi, cocicli, olonomie e classi di transizione.
- **WP3 — Realizzazione su Q6:** scelta del complesso e della superficie discreta, calcolo della coomologia e test di raffinamento.
- **WP4 — Confronto critico:** stringa di Dirac, descrizione di Wu–Yang, formulazioni alternative del momento angolare di campo e limiti delle interpretazioni.
- **WP5 — Estensioni:** eventuale accoppiamento assione–dilatone solo dopo aver fissato topologia, normalizzazioni e reticolo delle cariche.

Il contributo richiesto agli interlocutori non è un’approvazione generale del programma. È una valutazione critica di problemi matematici definiti: coomologia integrale, compatibilità dei cocicli, realizzabilità geometrica, stabilità e significato delle condizioni di quantizzazione.

## 6. Risultati attesi e criteri di successo

Il progetto sarà considerato riuscito se produrrà almeno uno dei seguenti risultati:

1. una costruzione discreta rigorosa di una classe di Chern non banale, con quantizzazione del flusso dimostrata;
2. un teorema di invarianza della classe integrale sotto una famiglia esplicita di raffinamenti;
3. una dimostrazione di impossibilità per una specifica scelta di Q6, che identifichi con precisione l’ostacolo topologico;
4. una classificazione delle condizioni necessarie affinché un complesso discreto rappresenti correttamente il fibrato (U(1)) del monopolo di Dirac.

Non costituiscono criteri di successo la sola vicinanza numerica a una costante fisica, la somiglianza visiva tra poliedri o la presenza di una forma chiusa senza una dimostrazione della sua classe integrale.

## 7. Stato complessivo e richiesta scientifica

Il programma dispone già di risultati matematici concreti: complessi finiti espliciti, identità di incidenza esatte, fattorizzazioni spettrali dimostrate, certificazioni di spettri finiti, dati esatti sul quoziente icosaedrale e verifiche riproducibili dei raffinamenti discreti.

Il passaggio ancora da compiere è specifico: utilizzare queste strutture per costruire e classificare dati di gauge (U(1)) a coefficienti integrali, verificando se possano sostenere una classe di Chern non nulla e una quantizzazione del flusso magnetico.

La richiesta rivolta alla comunità scientifica è pertanto una collaborazione critica e circoscritta su un problema matematico definito, non un riconoscimento anticipato di una nuova teoria fisica.

---

## Riferimenti di progetto

- Repository principale: https://github.com/fabianleonaressi95/theorem
- Monografia RGS–PRISM–Q6: https://zenodo.org/records/24874186
- PR #1039 — certificazione dello spettro del Laplaciano di bandiera H3: https://github.com/fabianleonaressi95/theorem/pull/1039
- PR #1048 — audit della tesi di Scapolo e proposta sui monopoli: https://github.com/fabianleonaressi95/theorem/pull/1048
- Tesi di Pietro Scapolo: https://thesis.unipd.it/handle/20.500.12608/64687

**Nota epistemica:** le etichette “esatto”, “dimostrato”, “verificato numericamente”, “condizionale” e “aperto” si riferiscono ai singoli risultati descritti e non si trasferiscono automaticamente alle interpretazioni fisiche del programma.
