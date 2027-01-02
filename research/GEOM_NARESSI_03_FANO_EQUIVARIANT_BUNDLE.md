# GEOM-NARESSI-03 — Fibrato Fano equivarante sulla conica di Singer

**Scopo.** Costruire il ponte che GEOM-NARESSI-02 lasciava aperto: la conica porta l'azione proiettiva geometrica \(C_7\), mentre la fibra porta l'intero piano di Fano e il suo gruppo \(G=GL(3,\mathbb F_2)\). Non si cerca un'azione di \(G\) sulla conica.

**Stato epistemico:** **PROVED** per la costruzione algebrica equivarante e per il cociclo costante; **OPEN** per qualsiasi identificazione con i trasporti Cartan/BBGN o con la torsione \(K_T\).

## 1. Dati di base

Sia
\[
\mathcal C:\ X^2+YZ=0\subset\mathbb P^2_{\mathbb C},
\qquad P(t)=[t:-t^2:1].
\]
Poniamo \(\zeta=e^{2\pi i/7}\). Il generatore geometrico è
\[
m(t)=\zeta t,
\]
indotto dalla proiettività \(\operatorname{diag}(\zeta,\zeta^2,1)\).

Sia \(V=\mathbb F_2^3\), \(P_F=V\setminus\{0\}\) l'insieme dei sette punti Fano e
\[
G=GL(V),\qquad |G|=(8-1)(8-2)(8-4)=168.
\]
Le rette Fano sono i sottoinsiemi \(\{u,v,u+v\}\), con \(u,v\) linearmente indipendenti.

Scegliamo il generatore di Singer \(s\in G\) rappresentato, nella base canonica, da
\[
S=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix}.
\]
Il polinomio caratteristico è \(x^3+x+1\), primitivo su \(\mathbb F_2\); dunque \(S^7=I\) e \(S\) permuta ciclicamente i sette vettori non nulli.

## 2. Il fibrato equivarante

Prendiamo il \(G\)-torsore destro banale
\[
E=\mathcal C\times G,\qquad (t,g)\cdot h=(t,gh).
\]
Il gruppo \(C_7=\langle m\rangle\) agisce a sinistra su \(E\) mediante
\[
k\cdot(t,g)=(\zeta^k t,S^k g),\qquad k\in\mathbb Z/7.
\]
Le due azioni commutano:
\[
k\cdot((t,g)\cdot h)=(k\cdot(t,g))\cdot h.
\]
La legge di gruppo è esatta perché \(S^7=I\). Il quoziente equivarante è quindi un \(G\)-torsore sopra lo stack quoziente \([\mathcal C/C_7]\).

Per ottenere il fascio discreto dei punti Fano, sia \(H_P\leq G\) lo stabilizzatore di un punto non nullo, per esempio \(e_1\). Si ha
\[
H_P\cong S_4,\qquad |H_P|=24,\qquad G/H_P\simeq P_F
\]
come \(G\)-insiemi. Il fibrato associato dei punti è
\[
\mathscr P=E\times_G(G/H_P)\longrightarrow[\mathcal C/C_7].
\]
Analogamente, scegliendo lo stabilizzatore \(H_L\cong S_4\) di una retta Fano si ottiene il fibrato associato delle rette \(\mathscr L\). L'incidenza fibra per fibra è quella del piano di Fano standard ed è preservata da \(G\).

Questa è la distinzione cercata:
- la base conserva la geometria complessa della conica e la proiettività \(m\);
- la fibra conserva tutti i sette punti, le sette rette e le incidenze Fano;
- il gruppo completo \(G\) è il gruppo strutturale discreto della fibra, non un sottogruppo di \(PGL(2,\mathbb C)\).

## 3. Cociclo e stabilizzatori

Il sollevamento del generatore alla fibra è \(s\). Il sollevamento definisce un **1-cociclo del gruppoide d'azione** (equivalentemente, una rappresentazione di \(C_7\) nella struttura di gruppo \(G\)):
\[
\rho(k)=S^k,\qquad \rho(k)\rho(\ell)=\rho(k+\ell\ {\rm mod}\ 7).
\]
Per due frecce composabili del gruppoide, la matrice assegnata alla freccia composta è quindi il prodotto delle matrici assegnate alle due frecce. La relazione di chiusura è \(\rho(7)=S^7=I\). Non si sta introducendo un 2-cociclo indipendente.

Gli stabilizzatori \(H_P,H_L\) hanno indice sette. Inoltre \(S\) e \(H_P\) generano \(G\): lo script verifica la chiusura del sottogruppo generato e ottiene tutti i 168 elementi. Quindi la fibra non è riducibile al solo ciclo \(C_7\): il ciclo descrive il monodromo/sollevamento selezionato, mentre lo stabilizzatore \(S_4\) e i suoi coniugati ricostruiscono l'intera azione Fano.

## 4. Perché si usa lo stack quoziente

L'azione \(t\mapsto\zeta t\) ha due punti fissi sulla \(\mathbb P^1\): \(t=0\) e \(t=\infty\). Perciò \(\mathcal C\to\mathcal C/C_7\) non è un rivestimento principale non ramificato e il quoziente grossolano dimentica i gruppi di isotropia ai due punti fissi.

La notazione \([\mathcal C/C_7]\) conserva invece l'informazione isotropa. Sopra \(0\) e \(\infty\), l'isotropia \(C_7\) agisce sulla fibra attraverso \(S\); sui punti generici l'azione sulla base è libera. Non si deve dunque chiamare questo oggetto un fibrato ordinario su una curva liscia senza specificare la struttura orbifold/stack.

## 5. Che cosa è stato dimostrato e che cosa no

**PROVED (costruzione):**
1. \(G=GL(3,\mathbb F_2)\) ha ordine 168.
2. \(S\) ha ordine sette e agisce come ciclo di Singer sui sette punti Fano.
3. Gli stabilizzatori di punto e retta hanno ordine 24 e sono isomorfi a \(S_4\).
4. \(G/H_P\) e \(G/H_L\) hanno sette elementi; l'incidenza Fano è preservata.
5. Il sollevamento \(k\mapsto S^k\) soddisfa esattamente il cociclo e la relazione \(S^7=I\).
6. \(S\) insieme allo stabilizzatore \(H_P\) genera tutto \(G\).

**OPEN:**
- identificare questo cociclo con un cociclo già presente nei trasporti Cartan del dossier B7;
- costruire un intertwiner esplicito verso le fibre Majorana BBGN e \(K_T\);
- dimostrare compatibilità con olonomia, curvatura o torsione BBGN;
- dare un'interpretazione fisica o percettiva della fibra Fano.

La costruzione è un modello geometrico-algebrico coerente, non ancora un ponte BBGN dimostrato.

## 6. Audit riproducibile

Eseguire:
\`\`\`bash
python scripts/audit_naressi_fano_equivariant_bundle.py
\`\`\`
Lo script enumera le matrici invertibili \(3\times3\) su \(\mathbb F_2\), verifica gli ordini e gli stabilizzatori, la transitività del Singer, la generazione di \(G\), l'incidenza Fano e la legge del 1-cociclo del gruppoide d'azione.
