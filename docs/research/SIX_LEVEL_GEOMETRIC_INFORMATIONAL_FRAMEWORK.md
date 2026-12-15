# D1–D6: dalla fondazione geometrica alla luce e alla proiezione
## Quadro di ricerca, formalizzazione e programma di verifica

**Stato:** dossier di ricerca strutturato. Le parti standard sono distinte dalle estensioni proposte. Non si dichiara dimostrata una sesta dimensione fisica.

## 1. Scopo e regola epistemica

Questo documento organizza il percorso che parte dall'assioma del punto e arriva alla rappresentazione osservativa. La scelta di lavoro è:

- D1–D3: dimensioni spaziali;
- D4: tempo e struttura relativistica dello spazio-tempo;
- D5: luce come campo e trasporto fisico di segnali/informazione;
- D6: proiezione, acquisizione e rappresentazione osservabile.

D1–D6 designa qui **sei livelli strutturali**, non sei coordinate fisiche già accertate. D5 è un livello di campo e propagazione; D6 è un livello di operatori di misura. Per farne vere dimensioni geometriche occorrerebbe costruire fibre unidimensionali, struttura differenziabile, carte, transizioni e metrica compatibile. Questo passaggio resta OPEN.

Classificazione vincolante:
- **STANDARD:** risultato consolidato della matematica o della fisica;
- **DEFINIZIONE DI MODELLO:** scelta esplicita di formalizzazione;
- **CONSEGUENZA:** deduzione dalle ipotesi dichiarate;
- **CANDIDATE / OPEN:** ponte da dimostrare;
- **ANALOGIA:** interpretazione utile, non identificazione matematica o fisica.

Nessuna analogia con la visione o con Q6 promuove automaticamente un'ipotesi a teorema.

## 2. Fondazione: prima di D1

Si conserva AX-POINT-001:

\[
\exists x\in U:\operatorname{Point}(x).
\]

Qui \(U\) è un universo di oggetti e \(\operatorname{Point}\) un predicato primitivo. L'assioma afferma soltanto l'esistenza di almeno un punto. Non afferma unicità, pluralità, distanza, incidenza, direzione, coordinate, continuità o dimensione.

L'esistenza di un secondo punto distinto non segue dall'assioma. Per costruire geometria occorrono estensioni esplicite, come già previsto in axioms/EXTENSIONS.md.

Per esempio, una retta affine su un campo \(K\) può essere parametrizzata da
\[
\ell=\{P+t\,v:t\in K\},\qquad v\ne0.
\]
Ma questa scrittura presuppone già uno spazio affine modellato su uno spazio vettoriale: non è una conseguenza del solo assioma del punto.

## 3. D1–D3: costruzione dello spazio

### D1 — Una dimensione spaziale

Oggetto: una retta affine, modellata localmente su \(K^1\).

Prerequisiti: almeno due punti distinti; una struttura affine o relazione equivalente che determini la retta; un campo \(K\), se si vogliono coordinate numeriche. La coordinata \(x\in K\) codifica la posizione rispetto a un'origine e a una scala scelti: non crea ontologicamente il punto.

Una lunghezza richiede un'ulteriore metrica o norma.

### D2 — Due dimensioni spaziali

Oggetto: un piano affine, modellato su \(K^2\). Occorrono due direzioni linearmente indipendenti. Una terna di punti non allineati può determinare un piano affine nel contesto appropriato. Le coordinate \((x,y)\) dipendono dalla scelta di un riferimento.

La metrica euclidea non è implicata dal solo fatto di avere due coordinate.

### D3 — Tre dimensioni spaziali

Oggetto: uno spazio affine tridimensionale, modellato su \(K^3\). Occorrono tre direzioni indipendenti. Una quaterna di punti affine-indipendenti determina un riferimento affine tridimensionale.

Dopo aver scelto un prodotto scalare euclideo e coordinate ortonormali, la distanza è
\[
d(P,Q)=\sqrt{(x_Q-x_P)^2+(y_Q-y_P)^2+(z_Q-z_P)^2}.
\]
In una geometria affine generale o con metrica non euclidea la formula va sostituita.

D1, D2 e D3 sono dimensioni geometriche nel senso usuale, ma ciascuna richiede un'estensione strutturale. Non sono teoremi derivati da AX-POINT-001.

## 4. D4 — Tempo e spazio-tempo

Nel modello relativistico speciale un evento è
\[
X=(ct,x,y,z)
\]
e lo spazio-tempo è lo spazio affine di Minkowski con
\[
ds^2=-c^2dt^2+dx^2+dy^2+dz^2
\]
(convenzione \((-+++)\)). Gli intervalli nulli soddisfano \(ds^2=0\); nel vuoto i raggi luminosi seguono direzioni nulle. Il tempo non è una quarta direzione euclidea: entra nella metrica con segno diverso e ha ruolo causale.

In relatività generale la struttura si estende a una varietà lorentziana con metrica \(g_{\mu\nu}\).

**Stato:** fisica standard. La derivazione dall'assioma del punto non è rivendicata; servono estensioni geometriche, numeriche e differenziali esplicite.

