# Q6, due Singer di ordine 7 e bipiramide eptagonale — audit

**Data:** 2026-12-25  
**Stato:** EXACT_ALGEBRAIC_CHECKS (riproducibili dallo script allegato); nessuna CI eseguita in questo salvataggio.  
**Branch:** `q6-heptagonal-bipyramid-singer-audit-2026-12-25`

## 1. Modello e generatori

Si identifica
\[
Q_6=V\oplus V,\qquad V=\mathbb F_2^3.
\]
Con vettori colonna, si pongono
\[
A=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix},\quad
B=\begin{pmatrix}0&0&1\\1&0&0\\0&1&1\end{pmatrix},\quad
P=\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix}.
\]
I controlli esatti su \(\mathbb F_2\) sono
\[
A^7=B^7=I,\quad A\ne I,\quad B\ne I,\quad P^2=I,
\quad PAP=B^{-1}.
\]
Quindi A e B hanno ordine esattamente 7. I rispettivi polinomi caratteristici sono
\(x^3+x+1\) e \(x^3+x^2+1\), reciproci.

Definiamo
\[
L(x,y)=(Ax,y),\quad R(x,y)=(x,By),\quad
S_P(x,y)=(Py,Px),\quad D=LR.
\]
Allora
\[
L^7=R^7=S_P^2=1,\quad LR=RL,\quad
S_PLS_P=R^{-1},\quad S_PRS_P=L^{-1}.
\]
In particolare
\[
D^7=S_P^2=1,\qquad S_PDS_P=D^{-1}.
\]
Il gruppo \(\langle D,S_P\rangle\) è il diedrale di ordine 14. Il gruppo più grande \(\langle L,R,S_P\rangle\) è
\((C_7\times C_7)\rtimes C_2\), di ordine 98.

## 2. Orbite sui 64 stati

L'enumerazione esatta dei 64 vettori binari sotto \(D,S_P\) dà nove orbite:
\[
\boxed{64=1+14+7\cdot7.}
\]
Più precisamente: un'orbita fissa (lo zero), un'orbita libera di 14 elementi e sette orbite di 7 elementi. Le orbite di cardinalità 7 hanno stabilizzatore generato da una riflessione; l'orbita di cardinalità 14 ha stabilizzatore banale.

Lo script allegato verifica anche le relazioni di gruppo, la coniugazione, l'enumerazione e gli stabilizzatori, non soltanto la somma delle cardinalità.

## 3. Mappa equivarante sui nove vertici: costruzione corretta

Sia \(\mathcal B_7\) l'insieme dei nove vertici della bipiramide eptagonale: due apici \(N,S\) e sette vertici equatoriali \(v_j\), \(j\in\mathbb Z/7\).

L'azione diedrale è
\[
D(N)=N,\quad D(S)=S,\quad D(v_j)=v_{j+1};
\qquad
S_P(N)=S,\quad S_P(S)=N,\quad S_P(v_j)=v_{-j}.
\]
La decomposizione del bersaglio è \(2+7\): l'orbita degli apici ha stabilizzatore di ordine 7, quella equatoriale stabilizzatore di ordine 2.

**Correzione importante:** l'orbita libera di 14 stati in Q6 può essere mappata equivariantemente sui due apici. Sotto il sottogruppo ciclico \(\langle D\rangle\), quell'orbita libera si divide in due cicli di sette stati, scambiati da \(S_P\). Non è corretto dire che D agisca transitivamente sui 14 stati.

Per ogni orbita libera scelta con rappresentante \(x\), si definisce
\[
\Phi(gx)=gN,\qquad g\in D_7.
\]
La definizione è ben posta perché lo stabilizzatore di \(x\) è banale, ed è suriettiva sui due apici.

Per ciascuna orbita di 7 stati, il suo stabilizzatore è una riflessione \(\langle D^iS_P\rangle\). Si sceglie il vertice equatoriale \(v_j\) il cui stabilizzatore è la stessa riflessione, cioè \(2j=i\pmod 7\), e si pone
\[
\Phi(gx)=g v_j.
\]
La definizione è ben posta perché gli stabilizzatori coincidono. Ciascuna delle sette orbite di 7 stati può quindi essere mandata equivariantemente sull'orbita equatoriale.

