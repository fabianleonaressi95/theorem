# GEOM-NARESSI-06AE — decomposizione Hodge dell'olonomia e anisotropia spettrale

## Obiettivo

Dopo la risposta spettrale direzionale di 06AC e la risposta BGTD sui cicli di 06AB, separiamo:

1. variazione geometrica a connessione fissata;
2. variazione di connessione puramente di gauge;
3. variazione di connessione con olonomia non eliminabile.

La domanda è se il terzo contributo spieghi l'anisotropia direzionale osservata nella derivata di primo ordine di
\[
\Delta_1=D_0D_0^T+D_1^TD_1.
\]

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

## 4. La distinzione corretta: anisotropia direzionale, non splitting interno

L'autovalore minimo di base è
\[
\lambda_{\min}=16.748792702867743,
\qquad \dim E_{\min}=2.
\]
La restrizione
\[
H_j(g)=P_{\min}\dot\Delta_j(g)P_{\min}|_{E_{\min}}
\]
è, entro la precisione numerica, uno scalare per ciascuna direzione: i due valori di pendenza coincidono. Quindi non stiamo osservando uno splitting al primo ordine della doppia autovalore. L'anisotropia osservata è invece la dipendenza dalla direzione \(g\) del suo spostamento comune.

Definiamo
\[
\mu_j(g)=\frac{1}{2}\operatorname{tr}H_j(g),
\qquad
c_j=(\mu_j(e_x),\mu_j(e_y),\mu_j(e_z)).
\]
Il vettore \(c_{\rm tot}\) è il coefficiente lineare della risposta direzionale al primo ordine. Il test decisivo è il confronto fra \(c_{\rm tot}\) e \(c_{\rm hol}\), non fra le parti a traccia nulla di \(H_j\). La direzione aggiuntiva \((1,1,1)\) controlla la linearità:
\[
\mu_j(1,1,1)\simeq
\mu_j(e_x)+\mu_j(e_y)+\mu_j(e_z).
\]

Si misurano il residuo relativo
\[
r_{\rm hol}=
\frac{\|c_{\rm tot}-c_{\rm hol}\|_2}
{\|c_{\rm tot}\|_2}
\]
e il coseno fra i due vettori. Si controllano inoltre separatamente le risposte scalari geometrica e di gauge.

## 5. Risultato CI e interpretazione

Il workflow aggiornato **06AE** è **PASS** sul run [53300226633](https://github.com/fabianleonaressi95/theorem/actions/runs/53300226633): calcolo completo, tre test di regressione e caricamento dell'artefatto conclusi con successo. Il controllo di convergenza **06AD** è anch'esso **PASS** sul run [53299796831](https://github.com/fabianleonaressi95/theorem/actions/runs/53299796831), dopo la correzione del denominatore.

Per \\(\\epsilon=10^{-5}\\), la versione finale del calcolo produce i seguenti vettori di risposta direzionale:

| Direzione | Derivata totale di \\(\\lambda_{\\min}\\) | Derivata da olonomia |
|---|---:|---:|
| \\(e_x\\) | \\(+0.170080319278\\) | \\(+0.170080319267\\) |
| \\(e_y\\) | \\(-0.079969228283\\) | \\(-0.079969228317\\) |
| \\(e_z\\) | \\(-2.34627902\\times10^{-5}\\) | \\(-2.34628243\\times10^{-5}\\) |
| \\((1,1,1)\\) | \\(+0.090087627964\\) | \\(+0.090087628009\\) |

Il confronto sugli assi dà
\\[
c_{\\rm tot}=(0.17008031927790085,-0.07996922828294797,
-2.346279015455824\\cdot10^{-5}),
\\]
\\[
c_{\\rm hol}=(0.1700803192672895,-0.07996922831654128,
-2.3462824298021252\\cdot10^{-5}).
\\]
Il residuo relativo fra i due vettori è
\\[
r_{\\rm hol}=2.6103743926081226\\times10^{-10},
\\]
con coseno di allineamento numericamente pari a 1. Le risposte scalari geometriche e di gauge sono rispettivamente
\\[
c_{\\rm geom}=(2.16\\cdot10^{-13},-5.22\\cdot10^{-12},8.16\\cdot10^{-13}),
\\]
\\[
c_{\\rm gauge}=(-5.50\\cdot10^{-12},-6.61\\cdot10^{-12},-4.12\\cdot10^{-12}).
\\]
Il test aggiuntivo \\(g=(1,1,1)\\) dà residui di linearità \\(-2.41\\cdot10^{-10}\\) per la risposta totale e \\(-1.18\\cdot10^{-10}\\) per quella olonomica. Il residuo relativo della regola della catena resta dell'ordine \\(10^{-10}\\)-\\(10^{-9}\\).
Questi dati sostengono una conclusione precisa ma ancora **NUMERIC**: nel modello T386.5 e per la deformazione 06AA, la risposta direzionale del bordo spettrale minimo è spiegata quasi interamente dalla componente di olonomia della connessione BGTD. La componente puramente di gauge può avere una derivata matriciale grande in norma di Frobenius, ma la sua restrizione spettrale sul minimo autospazio è trascurabile, come richiesto dalla covarianza di gauge. Non si conclude che l'intero spettro, a tutti gli ordini e per ogni deformazione, sia determinato dall'olonomia.

## 6. Limiti epistemici

- **PROVED (combinatorio):** criterio cobordo/cicli sul grafo connesso; \(CB=0\), rango ciclico 8 e decomposizione Hodge per la metrica euclidea scelta.
- **EXACT_CONSTRUCTION:** proiettori Hodge definiti da matrici d'incidenza e Gram.
- **NUMERIC:** derivate della connessione, decomposizione dell'operatore, coefficienti direzionali e residui di regola della catena.
- **OPEN:** stabilità quantitativa della decomposizione al variare di \(\epsilon\), derivata simbolica, gauge-covarianza esatta dell'intero complesso e generalizzazione a perturbazioni non appartenenti alla famiglia 06AA.

Il dossier non identifica automaticamente l'olonomia BGTD con torsione di Cartan, né con un'azione Fano o Majorana. La PR #2028 resta aperta, draft e non merged.
