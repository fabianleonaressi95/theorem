# Q6–Vesica–Sfera in volo: modello 3+1 e 49 modi misti

**Stato:** OPEN — programma matematico e sperimentale; nessuna legge dinamica superaurea è assunta come dimostrata.

## 1. Scopo

Formalizzare l'ipotesi secondo cui la sovrapposizione geometrica associata a due momenti del moto di una sfera determina un ventaglio di direzioni accessibili. Il riferimento geometrico è la vesica piscis canonica; il modello discreto conserva integralmente la decomposizione Q6

\[
64=1+7+7+49.
\]

Il caso applicativo iniziale è un pallone da calcio in volo, prima in aria ferma e poi con resistenza aerodinamica, rotazione e forza di Magnus.

## 2. Vesica canonica: identità esatta

Siano due cerchi complanari di raggio \(R\), con centri separati da \(d\). Per \(0\le d\le 2R\), la lunghezza della corda comune è

\[
\ell(d)=2\sqrt{R^2-\frac{d^2}{4}}.
\]

Nella configurazione canonica \(d=R\):

\[
\boxed{\ell(R)=\sqrt{3}\,R.}
\]

Questa è un'identità euclidea esatta. La corda comune non va confusa con la distanza fra i centri, né con la distanza percorsa dalla sfera in un intervallo temporale.

Introduciamo la distanza adimensionale

\[
q=\frac{d}{R},\qquad
\frac{\ell}{R}=\sqrt{4-q^2},\quad 0\le q\le2.
\]

Il valore canonico è \(q=1\). La regione di sovrapposizione esiste per \(q<2\). Se \(q>2\), i cerchi non si intersecano.

**Nota tridimensionale.** Due sfere di raggio \(R\), con centri distanti \(d\), si intersecano secondo una circonferenza quando \(0<d<2R\). La circonferenza d'intersezione giace nel piano mediano e ha raggio \(\sqrt{R^2-d^2/4}\). La corda \(\sqrt3R\) è la corda di una sezione circolare canonica, non il raggio della circonferenza d'intersezione 3D.

## 3. Cinematica della sfera

Sia \(\mathbf r(t)\) il centro della sfera. Per due istanti \(t\) e \(t+\Delta t\), definiamo

\[
\mathbf s(t,\Delta t)=\mathbf r(t+\Delta t)-\mathbf r(t),\qquad
d(t,\Delta t)=\|\mathbf s(t,\Delta t)\|,\qquad
q(t,\Delta t)=d/R.
\]

Per intervalli piccoli,

\[
\mathbf s=\mathbf v(t)\Delta t+
\frac12\mathbf a(t)(\Delta t)^2+O((\Delta t)^3).
\]

La direzione tangente istantanea è \(\mathbf v/\|\mathbf v\|\), quando \(\mathbf v\ne0\). Le direzioni cinematicamente accessibili vanno definite separatamente come insieme di velocità o accelerazioni compatibili con le condizioni iniziali, le forze e i vincoli.

### Dinamica di volo

Un modello minimo è

\[
m\dot{\mathbf v}=m\mathbf g+\mathbf F_D+\mathbf F_M,
\qquad \dot{\mathbf r}=\mathbf v.
\]

Per esempio, una parametrizzazione standard della resistenza è

\[
\mathbf F_D=-\tfrac12\rho C_D A\|\mathbf v_{rel}\|\mathbf v_{rel},
\]

dove \(\mathbf v_{rel}\) è la velocità rispetto all'aria. La forza di Magnus dipende dalla rotazione e dalla velocità relativa; una forma fenomenologica possibile è proporzionale a \(\boldsymbol\omega\times\mathbf v_{rel}\), con coefficiente da stimare sperimentalmente. Non si fissano coefficienti senza dati.

## 4. Spazio Q6 di 64 stati

Si rappresenta Q6 come prodotto di due insiemi di otto configurazioni (per esempio due trigrammi):

\[
\mathcal Q_6=\{(a,b):a,b\in\{0,1,\ldots,7\}\},
\qquad |\mathcal Q_6|=64.
\]

Scelto uno stato di riferimento \((0,0)\), la decomposizione canonica è

\[
\begin{aligned}
\mathcal Q_6={}&\{(0,0)\}
\sqcup\{(a,0):a\ne0\}
\sqcup\{(0,b):b\ne0\}\\
&\sqcup\{(a,b):a\ne0,\ b\ne0\},
\end{aligned}
\]

con cardinalità \(1+7+7+49\). I 49 stati misti non vengono eliminati né compressi.

