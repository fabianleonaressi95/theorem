# Q6 — Struttura Fano esatta dei 49 stati misti

**Ambito:** settore misto \(T^*\times T^*\), con ciascun fattore identificato con i sette vettori non nulli di \(\mathbb F_2^3\).  
**Stato:** combinatoria esatta; nessuna interpretazione biologica o fisica è assunta.

## 1. Decomposizione diagonale

Sia \(P=\mathbb F_2^3\setminus\{0\}\), con \(|P|=7\). Il settore misto è
\[
M=P\times P,\qquad |M|=49.
\]
Si ha la partizione disgiunta
\[
M=D\sqcup O,\quad D=\{(u,u):u\in P\},\quad
O=\{(u,v):u,v\in P,\ u\ne v\},
\]
e quindi
\[
\boxed{49=7+42.}
\]
I sette stati diagonali descrivono coincidenza dei due vettori; i 42 stati fuori diagonale descrivono coppie ordinate distinte. È una classificazione combinatoria, non una distinzione già validata su dati oculari.

## 2. Il piano di Fano

Per ogni coppia distinta \(u,v\in P\), i vettori sono linearmente indipendenti su \(\mathbb F_2\), e la retta generata è
\[
L(u,v)=\{u,v,u+v\}.
\]
La terza coordinata è la somma XOR \(u\oplus v\). Ogni coppia ordinata distinta appartiene a un'unica retta. Ogni retta contiene tre punti e quindi sei coppie ordinate distinte. Ne segue
\[
42=7\cdot6.
\]
Le sette rette partizionano dunque le 42 coppie ordinate in sette blocchi di sei elementi. La mappa \((u,v)\mapsto L(u,v)\) è equivarante rispetto a ogni trasformazione lineare invertibile comune applicata ai due fattori, e in particolare rispetto alla rotazione ciclica diagonale \(C_3\).

## 3. Matrice d'incidenza

Sia \(B\in\{0,1\}^{7\times7}\) la matrice punti-retta del piano di Fano. Ogni punto appartiene a tre rette; due punti distinti appartengono a una sola retta. Pertanto
\[
BB^T=2I_7+J_7.
\]
Gli autovalori di \(2I+J\) sono \(9\) (molteplicità 1) e \(2\) (molteplicità 6), quindi
\[
(\det B)^2=9\cdot2^6=576,\qquad |\det B|=24.
\]
La matrice d'incidenza è dunque invertibile su \(\mathbb Q\). Questa invertibilità identifica il modulo dei punti con quello delle rette mediante \(B\), ma non fornisce da sola una polarità canonica che identifichi punti e rette.

## 4. Simmetria ciclica diagonale

Sia \(c=(0\ 1\ 2)\) la permutazione ciclica delle tre coordinate in ciascun fattore, applicata simultaneamente:
\[
(u,v)\mapsto(cu,cv).
\]
Il solo vettore non nullo fisso in ciascun fattore è \(111\). Di conseguenza:
- sui 7 stati diagonali: un'orbita fissa e due orbite di lunghezza 3;
- sui 42 stati fuori diagonale: 14 orbite di lunghezza 3;
- sui 49 stati misti: un'orbita fissa e 16 orbite di lunghezza 3.

Le sette rette di Fano hanno analogamente un'orbita fissa e due orbite di lunghezza 3. La mappa di completamento \((u,v)\mapsto\{u,v,u+v\}\) commuta con \(C_3\).

## 5. Limiti interpretativi

1. La classificazione \(7+42\) dipende dall'identificazione dichiarata dei due fattori con \(\mathbb F_2^3\setminus\{0\}\).
2. L'azione diagonale di \(GL(3,2)\) sul settore astratto \(P\times P\) non è automaticamente un'azione per automorfismi del complesso cubicale del 6-cubo.
3. Il risultato non identifica canonicamente i blocchi Fano con una base di \(H_3\). La precedente mappa \(C_3\)-equivariante verso \(\ker\partial_3\) usa una costruzione cubicale distinta.
4. Nessuna conclusione biologica sulla visione binoculare segue dal conteggio o dall'incidenza di Fano. Un eventuale valore predittivo richiede un benchmark separato, preregistrato e con controlli.
5. La struttura spettrale di operatori scelti sui 49 stati dipenderà dall'operatore e dal prodotto interno dichiarati; non esiste qui un Laplaciano canonico dedotto dal solo conteggio.

## 6. Audit riproducibile

Eseguire il comando:
    python scripts/audit_q6_mixed_fano_structure.py

Lo script standard-library verifica:
- i conteggi \(49=7+42\);
- le sette rette e l'unicità della retta per ogni coppia distinta;
- sei coppie ordinate per retta;
- l'identità d'incidenza \(BB^T=2I+J\);
- il determinante assoluto 24 mediante Bareiss;
- le orbite \(C_3\) su stati diagonali, fuori diagonale, totali e rette;
- l'equivarianza della mappa coppia-retta.

**Verdetto previsto:** EXACT_CERTIFICATE per la struttura combinatoria e l'azione \(C_3\), subordinato all'esecuzione CI dello script. Non è un certificato di una mappa canonica verso \(H_3\).
