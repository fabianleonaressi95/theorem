# Q6 — target eccentricity, triangolo binoculare e proiezioni ANOVA

**Scopo.** Proseguire la geometria continua della #1399 verificando se traslazioni controllate del target rendono osservabili variazioni monoculari nella codifica Q6. Il test mantiene invariati il simulatore B0–B4, le traiettorie A/B/Am/Bm, la baseline, l'altezza oculare e le soglie certificate della #1397.

## 1. Geometria continua per occhio

Centri oculari:
\[
E_L=(0,-B/2,H),\qquad E_R=(0,+B/2,H),
\]
con \(B=0.065\,\mathrm m\) e \(H=1.6\,\mathrm m\). Il target controfattuale è
\[
P_{dy,dz}(t)=(x(t),y(t)+dy,z(t)+dz).
\]
Per ciascun occhio:
\[
h_e=\operatorname{atan2}(y_e,x),\qquad
v_e=\operatorname{atan2}(z+dz-H,\sqrt{x^2+y_e^2}).
\]
Si conserva poi esattamente la quantizzazione:
\[
b_e=\operatorname{searchsorted}(E,|h_e|),\qquad
z_e=2b_e+\mathbf1_{v_e\geq0},
\]
con \(E=(0.17213258,0.3258972,0.5186336)\) rad.

L'elevazione continua è calcolata per occhio. Per le traiettorie considerate, con x non negativo, il suo segno coincide con quello della formula verticale usata nella #1397; quindi non cambia la regola di assegnazione delle zone.

## 2. Disegno

- 4 traiettorie deterministiche: A, B, Am, Bm.
- 25 condizioni controfattuali: \(dy\in\{-0.10,-0.05,0,0.05,0.10\}\) m e \(dz\in\{-1,-0.5,0,0.5,1\}\) m.
- Nessun rumore, seed, cambiamento delle soglie o modifica della dinamica.
- Le traslazioni verticali fino a 1 m sono stress test geometrici del quantizzatore, non valori presentati come eccentricità fisiologiche.

## 3. Due oggetti distinti: partizione e ANOVA

La partizione degli eventi \((d_L,d_R)\) assegna:
- 1: nessun occhio cambia zona;
- 7L: cambia solo L;
- 7R: cambia solo R;
- 49: cambiano entrambi.

Separatamente, per la matrice empirica \(F\in\mathbb R^{8\times8}\) delle frequenze di coppia, si usano
\[
J=\frac18\mathbf1\mathbf1^T,\qquad Q=I-J,
\]
\[
P_0F=JFJ,\quad P_LF=QFJ,\quad
P_RF=JFQ,\quad P_MF=QFQ.
\]
Le quattro componenti sono ortogonali e soddisfano la ricostruzione di Parseval. Sono calcolate sia sulla distribuzione degli stati q sia sulla distribuzione delle variazioni (dL,dR). **Non** si identifica la frequenza degli eventi 7L/7R con l'energia delle proiezioni ANOVA 7L/7R.

## 4. Risultato principale

Nel riferimento senza traslazione, gli eventi di cambiamento sono:

| Traiettoria | 1 | 7L | 7R | 49 |
|---|---:|---:|---:|---:|
| A | 1495 | 0 | 0 | 5 |
| B | 1743 | 2 | 2 | 3 |
| Am | 1497 | 0 | 0 | 3 |
| Bm | 1745 | 2 | 2 | 1 |

Quindi 7L e 7R non sono universalmente vuoti neppure nel riferimento: B e Bm contengono già due eventi ciascuno per settore.

Le proiezioni ANOVA della distribuzione delle variazioni sono invece già tutte non nulle nel riferimento. Per A, le frazioni di energia sono circa:
\[
(1,7_L,7_R,49)=(0.0157,0.1093,0.1093,0.7657).
\]
Questo è il controllo concreto che impedisce di confondere la partizione degli eventi con la decomposizione ortogonale.

Con traslazione laterale \(dy=+0.05\) m, sommando le cinque condizioni verticali e le quattro traiettorie, si contano 60 eventi 7L e 55 eventi 7R; con \(dy=-0.05\) m si scambiano i conteggi (55 e 60). La risposta è quindi sensibile al segno dell'eccentricità laterale, ma resta sparsa: in ogni singola traiettoria-condizione il massimo osservato è 3 eventi per ciascuna classe monoculare.

Le traslazioni verticali modificano gli angoli continui, ma spesso lasciano invariati gli eventi discreti: la mappa conserva soltanto il segno dell'elevazione, non il suo valore. È una perdita di risoluzione prevista dalla quantizzazione.

## 5. Verifiche e limiti

Il controllo numerico dei proiettori dà residuo massimo di ricostruzione circa \(2.3\times10^{-16}\) e massimo prodotto interno incrociato circa \(4.9\times10^{-17}\): compatibili con l'aritmetica floating-point.

- **EXACT_CERTIFICATE:** biiezione delle 8 etichette con \(\mathbb F_2^3\); partizione 1+7+7+49; identità e ortogonalità dei proiettori.
- **NUMERIC:** sweep deterministico delle 25 condizioni sulle quattro traiettorie.
- **OPEN:** validazione fisiologica, capacità predittiva, interpretazione dei settori come gradi di libertà fisici.
- **Non dimostrato:** che le perturbazioni sintetiche rappresentino il comportamento umano o che la comparsa di eventi 7L/7R implichi indipendenza fisiologica degli occhi.

## Riproducibilità

Eseguire il file scripts/audit_q6_eccentricity_zone_anova.py. Il riepilogo riproducibile è audits/Q6_ECCENTRICITY_ZONE_ANOVA.json.
