# Proposta di progetto scientifico
## Monopoli magnetici, stringa di Dirac e strutture discrete: dalla formulazione di Wu–Yang a un programma di coomologia integrale su Q6

**Documento di discussione — dicembre 2026**  
**Proponente:** programma indipendente di ricerca RGS–PRISM–QLG, repository di lavoro fabianleonaressi95/theorem  
**Interlocutore scientifico potenziale:** Pietro Scapolo, a partire dalla tesi *La stringa di Dirac è reale? / Is the monopole Dirac string real?* (Università di Padova, A.A. 2023/2024; relatore Dmitri Sorokin).

> **Natura della proposta.** Questo documento propone un programma di studio e verifica. Non presume adesione, coautorialità o approvazione da parte delle persone citate. I risultati standard sono separati dalle implementazioni da sviluppare e dalle congetture ancora aperte.

## 1. Sintesi

Il progetto intende studiare in modo unitario, ma senza confondere livelli fisici diversi, il problema della carica magnetica e della stringa di Dirac. Il punto di partenza è la formulazione globale del monopolo mediante fibrati U(1), connessioni locali, funzioni di transizione e classe di Chern, nella tradizione Dirac–Wu–Yang.

La domanda principale è: **è possibile costruire una formulazione discreta, verificabile e compatibile con la struttura integrale del monopolo di Dirac, che riproduca la quantizzazione del flusso e le olonomie di gauge, e che possa essere confrontata con un complesso geometrico finito del tipo Q6?**

La proposta si articola in quattro livelli:
1. **Fondazione continua:** ricostruire con convenzioni esplicite la costruzione di Dirac e Wu–Yang, la quantizzazione e il ruolo globale delle funzioni di transizione.
2. **Audit e confronto:** chiarire le questioni di normalizzazione e il dibattito sulla realtà della stringa, inclusi gli argomenti sul momento del campo elettromagnetico.
3. **Discretizzazione topologica:** costruire un modello su complessi cellulari con co-catene intere, classi di coomologia, connessioni discrete e olonomie.
4. **Estensioni fisiche:** valutare, solo dopo la validazione topologica, il collegamento con sistemi dyonici axion–dilaton e con geometrie di campo più complesse.

Il risultato atteso non è la pretesa scoperta di un monopolo fondamentale né una nuova legge elettromagnetica. È una formulazione discreta controllabile che permetta di distinguere una vera classe di flusso quantizzato da una semplice configurazione radiale o da un'analogia geometrica.

## 2. Motivazione scientifica

Il potenziale vettore di un monopolo non può essere rappresentato da un'unica 1-forma liscia e globale su tutta la sfera che circonda la carica, se il flusso è non nullo. La descrizione di Wu–Yang usa due carte e due potenziali locali, regolari in regioni complementari, collegati da una funzione di transizione sul loro overlap.

Il dato globale non è la posizione di una singolarità di gauge, ma la classe topologica del fibrato. Con una normalizzazione fissata, essa è misurata dal primo numero di Chern:
\[
c_1=\frac{q_{\min}}{2\pi}\int_{S^2}F\in\mathbb Z.
\]
La condizione di quantizzazione di Dirac è quindi una condizione di compatibilità globale della fase quantistica con la struttura del fibrato.

Questo rende il problema adatto a un confronto con metodi discreti: la coomologia cellulare, le co-catene intere e le olonomie sono strumenti naturali per codificare dati topologici e di gauge senza affidarsi a una singola rappresentazione locale del potenziale.

## 3. Fondazione matematica: convenzioni di riferimento

Per evitare ambiguità tra unità gaussiane e razionalizzate, il primo task del progetto fissa una convenzione e la mantiene in tutte le derivazioni. In unità \(\hbar=c=1\), adottiamo come riferimento:
\[
\mathbf B=g_m\frac{\hat{\mathbf r}}{r^2},
\qquad
F=g_m\sin\theta\,d\theta\wedge d\phi,
\qquad
\int_{S^2}F=4\pi g_m.
\]

