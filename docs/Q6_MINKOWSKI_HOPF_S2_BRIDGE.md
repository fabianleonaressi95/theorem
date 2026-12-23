# Q6, cono nullo conforme di Minkowski e sfera \(S^2\)

**Stato:** audit esatto della rappresentazione di Clifford e della mappa geometrica scelta.  
**Ambito:** costruzione esplicita dipendente da una decomposizione \(6=2+4\); non è un'identificazione canonica di Q6 con lo spazio-tempo.

## 1. La segnatura corretta

Usiamo la convenzione
\[
Q(X)=X_0^2+X_1^2-X_2^2-X_3^2-X_4^2-X_5^2,
\]
cioè segnatura \((2,4)\). Per le coordinate di Minkowski adottiamo \(\eta=\mathrm{diag}(+,-,-,-)\). Il cono nullo proiettivo in \(\mathbb R^{2,4}\) è il modello standard della compattificazione conforme di Minkowski (a meno delle convenzioni equivalenti \((4,2)\)).

Per \(x=(t,x,y,z)\), poniamo \(x^2=t^2-x^2-y^2-z^2\) e
\[
X(x)=(u,v,x^\mu)=\left(1,-\frac{x^2}{2},t,x,y,z\right).
\]
Con la forma quadratica \(Q=2uv+\eta_{\mu\nu}x^\mu x^\nu\), si ha \(Q(X(x))=0\). Il gruppo spinoriale pertinente è \(\mathrm{Spin}(2,4)\), localmente/come gruppo reale conforme collegato a \(SU(2,2)\); il sottogruppo di Lorentz è coperto da \(\mathrm{Spin}(1,3)\simeq SL(2,\mathbb C)\).

## 2. Matrici di Clifford

Lo script costruisce sei matrici \(8\times8\) complesse \(\Gamma_A\) e verifica tutte le 36 relazioni
\[
\Gamma_A\Gamma_B+\Gamma_B\Gamma_A=2\eta_{AB}I_8,
\qquad \eta=\mathrm{diag}(+,+,-,-,-,-).
\]
È una rappresentazione di Dirac complessa. In dimensione pari la rappresentazione si scinde in due settori chirali di dimensione complessa 4; lo script non attribuisce a questi settori una mappa fisica automatica dai 49 stati.

## 3. La sezione \(S^5\) del cono nullo

Intersechiamo il cono \(Q=0\) con la sfera euclidea unitaria in \(\mathbb R^6\). Scrivendo \(X=(a,b)\), \(a\in\mathbb R^2\), \(b\in\mathbb R^4\), le condizioni sono
\[
\|a\|^2+\|b\|^2=1,\qquad
\|a\|^2-\|b\|^2=0.
\]
Dunque
\[
\|a\|^2=\|b\|^2=\frac12,
\qquad
S^5\cap\{Q=0\}\simeq S^1\times S^3.
\]
Passando ai raggi proiettivi si identifica \(X\sim-X\), ottenendo \((S^1\times S^3)/\mathbb Z_2\), la doppia copertura naturale della compattificazione conforme.

## 4. Mappa esplicita dai 64 vertici Q6

Centriamo i vertici binari con \(s_i=2b_i-1\in\{-1,+1\}\), e scegliamo la partizione dichiarata
\[
a=(s_0,s_1),\qquad b=(s_2,s_3,s_4,s_5).
\]
Per ogni vertice \(\|a\|^2=2\) e \(\|b\|^2=4\). La mappa
\[
\Psi(s)=\left(\frac{a}{2},\frac{b}{2\sqrt2}\right)
\]
soddisfa esattamente \(\|\Psi(s)\|^2=1\) e \(Q(\Psi(s))=0\). Tutti i 64 vertici sono quindi inviati sulla sezione sferica del cono nullo. La proiezione proiettiva identifica le coppie antipodali, lasciando 32 raggi distinti.