## 5. D5 — Luce: campo e trasporto

In fisica standard la luce non è una coordinata addizionale dello spazio-tempo: è radiazione elettromagnetica descritta da campi definiti sullo spazio-tempo.

Nel formalismo covariante il campo elettromagnetico è una 2-forma \(F\), equivalentemente un tensore antisimmetrico \(F_{\mu\nu}\). In assenza di monopoli magnetici, le equazioni di Maxwell si scrivono, a convenzioni e normalizzazioni fissate,
\[
dF=0,\qquad d\star F=J.
\]
La stella di Hodge dipende dalla metrica; nei mezzi materiali le relazioni costitutive richiedono ulteriori dati.

La luce può trasportare energia, quantità di moto e informazione. L'informazione può essere codificata in intensità, frequenza, fase, polarizzazione, coerenza, direzione e tempi di arrivo. Il contenuto informativo dipende da codifica, canale, rumore e ricevitore; non è garantito che un segnale contenga una descrizione completa della sorgente.

Come definizione di modello, indichiamo con \(\mathcal L\) uno spazio di stati del segnale: campi, soluzioni di Maxwell, ampiezze modali, distribuzioni spettrali o dati di frontiera, secondo il problema. Un operatore schematico
\[
\mathcal T:\mathcal S\longrightarrow\mathcal L
\]
rappresenta generazione/trasporto da sorgenti o condizioni iniziali \(\mathcal S\). In un modello fisico concreto va sostituito dall'equazione di propagazione appropriata e dalle sue condizioni iniziali, al contorno e costitutive.

**D5 è un livello funzionale di campo e propagazione, non una coordinata aggiunta a \(M_4\).**

### 5.1 Ottica geometrica, ondulatoria e Zernike

Born–Wolf descrive il passaggio dalla propagazione elettromagnetica alla formazione delle immagini. L'ottica geometrica è un'approssimazione in regime di lunghezze d'onda piccole rispetto alle scale geometriche; interferenza, diffrazione, coerenza e scattering richiedono la descrizione ondulatoria.

I polinomi di Zernike descrivono modi del fronte d'onda e aberrazioni sull'apertura pupillare. Non sono da soli una base universale dell'intera immagine retinica: occorre specificare pupilla, point-spread function, optical transfer function e campionamento.

## 6. D6 — Proiezione, acquisizione e rappresentazione

Definiamo un operatore di misura
\[
\Pi_\theta:\mathcal L\longrightarrow\mathcal Y_\theta,
\]
dove \(\theta\) rappresenta la configurazione dell'osservatore o dello strumento e \(\mathcal Y_\theta\) lo spazio dei dati registrati. La mappa può includere ottica di formazione dell'immagine, risposta del rivelatore, campionamento, integrazione temporale, codifica e rumore. In generale non è necessariamente lineare.

Il processo complessivo è
\[
\mathcal O_\theta=\Pi_\theta\circ\mathcal T.
\]
È la formulazione operativa del passaggio sorgente/segnale/osservazione. La proiezione non coincide con la sola proiezione prospettica: in un sistema reale è un operatore di acquisizione che può comprendere più stadi.

### 6.1 Modello lineare locale, nucleo e rango

Quando una linearizzazione è appropriata:
\[
y=A_\theta u+\varepsilon,
\]
dove \(u\) è lo stato da ricostruire, \(A_\theta\) l'operatore diretto ed \(\varepsilon\) rumore o errore di modello.

Per un operatore lineare \(A:V\to W\) in dimensione finita,
\[
\dim V=\dim\ker A+\operatorname{rank}A.
\]
Il nucleo contiene variazioni non visibili attraverso quella misura; l'immagine contiene dati compatibili col modello.

La ricostruzione esatta e unica richiede che \(A\) sia iniettivo sul dominio ammissibile. La stabilità richiede ulteriori stime: in problemi inversi continui l'iniettività da sola non garantisce ricostruzione stabile.

### 6.2 Più osservazioni

Per due operatori \(A_L,A_R\), definiamo
\[
A_{LR}u=\begin{pmatrix}A_Lu\\A_Ru\end{pmatrix}.
\]
Allora
\[
\ker A_{LR}=\ker A_L\cap\ker A_R.
\]
È una conseguenza esatta: combinare due misure può ridurre il nucleo comune. Non garantisce automaticamente ricostruibilità: servono modello, dominio ammissibile, rango sufficiente e stabilità.

**D6 è un livello di rappresentazione e misura, non una nuova dimensione fisica già accertata.**

## 7. Visione binoculare: caso concreto D5–D6

La catena visiva non è una copia punto-per-punto dell'oggetto:
\[
\text{oggetto}\to\text{campo luminoso}\to\text{ottica oculare}
\to\text{immagine retinica}\to\text{fototrasduzione}
\to\text{elaborazione neurale}.
\]

