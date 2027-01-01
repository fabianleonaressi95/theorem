# GEOM-NARESSI-06K — QArena b12-n70: twists effettivi e spread Fano fissa

## Scopo

06J accetta matrici esplicite e calcola l'intersezione dei target quadratici trasportati con la spread Fano Desarguesiana fissa di 585 piani. 06K colma il dato mancante: rigenera deterministicamente le 4095 matrici dell'istanza QArena `b12-n70` dalla specifica pubblica del generatore.

Fonte dell'istanza e della specifica: [QArena OPI overview](https://qarena.ai/b/opi), [QArena instance files](https://qarena.ai/b/opi/files). La pagina documenta:
- campo GF(2^12), modulo (z^{12}+z^6+z^4+z+1);
- 4095 punti non nulli;
- per ciascun punto una matrice indipendente invertibile (H_y\in GL(12,2));
- generatore SplitMix64 con stato iniziale (s=(q\ll32)\,|\,n), qui (q=4096,n=70);
- 12 maschere di riga estratte con (U(q)), rigenerando la matrice se singolare;
- target (F_y=\{v:q_{\rm poly}(H_y\phi(v))=1\}), con (q_{\rm poly}(x)=\sum_{j=0}^{5}x_jx_{j+6}\pmod2).

Le matrici sono scaricabili dalla pagina dati dopo autenticazione; il generatore deterministico pubblicato consente una rigenerazione indipendente senza dipendere dal download.

## Convenzione di coordinate e conversione

Sia (B\) la matrice le cui colonne sono la base annidata 06H/06J, da coordinate ((a,b,c,d)\in GF(8)^4) alle coordinate polinomiali a 12 bit. Per riprodurre il target QArena usando l'auditor 06J, che valuta
\[
q_{A}(v)=q_{\rm nested}(A^{-1}B^{-1}v),
\]
si pone
\[
A_y=B^{-1}H_y^{-1}B.
\]
Infatti
\[
A_y^{-1}B^{-1}v=B^{-1}H_yv,
\]
e quindi
\[
q_{\rm nested}(A_y^{-1}B^{-1}v)=q_{\rm poly}(H_yv).
\]
Questa identità fissa esattamente la convenzione di coordinate e l'orientamento dell'inversa.

## Auditor

Script: `scripts/audit_geom_naressi_06k_qarena_b12n70.py`.

Comandi:
- `python3 scripts/audit_geom_naressi_06k_qarena_b12n70.py --self-test`
- `python3 scripts/audit_geom_naressi_06k_qarena_b12n70.py --audit-instance`

L'audit genera in ordine i 4095 (H_y), converte ogni matrice in (A_y), e conta le intersezioni del target con ciascuno dei 585 piani della spread fissa. Il risultato primario è l'istogramma sui 4095×585 accoppiamenti (twist, piano), oltre ai conteggi aggregati per piano.

## Controlli di correttezza

- La funzione (U(k)) usa rejection sampling per eliminare il bias modulo (k).
- Lo stato SplitMix64 è continuo fra punti; una matrice singolare viene rigenerata consumando altri 12 valori dallo stesso flusso.
- Le matrici sono interpretate come maschere di riga in base polinomiale, con bit meno significativo per primo.
- Il cambio di base è (A_y=B^{-1}H_y^{-1}B), non (B^{-1}H_yB).
- Ogni target deve avere cardinalità 2016; il codice di audit verifica il totale per ogni twist attraverso la partizione in spread.
- Il test identità 06J è incluso come regressione per la conversione di coordinate.

## Stato epistemico

- **PROVED (specifica):** la ricostruzione (A_y=B^{-1}H_y^{-1}B) realizza esattamente il target QArena nel formato 06J.
- **EXACT_CERTIFICATE (da eseguire):** istogramma effettivo delle 4095 matrici rispetto alla spread Fano fissa; lo script calcola tutti i conteggi con aritmetica esatta su GF(2).
- **OPEN:** rango dello spazio delle differenze delle 4095 forme quadratiche; radicale comune delle differenze polari; gruppo di simmetria comune.
- **OPEN:** identificazione di qualunque struttura comune con un settore Majorana o un operatore logico Q6.

Non si afferma alcun risultato numerico dell'istanza finché lo script non è stato eseguito e il suo output conservato come artefatto verificabile.
