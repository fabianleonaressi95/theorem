# D3–D4: spazio-tempo di Minkowski e costruzioni cut-and-project

**Versione:** 1.0  
**Data:** 2026-12-15  
**Stato:** SPECIFICA MATEMATICA E PROGRAMMA DI RICERCA — non nuova teoria gravitazionale  
**Documento padre:** `PHYSICS_METAPHYSICS_D1_D6_Q6_ARCHITECTURE.md`  
**Fondazioni:** `FOUNDATIONS_AXIOMS_D0_D3.md`

## 0. Obiettivo e separazione dei formalismi

Questo documento sviluppa due strutture che devono essere tenute distinte ma che possono dialogare:

1. **Minkowski:** geometria lorentziana dello spazio-tempo fisico relativistico, con struttura causale.
2. **Cut-and-project:** costruzione geometrica discreta ottenuta proiettando un reticolo di uno spazio ambiente su uno spazio fisico, selezionando i punti mediante una finestra nello spazio interno.

Il cut-and-project standard è formulato in uno spazio euclideo ambiente. Non è automaticamente una proiezione nello spazio-tempo di Minkowski. L'identificazione dello spazio interno con il tempo, con una dimensione nascosta, con D5 o D6 richiederebbe una struttura e una dimostrazione aggiuntive.

La relazione proposta in questa ricerca è quindi una **interfaccia tra geometria continua e codifica discreta**, non un'identità tra i due formalismi.

## 1. D3: dal piano affine allo spazio affine

Sia (A) uno spazio affine reale tridimensionale modellato su (V\cong\mathbb R^3). Senza un prodotto interno, (A) consente di definire rette, piani, parallelismo e combinazioni affini, ma non lunghezze o angoli.

Scegliendo un prodotto interno positivo definito (h) su (V), si ottiene una geometria euclidea spaziale:

\[
h:V\times V\to\mathbb R,\qquad h(v,v)>0\quad(v\ne0).
\]

La distanza è (d(p,q)=\sqrt{h(\overrightarrow{pq},\overrightarrow{pq})}). La scelta di (h) è una struttura aggiunta; non è conseguenza della sola dimensione affine 3.

## 2. D4: varietà spazio-temporale lorentziana

### 2.1 Definizione

Uno spazio-tempo relativistico classico è modellato da una varietà differenziabile quadridimensionale (M), dotata di una metrica lorentziana (g) di segnatura ((-+++)) (convenzione qui adottata):

\[
(M,g),\qquad \dim M=4,\qquad \operatorname{sign}(g)=(-,+,+,+).
\]

In coordinate inerziali di Minkowski:

\[
ds^2=g_{\mu\nu}dx^\mu dx^\nu
=-c^2dt^2+dx^2+dy^2+dz^2.
\]

La coordinata temporale non è una quarta direzione euclidea: il segno distinto della metrica determina la struttura causale.

### 2.2 Intervallo e classificazione causale

Per una separazione infinitesima o, in Minkowski, tra eventi:

\[
\Delta s^2=-c^2\Delta t^2+\Delta x^2+\Delta y^2+\Delta z^2.
\]

- **timelike:** (\Delta s^2<0);
- **null/lightlike:** (\Delta s^2=0);
- **spacelike:** (\Delta s^2>0).

Il cono di luce separa le direzioni causalmente accessibili da quelle non accessibili a un osservatore/ evento secondo la struttura lorentziana. La scelta del verso futuro richiede un'orientazione temporale (time orientation), ulteriore struttura globale.

Per una curva (\gamma(\lambda)), il carattere causale è determinato da (g(\dot\gamma,\dot\gamma)). Per una curva timelike parametrizzata dal tempo proprio (\tau):

\[
c^2d\tau^2=-ds^2
\]

con la convenzione ((-+++)).

### 2.3 Trasformazioni di Lorentz

Le trasformazioni lineari inerziali che preservano la forma quadratica di Minkowski appartengono al gruppo di Lorentz:

