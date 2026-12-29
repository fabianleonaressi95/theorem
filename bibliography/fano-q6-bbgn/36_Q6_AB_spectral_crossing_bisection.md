# 36 — Q6 A/B: raffinamento numerico dell'attraversamento spettrale

**Classificazione:** NUMERIC  
**Branch:** `audit/q6-fano-subspace-sheaves-ab`  
**Commit di calcolo:** `cee677e280ef72ded21e43c2fefbe382835ee801`  
**Workflow:** [GitHub Actions #52525977318](https://github.com/fabianleonaressi95/theorem/actions/runs/52525977318) — completed / success  
**Artifact:** `q6-ab-metric-perturbation-results`, ID `18147601038`

## Modello

Si considera la metrica ambientale
[
H(\varepsilon)=I+\varepsilon S,\qquad
S=\operatorname{diag}(1,-1,0,0),
]
sulla configurazione razionale immersa in \(\mathbb R^4\), e il primo autovalore positivo dei Laplaciani cellulari di grado 1 per i settori A e B. La matrice \(S\) ha norma operatore 1; per \(0\leq\varepsilon<1\), \(H(\varepsilon)\) è positiva definita.

Si studia il gap firmato
[
g(\varepsilon)=\lambda_1^{(1)}(B;\varepsilon)-
                 \lambda_1^{(1)}(A;\varepsilon).
]
Il segno positivo significa \(\lambda_1(B)>\lambda_1(A)\).

## Bisezione numerica

L'intervallo iniziale osservato era \([0.5,0.75]\), con
\(g(0.5)=+0.0207728933110\) e
\(g(0.75)=-0.0074982973350\).

Otto iterazioni di bisezione hanno prodotto:

| Quantità | Valore |
|---|---:|
| Intervallo finale | [0.689453125, 0.6904296875] |
| \(g(0.689453125)\) | +0.0000109659895 |
| \(g(0.6904296875)\) | −0.0001065114267 |
| Punto medio stimato | 0.68994140625 |

Quindi l'attraversamento numerico è localizzato nell'intervallo finale, di ampiezza
\(9.765625\times10^{-4}\). Il valore medio è una stima, non una radice certificata.

## Controlli

- Il workflow GitHub è terminato con successo; il passo di calcolo e il caricamento dell'artifact sono entrambi riusciti.
- La griglia precedente aveva già rilevato un solo cambio di segno tra le 24 metriche testate: direzione diagonale positiva, grado 1.
- Nel grado 2 non era stato rilevato alcun cambio di segno nella griglia.
- Per i campioni considerati, la metrica resta positiva definita; al bordo superiore della griglia \(\varepsilon=0.75\), il minimo autovalore di \(H\) è 0.25.
- I residui armonici numerici restano dell'ordine di \(10^{-15}\), coerenti con le nullità attese dai numeri di Betti certificati separatamente.

## Interpretazione e limiti

Il risultato mostra una transizione nell'ordinamento dei primi autovalori positivi di \(\Delta_1\), non una transizione coomologica. I numeri di Betti non dipendono dalla metrica e restano quelli già certificati per le due costruzioni.

**Non** è ancora dimostrato che esista un'unica radice nell'intervallo, né che il gap sia monotono. La bisezione presuppone soltanto il cambio di segno osservato e raffina numericamente il bracket. Non è un certificato esatto della radice, né una prova di stabilità uniforme rispetto a tutte le perturbazioni metriche.

## Prossimo audit raccomandato

1. Campionare densamente \(g(\varepsilon)\) nell'intervallo finale e seguire gli autovalori con controlli di convergenza numerica.
2. Verificare se il primo autovalore seguito resta lo stesso ramo spettrale oppure se intervengono incroci/riordinamenti di autovalori.
3. Confrontare la sensibilità del gap con le dipendenze triple diverse delle configurazioni A e B, usando controlli metrici che separino la geometria della configurazione dalla scelta di coordinate.
4. Solo dopo questi controlli cercare un certificato algebrico o intervallare per il punto di attraversamento.

**Conclusione:** crossing di grado 1 — NUMERIC; bracket raffinato — NUMERIC; radice esatta e spiegazione strutturale — OPEN.
