# Architettura scientifica: ontologia, fisica, osservazione e Q6

**Versione:** 1.0  
**Data:** 2026-12-15  
**Stato:** ARCHITETTURA DI RICERCA — non teoria fisica unificata  
**Ambito:** fondazioni concettuali, definizioni matematiche, interfacce empiriche e programma di falsificazione.

## 0. Tesi e vincolo epistemico

Questo documento costruisce un'architettura nella quale le domande ontologiche, i modelli fisici e i processi di osservazione sono collegati da interfacce esplicite.

Non assume che:
- l'esistenza di un punto implichi già uno spazio metrico;
- D5 e D6 siano dimensioni spaziali o coordinate fisiche aggiuntive;
- la luce sia un osservatore o che la proiezione crei la realtà;
- la cardinalità 64 dimostri una struttura fisiologica a 64 stati;
- una corrispondenza numerica o estetica sia una legge fisica.

Ogni passaggio deve avere premesse, definizioni, conseguenze e test separati. Le interpretazioni metafisiche non diventano risultati fisici senza un ponte operativo e predizioni falsificabili.

## 1. Tre livelli, tre domande

### 1.1 Ontologia (O)

Domanda: che cosa assumiamo esistere?

Assioma iniziale:

\[
\mathrm{AX}_1:\quad \exists P\;\mathrm{Point}(P).
\]

Questo assioma afferma l'esistenza di almeno un elemento chiamato punto. Da solo non implica:
- un secondo punto distinto;
- una relazione tra punti;
- una distanza o una metrica;
- una direzione, una dimensione o una topologia;
- un osservatore o un processo di misura.

La scelta di chiamare l'elemento «punto» è una convenzione del linguaggio formale; non importa di nascosto le proprietà della geometria euclidea.

### 1.2 Fisica (F)

Domanda: quali stati, interazioni e dinamiche producono osservabili misurabili?

Un modello fisico è rappresentato astrattamente da:

\[
\mathfrak F=(\mathcal S,\mathcal E,\Theta,\mathcal D,\mathcal O),
\]

dove \(\mathcal S\) è lo spazio degli stati, \(\mathcal E\) l'insieme degli eventi/interazioni, \(\Theta\) i parametri, \(\mathcal D\) le leggi dinamiche e \(\mathcal O\) gli osservabili definiti operativamente.

Una teoria fisica richiede almeno una dinamica e una procedura che colleghi le variabili del modello a misure riproducibili.

### 1.3 Epistemologia (E)

Domanda: come si passa da un fenomeno a dati e da dati a una ricostruzione?

Si distinguono:
1. stato fisico;
2. interazione con il sistema di misura;
3. segnale ricevuto;
4. risposta strumentale;
5. dato registrato;
6. stima/ricostruzione del fenomeno.

La ricostruzione non è, in generale, l'inversa esatta del processo di osservazione: rumore, risoluzione finita, geometria e perdita d'informazione possono renderla non iniettiva.

## 2. La catena D0–D6: livelli strutturali, non sette dimensioni

La notazione D0–D6 designa livelli di costruzione e descrizione. Non significa che la realtà abbia sette dimensioni fisiche.

| Livello | Oggetto introdotto | Contenuto | Stato logico |
|---|---|---|---|
| D0 | elemento \(P\) | esistenza di un punto | assioma |
| D1 | relazione/incidenza | relazioni tra elementi distinti | da assiomatizzare |
| D2 | struttura planare | configurazioni bidimensionali, quando definite | dipende da D1 e dagli assiomi geometrici |
| D3 | struttura spaziale | volume e geometria tridimensionale | dipende da struttura e metrica |
| D4 | spazio-tempo | eventi, causalità, intervallo spazio-temporale e dinamica | modello fisico |
| D5 | luce/campo propagante | propagazione e trasporto di energia e informazione | settore fisico su D4 |
| D6 | osservazione/proiezione | risposta strumentale, misura, codifica e ricostruzione | mappa epistemica |

### 2.1 D1: relazione prima della metrica

Una possibile estensione assiomatica è:

\[
\mathrm{AX}_2:\quad \exists P,Q\;(P\ne Q),
\qquad
\mathrm{AX}_3:\quad R\subseteq X\times X.
\]

La relazione \(R\) deve essere specificata: incidenza, adiacenza, ordine, causalità o altra relazione. Non tutte le relazioni sono distanze.