Unendo queste mappe si ottiene una mappa suriettiva ed equivarante
\[
\boxed{\Phi:Q_6\setminus\{0\}\longrightarrow V(\mathcal B_7).}
\]
La costruzione non è canonica: richiede la scelta di un'orbita libera, dei rappresentanti e delle identificazioni delle orbite di sette elementi. Lo script costruisce e verifica una scelta esplicita per ogni orbita.

Non si può estendere la mappa a tutto Q6 con codominio i nove vertici e mantenere l'equivarianza: lo zero è fissato da tutto il gruppo, mentre nessun vertice della bipiramide è fissato da tutto \(D_7\).

## 4. Limite combinatorio: vertici non significa complessi cellulari

La mappa precedente riguarda soltanto gli insiemi dei vertici. Non dimostra una mappa simpliciale, una mappa di complessi cellulari, né un'identificazione fra le 14 facce della bipiramide e le 14 rette di due piani di Fano.

Per una faccia superiore
\[
F_j^+=\{N,v_j,v_{j+1}\}
\]
e una faccia inferiore
\[
F_j^-=\{S,v_j,v_{j+1}\}.
\]
Le intersezioni fra facce superiori non hanno il pattern delle rette di Fano: due rette distinte del piano di Fano si incontrano in un punto, mentre due facce superiori adiacenti condividono due vertici (l'apice e un vertice equatoriale). Serve dunque una costruzione d'incidenza ulteriore, non un'identificazione per conteggio.

## 5. Due involuzioni diverse sul modello BGN

Sulla fibra \(\Lambda^*(\mathbb R^6)^*\), si consideri
\[
H_\tau=\tau(e^{012}-e^{345}),\qquad
K_T=\varepsilon(H_\tau)+\varepsilon(H_\tau)^*.
\]

Occorre distinguere:

1. Lo scambio semplice dei due blocchi \(S_0(x,y)=(y,x)\). La permutazione dei sei assi ha determinante \(-1\), manda \(e^{012}\) in \(e^{345}\) e viceversa, quindi
\[
S_0(H_\tau)=-H_\tau,\qquad
U_{S_0}K_TU_{S_0}^{-1}=-K_T.
\]
Questa è l'involuzione exchange-odd già usata nel modello BGN.

2. Lo scambio con inversione interna \(S_P(x,y)=(Py,Px)\). Poiché \(\det P=-1\), sulla 3-forma \(e^{012}\) induce un ulteriore segno meno:
\[
U_{S_P}(e^{012})=-e^{345},\qquad
U_{S_P}(e^{345})=-e^{012}.
\]
Pertanto
\[
S_P(H_\tau)=H_\tau,\qquad
U_{S_P}K_TU_{S_P}^{-1}=K_T.
\]

Le due involuzioni non vanno identificate. La seconda realizza la riflessione del gruppo diedrale dei due Singer; la prima è quella exchange-odd della torsione locale BGN.

La relazione fra queste azioni sulla fibra, la connessione globale covariante e un'eventuale realizzazione geometrica della bipiramide deve ancora essere formalizzata. Non si deduce dalla sola mappa sugli insiemi dei vertici.

## 6. Stato epistemico e prossimi controlli

- **EXACT_ALGEBRAIC_CHECKS:** ordini 7, coniugazione reciproca, relazioni diedrali, gruppo di ordine 98, orbite sui 64 stati e mappa equivarante sui nove vertici (script allegato).
- **PROVED BY CONSTRUCTION:** esistenza della mappa equivarante sui vertici non nulli, con scelte di rappresentanti e stabilizzatori esplicitate.
- **OPEN:** canonicità della mappa; compatibilità con incidenze, spigoli e facce; mappa di complessi cellulari; equivarianza del trasporto BGN globale; relazione con la sheaf e con la connessione Cartan covariante.
- **NOT CLAIMED:** identificazione delle 14 facce con le 14 rette dei due Fano; derivazione della bipiramide come sottocomplesso geometrico di Q6; CI superata.

Il successivo audit deve estendere la costruzione dagli insiemi dei vertici alle catene orientate e alle matrici d'incidenza, quindi verificare l'intertwining dei differenziali e dei trasporti.
