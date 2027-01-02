# GEOM-NARESSI-06AD — stabilità della derivata spettrale rispetto a epsilon

Audit di convergenza numerica della derivata direzionale di \(\lambda_{\min}(\Delta_1)\) ottenuta in 06AC. Riusa la strumentazione del sorgente canonico T386.5, senza duplicare la costruzione degli operatori.

Valuta differenze finite centrate per
\[
\epsilon\in\{2\cdot10^{-4},10^{-4},5\cdot10^{-5},2.5\cdot10^{-5},1.25\cdot10^{-5}\}
\]
e direzioni \(e_x,e_y,e_z,(1,1,1)\). Per ogni epsilon ricalcola D0,D1 a \(-\epsilon,0,+\epsilon\), forma la derivata di \(\Delta_1\), e diagonalizza la restrizione su ogni autospazio degenere di base.

Lo scopo specifico è stabilire se la piccola pendenza verticale osservata in 06AC (ordine \(10^{-5}\)) è stabile o compatibile con errore numerico, e quantificare la stabilità delle risposte orizzontali. L'audit controlla ancora dimensioni, simmetria, gradiente nullo e Gauss–Bonnet.

**Stato epistemico:** risultati **NUMERIC**; la stabilità al variare di epsilon non equivale a una stima rigorosa dell'errore né a una derivata simbolica. La pendenza verticale non va interpretata come esattamente nulla se non emerge un certificato ulteriore.