Una metrica è un'ulteriore struttura \(d:X\times X\to\mathbb R_{\ge0}\) che deve soddisfare gli assiomi metrici. Non si deduce da \(\mathrm{AX}_1\), \(\mathrm{AX}_2\) o dalla sola esistenza di \(R\).

### 2.2 D4: spazio-tempo

Quando si sceglie un modello relativistico, si può introdurre una varietà spazio-temporale \((M,g)\), con metrica lorentziana \(g\), campi e sorgenti. Le equazioni di campo e le condizioni iniziali determinano (quando il problema è ben posto) l'evoluzione.

La scelta di una varietà 3+1 è una struttura del modello fisico, non una conseguenza dell'assioma ontologico iniziale.

### 2.3 D5: luce come campo propagante

D5 non è postulato come una quinta coordinata. È il settore che descrive la propagazione elettromagnetica sullo spazio-tempo.

Nel caso classico, il tensore elettromagnetico \(F_{\mu\nu}\) soddisfa le equazioni di Maxwell (con convenzioni di unità e sorgenti esplicitate):

\[
\nabla_{\mu}F^{\mu\nu}=\mu_0 J^\nu,
\qquad
\nabla_{[\alpha}F_{\beta\gamma]}=0.
\]

La luce trasporta energia e quantità di moto e può trasportare informazione. Il segnale ricevuto dipende anche dalla sorgente, dal mezzo, dalla geometria e dall'interazione con il rivelatore.

### 2.4 D6: osservazione come mappa

D6 non è postulato come una sesta coordinata fisica. È una mappa dal fenomeno al dato:

\[
y=\Pi_{\eta}(\Phi)+\varepsilon.
\]

Qui \(\Phi\) rappresenta i campi o lo stato fisico rilevante, \(\Pi_{\eta}\) la risposta di misura parametrizzata da geometria e calibrazione \(\eta\), ed \(\varepsilon\) rumore/errore.

La ricostruzione è un problema distinto:

\[
\widehat\Phi=\mathcal R(y;\eta,\mathcal P),
\]

dove \(\mathcal P\) raccoglie prior, vincoli e ipotesi. In generale \(\mathcal R\circ\Pi_\eta\ne I\) su tutto lo spazio degli stati: l'osservazione può perdere informazione.

## 3. Geometria dell'osservazione: punto esterno, asse radiale e triangolazione

Per un esperimento binoculare ideale siano \(O_L,O_R\) i centri di proiezione e \(F\) il punto esterno di fissazione/riferimento.

\[
C=\frac{O_L+O_R}{2},\qquad
e_x=\frac{O_R-O_L}{\|O_R-O_L\|}.
\]

Si definisce il vettore radiale ortogonalizzato:

\[
v_r=(F-C)-((F-C)\cdot e_x)e_x,
\qquad e_r=\frac{v_r}{\|v_r\|},
\qquad e_y=e_r\times e_x.
\]

Questa definizione richiede \(\|v_r\|>0\). Per un punto di scena \(P\), le coordinate rispetto all'origine \(F\) sono:

\[
x=(P-F)\cdot e_x,\quad
y=(P-F)\cdot e_y,\quad
z=(P-F)\cdot e_r.
\]

L'ottante è determinato dai segni di \((x,y,z)\), con una convenzione esplicita per i punti sui piani di confine. La triangolazione richiede centri di proiezione, calibrazione e corrispondenze tra raggi; una singola direzione monoculare non determina da sola la profondità.

**Limite:** il frame geometrico e la triangolazione ideale non costituiscono una validazione fisiologica della visione, della fusione binoculare o dell'area di Panum.

## 4. Q6: struttura discreta e decomposizione esatta

Sia \(T\) un insieme di otto etichette e sia:

\[
Q_6=T\times T,\qquad |Q_6|=8\cdot8=64.
\]

Per funzioni reali su \(T\), con prodotto scalare uniforme, si definisca:

\[
\mathbb R^T=\langle\mathbf1\rangle\oplus U^0,
\qquad
U^0=\left\{f:\sum_{t\in T}f(t)=0\right\},
\qquad \dim U^0=7.
\]

Segue l'identità di spazi di funzioni:

\[
\mathbb R^{T\times T}
\cong
\mathbb R^T\otimes\mathbb R^T
=
(\langle1\rangle\oplus U_L^0)
\otimes
(\langle1\rangle\oplus U_R^0),
\]

