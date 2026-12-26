# Dossier 21: Stabilità dell'indice e apertura del gap per la famiglia di Dirac–Hodge–Cartan su $B_7$

**Script riproducibile:** `scripts/audits/b7_dirac_index_gap_stability_audit.py`  
**Output:** `audits/B7_DIRAC_INDEX_GAP_STABILITY.json`  
**Dipendenza dati:** `audits/B7_DIRAC_INDEX_RANK_GAUGE_AUDIT.json` (Dossier 19)

## 1. Teorema di indice a dimensioni fissate (`PROVED`)

Siano $V=C^1(\mathcal E)\cong\mathbb R^{42}$ e
$W=C^0(\mathcal E)\oplus C^2(\mathcal E)\cong\mathbb R^{46}$.
Per ogni applicazione lineare $A:V\to W$, il blocco chirale
\[
\mathcal D_A=\begin{pmatrix}0&A^T\\A&0\end{pmatrix}
\]
ha indice
\[
\operatorname{ind}(A^T)
=\dim\ker A^T-\dim\ker A
=\dim W-\dim V=4.
\]
Questa identità non richiede ipotesi di rango e non dipende dai parametri
$(\alpha,\kappa)$. È un indice finito-dimensionale: qui la sua costanza
discende dalle dimensioni fisse dei due spazi, non da una proprietà
speciale della connessione.

Se $r=\operatorname{rank}A$, allora
\[
\dim\ker A=42-r,\qquad
\dim\ker A^T=46-r=4+(42-r).
\]
Pertanto i quattro modi del cokernel sono protetti dall'indice. Se il rango
scende di $s$, compaiono inoltre $s$ modi zero in $\ker A$ e altrettanti
modi nel cokernel: la dimensione totale di $\ker\mathcal D_A$ diventa
$4+2s$. Il rango pieno $42$ è dunque precisamente la condizione che esclude
queste coppie supplementari.

## 2. Teorema di stabilità del gap (`PROVED`, sotto ipotesi esplicita)

Sia $X$ uno spazio dei parametri compatto e sia
$x\mapsto A_x\in M_{46\times42}(\mathbb R)$ continua. Se
\[
\operatorname{rank}A_x=42\qquad\forall x\in X,
\]
allora la più piccola singolarità
$\sigma_{\min}(A_x)$ è continua e strettamente positiva in ogni punto.
Per compattezza esiste quindi
\[
\boxed{\inf_{x\in X}\sigma_{\min}(A_x)>0.}
\]
Lo spettro di $\mathcal D_{A_x}$ è costituito da quattro zeri e dalle
coppie $\pm\sigma_j(A_x)$; il gap di Dirac è
$\sigma_{\min}(A_x)$, mentre il gap di
$\Delta_1(x)=A_x^TA_x$ è
$\lambda_{\min}(\Delta_1(x))=\sigma_{\min}(A_x)^2$.

La conclusione è condizionale al rango pieno **in ogni punto** della
famiglia continua. Se il rango perde $s$, il gap si chiude e appaiono le
coppie di modi zero descritte sopra. La sola osservazione di un gap piccolo
non prova che il rango sia già perso; il punto di chiusura esatta è
$\sigma_{\min}=0$.

## 3. Collegamento con i dati di Dossier 19 (`EXACT_CERTIFICATE` / `NUMERIC`)

Il Dossier 19 certifica su $\mathbb Q$ il rango $42$ nel limite piatto.
Negli altri sei regimi il rango $42$ e i valori singolari riportati sono
risultati numerici. Le due scansioni in $\kappa$ forniscono dieci campioni
ciascuna nell'intervallo $[-2,2]$:

- **BGTD Levi-Civita:** il gap quadratico campionato cresce da
  $11.3185$ a $26.3123$.
- **BGTD + torsione apex-anti:** il gap quadratico campionato non è
  monotono: vale circa $9.1673$ a $\kappa=-1$, $10.1656$ a $0$,
  $10.5095$ a $1.5$ e $10.5071$ a $2$.

Questi valori sono campioni numerici ereditati dall'audit Dossier 19,
non una nuova certificazione intervallare. Una griglia finita non dimostra
che il rango resti $42$ fra i campioni, né che il gap sia monotono su tutto
l'intervallo. Perciò il rango continuo, un limite inferiore uniforme
certificato e la monotonia globale restano `OPEN`.

## 4. Indice e difetto di nilpotenza sono invarianti distinti (`PROVED`)

L'indice $\operatorname{ind}(A^T)=4$ dipende soltanto dalle dimensioni
$46$ e $42$. Il difetto
$R^\alpha=D_1^\alpha D_0^\alpha$, invece, dipende dalla composizione
dei due operatori. Il Dossier 20 mostra che, quando
$M_{\alpha,\kappa}$ è invertibile,
$R^{\alpha,\kappa}=M_{\alpha,\kappa}R^\alpha$ conserva il rango del
difetto. Non segue dall'indice che $R^\alpha=0$, né il difetto determina
l'indice. Sono due informazioni indipendenti:

- **indice:** asimmetria dimensionale del blocco rettangolare;
- **gap:** distanza spettrale positiva dal nucleo protetto;
- **difetto:** mancata composizione nulla $D_1^\alpha D_0^\alpha$.

## 5. Stato epistemico e prossimo certificato necessario

| Affermazione | Stato |
|---|---|
| $\operatorname{ind}(A^T)=4$ per ogni $A: \mathbb R^{42}\to\mathbb R^{46}$ | `PROVED` |
| Rango piatto $42$ su $\mathbb Q$ | `EXACT_CERTIFICATE` (Dossier 19) |
| Rango $42$ negli altri regimi e nei campioni $\kappa$ | `NUMERIC` |
| Gap uniformemente positivo su tutto $[-2,2]$ per la famiglia concreta | `OPEN` |
| Monotonia continua del gap BGTD-LC | `OPEN` |
| Non monotonia campionata del gap apex-anti | `NUMERIC` |
| Stabilità del difetto sotto $M_{\alpha,\kappa}$ invertibile | `PROVED` (Dossier 20) |

Per elevare la famiglia concreta a certificato continuo occorre una
dimostrazione di rango uniforme (ad esempio un minor $42\times42$
con segno controllato su tutto l'intervallo, oppure una stima intervallare
della singolarità minima). Per la monotonia occorre inoltre controllare
il segno della derivata della più piccola autovalore, tenendo conto delle
eventuali molteplicità e incroci spettrali.

**Conclusione.** Il contenuto rigoroso nuovo è il teorema generale di
stabilità dell'indice e del gap sotto l'ipotesi di rango pieno lungo una
famiglia compatta. I dati $B_7$ di Dossier 19 sono coerenti con il quadro
nei punti campionati, ma non autorizzano ancora un'affermazione di rango
o gap uniforme continuo sull'intero intervallo.