Per i due occhi, in prima approssimazione,
\[
y_L=S_LH_LE+\varepsilon_L,\qquad
y_R=S_RH_RE+\varepsilon_R.
\]
\(E\) descrive il campo ottico incidente; \(H_L,H_R\) i trasferimenti ottici; \(S_L,S_R\) campionamento e codifica iniziale; \(\varepsilon_L,\varepsilon_R\) rumore e componenti non modellate. I coni retinici non sono pixel indipendenti: la densità è non uniforme e i circuiti retinici trasformano i segnali.

La stereopsi sfrutta differenze fra le immagini dei due occhi. Il prodotto cartesiano \(L\times R\) di descrittori elenca coppie candidate, ma non determina le corrispondenze: queste dipendono da vincoli geometrici, fotometrici e di continuità.

L'area fusiva di Panum è una tolleranza alla disparità entro la quale può verificarsi fusione percettiva. Non è una superficie fisica nello spazio né una costante universale indipendente dallo stimolo. Burt e Julesz (1980) mostrano che, in presenza di più elementi vicini, il gradiente di disparità può essere più determinante della sola disparità assoluta.

Una formula locale semplificata per la disparità orizzontale è
\[
\Delta_h\simeq fb\left(\frac1Z-\frac1{Z_f}\right),
\]
con \(f\) focale efficace, \(b\) baseline interpupillare, \(Z\) profondità dell'oggetto e \(Z_f\) profondità di fissazione. Segni e unità dipendono dalla convenzione: è un'approssimazione di geometria stereoscopica, non una legge universale della fisiologia visiva.

Il dossier già presente, docs/research/BINOCULAR_SPECTRAL_COMBINATORIAL_CONES_FEEC.md, approfondisce campionamento retinico, Zernike, Panum, ricostruzione binoculare, combinatoria e FEEC. Questo documento lo assume come dossier specialistico collegato, non lo sostituisce.

## 8. Q6: discretizzazione candidata e cardinalità

La struttura Q6 di riferimento è \(T\times T\), con \(8\times8=64\) stati e decomposizione
\[
64=1+7+7+49.
\]
La lettura di lavoro è: 1 riferimento comune; primo 7, prima famiglia; secondo 7, seconda famiglia; 49 combinazioni incrociate. La cardinalità \(7\times7=49\) è un fatto combinatorio una volta fissate le famiglie. Non prova che le 49 combinazioni siano linearmente indipendenti, osservabili o fisicamente realizzate; non prova neppure che i due gruppi corrispondano ai due occhi.

Sia \(V_{Q6}\) uno spazio di segnali sui 64 stati. Si possono definire operatori candidati
\[
A_L:V_{Q6}\to W_L,\qquad A_R:V_{Q6}\to W_R
\]
e il loro operatore congiunto. Verifiche necessarie:
1. costruire esplicitamente le matrici da operatori ottici/di misura o da un modello dichiarato;
2. calcolare rango e nucleo esatti, se i coefficienti sono esatti;
3. distinguere indipendenza lineare, distinguibilità osservativa e compatibilità fisica;
4. verificare equivarianza rispetto alle simmetrie Q6 dichiarate;
5. confrontare ricostruzione discreta e modello continuo.

**Cautela di coerenza:** il dossier binoculare preesistente contiene anche una struttura candidata 6+7 con 42 coppie e dichiara che è distinta dalla decomposizione canonica 1+7+7+49. Le due costruzioni non vanno fuse per analogia. La mappa fra esse resta OPEN e richiede un certificato.

Criteri di falsificazione dell'ipotesi Q6-binoculare: assenza di una mappa esplicita dagli stati Q6 ai due canali; mancato aumento del rango congiunto dove previsto; instabilità sotto perturbazioni ammissibili; violazione delle simmetrie dichiarate; dipendenza da etichette o basi arbitrarie.

## 9. FEEC e trasporto anisotropo

Il ponte fra geometria continua e discretizzazione passa per i complessi differenziali. Il complesso di de Rham è
\[
0\to\Omega^0(M)\xrightarrow{d}\Omega^1(M)
\xrightarrow{d}\Omega^2(M)\to\cdots,\qquad d^2=0.
\]
Nel FEEC si costruiscono sottospazi discreti \(V_h^k\) e proiezioni compatibili. La proprietà strutturale è
\[
d\,\pi_h^k=\pi_h^{k+1}d.
\]
Questa proiezione di complesso non è la stessa cosa della proiezione ottica di un'immagine.

Per una mappa differenziabile \(F:\widehat K\to K\), il pullback delle forme soddisfa
\[
F^*(d\omega)=d(F^*\omega).
\]
È una proprietà naturale della derivata esterna. Il trasporto di campi vettoriali e forme di diverso grado si esprime con le trasformazioni di Piola appropriate: non esiste un'unica formula valida per ogni grado.

L'anisotropia può provenire da:
- Jacobiano della mappa geometrica e suoi valori singolari;
- metrica non isotropa;
- tensori costitutivi del mezzo, per esempio permittività e permeabilità;
- norme pesate usate per stabilità e approssimazione.

La commutazione con \(d\) non dimostra da sola una stima anisotropa uniforme. Occorre fissare famiglia di mappe, grado delle forme, tensore costitutivo, norme e costanti dipendenti dal rapporto fra valori singolari del Jacobiano.