e quindi:

\[
\boxed{64=1+7+7+49}.
\]

I quattro settori sono:
- costante: \(1\);
- variazione del primo fattore: \(U_L^0\otimes\langle1\rangle\), dimensione 7;
- variazione del secondo fattore: \(\langle1\rangle\otimes U_R^0\), dimensione 7;
- interazione/misto: \(U_L^0\otimes U_R^0\), dimensione 49.

Questa è una decomposizione lineare esatta. Non implica che i 49 coefficienti siano 49 gradi di libertà fisici indipendenti in un esperimento particolare; vincoli, rango dei dati e modello generativo possono ridurre il rango effettivo.

### 4.1 Interpretazione binoculare, condizionata

Si può interpretare il primo e il secondo fattore come canali sinistro e destro solo se esiste una procedura sperimentale che produce due etichette calibrate e ripetibili:

\[
q_L:\mathcal Y_L\to T,\qquad
q_R:\mathcal Y_R\to T,
\qquad
q=(q_L,q_R):\mathcal Y_L\times\mathcal Y_R\to Q_6.
\]

La definizione combinatoria di \(Q_6\) è esatta; la validità dei decoder \(q_L,q_R\) è una questione empirica distinta.

Non si identifica automaticamente:
- un ottante con una coppia Q6;
- i due sottospazi di dimensione 7 con sette ottanti;
- la cardinalità 64 con 64 stati fisiologici;
- il blocco 49 con 49 modalità indipendenti osservate.

## 5. Dinamica: requisito per parlare di predizione

Una codifica statica non è una dinamica. Per una dinamica discreta occorrono uno stato, una legge di transizione e un modello di osservazione:

\[
s_{t+1}=f_\theta(s_t,u_t)+\xi_t,
\qquad
y_t=h_\eta(s_t)+\varepsilon_t.
\]

Dove \(s_t\) è lo stato latente, \(u_t\) l'input/controllo, \(f_\theta\) la transizione, \(h_\eta\) la funzione di osservazione e \(\xi_t,\varepsilon_t\) i termini stocastici/di errore.

Una previsione è valutabile soltanto su dati non usati per:
- scegliere le feature;
- stimare normalizzazioni;
- addestrare PCA o altri modelli;
- scegliere soglie e iperparametri;
- selezionare la migliore variante dopo aver visto il test.

La separazione deve essere per unità indipendenti (per esempio semi, soggetti o sessioni), con pipeline congelata prima del test. Vanno confrontati baseline semplici, ablation e controlli nulli.

## 6. Stato delle evidenze e limiti attuali

| Affermazione | Stato | Che cosa autorizza |
|---|---|---|
| \(|T\times T|=64\) | **EXACT** | cardinalità combinatoria |
| decomposizione \(1+7+7+49\) | **PROVED** (algebra lineare) | decomposizione dello spazio delle funzioni |
| frame esterno e ottanti | **EXACT** sotto ipotesi geometriche non degeneri | classificazione geometrica dei punti |
| triangolazione sintetica calibrata | **NUMERIC** nel setup simulato | controllo dell'implementazione ideale |
| soglie oculari canoniche | **OPEN** | nessuna soglia fisiologica stabilita |
| decoder spettrale canonico per Q6 | **OPEN** | nessuna derivazione dimostrata |
| generalizzazione train/test del quantizzatore spettrale | **OPEN / da consolidare** | richiede artefatto riproducibile e repliche |
| D5 come campo luminoso su D4 | **MODELLO FISICO standard**, dipendente dal regime | propagazione elettromagnetica |
| D6 come mappa di misura | **DEFINIZIONE OPERATIVA** | descrizione del processo osservativo |
| unificazione ontologia-fisica | **OPEN** | non segue dai risultati precedenti |

### 6.1 Risultati negativi da preservare

Gli audit precedenti hanno mostrato che:
- cambiare le soglie può cambiare frequenze e copertura delle classi;
- una costruzione PCA esplorativa non è automaticamente una codifica canonica;
- la parità retinica ideale è un'identità matematica del modello, non una validazione fisiologica;
- aggiungere velocità, spin, memoria o parametri non dimostra da sé una dinamica predittiva.

Questi esiti sono vincoli del programma di ricerca: non vanno rimossi per ottenere una narrazione più semplice.

## 7. Il ponte fisica–metafisica: forma logica corretta

