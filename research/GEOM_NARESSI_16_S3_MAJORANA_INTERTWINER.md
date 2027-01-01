# GEOM-NARESSI-16 — Intertwininge $S_3$ tra coframe e torsore Majorana

**Perimetro:** confronto esatto fra il tripletto della coframe T386.9 e l'azione naturale che preserva
\[
H_\tau=\tau(e_{012}-e_{345}),\qquad
K_T=\varepsilon(H_\tau)+\varepsilon(H_\tau)^*
\]
su $\Lambda^*(\mathbb R^6)$.

## 1. La rappresentazione del tripletto

Le tre norme coframe del primo blocco, centrate e normalizzate, sono
\[
\chi(x)=(2x_0-1,2x_1-1,2x_2-1)^T.
\]
Per $P\in S_3$, la coordinata agisce con la rappresentazione di permutazione $P$. Con
\[
W=\mathbf1^\perp=\{v\in\mathbb R^3:v_0+v_1+v_2=0\},
\qquad
\Pi=I-\tfrac13\mathbf1\mathbf1^T,
\]
si ha la decomposizione esatta
\[
\mathbb R^3=\mathbb R\mathbf1\oplus W
=\mathbf1\oplus\mathbf2.
\]

## 2. Azione $S_3$ che preserva $H_\tau$

Sia $\operatorname{sgn}(P)$ il segno della permutazione e poniamo
\[
A(P)=\operatorname{sgn}(P)P.
\]
Poiché $\det P=\operatorname{sgn}(P)$ in dimensione tre,
\[
\det A(P)=\operatorname{sgn}(P)^4=1.
\]
Inoltre $A(PQ)=A(P)A(Q)$. L'azione
\[
R(P)=A(P)\oplus A(P)\in SO(3)\times SO(3)
\]
preserva separatamente i due volumi orientati e quindi $H_\tau$. L'azione indotta $\Lambda^*R(P)$ commuta esattamente con $K_T$.

Questa è una scelta canonica di embedding $S_3\hookrightarrow SO(3)\times SO(3)$, non un'identificazione con l'azione di permutazione non orientata sulle coordinate coframe.

## 3. Ostruzione esatta sul canale scalare

La rappresentazione tridimensionale $P$ del tripletto ha carattere
\[
\chi_{\rm perm}(P)=\#\operatorname{Fix}(P),
\]
mentre $A(P)$ ha carattere
\[
\chi_A(P)=\operatorname{sgn}(P)\#\operatorname{Fix}(P).
\]
Sulle classi $e$, trasposizione, 3-ciclo, i caratteri sono rispettivamente
\[
(3,1,0),\qquad (3,-1,0).
\]
Dunque le due rappresentazioni tridimensionali non sono isomorfe: **non esiste un intertwiner $S_3$-equivariante invertibile fra l'intero tripletto coframe e il vettore fondamentale $A(P)$**.

La decomposizione è invece
\[
P:\quad \mathbf1\oplus\mathbf2,
\qquad
A:\quad \mathbf{sgn}\oplus\mathbf2.
\]
L'ostruzione riguarda soltanto il canale unidimensionale; i due piani standard sono isomorfi.

## 4. Intertwiner esplicito sul piano standard

Sia $n=(1,1,1)^T$ e sia $J_W:W\to W$ la restrizione di $v\mapsto n\times v$. Per ogni permutazione,
\[
J_WP=\operatorname{sgn}(P)PJ_W=A(P)J_W.
\]
Quindi $J_W$ è un intertwiner esatto fra la componente standard del tripletto e il piano standard del primo fattore $\mathbb R^3_A$.

L'inclusione $\mathbb R^3_A\hookrightarrow\Lambda^1(\mathbb R^6)$ è equivarante. Inoltre, per $v\in\mathbb R^3_A$,
\[
K_T(v)=\varepsilon(H_\tau)v
=-\tau\,e_{345}\wedge v,
\]
che è iniettivo su tutto $\mathbb R^3_A$ e, poiché $K_T$ commuta con $\Lambda^*R(P)$, trasporta il piano standard in un sottospazio standard di $\Lambda^4(\mathbb R^6)$.

Ne segue un **intertwininge esatto del canale standard bidimensionale**:
\[
W\xrightarrow{\ J_W\ }\mathbb R^3_A
\xrightarrow{\ K_T\ }\Lambda^4(\mathbb R^6).
\]

## 5. Che cosa non è ancora identificato

- **PROVED / EXACT_CERTIFICATE:** decomposizione $\mathbf1\oplus\mathbf2$ del tripletto; embedding $S_3$ in $SO(3)\times SO(3)$ che preserva $H_\tau$; commutazione con $K_T$; intertwiner esplicito sul piano standard.
- **EXACT OBSTRUCTION:** il canale scalare banale del tripletto non può essere identificato con il canale scalare di $A(P)$, che è la rappresentazione di segno.
- **OPEN:** scelta canonica del piano standard fra i due fattori $A/B$ e compatibilità con l'involuzione di scambio BBGN; identificazione del canale scalare con un ulteriore settore del Fock; compatibilità con la risposta Green–Kubo e con il generatore dinamico fisico.

Il risultato non identifica l'intero tripletto con $K_T$: stabilisce una corrispondenza esatta del suo settore standard e localizza l'ostruzione residua nel settore scalare.