La lettura **3+1** va intesa anzitutto in senso relativistico: un evento è descritto da quattro coordinate
\[
X^\mu=(ct,x,y,z),\qquad \mu=0,1,2,3,
\]
con tre coordinate spaziali e una coordinata temporale. Non si tratta dei quattro momenti statistici di una distribuzione. La metrica di Minkowski, nella convenzione \((-+++ )\), è
\[
ds^2=\eta_{\mu\nu}dX^\mu dX^\nu=-c^2dt^2+dx^2+dy^2+dz^2.
\]
La traiettoria del centro del pallone è una linea d'universo \(X_b^\mu(\tau)\); ogni giocatore ha una propria linea d'universo \(X_i^\mu(\tau_i)\). Un segnale luminoso ideale collega eventi separati da intervalli nulli, \(ds^2=0\). Perciò l'osservazione non è istantanea a distanza: l'evento del pallone visto dal giocatore è sul suo cono di luce passato.

Questa struttura 3+1 è cinematica relativistica e non va identificata automaticamente con i quattro settori dimensionali \(1+7+7+49\) di Q6. La partizione Q6 resta una decomposizione combinatoria di 64 stati. Un'eventuale mappa tra coordinate/eventi 3+1 e stati Q6 deve essere definita separatamente e verificata.

## 5. Stato a 64 componenti e operatore di evoluzione

Scriviamo

\[
\Psi(\tau)=
(u_0,u_P,u_A,u_M)^T
\in\mathbb R^{1}\oplus\mathbb R^7
\oplus\mathbb R^7\oplus\mathbb R^{49}.
\]

Un'evoluzione lineare locale candidata è

\[
\frac{d\Psi}{d\tau}=H(\tau)\Psi,
\]

con matrice a blocchi

\[
H=
\begin{pmatrix}
H_{00}&H_{0P}&H_{0A}&H_{0M}\\
H_{P0}&H_{PP}&H_{PA}&H_{PM}\\
H_{A0}&H_{AP}&H_{AA}&H_{AM}\\
H_{M0}&H_{MP}&H_{MA}&H_{MM}
\end{pmatrix}.
\]

Le dimensioni dei blocchi sono determinate dalle taglie \(1,7,7,49\). In assenza di una legge fisica derivata, gli elementi di \(H\) restano parametri o funzioni da identificare, non coefficienti da inventare.

Se si postula conservazione della norma euclidea \(\|\Psi\|^2\), una condizione sufficiente è \(H^T=-H\). Se si adotta una metrica interna diversa \(G\), la condizione diventa \(H^TG+GH=0\). Queste sono scelte di modello, non conseguenze automatiche della vesica.

## 6. Ipotesi direzionale falsificabile

**H1 — ipotesi dei tre centri.** Alla configurazione canonica \(q=1\), una regola di lettura dello stato Q6 individua tre direzioni privilegiate, associate al nucleo cinematico 3+1.

**H2 — dipendenza dalla sovrapposizione.** Il numero o la misura delle direzioni accessibili varia con \(q\) e con la geometria della sovrapposizione. La monotonia ipotizzata (più direzioni quando i due momenti sono vicini, meno quando si allontanano) deve essere testata; non è deducibile dalla sola formula della corda.

**H3 — accoppiamento misto.** La variazione di \(q\) modifica gli accoppiamenti tra i settori pur mantenendo tutte le 49 componenti miste. Una possibile parametrizzazione è

\[
H(q,\tau)=H^{(0)}+f(q)H^{(V)}+K(\tau),
\]

dove \(f\) è una funzione da scegliere e confrontare, \(H^{(V)}\) codifica l'accoppiamento associato alla geometria della vesica e \(K\) gli effetti cinematici/aerodinamici. Nessuna forma di \(f\) è privilegiata senza verifica.

**H4 — previsione empirica.** A parità di velocità iniziale, rotazione e condizioni atmosferiche, il modello Q6–vesica deve migliorare la previsione delle direzioni di uscita o delle traiettorie rispetto a un modello cinematico/aerodinamico di riferimento.

## 7. Protocollo numerico e dati

1. **Geometria ideale:** verificare numericamente le formule della corda e dell'intersezione per una griglia di valori \(q\); includere i casi limite \(q=0,1,2\).
2. **Moto balistico:** simulare una sfera senza resistenza e senza spin; confrontare la soluzione numerica con la parabola analitica.
3. **Aerodinamica:** aggiungere drag, spin e Magnus, stimando i parametri da dati misurati o riportando intervalli di incertezza.
4. **Tracking:** convertire coordinate normalizzate del pallone in metri usando le dimensioni effettive del campo; ricavare \(\mathbf r(t),\mathbf v(t),\mathbf a(t)\) con filtri dichiarati e analisi di sensibilità.
5. **Q6:** associare ogni campione cinematico a un vettore \(\Psi\) tramite una codifica esplicita e riproducibile; conservare la decomposizione \(1+7+7+49\).
6. **Confronto:** valutare errore di previsione, calibrazione, robustezza per intervalli temporali e generalizzazione a traiettorie non usate per la stima.
7. **Ablazioni:** confrontare modello completo, modello senza modi misti, modello senza accoppiamento vesica e baseline puramente aerodinamica.