I potenziali di Wu–Yang sono:
\[
A_N=g_m(1-\cos\theta)d\phi,
\qquad
A_S=-g_m(1+\cos\theta)d\phi.
\]
Sull'intersezione:
\[
A_N-A_S=2g_m\,d\phi.
\]
Con derivata covariante \(D=d-iq_{\min}A\), la funzione di transizione è:
\[
t_{NS}(\phi)=e^{i2q_{\min}g_m\phi}.
\]
La sua monovalenza per \(\phi\mapsto\phi+2\pi\) richiede:
\[
2q_{\min}g_m\in\mathbb Z,
\qquad
c_1=\frac{q_{\min}}{2\pi}\int_{S^2}F=2q_{\min}g_m.
\]
Queste formule costituiscono il benchmark continuo. Ogni formula alternativa dovrà essere accompagnata dalla conversione esplicita delle convenzioni.

## 4. Domande scientifiche

### Q1 — Che cosa significa precisamente che la stringa non è osservabile?

Occorre distinguere:
- la singolarità di un particolare potenziale A;
- la curvatura F, che è il campo locale gauge-invariante;
- la funzione di transizione U(1) tra carte;
- la classe di Chern, che contiene l'informazione globale;
- la fase di Wilson e le condizioni che rendono irrilevante lo spostamento della stringa.

La proposta è di formulare il risultato globale in termini di fibrati e transizioni, e di confrontare separatamente le formulazioni con stringa esplicita e quella a patch.

### Q2 — Come si riconciliano le diverse formulazioni del momento del campo?

Il confronto con la letteratura di Gonuguntla e Singleton richiede un calcolo con:
- definizione unica del tensore F;
- trattamento esplicito di eventuali contributi distribuzionali;
- condizioni al contorno e dominio di integrazione dichiarati;
- convenzioni di unità e normalizzazione della carica;
- quantità osservabili e gauge-invarianti chiaramente identificate.

Non si assume in anticipo che una delle posizioni sia corretta. L'obiettivo è produrre un confronto riproducibile, non una conclusione per autorità.

### Q3 — Qual è la struttura discreta minima capace di rappresentare la carica?

Una discretizzazione deve conservare non solo l'identità di chiusura \(D_1D_0=0\), ma anche l'informazione integrale che distingue una classe topologica non banale da una forma esatta reale.

Si dovrà identificare il dominio discreto corretto: un complesso cubico pieno è contrattile e ha \(H^2=0\). Perciò non può ospitare da solo la classe di monopolo desiderata. Occorre un complesso con il nucleo rimosso, una sfera discreta di contorno o una formulazione relativa, con omologia e condizioni al bordo dimostrate.

### Q4 — Che cosa aggiunge il settore axion–dilaton?

In una teoria con
\[
G=e^{-\sigma}*F+aF,
\]
il flusso magnetico è associato a F, mentre il flusso elettrico è associato allo spostamento G. L'assione può modificare la carica elettrica misurata in presenza di flusso magnetico. Per affermare un effetto Witten quantitativo occorre però fissare:
- compattezza del gruppo U(1);
- normalizzazione del termine topologico \(aF\wedge F\);
- periodicità dell'assione;
- carica elettrica minima e reticolo delle cariche;
- convenzioni del pairing di Dirac–Schwinger–Zwanziger.

Questa estensione è subordinata alla soluzione del problema topologico di base.

## 5. Programma di lavoro

### WP1 — Ricostruzione continua e audit delle convenzioni
- Trascrivere in forma coerente la costruzione di Dirac e Wu–Yang.
- Verificare regolarità dei potenziali alle rispettive polarità.
- Calcolare curvatura, flusso, funzione di transizione e numero di Chern.
- Riconciliare tutte le normalizzazioni di carica, flusso e fase di Wilson.
- Ricostruire il calcolo del momento del campo nella formulazione con stringa.

**Deliverable:** nota matematica continua con derivazioni e test simbolici indipendenti.

### WP2 — Confronto critico della stringa di Dirac
- Confrontare la formulazione a stringa con quella a patch.
- Esplicitare il dominio in cui la trasformazione di gauge è definita.
- Distinguere una funzione di gauge locale dalla transizione globale U(1).
- Riprodurre il calcolo del momento elettromagnetico con convenzioni dichiarate.
- Redigere una tabella delle ipotesi e delle conclusioni delle diverse formulazioni.

