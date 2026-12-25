# BGN: audit esatto dell'operatore sulla fibra esterna

**Data:** 2026-12-25  
**Stato:** EXACT_CERTIFICATE per le identità matriciali e i controlli razionali dello script.  
**Dipendenza:** nessuna; Python standard library.  
**Collegamento:** estende l'audit dei due Singer e della bipiramide eptagonale senza identificare la riflessione diedrale con lo scambio exchange-odd.

## Definizione

Sulla base ortonormale di \(\Lambda^*(\mathbb R^6)^*\), indicizzata dai 64 sottoinsiemi di \(\{0,\ldots,5\}\), si prende

\[
H=e^{012}-e^{345},\qquad K=\varepsilon(H)+\varepsilon(H)^*,
\]

dove \(\varepsilon(H)\) è la moltiplicazione esterna a sinistra per \(H\), e l'aggiunto è rispetto alla base ortonormale dei monomi esterni.

Le due permutazioni di coordinate sono distinte:

- \(S_0(x,y)=(y,x)\), scambio semplice dei due blocchi;
- \(S_P(x,y)=(Py,Px)\), dove \(P\) inverte l'ordine delle tre coordinate in ciascun blocco.

## Certificati esatti

Lo script costruisce le matrici intere 64×64, senza floating point, e verifica:

\[
U_{S_0}KU_{S_0}^{-1}=-K,
\qquad
U_{S_P}KU_{S_P}^{-1}=K.
\]

Inoltre verifica l'identità polinomiale

\[
K(K^2-I)(K^2-2I)=0,
\]

e calcola esattamente

\[
\operatorname{rank}K=28,\quad
\operatorname{tr}K=0,\quad
\operatorname{tr}K^2=32,\quad
\operatorname{tr}K^4=40.
\]

Ne segue lo spettro:

\[
0\;(m=36),\qquad
+1,-1\;(m=12\text{ ciascuno}),\qquad
+\sqrt2,-\sqrt2\;(m=2\text{ ciascuno}).
\]

Per il parametro generale \(\tau\), gli autovalori non nulli si scalano per \(|\tau|\). Il polinomio caratteristico è

\[
\chi_K(t)=t^{36}(t^2-\tau^2)^{12}(t^2-2\tau^2)^2.
\]

Il fattore \(\sqrt2\) è quindi un risultato spettrale algebrico della fibra, non una deduzione da un disegno geometrico.

## Distinzione concettuale

\(S_0\) è exchange-odd e cambia il segno di \(K\). \(S_P\) è la riflessione usata nell'azione diedrale sui due blocchi Singer e conserva \(K\). Le due azioni non sono intercambiabili.

Questo certificato è **locale sulla fibra**. Non prova ancora l'intertwining della connessione globale BGN, la compatibilità con i differenziali d'incidenza della bipiramide, né un'identificazione fra le facce della bipiramide e le rette dei due piani di Fano.

## Esecuzione

\`\`\`bash
python scripts/audits/q6_bgn_exterior_intertwining_audit.py
\`\`\`