Programma minimo: dichiarare \(F,J_F\); fissare le trasformazioni di Piola per ciascun grado; specificare metrica/tensore anisotropo; dimostrare il diagramma commutativo; derivare stime di stabilità e approssimazione con dipendenza esplicita dalla distorsione; verificare convergenza su famiglie di mesh. Arnold–Falk–Winther (2006) e Hiptmair (2002) fondano il quadro FEEC/elettromagnetico, ma le stime anisotrope per la specifica geometria Q6 vanno dimostrate separatamente.

## 10. Teoria dell'informazione e problemi inversi

Shannon fornisce una misura quantitativa dell'informazione di una sorgente e della capacità di un canale; non identifica automaticamente informazione, significato o conoscenza geometrica.

I problemi inversi distinguono:
- esistenza: esiste uno stato compatibile con i dati?
- unicità: lo stato è determinato univocamente?
- stabilità: piccole variazioni dei dati producono piccole variazioni della ricostruzione?

Le tre proprietà vanno studiate separatamente. La regolarizzazione affronta spesso la stabilità quando il problema è mal posto.

## 11. Interpretazione filosofica

La filosofia fornisce un quadro epistemologico, non una dimostrazione fisica di D1–D6.

- **Aristotele, Metafisica A 1, 980a:** la vista è particolarmente amata perché permette di conoscere molte differenze. La percezione è punto di partenza dell'esperienza, non garanzia automatica di scienza.
- **Platone, Repubblica VI, 507b–509c:** analogia del Sole e del Bene; distinzione fra visibile e intelligibile.
- **Cartesio, La Géométrie (1637):** coordinatizzazione e connessione algebra/geometria; le coordinate rappresentano posizioni rispetto a un riferimento.
- **Kant, Critica della ragion pura:** spazio e tempo come forme a priori della sensibilità; fenomeno e cosa in sé. Non attribuirgli una teoria della quinta e sesta dimensione fisica.
- **Cassirer, Filosofia delle forme simboliche:** rapporto fra percezione, simbolizzazione e costruzione delle rappresentazioni.

L'operatore \(\Pi_\theta\) è una formalizzazione fisico-matematica della misura, non una traduzione completa dell'estetica trascendentale kantiana.

## 12. Architettura sintetica D1–D6

| Livello | Contenuto | Oggetto matematico | Stato |
|---|---|---|---|
| Fondazione | Esistenza di almeno un punto | Predicato \(Point\) su \(U\) | AX-POINT-001 attivo |
| D1 | Una dimensione spaziale | Retta affine / \(K^1\) | Estensione richiesta |
| D2 | Due dimensioni spaziali | Piano affine / \(K^2\) | Estensione richiesta |
| D3 | Tre dimensioni spaziali | Spazio affine / \(K^3\), poi metrica | Estensione richiesta |
| D4 | Tempo e causalità | Spazio-tempo lorentziano | Fisica standard, prerequisiti espliciti |
| D5 | Luce e trasporto | Campo elettromagnetico, soluzioni, canale | Fisica standard; livello 5 interpretativo |
| D6 | Proiezione e osservazione | Operatore di misura e problema inverso | Matematica standard; livello 6 interpretativo |

La sequenza è un'architettura a livelli. La sua eventuale realizzazione come varietà di dimensione sei resta una domanda aperta.

## 13. Programma di lavoro

**T1 — Fondazione geometrica:** raccordare AX-POINT-001, AX-IDENTITY-002 ed EXT-GEOM-001/002; specificare quando esistono retta, piano e spazio; non introdurre distanza prima della metrica.

**T2 — Spazio-tempo:** formalizzare eventi, metrica di Minkowski e trasformazioni di Lorentz; separare spazio-tempo piatto e varietà lorentziana curva.

**T3 — Campo luminoso:** scegliere formulazione di Maxwell; specificare condizioni iniziali, al contorno e costitutive; separare campo, energia, segnale e informazione.

**T4 — Proiezione e ricostruzione:** definire operatore diretto, spazio dei dati e rumore; calcolare nucleo, rango e identificabilità; dimostrare stabilità o specificare regolarizzazione.

**T5 — Visione binoculare:** integrare il dossier specialistico; separare ottica, campionamento retinico, disparità, Panum e ricostruzione; verificare l'operatore congiunto dei due occhi.

**T6 — FEEC anisotropo:** derivare pullback/Piola per grado; specificare norme anisotrope; dimostrare stabilità e convergenza.

**T7 — Q6:** costruire mappe esplicite fra 64 stati e canali; calcolare ranghi, nuclei e simmetrie; riconciliare senza fusione arbitraria il ramo 6+7/42 con il ramo 1+7+7+49.

**T8 — Dimensione sei geometrica:** solo se D5 e D6 vengono realizzati come fibre geometriche, studiare varietà totale, carte, transizioni, metrica, causalità e osservabili che distinguano il modello da una semplice riformulazione a livelli.

## 14. Stato scientifico

