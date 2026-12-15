# Campionamento retinico, ricostruzione binoculare e riduzione combinatoria
## Connessioni con Q6, analisi spettrale, teoremi sui coni e FEEC anisotropo

**Stato complessivo:** nota di sintesi concettuale. Le proposizioni matematiche standard sono richiamate nei rispettivi ambiti; il loro accoppiamento in un modello Q6 della visione è **OPEN** e non costituisce una teoria fisiologica dimostrata.

## 1. Tesi di lavoro

Un oggetto osservato è macroscopicamente esteso rispetto agli occhi e, soprattutto, rispetto alla popolazione discreta dei fotorecettori. L'immagine retinica non è una copia punto per punto dell'oggetto: è il risultato di proiezione ottica, filtraggio, campionamento, codifica neurale e integrazione. La ricostruzione visiva dipende quindi da informazione selezionata e organizzata, non dalla conservazione di ogni dettaglio dell'oggetto.

La parola *cono* compare qui in due significati distinti:
- i **coni retinici**, fotorecettori sensibili alla luce;
- i **coni matematici**, sottoinsiemi di spazi vettoriali o di Banach che possono definire positività e ordinamenti.

Il nome comune non implica identità matematica o fisiologica. Il ponte da studiare è strutturale: campionamento discreto e selezione vincolata da una parte; positività, ordine e convergenza di operatori dall'altra.

## 2. Catena ottico-retinica e campionamento

Una descrizione schematica della catena è

\[
\text{oggetto}\longrightarrow\text{campo ottico}\longrightarrow
\text{ottica oculare}\longrightarrow\text{immagine retinica}
\longrightarrow\text{campionamento dei fotorecettori}
\longrightarrow\text{codifica neurale}.
\]

La densità dei coni non è uniforme: è particolarmente elevata nella regione foveale e varia con l'eccentricità retinica. I coni non sono pixel indipendenti: i loro segnali sono trasformati da circuiti retinici, con convergenza e campi recettivi, prima di raggiungere le vie visive. Di conseguenza, un modello puramente cartesiano di campioni indipendenti è una prima idealizzazione, non una descrizione completa della retina.

Per ciascun occhio si può introdurre un operatore complessivo di acquisizione:

\[
y_L=S_L H_L E+\varepsilon_L,\qquad
y_R=S_R H_R E+\varepsilon_R.
\]

Qui:
- \(E\) è una rappresentazione del campo ottico incidente;
- \(H_L,H_R\) comprendono propagazione e trasferimento ottico dei due occhi;
- \(S_L,S_R\) rappresentano campionamento e codifica iniziale;
- \(\varepsilon_L,\varepsilon_R\) raccolgono rumore e componenti non modellate.

La fattorizzazione è concettuale: in un modello più fedele, ottica, fototrasduzione, adattamento, retina e codifica neurale vanno separati.

## 3. Rappresentazione spettrale e aberrazioni

In una rappresentazione di Fourier, l'immagine può essere descritta attraverso frequenze spaziali \(\mathbf{k}\) e, per campi variabili nel tempo, frequenze temporali \(\omega\). Un modello lineare locale semplificato è

\[
\widehat I_e(\mathbf{k},\omega)
=H_e(\mathbf{k},\omega)\widehat E(\mathbf{k},\omega),
\qquad e\in\{L,R\}.
\]