Il ponte non è una deduzione diretta dall'ontologia alla fisica. Ha la forma:

\[
\text{Assunzioni ontologiche}
\xrightarrow{\text{principi-ponte espliciti}}
\text{modello matematico}
\xrightarrow{\text{operazionalizzazione}}
\text{osservabili}
\xrightarrow{\text{test}}
\text{evidenza}.
\]

Una tesi metafisica diventa empiricamente discriminabile solo quando produce, insieme a principi-ponte dichiarati, conseguenze osservabili che differiscono da quelle di modelli alternativi.

Se due interpretazioni metafisiche generano le stesse distribuzioni per tutti gli osservabili disponibili, l'esperimento non le distingue. In quel caso la differenza resta interpretativa, non un risultato sperimentale.

### 7.1 Domande ontologiche ammissibili

Il programma può indagare:
- se la struttura relazionale sia più fondamentale della descrizione metrica in una data classe di modelli;
- quali aspetti della realtà siano identificabili da una famiglia di osservazioni;
- quali invarianti sopravvivano a cambiamenti di coordinate, calibrazione e rappresentazione;
- quali informazioni siano perse dalla proiezione e quali possano essere recuperate con vincoli indipendenti.

Non deve dichiarare che l'osservatore crea l'esistenza, né che l'esistenza indipendente dall'osservatore sia dimostrata dal solo fatto di avere un modello di misura.

## 8. Programma di lavoro e criteri di accettazione

### Fase A — fondazioni formali
1. Formalizzare \(\mathrm{AX}_1\) senza importare proprietà metriche.
2. Dichiarare separatamente assiomi di distinzione, relazione, topologia e metrica.
3. Dimostrare quali proprietà dipendono da quali assiomi.
4. Mantenere una tabella di dipendenze logiche.

**Accettazione:** nessun teorema usa una struttura non dichiarata.

### Fase B — modello fisico D4–D5
1. Specificare regime (classico, geometrico-ottico, elettromagnetico o quantistico).
2. Definire campi, sorgenti, condizioni al contorno e osservabili.
3. Separare propagazione nel mezzo, interazione con la materia e rivelazione.
4. Confrontare con soluzioni note e limiti standard.

**Accettazione:** equazioni dimensionalmente coerenti, unità dichiarate, condizioni iniziali e test riproducibili.

### Fase C — osservazione D6
1. Definire geometria e calibrazione dello strumento.
2. Scrivere la mappa di misura e il modello di rumore.
3. Analizzare iniettività, kernel, identificabilità e propagazione dell'incertezza.
4. Confrontare ricostruzione monoculare e binoculare con controlli.

**Accettazione:** parametri identificabili, incertezze quantificate, controlli non tautologici.

### Fase D — Q6
1. Conservare la definizione \(T\times T\) e la decomposizione \(1+7+7+49\).
2. Definire i decoder oculari senza scegliere soglie sul test.
3. Valutare copertura, stabilità, calibrazione e generalizzazione.
4. Testare separatamente i quattro blocchi ANOVA e il rango del blocco misto.
5. Confrontare contro quantizzatori casuali, baseline lineari e alternative non-Q6.

**Accettazione:** la codifica deve generalizzare su semi/soggetti/sessioni indipendenti e battere baseline preregistrate; altrimenti resta esplorativa.

### Fase E — collegamento ontologico
1. Formulare una tesi ontologica precisa.
2. Esplicitare il principio-ponte che la collega a una classe di modelli.
3. Derivare conseguenze osservabili.
4. Identificare un modello alternativo e un test discriminante.
5. Se non esiste un test discriminante, classificare la tesi come interpretativa/metafisica, non come fisica verificata.

**Accettazione:** nessun salto da analogia, simmetria o cardinalità a causalità o ontologia.

## 9. Vocabolario obbligatorio del registro

- **PROVED:** dimostrazione matematica valida sotto ipotesi esplicite.
- **EXACT_CERTIFICATE:** certificato finito verificabile da codice o enumerazione esatta.
- **NUMERIC:** risultato numerico limitato al protocollo e ai dati dichiarati.
- **CONDITIONAL:** conseguenza valida soltanto sotto ipotesi aggiuntive esplicite.
- **MODEL:** definizione o costruzione proposta, non ancora validata empiricamente.
- **OPEN:** domanda non risolta o non testata.