I dati evento (passaggi e tiri) non equivalgono a tracking continuo. Le coordinate dei giocatori e del pallone vanno usate solo quando il dataset le fornisce effettivamente, documentando frequenza, unità, sistema di riferimento e dati mancanti.

## 8. Criteri di stato

- **PROVED:** identità geometriche dimostrate, come \(\ell(R)=\sqrt3R\).
- **EXACT_CERTIFICATE:** proprietà finite/algebriche verificate con certificato riproducibile.
- **NUMERIC:** risultati di simulazioni o fit, con codice, dati e tolleranze.
- **CONDITIONAL:** teoremi validi sotto ipotesi esplicite, per esempio skew-simmetria di \(H\).
- **OPEN:** identificazione fisica dei tre centri, legge direzionale, mappa 3+1, dinamica dei 49 modi misti e validazione sui dati.

## 9. Cosa non si deve concludere

- \(\sqrt3R\) è una lunghezza di corda canonica; non è di per sé una legge del volo.
- La vicinanza tra due posizioni non implica automaticamente un numero maggiore di direzioni fisicamente realizzabili.
- I tre assi spaziali più il tempo non identificano automaticamente una sottostruttura canonica dei 64 stati.
- La presenza dei 49 modi misti nella decomposizione combinatoria non prova ancora che essi siano gradi di libertà fisici.
- Una correlazione nei dati calcistici non dimostra causalità né universalità.

## 10. Obiettivo del primo rilascio

Il primo rilascio deve contenere:
- formule geometriche esatte e test dei casi limite;
- simulatore della sfera in volo con parametri espliciti;
- codifica Q6 documentata a 64 stati;
- operatori a blocchi con dimensioni verificate;
- analisi riproducibile e classificazione dei risultati secondo PROVED / EXACT_CERTIFICATE / NUMERIC / CONDITIONAL / OPEN.

**Conclusione:** la geometria canonica della vesica è esatta; il collegamento tra sovrapposizione, tre direzioni, nucleo 3+1 e accoppiamento dei 49 modi misti è il programma di ricerca da formalizzare e sottoporre a test.


## 11. Implementazione numerica iniziale

Implementazione: `research/simulations/q6_vesica_sphere_flight.py`.
Test: `tests/test_q6_vesica_sphere_flight.py`.

Esecuzione dalla root del repository:

```bash
python3 research/simulations/q6_vesica_sphere_flight.py --output q6_vesica_flight.csv
python3 -m pytest tests/test_q6_vesica_sphere_flight.py -q
```

Parametri modificabili da CLI: durata, frequenza di campionamento, velocità iniziale orizzontale/verticale, vettore di spin, coefficiente fenomenologico di Magnus, intensità di accoppiamento Q6 e file CSV di output.

Il simulatore:
- integra il modello puntiforme della sfera con gravità, drag quadratico e termine di Magnus opzionale;
- confronta la posizione con quella a tempo successivo (t+\Delta t), con default (\Delta t=R/\|v_0\|), così che la separazione iniziale sia canonica (d\simeq R);
- calcola (q=d/R), la corda della vesica e il peso normalizzato (w(q)=\ell(d)/(\sqrt3R));
- costruisce il grafo 6-cubo sui 64 stati ((a,b)\in\{0,\ldots,7\}^2), con 192 archi;
- usa un generatore reale antisimmetrico orientato e integra (\dot\Psi=\kappa w(q)K\Psi), preservando la norma euclidea;
- esporta le quattro norme settoriali (1,7,7,49), oltre alle osservabili cinematiche.

**Interpretazione:** l'orientamento degli archi e il generatore antisimmetrico sono una scelta numerica riproducibile per un primo esperimento di trasporto sul grafo Q6. Il peso (w(q)) è una scelta di accoppiamento motivata dalla corda canonica. Né questo generatore né il suo accoppiamento sono derivati da una teoria fisica; non costituiscono prova che i 49 modi siano gradi di libertà del pallone. Il conteggio di direzioni accessibili non è ancora implementato: richiede una definizione operativa indipendente e falsificabile.

Test previsti: identità canonica \(\ell(R)=\sqrt3R\), limiti della corda, partizione disgiunta dei 64 stati, antisimmetria del generatore e conteggio di 192 archi, limite balistico senza drag e conservazione della norma Q6.
