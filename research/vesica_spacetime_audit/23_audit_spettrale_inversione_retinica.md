# Audit spettrale dell'inversione retinica e della correlazione binoculare

## Scopo

Prima di confrontare le codifiche dei due occhi, bisogna dichiarare i riferimenti retinici e riportarli in un riferimento visivo comune. Nel modello ideale l'immagine retinica è ruotata di 180° nel piano dell'immagine. Questo audit verifica le conseguenze spettrali senza fingere di descrivere tutta la fisiologia oculare.

## 1. Inversione e armoniche angolari

In coordinate polari centrate sulla fissazione, poniamo

\[
(\mathcal R I)(r,\theta)=I(r,\theta+\pi).
\]

Se

\[
I(r,\theta)=\sum_{m\in\mathbb Z}c_m(r)e^{im\theta},
\]

allora

\[
c_m^{\rm ret}(r)=(-1)^m c_m^{\rm obj}(r).
\]

Gli ordini angolari pari conservano il segno; quelli dispari lo cambiano. L'indice radiale resta distinto dall'ordine angolare.

## 2. Spettro incrociato binoculare

Con \(S_{LR}(r,m)=c_L(r,m)\overline{c_R(r,m)}\), l'inversione comune dei due canali si cancella:

\[
S_{LR}^{\rm ret}=[(-1)^mc_L]\overline{[(-1)^mc_R]}=S_{LR}.
\]

Se viene invertito un solo canale, invece, \(S_{LR}^{\rm misto}=(-1)^mS_{LR}\). Una convenzione incoerente può quindi introdurre una falsa differenza di fase nei modi dispari.

Per una coppia sintetica con \(I_R(r,\theta)=I_L(r,\theta-\delta)\), la convenzione usata dà \(\arg S_{LR}(r,m)=m\delta\pmod{2\pi}\).

## 3. Zernike

Per \(Z_n^m(r,\theta)=R_n^{|m|}(r)e^{im\theta}\):

\[
Z_n^m(r,\theta+\pi)=(-1)^mZ_n^m(r,\theta).
\]

Lo script verifica 28 modi ammessi con \(0\leq n\leq6\). È una proprietà di simmetria, non una prova di una codifica Zeckendorf nell'occhio.

## 4. Protocollo e risultati

Parametri: 2.048 campioni angolari, 96 raggi, ordini fino a \(m=12\), campo sintetico con modi \(m=1,2,3,4,5,8\), scarto angolare binoculare imposto \(\delta=0,037\) radianti.

Esecuzione locale del medesimo script:
- errore della legge di inversione nei due canali: 0;
- errore dello spettro incrociato con inversione comune: 0;
- errore del controllo a inversione singola rispetto a \((-1)^m\): 0;
- errore massimo di fase rispetto a \(m\delta\): \(6,67\times10^{-16}\) rad;
- parità Zernike: 28 modi, errore massimo \(7,93\times10^{-15}\).

Il JSON riproducibile viene generato in audits/Q6_RETINAL_SPECTRAL_AUDIT.json.

## 5. Sequenza corretta verso Q6

1. definire gli assi retinici dei due occhi;
2. correggere inversione e registrare entrambi i canali in un riferimento comune;
3. calcolare coefficienti complessi conservando modulo e fase;
4. calcolare spettro incrociato e disparità;
5. mantenere separati raggio, ordine angolare e frequenza spaziale;
6. solo dopo definire e verificare una quantizzazione Q6.

La Fourier non determina da sola la profondità 3D: servono calibrazione, corrispondenze e triangolazione o ulteriori vincoli metrici. Lo spettro di potenza, da solo, perde la fase.

## 6. Stato epistemico

| Affermazione | Stato |
|---|---|
| \(c_m^{ret}=(-1)^mc_m^{obj}\) per rotazione ideale di pi | **EXACT** |
| Inversione comune cancellata in \(S_{LR}\) | **EXACT**, con riferimenti coerenti |
| Inversione di un solo canale introduce \((-1)^m\) | **EXACT** |
| Recupero di fase nel campo sintetico | **NUMERIC** |
| Parità dei modi Zernike | **EXACT** identità; **NUMERIC** controllo |
| Modello fisiologico completo | **OPEN** |
| Mappa spettrale canonica verso otto stati per occhio | **OPEN** |
| Preferenza Fibonacci/Zeckendorf | **OPEN** |
| Validazione su immagini binoculari calibrate | **OPEN** |

## 7. Prossimo test

Usare un simulatore prospettico binocularmente calibrato o immagini reali calibrate, includendo PSF, aberrazioni, campionamento retinico, rumore, registrazione e corone a raggio controllato. Variare separatamente raggio, direzione e disparità. Solo allora verificare se energia e fase mostrano una struttura Fibonacci/non-Fibonacci stabile. Nessuna preferenza Zeckendorf è assunta in questo audit.

Riproduzione: python3 scripts/audit_q6_retinal_spectral.py.