Non usare «dimostrato» per una simulazione, «legge» per una correlazione, «dimensione» per un livello descrittivo, o «predittivo» senza test out-of-sample.

## 10. Conclusione

L'architettura costruita è una catena di dipendenze, non una teoria del tutto:

\[
\boxed{
O\;\to\;G\;\to\;F_{3+1}\;\to\;L\;\to\;\Pi\;\to\;D
}
\]

dove \(O\) sono le assunzioni ontologiche, \(G\) la struttura geometrica, \(F_{3+1}\) il modello spazio-temporale, \(L\) il settore luminoso/propagante, \(\Pi\) la misura/proiezione e \(D\) i dati.

Q6 è un possibile livello discreto di organizzazione/quantizzazione che deve essere collegato a questa catena con un decoder verificato; non sostituisce la dinamica fisica.

La metafisica specifica le domande e le assunzioni di fondo. La matematica ne esplicita le conseguenze. La fisica seleziona modelli attraverso osservabili e test. L'epistemologia chiarisce che cosa i dati permettono davvero di conoscere.

**Conclusione epistemica:** è costruita un'architettura coerente per formulare e testare il ponte. L'unificazione fisica-metafisica, la derivazione empirica di Q6 e l'interpretazione fisiologica dei canali oculari restano questioni aperte.


## 11. Raccordo con i risultati Minkowski e cut-and-project già esistenti

Il ponte D3–D4 non parte da zero. Il repository contiene già la catena Q6:

- **T129:** frame aureo e cut-and-project (6D\to3D_\parallel\oplus3D_\perp);
- **T161:** finestra interna proiettata e zonotopo rombico;
- **T163:** frame lorentziano finito (6D\to4D), con carrier ramificato;
- **T169:** connessione discreta (SL(2,\mathbb C)), torsione, curvatura e identità cubiche di Bianchi;
- **PR #1373:** audit del frame Q6 (3+3) e certificato ciclotomico C5/C6 di rango 8.

La parola Minkowski ha qui due significati diversi: immersione di Minkowski di un campo numerico (PR #1373) e spazio-tempo con metrica lorentziana (T163/T169). Non vanno confusi. Analogamente, la proiezione aurea finita dei 64 stati non equivale da sola a un model set infinito.

Il nuovo crosswalk [SPACETIME_MINKOWSKI_CUT_AND_PROJECT.md](SPACETIME_MINKOWSKI_CUT_AND_PROJECT.md) mappa i risultati, i loro status e i problemi residui, evitando di duplicare le costruzioni già certificate.

**Limiti da preservare:** T163/T169 lavorano su un 4-complex ramificato, non su una 4-varietà; la direzione interna scelta come tempo è una selezione geometrica, non ancora un tempo fisico derivato; il ponte dal settore misto 49 alla finestra interna e il limite continuo restano **OPEN**. D5 (campi propaganti) e D6 (misura/proiezione osservativa) sono livelli funzionali dell'architettura, non coordinate automaticamente fornite dal cut-and-project.


Il raccordo topologico è ora dettagliato nel crosswalk: T166 dimostra il link locale non-sferico, T170 dimostra (H_4(K)=\mathbb Z^{11}) e l'impossibilità di una varietà compatta connessa omotopicamente equivalente al 4-scheletro grezzo; T167 costruisce invece un handlebody 4D con spine (Q_6^{(2)}), e T168 fissa le 240 parole di attacco. La continuazione coerente è estendere T167, non suddividere soltanto il carrier grezzo.

Il documento distingue inoltre il 4D handlebody T167 dal doppio del 3D handlebody PL di genere 129, e conserva la non-identificazione T201 tra i due moduli di dimensione 49. I dettagli, i limiti e i gate H1–H4 sono nel crosswalk complementare.


## 12. Gate H1 per l'estensione dell'handlebody

La costruzione T167 conserva il Q6 square spine; T168 fissa le 240 parole di attacco. Il documento [H1 — geometric attaching curves and framing](H1_GEOMETRIC_ATTACHING_CURVES_AND_FRAMING.md) formalizza perché le parole non determinano né embedding né framing e definisce il contratto riproducibile per costruirli. Il framing richiede una trivializzazione normale di riferimento; senza questa struttura, i 240 interi non sono determinati. H1 resta **OPEN** fino alla pubblicazione del link poligonale disgiunto, dei push-off e della matrice di linking certificata.