**Deliverable:** rapporto di confronto, con punti concordanti, differenze di convenzione e questioni ancora controverse.

### WP3 — Modello discreto integrale
- Definire un complesso cellulare tridimensionale con un nucleo rimosso o una costruzione relativa.
- Costruire matrici di incidenza intere e verificare esattamente \(D_{k+1}D_k=0\).
- Calcolare \(H^2(X;\mathbb Z)\), inclusi eventuali gruppi di torsione.
- Rappresentare il flusso come 2-cociclo intero e dimostrare quando non è un cobordo.
- Definire connessioni discrete e funzioni di transizione sui sottocomplessi.
- Calcolare olonomie e confrontarle con il benchmark continuo di Wu–Yang.
- Studiare raffinamento e convergenza, senza assumere che la somiglianza grafica implichi equivalenza topologica.

**Deliverable:** costruzione discreta documentata, codice riproducibile, test esatti e classificazione delle classi di flusso.

### WP4 — Innesto nel programma Q6

Il programma Q6 considera una struttura finita di 64 vertici, 192 spigoli e 240 facce quadrate, con operatori di incidenza già studiati nel complesso reale. Questi dati offrono una base combinatoria utile per sperimentare operatori e olonomie.

Il passaggio nuovo non consiste nel reinterpretare automaticamente i risultati spettrali già disponibili come cariche magnetiche. Consiste nel costruire una versione integrale e topologicamente non banale, scegliendo e giustificando:
- il sottocomplesso o spazio quoziente;
- il nucleo rimosso e la superficie discreta che lo circonda;
- le condizioni al bordo;
- la classe in \(H^2(-;\mathbb Z)\);
- le transizioni U(1) e la normalizzazione della carica.

**Deliverable:** test di esistenza/non-esistenza della classe di monopolo nel dominio Q6 scelto, con dimostrazione e dati riproducibili.

### WP5 — Estensione dyonica axion–dilaton

Solo dopo WP1–WP4:
- fissare l'azione e le convenzioni;
- derivare le equazioni del moto e le cariche di superficie;
- imporre periodicità dell'assione e quantizzazione;
- verificare il pairing DSZ;
- distinguere carica magnetica globale, configurazione dyonica e split-monopole force-free.

**Deliverable:** formulazione condizionale e auditata del settore dyonico, senza identificare il monopolo BZ con un monopolo fondamentale.

## 6. Distinzioni fisiche che il progetto manterrà

| Configurazione | Natura | Non va confusa con |
|---|---|---|
| Monopolo di Dirac | Bundle U(1), flusso e classe di Chern | Una singolarità fisica del potenziale |
| Monopolo di ’t Hooft–Polyakov | Solitone regolare di una teoria non abeliana con Higgs | Il monopolo di Dirac come semplice ansatz |
| Split-monopole Blandford–Znajek | Campo magnetosferico force-free con polarità opposta nei due emisferi e current sheet equatoriale | Una carica magnetica netta |
| Kerr–Newman magneticamente carico | Soluzione di buco nero con parametro di carica magnetica | Una magnetosfera BZ di Kerr neutro |

Lo split-monopole ha flusso netto nullo attraverso una sfera che racchiude entrambi gli emisferi. Il suo studio appartiene alla magnetosfera e alla chiusura delle correnti, non dimostra l'esistenza di una carica magnetica fondamentale.

## 7. Risultati preliminari e stato epistemico

| Elemento | Stato |
|---|---|
| Costruzione continua Dirac–Wu–Yang e quantizzazione con convenzioni fissate | **STANDARD** |
| Interpretazione tramite primo numero di Chern | **STANDARD** |
| Complesso reale Q6 e identità di chiusura delle incidenze | **GIÀ DISPONIBILE nel programma** |
| Classe integrale non banale di monopolo su una variante Q6 | **OPEN** |
| Connessioni e olonomie discrete che convergono alla costruzione di Wu–Yang | **OPEN** |
| Reticolo dyonico axion–dilaton con normalizzazione completa | **CONDITIONAL / DA DERIVARE** |
| Identificazione di split-monopole BZ con carica magnetica fondamentale | **ESCLUSA** |

