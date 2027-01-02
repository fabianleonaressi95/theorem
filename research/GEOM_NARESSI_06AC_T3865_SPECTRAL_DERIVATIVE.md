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


## Risultato CI — run 53298086808

**PASS** (job `audit`, concluso il 2 gennaio 2027). Il calcolo è stato eseguito sul sorgente T386.5 con \(\epsilon=10^{-5}\).

La minima autovalore di base è \(\lambda_{\min}=16.748792702867743\), con molteplicità 2. Le derivate direzionali di primo ordine del suo autospazio sono:

| Direzione \(g\) | Derivata direzionale di \(\lambda_{\min}\) |
|---|---:|
| \(e_x\) | \(+0.17008031925162984\) |
| \(e_y\) | \(-0.07996922832620447\) |
| \(e_z\) | \(-2.346279644696814\times10^{-5}\) |
| \((1,1,1)\) | \(+0.09008762796725496\) |

Le norme di Frobenius di \(\dot\Delta_1\) sono rispettivamente 113.4886785, 90.2872293, 10.4931184 e 120.3384274 per x,y,z,(1,1,1). I residui di simmetria sono zero nella precisione macchina. Il test a gradiente nullo dà \(\|\dot\Delta_1\|_F=0\). Gauss–Bonnet restituisce \(4\pi\) per tutti gli embedding perturbati, entro l'errore floating-point.

**Interpretazione:** la risposta spettrale è anisotropa: la direzione x aumenta al primo ordine il bordo inferiore dello spettro, y lo diminuisce, mentre z produce una pendenza molto piccola ma non certificata come esattamente nulla. La positività dell'operatore a \(\tau=0\) è robusta localmente per continuità, ma questo audit non fornisce ancora un intervallo quantitativo di \(\tau\) su cui il gap resta positivo.

I valori sono **NUMERIC** (differenze finite), non certificati esatti. Il PASS certifica l'esecuzione dei controlli implementati, non une stima rigorosa dell'errore di troncamento né una formula simbolica della derivata.
