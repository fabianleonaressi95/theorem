# GEOM-NARESSI-06K — QArena b12-n70: twist effettivi sulla spread Fano

## Scopo

06K rigenera deterministicamente le 4095 matrici (H_y) dell'istanza QArena `b12-n70` e misura l'intersezione dei target con la spread Fano Desarguesiana fissa di 585 piani.

La specifica pubblica QArena documenta:
- (GF(2^{12})), modulo (z^{12}+z^6+z^4+z+1);
- 4095 punti non nulli;
- per ciascun punto una matrice indipendente invertibile (H_y\in GL(12,2));
- SplitMix64 con stato iniziale (s=(4096\ll32)\,|\,70);
- 12 maschere di riga estratte con (U(4096)), rigenerando l'intera matrice se singolare;
- target (F_y=\{v:q_{\rm poly}(H_yv)=1\}), con
\[
q_{\rm poly}(x)=\sum_{j=0}^{5}x_jx_{j+6}\pmod2.
\]

Fonti: [QArena OPI overview](https://qarena.ai/b/opi), [QArena instance files](https://qarena.ai/b/opi/files).

## Correzione di coordinate rispetto a 06J

Non si assume che la forma quadratica polinomiale (q_{\rm poly}) coincida con la forma (q_{\rm nested}(a,b,c,d)=a\cdot c+b\cdot d) usata in 06J. La matrice di base (B) non è stata certificata come isometria fra queste due forme.

Per evitare tale identificazione, 06K opera direttamente nella base polinomiale: ogni punto (v\) della spread viene trasformato in (H_yv\), poi si valuta (q_{\rm poly}(H_yv)\). Non è necessario introdurre una matrice (A_y\) fittiziamente equivalente alla convenzione di 06J.

## Auditor

Script: `scripts/audit_geom_naressi_06k_qarena_b12n70.py`.

Comandi:
- `python3 scripts/audit_geom_naressi_06k_qarena_b12n70.py --self-test`
- `python3 scripts/audit_geom_naressi_06k_qarena_b12n70.py --audit-instance`

L'audit genera in ordine i 4095 (H_y), e conta le intersezioni del target con ciascuno dei 585 piani. Il risultato primario è l'istogramma sui 4095×585 accoppiamenti (twist, piano), oltre ai conteggi aggregati per piano.

## Controlli

- (U(k)) usa rejection sampling per eliminare il bias modulo (k).
- Lo stato SplitMix64 è continuo fra punti; una matrice singolare viene rigenerata consumando altri 12 valori dallo stesso flusso.
- Le matrici sono interpretate come maschere di riga in base polinomiale, con bit meno significativo per primo.
- Ogni matrice viene verificata invertibile.
- Ogni twist deve produrre esattamente 2016 target points; il codice controlla questo fatto tramite la partizione in spread.
- Il test identità verifica la copertura dei 585 piani e la cardinalità 2016, senza imporre l'istogramma 06J che appartiene a un'altra forma quadratica.

## Stato epistemico

- **PROVED (specifica):** la valutazione diretta (q_{\rm poly}(H_yv)) riproduce la definizione QArena dei target.
- **EXACT_CERTIFICATE (da eseguire):** istogramma effettivo delle 4095 matrici rispetto alla spread Fano fissa.
- **OPEN:** rango dello spazio delle differenze delle 4095 forme quadratiche; radicale comune delle differenze polari; gruppo di simmetria comune.
- **OPEN:** confronto isometrico fra la forma polinomiale QArena e la forma annidata 06J; identificazione con un settore Majorana o un operatore logico Q6.

Non si afferma alcun risultato numerico dell'istanza finché lo script non è stato eseguito e il suo output conservato come artefatto verificabile.