**STANDARD:** geometria affine/euclidea dopo aver dichiarato le strutture; spazio-tempo di Minkowski e relatività generale; Maxwell; ottica ondulatoria e formazione delle immagini; disparità binoculare; rango-nullità e problemi inversi; complessi di de Rham e proiezioni commutanti FEEC.

**DEFINIZIONE DI MODELLO:** architettura D1–D6; \(\mathcal T\) come trasporto; \(\Pi_\theta\) come osservazione; operatori discreti \(A_L,A_R\) su Q6.

**OPEN:** D5/D6 come coordinate geometriche aggiuntive; derivazione di 1+7+7+49 da un modello ottico-binoculare; corrispondenza fisica fra i due gruppi di sette e i due occhi; ricostruzione continuo-discreta con stime di errore; teorema FEEC anisotropo specifico per la geometria e i tensori del progetto.

Nessuna voce OPEN deve essere registrata come PROVED senza un certificato autonomo.

## 15. Bibliografia ragionata

### Fondazioni geometriche e spazio-tempo
1. D. Hilbert, *Grundlagen der Geometrie*, 1899. Sistemi assiomatici geometrici.
2. A. Tarski, “What is Elementary Geometry?”, in *The Axiomatic Method*, 1959. Geometria elementare assiomatizzata.
3. A. Einstein, “Zur Elektrodynamik bewegter Körper”, *Annalen der Physik* 17 (1905), 891–921. DOI: https://doi.org/10.1002/andp.19053221004.
4. H. Minkowski, “Raum und Zeit”, *Physikalische Zeitschrift* 10 (1909), 104–111 (discorso del 1908).

### Elettromagnetismo e ottica
5. J. C. Maxwell, “A Dynamical Theory of the Electromagnetic Field”, *Philosophical Transactions of the Royal Society of London* 155 (1865), 459–512. DOI: https://doi.org/10.1098/rstl.1865.0008.
6. J. D. Jackson, *Classical Electrodynamics*, 3rd ed., Wiley, 1998.
7. M. Born and E. Wolf, *Principles of Optics: Electromagnetic Theory of Propagation, Interference and Diffraction of Light*, 7th expanded ed., Cambridge University Press, 1999. DOI: https://doi.org/10.1017/CBO9781139644181.
8. F. Zernike, “Beugungstheorie des Schneidenverfahrens und seiner verbesserten Form, der Phasenkontrastmethode”, *Physica* 1 (1934), 689–704.

### Informazione e problemi inversi
9. C. E. Shannon, “A Mathematical Theory of Communication”, *Bell System Technical Journal* 27 (1948), 379–423 e 623–656. DOI: https://doi.org/10.1002/j.1538-7305.1948.tb01338.x.
10. A. Kirsch, *An Introduction to the Mathematical Theory of Inverse Problems*, 3rd ed., Springer, 2021. DOI: https://doi.org/10.1007/978-3-030-63343-1.
11. F. Natterer, *The Mathematics of Computerized Tomography*, Wiley, 1986; ristampa SIAM, Classics in Applied Mathematics 32, 2001.
12. A. Tarantola, *Inverse Problem Theory and Methods for Model Parameter Estimation*, SIAM, 2005.

### Visione binoculare
13. B. Julesz, *Foundations of Cyclopean Perception*, University of Chicago Press, 1971.
14. P. Burt and B. Julesz, “Modifications of the classical notion of Panum's fusional area”, *Perception* 9(6) (1980), 671–682. DOI: https://doi.org/10.1068/p090671.
15. I. P. Howard and B. J. Rogers, *Binocular Vision and Stereopsis*, Oxford University Press, 1995.
16. D. Marr, *Vision: A Computational Investigation into the Human Representation and Processing of Visual Information*, W. H. Freeman, 1982.

### FEEC ed elettromagnetismo computazionale
17. D. N. Arnold, R. S. Falk and R. Winther, “Finite Element Exterior Calculus, Homological Techniques, and Applications”, *Acta Numerica* 15 (2006), 1–155. DOI: https://doi.org/10.1017/S0962492906210018.
18. R. Hiptmair, “Finite Elements in Computational Electromagnetism”, *Acta Numerica* 11 (2002), 237–339. DOI: https://doi.org/10.1017/S0962492902000041.
19. D. N. Arnold and J. Guzmán, “Local \(L^2\)-bounded commuting projections in FEEC”, *ESAIM: Mathematical Modelling and Numerical Analysis* 55 (2021), 2169–2184. DOI: https://doi.org/10.1051/m2an/2021054.

### Filosofia della conoscenza
20. Aristotele, *Metafisica*, A 1, 980a 21 ss.
21. Platone, *Repubblica*, VI, 507b–509c.
22. R. Descartes, *La Géométrie*, 1637.
23. I. Kant, *Critica della ragion pura*, 1781/1787.
24. E. Cassirer, *Philosophie der symbolischen Formen*, 1923–1929.

