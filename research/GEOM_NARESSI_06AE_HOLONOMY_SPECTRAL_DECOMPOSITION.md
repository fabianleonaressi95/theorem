# GEOM-NARESSI-06AE — decomposizione Hodge dell'olonomia e anisotropia spettrale

## Obiettivo

Dopo la risposta spettrale direzionale di 06AC e la risposta BGTD sui cicli di 06AB, separiamo:

1. variazione geometrica a connessione fissata;
2. variazione di connessione puramente di gauge;
3. variazione di connessione con olonomia non eliminabile.

La domanda sperimentale è se il terzo contributo spieghi la parte anisotropa della risposta di primo ordine di
\[
\Delta_1=D_0D_0^T+D_1^TD_1
\]
sull'autospazio minimo di molteplicità 2.

## 1. Grafo duale e coomologia

Il grafo duale della bipiramide eptagonale ha 14 facce, 21 lati e rango ciclico 8. Si usa l'ordine dei lati
\[
(e_0,\ldots,e_6,a_0,\ldots,a_6,b_0,\ldots,b_6)
\]
e l'ordine delle facce \((U_0,\ldots,U_6,L_0,\ldots,L_6)\).

Sia \(B\in\mathbb Z^{21\times14}\) la matrice d'incidenza orientata, con ogni lato duale orientato dalla faccia destra alla faccia sinistra del lato primale. Sia \(C\in\mathbb Z^{8\times21}\) la matrice dei cicli fondamentali integrali 06Y. Si verifica
\[
CB=0,\qquad \operatorname{rank}B=13,\qquad
\operatorname{rank}C=8.
\]

Una variazione della connessione \(\dot\alpha\in\mathbb R^{21}\) è una variazione di gauge infinitesima se e solo se è un cobordo:
\[
\dot\alpha=B\chi.
\]
Le somme cicliche \(C\dot\alpha\) sono invarianti di gauge.

## 2. Decomposizione Hodge

Con la metrica euclidea non pesata sui 21 lati, fissando il potenziale della faccia \(U_0\) a zero, poniamo
\[
P_{\rm gauge}=B_{\rm red}
(B_{\rm red}^TB_{\rm red})^{-1}B_{\rm red}^T,
\qquad
P_{\rm hol}=I-P_{\rm gauge}.
\]
Allora
\[
\dot\alpha_{\rm gauge}=P_{\rm gauge}\dot\alpha,
\qquad
\dot\alpha_{\rm hol}=P_{\rm hol}\dot\alpha,
\]
e
\[
\dot\alpha=\dot\alpha_{\rm gauge}+\dot\alpha_{\rm hol},
\quad
C\dot\alpha_{\rm gauge}=0,
\quad
C\dot\alpha_{\rm hol}=C\dot\alpha.
\]
Il termine \(\dot\alpha_{\rm hol}\) è il rappresentante ortogonale della classe di olonomia per la metrica dichiarata. Non è un'identificazione fisica assoluta: dipende dalla metrica sugli spigoli, mentre i periodi ciclici sono indipendenti dalla scelta della metrica.

## 3. Separazione della derivata dell'operatore

Per ciascuna direzione di deformazione \(g=e_x,e_y,e_z,(1,1,1)\), si usa la stessa deformazione geometrica 06AA e il sorgente canonico T386.5. Le differenze finite centrate forniscono la derivata totale
\[
\dot\Delta_{\rm tot}
=\frac{\Delta_1(+\epsilon)-\Delta_1(-\epsilon)}{2\epsilon}.
\]

Si effettuano inoltre tre esperimenti parziali, tutti ricostruendo \(D_0,D_1\) con il sorgente T386.5:

- \(\dot\Delta_{\rm geom}\): si perturba l'embedding, ma si congela \(\alpha\) al valore di base \(\alpha(0)\);
- \(\dot\Delta_{\rm hol}\): si tiene fisso l'embedding e si perturba soltanto \(\alpha(0)\) lungo \(\dot\alpha_{\rm hol}\);
- \(\dot\Delta_{\rm gauge}\): si tiene fisso l'embedding e si perturba soltanto \(\alpha(0)\) lungo \(\dot\alpha_{\rm gauge}\).

Al primo ordine ci si attende la regola della catena
\[
\dot\Delta_{\rm tot}
=\dot\Delta_{\rm geom}
+\dot\Delta_{\rm hol}
+\dot\Delta_{\rm gauge}.
\]
Il residuo numerico di questa identità è misurato, non assunto nullo. La componente gauge è anche un controllo: se l'assemblaggio è pienamente gauge-covariante, il suo contributo spettrale deve annullarsi al primo ordine.

## 4. Test spettrale dell'anisotropia

Sia \(E_{\min}\) l'autospazio minimo di \(\Delta_1(0)\), di dimensione 2, e \(P_{\min}\) la sua proiezione ortogonale. Per ogni contributo si calcola
\[
H_j=P_{\min}\dot\Delta_jP_{\min}|_{E_{\min}},
\qquad j\in\{\mathrm{tot},\mathrm{geom},\mathrm{hol},\mathrm{gauge}\}.
\]
La parte anisotropa è la parte a traccia nulla
\[
H_j^0=H_j-\frac{\operatorname{tr}H_j}{2}I_2.
\]
La quota di proiezione dell'olonomia sull'anisotropia totale è
\[
\rho_{\rm hol}
=\frac{\langle H_{\rm hol}^0,H_{\rm tot}^0\rangle_F}
{\|H_{\rm tot}^0\|_F^2},
\]
con coseno di allineamento e residuo relativo dopo sottrazione di \(H_{\rm hol}^0\). Un valore vicino a 1 per \(\rho_{\rm hol}\), coseno vicino a 1 e residuo piccolo costituirebbero evidenza numerica che l'olonomia spiega l'anisotropia. Il controllo gauge deve essere piccolo e il residuo della regola della catena deve essere stabile rispetto a \(\epsilon\).

Le pendenze individuali dei contributi non sono additive come numeri ordinati: si confrontano le matrici ristrette \(H_j\), la cui somma è la decomposizione di primo ordine.

## 5. Limiti epistemici

- **PROVED (combinatorio):** criterio cobordo/cicli sul grafo connesso; \(CB=0\), rango ciclico 8 e decomposizione Hodge per la metrica euclidea scelta.
- **EXACT_CONSTRUCTION:** proiettori Hodge definiti da matrici d'incidenza e Gram.
- **NUMERIC:** derivate della connessione, decomposizione dell'operatore, restrizioni spettrali e coefficienti di allineamento.
- **OPEN:** stabilità quantitativa al variare di \(\epsilon\), derivata simbolica, gauge-covarianza esatta dell'intero complesso, e spiegazione geometrica definitiva dell'anisotropia.

Il dossier non identifica automaticamente l'olonomia BGTD con torsione di Cartan, né con un'azione Fano o Majorana. La PR #2028 resta aperta, draft e non merged.
