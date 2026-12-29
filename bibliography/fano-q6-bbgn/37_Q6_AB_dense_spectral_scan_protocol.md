# 37 — Protocollo di scansione spettrale densa e tracciamento dei modi Q6 A/B

**Stato:** IMPLEMENTAZIONE COMMITTATA; ESECUZIONE GITHUB ANCORA DA VALIDARE  
**Classificazione attesa:** NUMERIC  
**Branch:** `audit/q6-fano-subspace-sheaves-ab`  
**Commit script:** `4979dab510da6ec46090876822e90783b34be2e9`

## Motivazione

La bisezione precedente ha ristretto il cambio di segno del gap del primo autovalore positivo di grado 1 a
[
[0.689453125,;0.6904296875].
]
Il solo gap del primo autovalore non permette però di distinguere un attraversamento tra rami spettrali da un semplice riordinamento dei livelli.

## Nuovo audit implementato

Lo script `scripts/audits/q6_freudenthal_ab_metric_perturbation_audit.py` è stato esteso per:

- campionare 41 valori equispaziati di \(\varepsilon\) in \([0.6885,0.6915]\);
- usare la perturbazione \(H(\varepsilon)=I+\varepsilon\operatorname{diag}(1,-1,0,0)\);
- calcolare i primi quattro autovalori positivi ordinati per ciascuna configurazione A/B;
- ripetere il confronto nei gradi 1 e 2;
- registrare i gap \(\lambda_j(B)-\lambda_j(A)\) per ciascun indice ordinato \(j=1,2,3,4\);
- individuare cambi di segno tra campioni adiacenti e verificare la positività definita della metrica.

Il solutore usa il problema generalizzato simmetrico e shift-invert, con nullità armonica imposta dai numeri di Betti certificati esattamente.

## Cautela interpretativa

L'indice ordinato \(j\) non è un'etichetta di ramo analitico: il confronto degli autovalori ordinati non equivale al tracciamento degli autovettori. Un cambio di segno dello stesso indice ordinato non esclude un'interazione o uno scambio di rami.

Per dimostrare la continuità di un ramo occorre un audit aggiuntivo basato sugli autovettori, con prodotti scalari generalizzati tra autospazi a parametri consecutivi e trattamento separato delle degenerazioni. Questo protocollo non è ancora implementato.

## Stato dell'esecuzione

Il commit dello script è presente sul branch. La precedente esecuzione Actions #4 ha validato il codice di bisezione precedente, non questa nuova scansione. Il commit tramite integrazione GitHub non ha prodotto una nuova run Actions osservabile; pertanto non si riportano valori della scansione densa come se fossero già calcolati.

## Conclusioni ammesse

- Attraversamento del gap \(j=1\) di grado 1: NUMERIC, già osservato e raffinato a 8 passi.
- Scansione densa dei primi quattro modi: IMPLEMENTATA, non ancora eseguita/validata su Actions.
- Identificazione di rami spettrali mediante autovettori: OPEN.
- Collegamento causale con le dipendenze triple delle configurazioni A/B: OPEN.

La PR #1997 resta aperta e non mergiata.