### Riferimenti interni THEOREM
- axioms/AX-POINT-001.md — fondazione assiomatica del punto.
- axioms/EXTENSIONS.md — registro delle estensioni geometriche e relativistiche.
- docs/AQUARIUS_Q6_ELECTROMAGNETIC_BRIDGE.md — ponte Q6/elettromagnetismo discreto e limiti dichiarati.
- docs/research/BINOCULAR_SPECTRAL_COMBINATORIAL_CONES_FEEC.md — visione binoculare, campionamento, Panum, Zernike e FEEC.
- docs/Q6_D5_D4_LIOUVILLE_BRIDGE.md — omonimia interna D5/D4: il D5 spettrale lì definito non è la quinta struttura luminosa di questo dossier.
- docs/REPOSITORY_GUIDE.md — stati epistemici e regole di registrazione.

## 16. Conclusione

La tesi formalizzabile non è che la luce aggiunga automaticamente una coordinata allo spazio-tempo o che la proiezione sia già una sesta dimensione fisica. È la catena:
\[
\boxed{\text{geometria dello spazio-tempo}
\to\text{campo e propagazione luminosa}
\to\text{misura e proiezione}
\to\text{ricostruzione}.}
\]
D1–D4 descrivono supporto geometrico e temporale; D5 il campo e il trasporto; D6 l'osservazione e la rappresentazione. La priorità scientifica è definire l'operatore diretto, studiarne nucleo, rango e stabilità, quindi verificarne la discretizzazione su Q6. La costruzione resta aperta alle intuizioni del progetto senza confondere analogie, modelli e risultati dimostrati.


## 17. Integrazione con le PR ottiche e FEEC già aperte nel repository

Al 15 dicembre 2026 risultano aperte PR che sviluppano parti operative del presente schema. Sono richiamate come evidenza di lavoro in corso, non come risultati già integrati in main o automaticamente accettati come teoremi.

### 17.1 PR #1367 — spettro, luce, informazione e Q6

La nota research/vesica_spacetime_audit/21_spettro_luce_q6.md propone una catena concreta:

\[
L(\lambda,x,\theta,t)\to(c_L,c_R)\to(f_L,f_R)\to Q6.
\]

Distingue correttamente quattro oggetti che non vanno identificati:
- spettro elettromagnetico \(L(\lambda)\);
- campo radiativo/ottico dipendente anche da posizione, direzione e tempo;
- spettro matematico di un operatore;
- coefficienti modali di Zernike.

L'operatore spettrale verso i tre canali conici per occhio è modellato mediante integrali di sensibilità. La nota dichiara che le sensibilità impiegate sono funzioni lognormali esemplificative, non primarie cone fundamentals misurate. Il rango non superiore a sei descrive la compressione del particolare operatore modellato, non una proprietà universale della visione.

La nota evidenzia un punto metodologico importante: una fusione media dei due canali può cancellare la disparità utile alla profondità. I canali sinistro e destro devono quindi rimanere distinti almeno fino alla fase di corrispondenza stereoscopica. La fattorizzazione \(H_{\rm spec}\otimes H_{\rm spat}\otimes H_{\rm binoc}\) è dichiarata formale, non una fattorizzazione esatta dimostrata.

**Conseguenza per D5–D6:** D5 va descritto come campo radiativo e propagazione; D6 come catena di operatori distinti, non come un unico atto di proiezione. La sequenza può comprendere risposta spettrale, formazione dell'immagine, campionamento, matching e codifica Q6.

### 17.2 PR #1364 e #1369 — campionamento discreto e vincolo di Panum

La PR #1364 propone una regola a otto zone per ciascun occhio e associa la coppia di zone a uno stato di \(T\times T\). L'audit del JSON registra 63 stati raggiunti su 64 e surjective=false, mentre la nota Markdown dichiara erroneamente 64/64: la suriettività non è quindi dimostrata. Anche la semantica dello stato 0 come riferimento neutro è da correggere. La compatibilità delle etichette è più frequente vicino alla soglia sintetica scelta che lontano, ma non costituisce da sola una verifica fisiologica dell'area di Panum. La regola resta modellistica e la sua canonicalità OPEN.

La PR #1369 confronta tale regola con una quantizzazione Voronoi/Lloyd. La quantizzazione ottimale riequilibra la popolazione del settore 7_L, ma peggiora drasticamente la corrispondenza delle zone vicino all'orottero. Il risultato è un utile controesempio all'idea che la sola compressione statistica renda una discretizzazione percettivamente corretta.

**Conclusione:** la funzione obiettivo per il campionamento deve includere geometria delle corrispondenze e tolleranza fusiva, non soltanto densità dei dati o bilanciamento delle zone. I numeri riportati sono risultati di esperimenti sintetici e dipendono dalla scena, dal modello e dalla regola adottata.

### 17.3 PR #1363 e #1368 — trasporto anisotropo e masse di Hodge

La PR #1363 confronta famiglie finite di pesi uniformi, per-direzione, fattorizzati per lo stesso fattore, dipendenti dall'altro fattore e casuali. I commutatori numerici indicano preservazione della decomposizione \(1+7+7+49\) per le prime famiglie e leakage per le seconde. È un audit computazionale importante, ma il campionamento di cinque famiglie di pesi non prova da solo un teorema universale “se e solo se” per tutte le possibili anisotropie.

