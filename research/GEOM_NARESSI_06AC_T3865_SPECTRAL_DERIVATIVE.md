# GEOM-NARESSI-06AC — derivata spettrale direzionale dell'operatore BGTD T386.5

## Correzione metodologica
Questo audit non usa una Laplaciana dedotta dai soli 21 angoli. A ogni embedding perturbato ricalcola il sorgente canonico T386.5, inclusi i trasporti BGTD nelle stelle dei vertici, e forma
\[
\Delta_1(\tau)=D_0(\tau)D_0(\tau)^T+D_1(\tau)^TD_1(\tau).
\]
La deformazione dei vertici è esattamente quella fissata in 06AA. Il driver strumenta il sorgente T386.5 senza duplicarne le convenzioni; se il blocco geometrico o lo schema sorgente cambiano, si arresta invece di usare una copia obsoleta.

## Derivata e degenerazioni
Si usa
\[
\dot\Delta_1(0)=\frac{\Delta_1(+\epsilon)-\Delta_1(-\epsilon)}{2\epsilon},
\qquad \epsilon=10^{-5}.
\]
Per gli autovalori multipli di \(\Delta_1(0)\), non si differenziano ingenuamente gli autovalori ordinati. Su ogni autospazio degenere \(E_\lambda\), le derivate di primo ordine sono gli autovalori della restrizione
\[
P_\lambda\dot\Delta_1(0)P_\lambda\big|_{E_\lambda}.
\]
Questa è la perturbazione spettrale di primo ordine per matrici simmetriche. Il driver restituisce le molteplicità e l'intero intervallo delle pendenze in ogni autospazio.

## Controlli
Il test controlla dimensioni D0=(42,18), D1=(28,42), simmetria di \dot\Delta, caso g=0 e Gauss–Bonnet sui tre embedding \tau=-\epsilon,0,+\epsilon. Riporta anche la norma dell'ostruzione \(D_1D_0\).

## Stato epistemico
- **EXACT_DEFINITION:** l'operatore T386.5 e la formula della derivata matriciale.
- **PROVED:** la regola di primo ordine su un autospazio degenere per una famiglia simmetrica differenziabile.
- **NUMERIC:** derivate finite, pendenze spettrali e residui floating-point.
- **OPEN:** limite rigoroso dell'errore O(\epsilon^2), derivata simbolica, interpretazione geometrica dei modi spettrali e separazione gauge/olonomia a livello dell'operatore.

**Nota di audit:** GEOM-NARESSI-06AB è il test precedente sulle connessioni/cicli. 06AC è il primo audit che differenzia l'intero operatore T386.5, includendo il trasporto vertex-star in D0.