Questa mappa non è la normalizzazione radiale euclidea ordinaria: normalizza separatamente i due blocchi. La scelta \(2+4\) è parte dei dati della costruzione, non è canonica né invariante sotto tutto il gruppo di simmetria del cubo.

## 5. La sfera celeste \(S^2\) tramite Hopf

Identifichiamo il blocco \(\mathbb R^4\) con \(\mathbb C^2\):
\[
z_1=\frac{s_2+i s_3}{2},\qquad
z_2=\frac{s_4+i s_5}{2}.
\]
Poiché \(|z_1|^2+|z_2|^2=1\), lo spinore normalizzato \(z=(z_1,z_2)\in S^3\) definisce
\[
n_1=2\operatorname{Re}(\bar z_1z_2),\quad
n_2=2\operatorname{Im}(\bar z_1z_2),\quad
n_3=|z_1|^2-|z_2|^2.
\]
Si verifica \(n_1^2+n_2^2+n_3^2=1\). Questa è la mappa di Hopf \(S^3\to S^2\). La stessa struttura matematica \(\mathbb{CP}^1\simeq S^2\) descrive sia le direzioni nulle celesti sia la sfera di Poincaré di uno spinore/Jones vector normalizzato. Le interpretazioni fisiche restano distinte: una direzione celeste è una direzione di propagazione nello spazio-tempo; un punto della sfera di Poincaré è uno stato di polarizzazione. La coincidenza è nella geometria spinoriale e nella fibratura Hopf, non nell'identità degli osservabili.

**Risultato non banale dell'audit:** per i vertici del cubo scelti, \(|z_1|=|z_2|=1/\sqrt2\), quindi \(n_3=0\). I 64 vertici non coprono \(S^2\): si concentrano esattamente in quattro punti equatoriali cardinali, 16 vertici per punto.

Per il settore misto \(P\times P\), \(P=\mathbb F_2^3\setminus\{0\}\), lo stesso chart dà 49 stati distribuiti sui medesimi quattro punti con molteplicità:
\[
(1,0,0):11,\quad (0,-1,0):10,\quad
(-1,0,0):14,\quad (0,1,0):14.
\]
La partizione diagonale/off-diagonale produce rispettivamente:
- 7 diagonali: \(1,0,2,4\) sui quattro punti nell'ordine sopra;
- 42 fuori diagonale: \(10,10,12,10\).

Queste molteplicità dipendono dalla scelta delle coordinate e dell'identificazione \(\mathbb R^4\simeq\mathbb C^2\). Non sono invarianti Fano o Lorentziane.

## 6. Relazione con le rette di Fano

Lo script registra anche, per ciascuna delle sette rette Fano, la distribuzione dei suoi sei stati ordinati sotto la mappa \(S^2\). Questo consente un confronto riproducibile, ma **non** dimostra che la mappa Hopf sia equivarante rispetto a \(GL(3,2)\), al gruppo cubicale completo o all'azione di Lorentz. Un cambio di chart spinoriale può cambiare la distribuzione.

## 7. Verdetto e limiti

- **EXACT_CERTIFICATE:** relazioni di Clifford per la segnatura dichiarata; cono nullo della mappa a blocchi; norma unitaria; identità della mappa di Hopf; conteggi dei 64 e dei 49 stati.
- **NON-CANONICAL:** scelta dei due assi positivi, dei quattro assi negativi e della struttura complessa sul blocco \(\mathbb R^4\).
- **NO-GO per la copertura sferica con questo chart:** i vertici Q6 producono solo quattro punti di \(S^2\), non un campionamento uniforme o denso.
- **OPEN:** trovare una mappa compatibile con le simmetrie dichiarate, e verificare se una sua versione continua sui dati binoculari produce un vantaggio misurabile.
- Nessuna equazione di Einstein, soluzione di wormhole, identificazione PSU–Anti-Twin o interpretazione fisiologica è dimostrata da questo audit.

## 8. Riproducibilità

Eseguire:
\`python scripts/audit_q6_minkowski_hopf_s2.py\`

Lo script usa solo la libreria standard Python.