\[
\Lambda^T\eta\Lambda=\eta,
\qquad
\eta=\operatorname{diag}(-1,1,1,1).
\]

Le trasformazioni di Lorentz preservano l'intervallo e i coni di luce, non le coordinate temporali e spaziali separatamente. Le trasformazioni di Poincaré aggiungono le traslazioni.

### 2.4 Dalla relatività speciale alla geometria curva

Minkowski è il modello piatto. In relatività generale la metrica (g_{\mu\nu}(x)) può variare con la posizione e la curvatura è descritta dalla connessione e dal tensore di Riemann. Le equazioni di Einstein, nella convenzione usuale, sono:

\[
G_{\mu\nu}+\Lambda g_{\mu\nu}
=\frac{8\pi G}{c^4}T_{\mu\nu}.
\]

Questa equazione è una legge fisica del modello relativistico generale, non una conseguenza degli assiomi D0–D3. Richiede il principio fisico di accoppiamento tra geometria e tensore energia-impulso.

## 3. D3 e D4: che cosa viene mantenuto e che cosa cambia

| Struttura | D3 euclideo | D4 Minkowski |
|---|---|---|
| Dimensione | 3 | 4 |
| Metrica | positiva definita | lorentziana |
| Norma | positiva per ogni vettore non nullo | può essere positiva, negativa o nulla |
| Causalità | non intrinseca | definita dai coni di luce |
| Simmetrie lineari | ortogonali (O(3)) | Lorentz (O(1,3)) |
| Invariante fondamentale | distanza euclidea | intervallo lorentziano |
| Interpretazione | spazio | spazio-tempo |

Una sezione spaziale a tempo costante in coordinate inerziali di Minkowski eredita la metrica euclidea (dx^2+dy^2+dz^2). Questa è una struttura indotta nel caso standard; in uno spazio-tempo generale, la geometria delle ipersuperfici spaziali dipende dalla foliazione scelta.

## 4. Cut-and-project: definizione standard

### 4.1 Spazio ambiente e decomposizione

Sia (E=\mathbb R^N) uno spazio euclideo ambiente, con decomposizione ortogonale:

\[
E=E_{\parallel}\oplus E_{\perp},
\qquad
\dim E_{\parallel}=d,
\qquad
\dim E_{\perp}=N-d.
\]

Le proiezioni ortogonali sono:

\[
\pi_{\parallel}:E\to E_{\parallel},
\qquad
\pi_{\perp}:E\to E_{\perp}.
\]

Sia (\Gamma\subset E) un reticolo pieno (lattice) di rango (N), e sia (W\subset E_{\perp}) una finestra, tipicamente compatta e con interno non vuoto.

### 4.2 Insieme modello

Il modello cut-and-project associato è:

\[
\boxed{
\Lambda(W)=
\{\pi_{\parallel}(\gamma):
\gamma\in\Gamma,\;
\pi_{\perp}(\gamma)\in W\}.
}
\]

La proiezione fisica seleziona le posizioni; la proiezione interna decide quali punti del reticolo vengono ammessi dalla finestra.

Condizioni standard importanti:
- (\pi_{\parallel}|_{\Gamma}) è iniettiva, per evitare collisioni di punti reticolari distinti nella proiezione fisica;
- (\pi_{\perp}(\Gamma)) è densa in (E_{\perp}), condizione tipica per ottenere insiemi modello non periodici;
- per un modello set regolare, (W) è compatta, è la chiusura del proprio interno e il suo bordo ha misura di Haar nulla.

La scelta di finestra aperta/chiusa e il trattamento dei punti sul bordo vanno dichiarati. Le proprietà di uniformità, ripetitività e diffrazione richiedono ipotesi ulteriori e non sono tutte automatiche dalla formula.

### 4.3 Interpretazione

Il cut-and-project produce insiemi discreti e spesso aperiodici nello spazio fisico, pur partendo da un reticolo periodico in uno spazio di dimensione superiore. Il termine «proiezione» qui ha un significato matematico preciso: non è una metafora dell'osservazione ottica né la mappa di misura D6.

