# Q6–D6: restrizioni binoculari apprese e decomposizione di Forman

**Stato:** benchmark numerico sintetico; calibrazione delle restrizioni limitata al training. Nessuna validazione fisiologica.

## Modello

Per ogni arco orientato (e=(u,v)) del grafo Q6, sostituiamo il trasporto ortogonale con due mappe di restrizione diagonali positive:

\[
\delta_e x=A_e x_u-B_e x_v,\qquad
A_e=\operatorname{diag}(1+t_{e,1},1+t_{e,2}),\quad
B_e=\operatorname{diag}(1-t_{e,1},1-t_{e,2}).
\]

La gauge simmetrica (A_e+B_e=2I) elimina la libertà di scala comune. I parametri sono stimati minimizzando sui soli campioni di training

\[
\sum_{n\in\mathrm{train}}\|(I+T_e)x_u^{(n)}-(I-T_e)x_v^{(n)}\|^2
+2\lambda_e\|t_e\|^2.
\]

La regolarizzazione è proporzionale all'energia di training dell'arco; i guadagni sono vincolati positivi. Il Laplaciano è costruito come (L=\delta^\mathsf T\delta), quindi è positivo semidefinito per costruzione.

## Decomposizione

Si applica la decomposizione a blocchi (L=B+F) già implementata in PR #1408. Con restrizioni positive diagonali, il termine (F) è in generale non nullo. Non è una curvatura ottica: è il termine locale della decomposizione dell'operatore sheaf appreso.

## Protocollo

- Stessi stimoli sintetici, rumore, split deterministico 70/15/15 e readout ridge del benchmark D6.
- I frame Q6 e le mappe di restrizione sono stimati solo sul training.
- Confronto: diffusione su grafo ordinario, connessione sferica ortogonale, sheaf con restrizioni non ortogonali apprese.
- La scala del filtro appreso è scelta tramite il massimo autovalore del Laplaciano; il readout usa la stessa selezione ridge su validation.
- Bootstrap appaiato sugli stimoli test per le differenze di errore relativo.
- Diagnostica esplorativa: correlazione tra norma dei blocchi di Forman e residuo locale di consistenza sugli stimoli test.

## Interpretazione e limiti

Il benchmark verifica se una calibrazione non ortogonale, appresa senza accesso a validation/test, migliora la ricostruzione sintetica della profondità. La correlazione Forman–residuo è descrittiva e non dimostra causalità né localizzazione di errori fisiologici.

La partizione (64=1+7+7+49) è preservata. Nessun meccanismo biologico è attribuito ai 49 stati misti. Nessun dato umano, eye-tracking o neurale è utilizzato.

## Stati epistemici

| Affermazione | Stato |
|---|---|
| (L=\delta^\mathsf T\delta\succeq0) | PROVED per la costruzione |
| Restrizioni stimate esclusivamente sul training | EXACT_PROTOCOL_CHECK |
| (L=B+F) | EXACT_CERTIFICATE numerico entro tolleranza |
| (F\ne0) per le restrizioni apprese | NUMERIC da verificare nell'audit |
| Vantaggio predittivo rispetto alle baseline | OPEN fino all'esito del benchmark |
| Interpretazione fisiologica | OPEN; non testata |

## Esito del benchmark CI (seed 20261215)

**Verdetto:** `NUMERIC` — la calibrazione non ortogonale appresa peggiora l'errore nel benchmark sintetico considerato.

| Modello | Errore relativo medio test | Errore relativo mediano test |
|---|---:|---:|
| Grafo ordinario | 12.1391% | 8.1905% |
| Sheaf sferica ortogonale | 12.1393% | 8.1900% |
| Sheaf non ortogonale appresa | 12.3406% | 8.6044% |

Differenza appresa meno riferimento, bootstrap appaiato (2.000 repliche):
- rispetto al grafo: **+0.002015**, IC percentile 95% `[+0.000956, +0.003107]`;
- rispetto alla sheaf sferica: **+0.002013**, IC percentile 95% `[+0.000956, +0.003110]`.

Entrambi gli intervalli sono positivi: nel singolo benchmark l'errore del modello appreso è maggiore. Non va quindi presentato come miglioramento.

La decomposizione è numericamente ricostruita con errore Frobenius zero; il minimo autovalore di Bochner è `-3.6e-15` (compatibile con zero a precisione floating-point). Il termine di Forman è non nullo su 64/64 blocchi, con norma Frobenius `40.1595`.

La correlazione tra norma locale di Forman e residuo held-out di consistenza è **negativa** (Pearson `-0.528`, Spearman `-0.689`). È una diagnostica descrittiva su un solo split: non dimostra causalità né validazione fisiologica e non supporta l'ipotesi iniziale che valori Forman alti localizzino residui più alti.

Il risultato suggerisce che questa parametrizzazione semplice delle restrizioni non ortogonali è troppo flessibile o non adatta all'obiettivo di profondità usato. Il baseline ortogonale resta preferibile finché ulteriori split/semi e dati indipendenti non mostrino il contrario.

Audit completo: `audits/Q6_D6_LEARNED_BINOCULAR_SHEAF.json`.
