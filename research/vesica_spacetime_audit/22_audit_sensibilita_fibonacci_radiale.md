# Audit di sensibilità: soglie oculari, raggio e classi Fibonacci Q6

## Obiettivo

Verificare se la classificazione \(FF,FN,NF,NN\), ottenuta con la codifica
candidata \(n(a)=a+1\) dopo la rietichettatura rispetto alla fissazione,
è stabile rispetto a:

1. variazione delle soglie angolari del quantizzatore;
2. posizione radiale dei punti rispetto alla fissazione;
3. ottante geometrico nel frame comune.

Il test riusa la scena sintetica seed 31 da 20.000 punti, la baseline
\(B=1\), la fissazione \(F=(0,0,4)\), gli occhi
\(O_L=(-0.5,0,0)\), \(O_R=(0.5,0,0)\), e la regola angolare legacy.
Non è un esperimento fisiologico.

## Soglie sottoposte a sweep

Le soglie originali \((0.05,0.15,0.35)\) radianti sono moltiplicate per
\(s\in\{0.5,0.75,1,1.25,1.5,2\}\).

| Scala s | Soglie (radianti) | Stati Q6 raggiunti | FF | FN | NF | NN |
|---:|---|---:|---:|---:|---:|---:|
| 0,50 | 0,025 / 0,075 / 0,175 | 64 | 5.355 | 1.834 | 1.565 | 11.246 |
| 0,75 | 0,0375 / 0,1125 / 0,2625 | 64 | 6.261 | 2.023 | 1.674 | 10.042 |
| 1,00 | 0,05 / 0,15 / 0,35 | 63 | 7.215 | 2.073 | 1.791 | 8.921 |
| 1,25 | 0,0625 / 0,1875 / 0,4375 | 61 | 8.516 | 1.758 | 1.553 | 8.173 |
| 1,50 | 0,075 / 0,225 / 0,525 | 59 | 9.722 | 1.320 | 1.325 | 7.633 |
| 2,00 | 0,10 / 0,30 / 0,70 | 52 | 11.295 | 1.108 | 1.082 | 6.515 |

La quota FF cresce da 26,775% a 56,475%; la quota NN scende da 56,230%
a 32,575%. La copertura Q6 passa da 64/64 a 52/64. Alla soglia originale
il solo stato mancante è \((5,6)\); a scala 2 mancano 12 stati.

**Esito:** le frequenze e la copertura non sono invarianti rispetto alle
soglie. La partizione teorica 25+15+15+9 resta invariata solo perché
è definita a priori sull'alfabeto di otto etichette; la popolazione
osservata delle quattro classi è dipendente dal quantizzatore.

## Dipendenza radiale alla soglia originale

Sono state usate due coordinate, entrambe riferite a \(F\):

- distanza radiale euclidea \(r=\|P-F\|\);
- coordinata assiale firmata \(z_r=(P-F)\cdot e_r\), con \(e_r\)
  asse di fissazione del frame comune.

I quartili della distanza sono delimitati da circa
\(2.0311,2.7456,3.3746\); quelli di \(z_r\) da
\(-1.3701,0.4059,2.1931\). Ogni quartile contiene 5.000 punti.

| Quartile r | FF | FN | NF | NN |
|---:|---:|---:|---:|---:|
| Q1 | 54,08% | 5,98% | 6,70% | 33,24% |
| Q2 | 31,68% | 9,58% | 9,64% | 49,10% |
| Q3 | 28,82% | 8,80% | 9,08% | 53,30% |
| Q4 | 29,72% | 17,10% | 10,40% | 42,78% |

| Quartile asse radiale z_r | FF | FN | NF | NN |
|---:|---:|---:|---:|---:|
| Q1 | 24,20% | 6,82% | 11,56% | 57,42% |
| Q2 | 39,08% | 2,68% | 2,72% | 55,52% |
| Q3 | 40,68% | 11,50% | 7,66% | 40,16% |
| Q4 | 40,34% | 20,46% | 13,88% | 25,32% |

Nel campione la distribuzione delle classi cambia sensibilmente con entrambe
le coordinate. Questo è un effetto numerico della scena e del quantizzatore,
non ancora una legge radiale: la distribuzione uniforme nel parallelepipedo
di generazione non è uniforme in coordinate sferiche e la fissazione è
esterna alla regione campionata.

## Ottanti e classi

Alla soglia originale, il numero di classi presenti per ottante è
\([4,3,4,4,4,3,4,4]\). A scala 2 diventa
\([4,1,4,3,4,3,4,1]\). Quindi, con soglie sufficientemente larghe,
gli ottanti 1 e 7 del campione contengono soltanto FF. Non esiste dunque
una corrispondenza universale ottante→classe; inoltre la molteplicità
osservata dipende dalla soglia.

## Interpretazione corretta

1. **Combinatorio esatto, condizionato alla codifica:** otto etichette
   divise in cinque Fibonacci e tre non-Fibonacci danno
   \(25+15+15+9=64\) coppie ordinate.
2. **Numerico e non robusto:** la distribuzione dei punti fra FF/FN/NF/NN
   cambia al variare delle soglie; anche il numero di stati raggiunti cambia.
3. **Dipendenza radiale campionaria:** le frequenze cambiano nei quartili
   di distanza e coordinata assiale; non si può ancora chiamare legge fisica.
4. **Aperto:** la mappa \(n(a)=a+1\) non è dedotta dalla geometria o dalla
   fisiologia. Le soglie non sono calibrate su dati binoculari reali.
5. **Prossimo test necessario:** ripetere su più seed, su scene con distribuzione
   controllata in coordinate radiali (non solo cartesiane), e poi su dati
   binoculari calibrati; stimare intervalli di confidenza e stabilità delle
   frequenze.

## Stato

- Partizione aritmetica 1–13: **EXACT**.
- Cardinalità 25/15/15/9: **EXACT**, condizionata a \(n(a)=a+1\).
- Sweep delle soglie e stratificazione radiale: **NUMERIC**, seed 31.
- Stabilità rispetto alla soglia: **NON CONFERMATA** (evidenza numerica contraria).
- Interpretazione fisiologica e canonicità Zeckendorf: **OPEN**.

Riproduzione:

```bash
python3 scripts/audit_q6_zeckendorf_sensitivity.py
```

Lo script genera `audits/Q6_ZECKENDORF_SENSITIVITY.json`.