La PR #1368 estende il controllo a un Laplaciano di Hodge con prescrizioni di massa. La nota disponibile dichiara risultati sul Laplaciano delle 0-forme e lascia condizionali le forme di grado \(k\geq1\), le matrici di massa non diagonali e la convergenza al continuo.

**Conclusione FEEC:** i risultati computazionali sostengono una congettura strutturale di compatibilità fra fattorizzazione per fattore e preservazione dei settori. Per elevare la congettura a teorema generale occorrono una classe di operatori precisamente definita, ipotesi necessarie e sufficienti, prova simbolica e controesempi certificati fuori classe.

### 17.4 PR #1366 — modello ottico e osservatore ideale

La nota di validazione richiama la ricostruzione pesata dei due canali e la triangolazione stereoscopica. Qualifica correttamente:
- la fusione lineare come approssimazione di primo ordine in condizioni controllate;
- i pesi come potenzialmente dipendenti dal segnale/contrasto;
- la fusione come limitata dal regime di compatibilità, con soppressione e diplopia fuori da esso;
- il matching come problema di corrispondenza/ottimizzazione, non semplice somma.

La ricerca bibliografica identifica Cottaris, Wandell, Rieke e Brainard (2020), Journal of Vision 20(7):17, DOI 10.1167/jov.20.7.17, ma il lavoro riguarda la sensibilità al contrasto spaziale e non dimostra la fusione binoculare lineare. Non va usato come fonte a sostegno di tale affermazione. La citazione “Georgeson & Wallis (1976)” resta priva di metadati identificabili e va rimossa o completata. La formulazione \(R_LH_L+R_RH_R=I\) è una condizione di ricostruzione nel modello lineare, non una legge fisiologica universale.

### 17.5 Stato delle PR e regola di integrazione

Riferimenti di lavoro:
- PR #1363 — trasporto anisotropo: https://github.com/fabianleonaressi95/theorem/pull/1363
- PR #1364 — mappa campionamento/Q6: https://github.com/fabianleonaressi95/theorem/pull/1364
- PR #1366 — validazione del modello ottico: https://github.com/fabianleonaressi95/theorem/pull/1366
- PR #1367 — spettro, luce e ricostruzione Q6: https://github.com/fabianleonaressi95/theorem/pull/1367
- PR #1368 — massa di Hodge anisotropa: https://github.com/fabianleonaressi95/theorem/pull/1368
- PR #1369 — campionamento ottimale e Panum: https://github.com/fabianleonaressi95/theorem/pull/1369

Prima del merge, le note e gli audit di queste PR restano branch-local. Il presente dossier ne sintetizza i risultati dichiarati e le limitazioni, senza attribuire loro lo stato PROVED nel registro principale.


## 18. Audit indipendente delle PR ottiche e FEEC #1363–#1369

L'audit puntuale è registrato in docs/research/AUDIT_OPTICAL_FEEC_PRS_1363_1369.md. Le conclusioni da recepire nel programma D1–D6 sono:

1. La partizione dei 64 stati in blocchi di cardinalità \(1+7+7+49\) è distinta dalla decomposizione ANOVA dello spazio delle funzioni, anche se le dimensioni coincidono. La prima è una partizione di punti; la seconda una somma diretta di sottospazi funzionali. Il raccordo percettivo va costruito esplicitamente.
2. PR #1364: il JSON dà 63/64 e surjective=false; la dichiarazione di suriettività nel testo è errata. La zona etichettata 0 non è attualmente una zona neutra centrata sulla fissazione; il test monoculare è codificato per definizione, non simulato.
3. PR #1366: \(R_LH_L+R_RH_R=I\) è una condizione algebrica di ricostruzione, non una legge fisiologica. Il riferimento JOV 2020 non prova fusione binoculare lineare.
4. PR #1367: l'operatore di fusione è calcolato ma non usato per generare Q6; le risposte dei coni e le coordinate retiniche sono sottoprocedure parallele. Il rango della matrice discreta 6×40 non è il rango dell'operatore continuo radiance-to-retina. La formula dei conteggi Zernike va corretta.
5. PR #1363 e #1368: gli audit sostengono esempi numerici per il grafo prodotto e per il Laplaciano pesato su 0-cochain; le equivalenze necessarie e sufficienti richiedono una prova simbolica. Il test k=1 e la sola \(\Delta_0\) non costituiscono un teorema FEEC generale.
6. PR #1369: il codice esegue Lloyd/k-means euclideo non pesato; la corrispondenza fra etichette dei due occhi e la stabilità della partizione non sono certificate.

Di conseguenza, le PR sono riferimenti di ricerca utili, ma le loro conclusioni restano NUMERIC, MODEL, CONDITIONAL o OPEN nei punti indicati. Nessun risultato è promosso a PROVED sulla sola base dei campioni numerici.


## 19. Asse radiale, proiezione monoculare e triangolazione