La finestra interna è un criterio di selezione geometrica. Non è, senza ulteriori postulati, una variabile temporale, una memoria, una coscienza o un campo fisico nascosto.

## 5. Esempio canonico: catena di Fibonacci

Un esempio illustrativo in (E=\mathbb R^2) parte da un reticolo quadrato (\Gamma=\mathbb Z^2), scegliendo due direzioni non commensurabili come spazio fisico e interno. Una finestra intervallare nello spazio interno seleziona i punti del reticolo le cui coordinate interne cadono nell'intervallo; la proiezione dei punti selezionati sulla retta fisica genera una catena di punti con due spaziature, che nel caso canonico possono essere associate a lunghezze in rapporto aureo.

Per evitare ambiguità, la costruzione effettiva deve dichiarare:
- i versori unitari (e_{\parallel},e_{\perp});
- la convenzione di proiezione;
- la finestra (W) e la sua traslazione;
- la regola per i punti di bordo;
- la normalizzazione delle lunghezze.

Il rapporto aureo non è prodotto da qualsiasi finestra o qualsiasi orientazione: è legato alla scelta specifica della pendenza irrazionale/rotazione e della finestra canonica.

## 6. Interfaccia possibile tra Minkowski e cut-and-project

I due formalismi possono essere messi in relazione in più modi, ma nessuno è automatico.

### Opzione A — reticolo spaziale su una sezione temporale

Si fissa una foliazione o una sezione spaziale (\Sigma_t\) dello spazio-tempo. Su una rappresentazione spaziale euclidea di (\Sigma_t) si costruisce un cut-and-project:

\[
\Lambda_t(W)\subset\Sigma_t.
\]

La dipendenza da (t) può essere introdotta da una famiglia di finestre (W_t), da una deformazione del reticolo o da una dinamica esplicita. Senza una legge per (W_t) o per il reticolo, la sequenza di insiemi è solo una famiglia cinematica, non una dinamica fisica.

### Opzione B — campionamento discreto di campi continui

Un campo fisico (\Phi(x,t)) può essere campionato sui punti di un insieme modello:

\[
D_t=\{\Phi(x,t):x\in\Lambda_t(W)\}.
\]

Questo definisce un operatore di campionamento. Per ricostruire il campo servono condizioni su regolarità, densità di campionamento, banda/spettro e geometria dei punti. Non ogni insieme cut-and-project è automaticamente un campionamento stabile o completo.

### Opzione C — embedding in uno spazio-tempo di dimensione superiore

Si potrebbe postulare un ambiente (\mathcal E\) con una forma bilineare e una decomposizione in sottospazi, uno dei quali ha firma lorentziana. Questo è un nuovo modello, non il cut-and-project euclideo standard. Occorre definire:
- firma della forma bilineare;
- reticolo compatibile con tale struttura;
- proiezioni e loro continuità;
- causalità sul sottospazio fisico;
- dinamica e osservabili;
- condizioni che evitino instabilità o direzioni temporali multiple.

Non si deve trasferire la formula euclidea standard in un ambiente lorentziano senza dimostrare che la costruzione è matematicamente ben definita.

## 7. Collegamento prudente con Q6 e con D5–D6

Q6 può essere studiato come codifica finita o quantizzatore applicato a:
- configurazioni di campi campionati su (\Lambda(W));
- classi di simmetria del pattern;
- coppie di osservazioni o canali;
- stati di un automa dinamico definito separatamente.

Per esempio, una mappa candidata sarebbe:

\[
\mathcal C:\;\mathcal D(\Lambda(W))\to T\times T,
\qquad |T|=8.
\]

Ma la definizione di tale mappa, la sua stabilità e la sua capacità predittiva sono problemi empirici e computazionali distinti. La decomposizione (64=1+7+7+49) rimane un fatto lineare esatto sullo spazio delle funzioni su (T\times T); non è una conseguenza automatica del cut-and-project.