La frequenza ottica (lunghezza d'onda o frequenza temporale della luce) non va confusa con la frequenza spaziale dell'immagine. Sono coordinate spettrali diverse, collegate dalla propagazione e dalla risposta del sistema ottico.

I polinomi di **Zernike** descrivono comunemente il fronte d'onda sull'apertura pupillare e le sue aberrazioni. Non sono, da soli, una base universale dei segnali retinici: il passaggio dal fronte d'onda alla point-spread function e alla optical transfer function è parte essenziale del modello.

Per un oggetto/modalità rappresentato da un vettore di coefficienti \(c\), si può scrivere

\[
y_L=A_Lc+\varepsilon_L,\qquad
y_R=A_Rc+\varepsilon_R.
\]

La ricostruzione congiunta è identificabile soltanto se l'operatore impilato
\[
A=\begin{pmatrix}A_L\\A_R\end{pmatrix}
\]
ha rango sufficiente rispetto alle incognite. In un problema ai minimi quadrati pesati, quando le ipotesi di rango e positività sono soddisfatte,
\[
\widehat c=(A^TWA)^{-1}A^TW
\begin{pmatrix}y_L\\y_R\end{pmatrix}.
\]
Questa è una formulazione di problema inverso; non afferma che il sistema nervoso esegua letteralmente questa formula.

La moltiplicazione nel dominio spaziale corrisponde a convoluzione nel dominio delle frequenze (a convenzioni di trasformata fissate). La regola di Leibniz
\[
d(ab)=b\,da+a\,db
\]
descrive invece la variazione di un prodotto di quantità dipendenti da una variabile. Per coefficienti dipendenti dal tempo,
\[
\frac{d}{dt}(a_i b_j)=\dot a_i b_j+a_i\dot b_j.
\]
Le due proprietà sono compatibili ma non vanno confuse: una è la regola di derivazione del prodotto, l'altra è il teorema prodotto/convoluzione di Fourier.

## 4. Due occhi, corrispondenze e geometria binoculare

Siano \(L=\{\ell_1,\ldots,\ell_m\}\) e \(R=\{r_1,\ldots,r_n\}\) due insiemi di campioni o descrittori. L'insieme iniziale delle coppie candidate è
\[
L\times R,\qquad |L\times R|=mn.
\]
Il prodotto cartesiano elenca possibilità, non corrispondenze già riconosciute. Vincoli geometrici, fotometrici e di continuità riducono le associazioni ammissibili. Questo rende naturale una formulazione combinatoria (matching, assegnamento, compatibilità, esclusione di conflitti e regolarizzazione).

Il **cerchio di Vieth–Müller** è un riferimento geometrico teorico dell'horopter: passa per i centri di rotazione oculari e il punto di fissazione nel modello classico. L'horopter empirico non coincide esattamente con quello geometrico ideale.

L'**area di fusione di Panum** esprime una tolleranza alla disparità retinica entro la quale due immagini possono essere fuse in una singola percezione. Non è una superficie fisica nello spazio, né un unico valore costante: varia con eccentricità, direzione, stimolo e condizioni di osservazione.

Una parametrizzazione locale idealizzata della disparità è
\[
\boldsymbol\Delta=
\begin{pmatrix}\Delta_h\\\Delta_v\end{pmatrix},
\qquad
\frac{\Delta_h^2}{p_h^2}+\frac{\Delta_v^2}{p_v^2}\leq 1.
\]
È un'approssimazione ellittica utile per esprimere una regione di fusione, non una legge universale valida in ogni condizione. In una geometria semplificata, per distanza di fissazione \(Z_f\), distanza dell'oggetto \(Z\), separazione interpupillare \(b\) e focale efficace \(f\), la disparità orizzontale può essere approssimata da
\[
\Delta_h\simeq fb\left(\frac1Z-\frac1{Z_f}\right),
\]
con convenzioni di segno e unità da specificare nel modello concreto.

## 5. Riduzione combinatoria e schema Q6 (ipotesi)

Nel programma di concatenazione concentrica sono stati distinti due gruppi numerici di cardinalità 6 e 7 e un punto di riferimento visivo preferenziale aggiuntivo, distinto dal punto di osservazione. Per questa nota si conservano soltanto tali dati strutturali:

\[
|G_6|=6,\qquad |G_7|=7,\qquad |G_6\times G_7|=42.
\]

Il numero 42 conta le relazioni candidate tra i due insiemi; non prova che esistano 42 fotorecettori, 42 connessioni neuronali o 42 corrispondenze fisiologiche. La composizione esplicita dei gruppi e la loro interpretazione geometrica devono essere fissate con un certificato separato prima di assegnare loro valori o ruoli individuali.

Il punto di riferimento preferenziale è un elemento aggiuntivo rispetto al punto di osservazione: non va assorbito in uno dei due gruppi né identificato automaticamente con il punto di fissazione fisiologico.

Il collegamento a Q6 è una proposta di organizzazione discreta. La struttura canonica Q6 resta \(T\times T\), con 64 stati e decomposizione \(64=1+7+7+49\). La struttura 6+7 qui discussa è un livello distinto della costruzione e non sostituisce né ridefinisce la decomposizione Q6. L'eventuale mappa fra le due strutture è **OPEN**.

## 6. Zeckendorf, Zernike e Leibniz: ruoli non intercambiabili

- **Zernike:** descrizione modale del fronte d'onda e delle aberrazioni sull'apertura.
- **Zeckendorf:** rappresentazione intera canonica mediante numeri di Fibonacci non consecutivi. È una possibile codifica discreta o indicizzazione; non è una trasformata ottica.
- **Leibniz:** regola di derivazione dei prodotti, utile a descrivere la variazione di relazioni costruite da componenti.
- **Fourier:** decomposizione in frequenze e relazione prodotto/convoluzione.
- **Combinatoria:** organizzazione delle corrispondenze candidate e dei vincoli di compatibilità.

La concatenazione fra questi strumenti è un'architettura di modellazione da specificare, non una conseguenza automatica dei singoli teoremi.

## 7. Coni in spazi vettoriali e di Banach

Un cono convesso \(C\) in uno spazio vettoriale reale soddisfa
\[
x,y\in C,\ \alpha,\beta\geq0
\quad\Longrightarrow\quad
\alpha x+\beta y\in C.
\]
Se è anche puntato (\(C\cap(-C)=\{0\}\)), induce un ordine parziale:
\[
x\preceq_C y
\quad\Longleftrightarrow\quad y-x\in C.
\]
In uno spazio di Banach, la chiusura del cono e la struttura della norma consentono di formulare problemi di positività e di ordine per operatori. La nozione di cono matematico non coincide con il cono anatomico retinico o con il cono di raggi dell'ottica geometrica.

### 7.1 Principio di contrazione di Banach

Sia \((X,d)\) uno spazio metrico completo e sia \(T:X\to X\) una contrazione: esiste \(q\in[0,1)\) tale che
\[
d(Tx,Ty)\leq qd(x,y)\quad\forall x,y\in X.
\]
Allora \(T\) ammette un unico punto fisso \(x^*\), e le iterazioni \(x_{k+1}=T(x_k)\) convergono a \(x^*\) per ogni dato iniziale.

Possibile applicazione modellistica: definire un operatore iterativo di ricostruzione e verificare completezza dello spazio, invarianza del dominio ammissibile e contrattività. Solo dopo aver provato queste ipotesi il teorema garantisce convergenza e unicità. La convergenza fisiologica della percezione non segue dal teorema senza una dimostrazione del modello.

### 7.2 Metriche coniche

In una formulazione classica di spazio metrico conico, la distanza assume valori in un cono ordinato di uno spazio di Banach e soddisfa analoghi degli assiomi di distanza rispetto all'ordine. Le versioni del teorema di punto fisso richiedono ipotesi specifiche sulla completezza, sul cono e sulla contrazione; non si deve trasferire automaticamente ogni versione scalare del teorema di Banach a qualunque cono. Ogni uso futuro dovrà indicare esplicitamente la variante adottata.

### 7.3 Operatori positivi e selezione

Se \(C\) è un cono e \(T(C)\subseteq C\), l'operatore preserva la positività/ammissibilità codificata da \(C\). Questo può essere utile per imporre vincoli a coefficienti, distribuzioni o residui. La sola positività non implica un punto fisso unico: occorrono ulteriori ipotesi (per esempio contrattività o un teorema di punto fisso appropriato).

## 8. Trasporto anisotropo e FEEC

Per collegare geometria ottica, discretizzazione e strutture differenziali, è utile richiamare il quadro del **Finite Element Exterior Calculus (FEEC)**.

Sia \(F:\widehat K\to K\) una mappa regolare e invertibile tra elemento di riferimento ed elemento fisico. Le forme differenziali si trasportano mediante il pullback \(F^*\), che commuta con la derivata esterna:
\[
F^*(d\omega)=d(F^*\omega).
\]
Questa proprietà è alla base dei gradi di libertà compatibili e dei diagrammi di complesso FEEC. Per campi vettoriali e forme di diverso grado, il trasporto si esprime attraverso le trasformazioni di Piola appropriate.

Nel caso anisotropo, il Jacobiano di \(F\), la metrica e i rapporti di allungamento entrano nelle stime di stabilità e approssimazione. Non esiste una singola formula universale di trasporto anisotropo indipendente dal grado della forma, dalla mappa e dalle norme scelte. La formulazione da sviluppare per il nostro problema deve:
1. fissare la mappa geometrica e il suo Jacobiano;
2. specificare il grado delle forme e il pullback/Piola corrispondente;
3. dichiarare le metriche anisotrope e le norme pesate;
4. verificare la commutazione con \(d\);
5. dimostrare stime di stabilità con costanti esplicite rispetto alla distorsione anisotropa.

Il diagramma di complessi da preservare è
\[
\begin{array}{cccccc}
\widehat V^0&\xrightarrow{\widehat d}&\widehat V^1&\xrightarrow{\widehat d}&\widehat V^2&\cdots\\
\downarrow F_0&&\downarrow F_1&&\downarrow F_2&\\
V^0&\xrightarrow{d}&V^1&\xrightarrow{d}&V^2&\cdots
\end{array}
\qquad dF_k=F_{k+1}\widehat d.
\]
La compatibilità di complesso è una proprietà strutturale esatta del pullback; le stime anisotrope discrete richiedono invece ipotesi quantitative aggiuntive.

**Status:** il principio di commutazione del pullback con \(d\) è standard; l'applicazione a una discretizzazione anisotropa del modello binoculare/Q6 resta **OPEN** finché non sono fissati mesh, mappe, spazi discreti, metriche e stime.

## 9. Tempo orizzontale e tempo verticale come livelli descrittivi

La distinzione filosofica fra tempo orizzontale (successione) e tempo verticale (relazioni simultanee nel presente) può essere tradotta, con cautela, in due livelli matematici:

- **orizzontale:** evoluzione temporale dei coefficienti \(a_i(t),b_j(t)\);
- **verticale:** struttura delle relazioni tra famiglie fissato un istante.

Per esempio,
\[
K_{ij}(t)=a_i(t)\overline{b_j(t)}
\]
è una matrice istantanea di relazioni, mentre
\[
\dot K_{ij}(t)=\dot a_i(t)\overline{b_j(t)}
+a_i(t)\overline{\dot b_j(t)}
\]
descrive la sua evoluzione. Correlazioni e coerenza spettrale possono quantificare sincronizzazione statistica; non dimostrano una sincronicità acausale in senso filosofico o junghiano. La traduzione è un'analogia matematica controllabile, non una conferma fisica della tesi metafisica.

## 10. Programma di formalizzazione e audit

Per trasformare questa nota in risultati verificabili, il lavoro va suddiviso:

1. **Modello ottico:** specificare campo, aperture, funzioni di trasferimento, aberrazioni Zernike e regime di validità.
2. **Campionamento:** specificare distribuzione retinica, densità dei coni, campi recettivi e operatori di campionamento.
3. **Matching binoculare:** definire costo di corrispondenza, vincoli geometrici e fotometrici, disparità e regione di fusione.
4. **Struttura 6+7:** recuperare e congelare la lista esatta dei membri e la regola di costruzione; mantenere separato il punto di riferimento aggiuntivo.
5. **Interfaccia Q6:** costruire una mappa esplicita e verificarne iniettività/suriettività o dichiararne le perdite; non inferire la struttura Q6 dal solo conteggio 42.
6. **Operatore iterativo:** definire spazio, norma, dominio ammissibile, cono, completezza e dimostrare (o non dimostrare) la contrattività.
7. **FEEC anisotropo:** fissare mappe, spazi di forme, pullback/Piola e stime di stabilità; verificare la proprietà di commutazione.
8. **Audit riproducibile:** testare dimensioni, ranghi, vincoli, stabilità numerica e casi degeneri. Ogni risultato va classificato nel registro con uno status epistemico esplicito.

## 11. Registro epistemico

| Affermazione | Stato |
|---|---|
| Principio di contrazione di Banach nelle ipotesi enunciate | **PROVED** (teorema standard) |
| Pullback commuta con la derivata esterna per mappe regolari | **PROVED** (identità standard) |
| Zernike descrive modi del fronte d'onda sull'apertura | **PROVED** (ambito ottico standard) |
| La fusione binoculare tollera disparità entro una regione dipendente dalle condizioni | **PROVED** (fenomeno sperimentale; modello ellittico qui solo idealizzato) |
| Il matching tra campioni si può formulare combinatoriamente | **PROVED** come formulazione matematica; modello biologico da specificare |
| Le famiglie 6 e 7 producono 42 coppie candidate | **EXACT_CERTIFICATE** solo come identità combinatoria, una volta fissati gli insiemi |
| La struttura 6+7 codifica il processo fisiologico binoculare | **OPEN** |
| Il punto di riferimento preferenziale coincide con una struttura fisiologica identificata | **OPEN** |
| L'operatore di ricostruzione è contrattivo e ha un unico punto fisso | **OPEN** finché non è definito e verificato |
| La struttura 6+7 si incorpora canonicamente in Q6 | **OPEN** |
| La discretizzazione FEEC anisotropa descrive il trasporto dei dati binoculari/Q6 | **OPEN**; richiede costruzione e stime |

## 12. Riferimenti teorici da associare nella fase bibliografica

- S. Banach, *Sur les opérations dans les ensembles abstraits et leur application aux équations intégrales*, 1922 (principio di contrazione).
- L.-G. Huang e X. Zhang, *Cone metric spaces and fixed point theorems of contractive mappings*, 2007 (formulazione di metriche coniche; verificare le ipotesi della versione utilizzata).
- D. N. Arnold, R. S. Falk e R. Winther, lavori fondativi su finite element exterior calculus (complessi, pullback e stabilità).
- A. T.? — Per i dettagli ottici e fisiologici inserire riferimenti specialistici verificati su horopter, Panum, mosaico dei coni, PSF/OTF e polinomi di Zernike prima di attribuire numeri o soglie quantitative.

**Nota redazionale:** questa nota raccoglie il quadro concettuale e le formulazioni matematiche utilizzabili. Non dichiara dimostrato che la visione biologica implementi Q6, Zeckendorf, un matching 6×7 o un algoritmo di Banach. Tali collegamenti restano ipotesi da formalizzare e confrontare con dati sperimentali.