### 19.1 Correzione geometrica: la profondità non è un quarto asse spaziale
La descrizione ottica centrata sull'occhio deve esplicitare la coordinata radiale. In coordinate sferiche un punto rispetto al centro di proiezione \(O\) è descritto da
\[
P=O+r\,\mathbf u(\theta,\phi),\qquad r>0,
\]
dove \(r\) è la distanza radiale e \((\theta,\phi)\) individuano la direzione. La terna \((r,\theta,\phi)\) descrive ancora tre dimensioni spaziali, non quattro: il raggio è una coordinata dello spazio tridimensionale, non una dimensione aggiuntiva.

In coordinate cartesiane eye-centred, la stessa geometria si scrive \(P-O=(x,y,z)\), scegliendo per esempio \(z\) lungo l'asse ottico e \(x,y\) nel piano trasversale. La distanza è
\[
r=\|P-O\|=\sqrt{x^2+y^2+z^2}.
\]
Il teorema di Pitagora calcola la distanza quando le componenti sono note; non ricava da solo la profondità da una singola immagine.

### 19.2 Che cosa determina un solo occhio
Nel modello di camera stenopeica, un punto \(P=O+r\mathbf u\) proietta sul medesimo punto immagine per ogni \(r>0\), se la direzione \(\mathbf u\) resta invariata. L'immagine monoculare identifica quindi una direzione/raggio visuale, non la posizione tridimensionale completa. La profondità può essere stimata usando informazioni aggiuntive: dimensione nota, prospettiva, occlusione, sfocatura, movimento parallattico, accomodazione o conoscenza della scena. Questi indizi introducono vincoli o prior, non cancellano l'ambiguità geometrica della sola proiezione.

Formalmente, per la proiezione prospettica ideale
\[
\pi(x,y,z)=\left(f\frac{x}{z},f\frac{y}{z}\right),\quad z>0,
\]
si ha \(\pi(\lambda x,\lambda y,\lambda z)=\pi(x,y,z)\) per ogni \(\lambda>0\). Il nucleo dell'informazione geometrica perduta è dunque la scala lungo il raggio visuale.

### 19.3 Il terzo punto e la triangolazione
Per determinare una distanza metrica con la trigonometria occorre un vincolo ulteriore: per esempio un secondo centro di osservazione noto, oppure un punto di riferimento la cui posizione sia nota. Con due occhi \(O_L,O_R\), la base oculare \(b=|O_LO_R|\) e due direzioni di vista calibrate definiscono un triangolo. L'intersezione delle due rette visuali determina \(P\) nel caso ideale; con rumore si stima il punto di minima distanza fra le rette.

Nel modello stereo rettificato, per focal length \(f\), baseline \(b\) e disparità \(d\) misurata sul piano immagine:
\[
Z=\frac{fb}{d}.
\]
La formula richiede calibrazione, corrispondenze fra immagini e disparità non nulla; non è una legge applicabile senza tali ipotesi. La visione binoculare fornisce quindi una triangolazione naturale, mentre il monocolo necessita di indizi aggiuntivi o di movimento.

Il “terzo punto” può anche essere un riferimento esterno noto \(A\): conoscendo \(OA\), gli angoli del triangolo \(OAP\) o altri vincoli sufficienti, si può risolvere la distanza. Il punto aggiuntivo non deve essere necessariamente un secondo occhio; ciò che conta è la presenza di una baseline o di vincoli geometrici indipendenti.

### 19.4 Conseguenza per D1–D6
Questa correzione precisa il ruolo delle sei fasi:
- D1–D3: spazio tridimensionale; la coordinata radiale è esplicita nella parametrizzazione eye-centred \((r,\theta,\phi)\), senza essere una quarta dimensione spaziale.
- D4: tempo e struttura causale relativistica.
- D5: campo luminoso e propagazione del segnale, che trasporta direzione, spettro, fase, polarizzazione e tempi di arrivo.
- D6: formazione della rappresentazione/proiezione, che in monoculare collassa i punti lungo un raggio visuale nella stessa posizione immagine; nel binoculare combina due proiezioni calibrate e può recuperare profondità per triangolazione.

D5 e D6 restano livelli funzionali del modello, non coordinate supplementari dello spazio-tempo. L'asse radiale non va aggiunto come D7: va reso esplicito dentro D1–D3 e nella geometria della proiezione D6.

### 19.5 Implicazione per Q6 e i due gruppi di sette
La coppia di canali oculari può essere modellata come due mappe di proiezione distinte \(\pi_L,\pi_R\), con centri \(O_L,O_R\). Le loro immagini non vanno mediate prima della calibrazione e della corrispondenza. Il dato stereoscopico è la relazione fra le due osservazioni, in particolare la disparità e la sua geometria, non la semplice uguaglianza delle etichette di zona.

La partizione Q6 \(1+7+7+49\) può codificare due famiglie di stati e le loro combinazioni, ma non è ancora dimostrato che i blocchi 7 e 49 coincidano con canali monoculari e informazione di profondità. Il passaggio richiede una mappa esplicita da raggi visuali/coppie di raggi a stati Q6, una definizione del riferimento neutro e un audit di rango/iniettività sul dominio dichiarato.

**Stato:** geometria prospettica e triangolazione classiche; loro uso come architettura D1–D6 ben definito; identificazione dei settori Q6 con classi percettive OPEN.