D5 può descrivere il campo luminoso o elettromagnetico che viene valutato/campionato; D6 può descrivere il rivelatore e la mappa che converte l'interazione in dati. Il pattern cut-and-project può definire una griglia o un insieme di campionamento, ma non sostituisce né la propagazione né la misura.

## 8. Programma di verifica computazionale

### Test CP-1 — geometria esatta
- scegliere (N,d,\Gamma,E_{\parallel},E_{\perp},W);
- verificare rango e base del reticolo;
- verificare l'iniettività della proiezione fisica sul sottoinsieme finito enumerato;
- enumerare i punti ammessi e conservare coordinate fisiche/interne;
- trattare esplicitamente i punti sul bordo.

### Test CP-2 — periodicità e statistiche
- verificare se esistono periodi non banali nel campione;
- distinguere periodicità del campione finito da aperiodicità matematica dell'insieme infinito;
- misurare distribuzioni di spaziature e autocorrelazioni;
- non inferire diffrazione pura-point da un grafico finito.

### Test CP-3 — campionamento di campi
- definire un campo sintetico con spettro noto;
- campionarlo su reticolo regolare e su model set;
- confrontare errore di ricostruzione e stabilità rispetto a rumore;
- variare finestra, orientazione, densità e banda;
- confrontare con baseline e split indipendenti.

### Test CP-4 — interfaccia Minkowski
- fissare una foliazione e una metrica lorentziana;
- definire le sezioni spaziali;
- costruire il pattern su ciascuna sezione;
- specificare una legge temporale per reticolo/finestra/campo;
- verificare covarianza o dichiarare esplicitamente la dipendenza dalla foliazione.

### Test CP-5 — decoder Q6
- preregistrare la mappa dai dati del pattern alle due etichette (T);
- congelare feature, normalizzazione, PCA/quantizzatore e soglie sul training;
- testare su semi/configurazioni non visti;
- riportare copertura 8/8 per canale, copertura 64/64 per coppia, distribuzione, stabilità e prestazioni rispetto a baseline;
- non forzare la suriettività.

## 9. Registro epistemico

| Affermazione | Stato |
|---|---|
| metrica di Minkowski con firma ((-+++)) e intervallo invariato da Lorentz | **PROVED** (algebra lineare) |
| classificazione timelike/null/spacelike | **DEFINIZIONE esatta** |
| relatività generale come teoria geometrica con equazioni di Einstein | **MODELLO FISICO standard** |
| formula cut-and-project | **DEFINIZIONE esatta** |
| proprietà di un model set regolare sotto ipotesi dichiarate | **CONDITIONAL / risultati standard** |
| rapporto aureo in ogni cut-and-project | **FALSO** |
| identificazione dello spazio interno con il tempo | **OPEN / non automatica** |
| cut-and-project come modello di D6 | **FALSO senza ulteriore mappa** |
| derivazione di Q6 dal cut-and-project | **OPEN** |
| dinamica fisica di finestre/reticoli nel tempo | **OPEN finché non specificata** |

## 10. Conclusione

Minkowski e cut-and-project forniscono due strumenti complementari ma non intercambiabili:

\[
\boxed{
\text{D3: geometria spaziale}
\quad\longrightarrow\quad
\text{D4: geometria lorentziana e causalità}
}
\]

e, su una sezione spaziale o su un ambiente euclideo specificato,

\[
\boxed{
\text{reticolo in }E
\quad\xrightarrow{\text{finestra interna + proiezione}}
\quad
\text{insieme discreto in }E_{\parallel}.
}
\]

Il primo descrive intervalli e causalità dello spazio-tempo; il secondo genera strutture discrete e potenzialmente aperiodiche. Il ponte scientifico da sviluppare è l'uso controllato di pattern cut-and-project come griglie o campionamenti di campi fisici definiti su uno spazio-tempo, mantenendo esplicite la foliazione, la dinamica e la mappa osservativa.

Nessuna identificazione ontologica o fisica ulteriore è assunta senza un modello e un test.
