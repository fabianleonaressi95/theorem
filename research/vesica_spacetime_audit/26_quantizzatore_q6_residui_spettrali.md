# Audit 26 — Quantizzatore Q6 esplorativo dai residui spettrali

## Domanda

È possibile costruire una codifica \(8\times8=64\) dai residui spettrali binoculari senza imporre a priori le etichette Fibonacci/non-Fibonacci?

## Costruzione esplicita

Per ciascun occhio e ciascuna condizione sintetica si calcola il vettore:
\[
x_m=\log_{10}\left(\frac1{|K|}\sum_{k\in K}|b_m(k)|\right),
\qquad m=1,\ldots,13.
\]
Si rimuove da ogni vettore la regressione affine in \(m\), si standardizzano le 13 componenti e si calcola una PCA sul campione congiunto dei due occhi. I segni dei primi tre score principali definiscono tre bit:
\[
q_{\rm eye}=4\,\mathbf1[s_1\ge0]+2\,\mathbf1[s_2\ge0]+\mathbf1[s_3\ge0]\in\{0,\ldots,7\}.
\]
Le due etichette oculari vengono accoppiate:
\[
q_{Q6}=8q_L+q_R\in\{0,\ldots,63\}.
\]

La procedura non usa Fibonacci, Zeckendorf, né una partizione imposta dei modi. È una costruzione data-dependent: le componenti PCA dipendono dal campione e non definiscono una base canonica.

## Protocollo sintetico

- Fissazione \(F=(0,0,4)\), occhi su baseline variabile.
- 13 raggi comuni \(\rho=0.1,\ldots,1.3\).
- 6 semi, 3 aperture (15°, 25°, 35°), 3 baseline (0.25, 0.50, 0.75).
- 512 direzioni per guscio.
- Proiezione pinhole separata; Fourier-Bessel per \(m=1,\ldots,13\), \(k=0,3,\ldots,30\).
- 702 condizioni binoculari appaiate.

## Risultati numerici

- Ogni occhio assume tutti gli 8 stati nel campione aggregato.
- Q6: 27 stati occupati su 64; 37 assenti. Quindi la mappa osservata non è suriettiva.
- Informazione mutua fra stato Q6 e indice del guscio radiale: 0.10765 bit.
- Stabilità split-half (primi tre semi contro ultimi tre), distanza di variazione totale fra distribuzioni dei 64 stati: 0.75499. È una discrepanza elevata; la codifica è instabile fra metà del campione.
- Varianza spiegata dalle prime tre componenti: 20.94%, 18.47%, 14.21%.
- Errore massimo della parità retinica: \(5.59\times10^{-17}\).

La PCA è stata adattata sul campione intero per questo audit descrittivo; la split-half misura la differenza delle distribuzioni risultanti, non è una validazione out-of-sample con PCA riaddestrata separatamente. La stabilità va quindi ulteriormente testata con un protocollo train/test bloccato.

## Interpretazione

Questo audit mostra che si può definire formalmente una codifica \(8\times8\) dai residui spettrali senza ricorrere a Fibonacci. Tuttavia, la copertura è solo 27/64 e la distribuzione cambia molto fra le due metà dei semi.

Pertanto non abbiamo ancora derivato Q6 dai dati visivi: abbiamo costruito un quantizzatore esplorativo e misurato i suoi limiti. In particolare:
- non è una corrispondenza canonica fra spettro e Q6;
- non è suriettivo sul campione;
- non è stabile fra split;
- non dimostra una struttura fisiologica a 64 stati;
- non testa né conferma una preferenza Fibonacci.

## Stato epistemico

| Affermazione | Stato |
|---|---|
| Definizione formale del quantizzatore PCA a 3 bit per occhio | **EXACT** rispetto alla procedura dichiarata |
| Risultati sulla scena sintetica | **NUMERIC** |
| Occupazione di 27/64 stati | **NUMERIC** |
| Stabilità della codifica | **NUMERIC**, scarsa nel test descrittivo |
| Quantizzatore canonico verso Q6 | **OPEN** |
| Interpretazione fisiologica | **OPEN** |
| Collegamento Fibonacci/Zeckendorf | **NON TESTATO** |

## Riproduzione

\`python3 scripts/audit_q6_spectral_residual_q6_quantizer.py\`

Richiede NumPy e SciPy e genera \`audits/Q6_SPECTRAL_RESIDUAL_Q6_QUANTIZER.json\`.