Non viene rivendicata alcuna nuova predizione sperimentale, né una dimostrazione che Q6 descriva una carica magnetica fisica. Il criterio di successo è matematico: costruzione, classificazione, verifica esatta e confronto con il limite continuo.

## 8. Ruolo possibile di un confronto con Pietro Scapolo

La tesi di Scapolo è un punto di partenza pertinente perché tratta proprio il significato della stringa, la formulazione lagrangiana/hamiltoniana, la quantizzazione e la costruzione di Wu–Yang.

Il contributo richiesto in una prima fase sarebbe circoscritto e non oneroso:
1. un confronto sulle convenzioni e sulla formulazione globale del fibrato;
2. un chiarimento sul rapporto tra descrizione a stringa e descrizione a patch;
3. un'indicazione bibliografica o tecnica sul dibattito relativo al momento del campo;
4. un parere sulla formulazione discreta proposta e sui criteri necessari per non perdere la classe integrale.

Solo se vi fosse interesse reciproco si potrebbe concordare un'attività condivisa più strutturata, definendo contributi, responsabilità e risultati attesi. Nessuna collaborazione o coautorialità è presupposta.

## 9. Risultati attesi e criteri di successo

Il progetto sarà considerato riuscito se produce:
1. una derivazione continua coerente, con tutte le normalizzazioni esplicite;
2. una spiegazione globale della stringa in termini di patch, transizioni e Chern class;
3. un confronto riproducibile delle formulazioni del momento del campo;
4. un complesso discreto integrale nel quale la classe di flusso sia calcolata e classificata;
5. una verifica di convergenza verso il benchmark continuo;
6. un risultato negativo altrettanto utile qualora la topologia della struttura Q6 scelta impedisca una classe non banale.

Un'ostruzione dimostrata è un risultato matematico, non un fallimento da mascherare.

## 10. Bibliografia essenziale

1. P. A. M. Dirac, “Quantised Singularities in the Electromagnetic Field,” *Proceedings of the Royal Society A* **133** (1931), 60–72.
2. P. A. M. Dirac, “The Theory of Magnetic Poles,” *Physical Review* **74** (1948), 817–830.
3. T. T. Wu and C. N. Yang, “Concept of Nonintegrable Phase Factors and Global Formulation of Gauge Fields,” *Physical Review D* **12** (1975), 3845–3857.
4. S. M. Gonuguntla and D. Singleton, “Field momentum and the reality of the Dirac string,” *Physical Review D* **108** (2023), 075005.
5. S. M. Gonuguntla and D. Singleton, “Revisiting the Wu–Yang approach to magnetic charge,” arXiv:2308.14706 (2023).
6. P. Scapolo, *La stringa di Dirac è reale? / Is the monopole Dirac string real?*, tesi di laurea, Università degli Studi di Padova, A.A. 2023/2024, relatore D. Sorokin. https://thesis.unipd.it/handle/20.500.12608/64687
7. J. D. Jackson, *Classical Electrodynamics*, 3rd ed., Wiley (1998), per le convenzioni elettromagnetiche classiche.
8. M. Nakahara, *Geometry, Topology and Physics*, 2nd ed., Taylor & Francis (2003), per fibrati, connessioni e classi caratteristiche.

## 11. Appendice — benchmark continuo minimo

Il test di riferimento deve riprodurre:
\[
dA_N=dA_S=F,
\qquad
A_N-A_S=d(2g_m\phi),
\]
\[
\int_{S^2}F=4\pi g_m,
\qquad
\frac{q_{\min}}{2\pi}\int_{S^2}F=2q_{\min}g_m\in\mathbb Z.
\]

La costruzione discreta dovrà riprodurre questi quattro dati in forma combinatoria: curvatura come 2-cociclo, integrità del flusso, transizione come dato U(1) sull'overlap e olonomia coerente. Non basterà verificare numericamente \(D_1D_0=0\) su coefficienti reali.

**Versione:** 0.1 — proposta per discussione scientifica.  
**Stato:** documento di progetto; nessuna collaborazione esterna ancora concordata.
