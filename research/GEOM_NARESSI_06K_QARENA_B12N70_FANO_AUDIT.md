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

## Convenzioni

Non si assume che la forma quadratica polinomiale (q_{\rm poly}) coincida con la forma (q_{\rm nested}(a,b,c,d)=a\cdot c+b\cdot d) usata in 06J. La matrice di base (B) non è stata certificata come isometria fra queste due forme.

06K opera direttamente nella base polinomiale: ogni punto (v\) della spread viene trasformato in (H_yv\), poi si valuta (q_{\rm poly}(H_yv)\).

## Auditor

Script: `scripts/audit_geom_naressi_06k_qarena_b12n70.py`.

Comandi:
- `python3 scripts/audit_geom_naressi_06k_qarena_b12n70.py --self-test`
- `python3 scripts/audit_geom_naressi_06k_qarena_b12n70.py --audit-instance`

L'audit genera in ordine i 4095 (H_y), e conta le intersezioni del target con ciascuno dei 585 piani. Il risultato primario è l'istogramma sui 4095×585 accoppiamenti (twist, piano), oltre ai conteggi aggregati per piano.

## Risultato esatto 06K

<badge>EXACT_CERTIFICATE</badge> GitHub Actions run [#53202992061](https://github.com/fabianleonaressi95/theorem/actions/runs/53202992061) completato con `success`. Self-test identità e audit completo superati. L'artefatto `geom-naressi-06k-b12-n70-results` ha SHA-256:
`935b70820ddafb123a1eaccbc59e5c3e35ab728aad8c72b6697d10a2e9ab4227`.

| Intersezione target/piano | Numero di coppie (twist,piano) | Percentuale |
|---:|---:|---:|
| 0 | 41,187 | 1.719295% |
| 2 | 823,088 | 34.358682% |
| 4 | 1,289,228 | 53.817059% |
| 6 | 242,072 | 10.104964% |
| **Totale** | **2,395,575** | **100%** |

Controllo pesato:
\[
2(823088)+4(1289228)+6(242072)
=8,255,520=4095\cdot2016.
\]
Quindi ogni twist ha esattamente 2016 punti nel target, e il conteggio complessivo è coerente con la partizione in 585 piani Fano.

Aggregando su tutti i 4095 twist, ciascun piano riceve in media 14,112 punti; minimo 13,868 e massimo 14,332. La media coincide con (4095\cdot2016/585=14,112).

## Correzione di coordinate rispetto a 06J

Il risultato sopra riguarda la forma QArena (q_{\rm poly}) nella base polinomiale. Non trasferisce automaticamente l'istogramma 06J della forma annidata (q_{\rm nested}), né dimostra che le due forme siano isometriche sotto (B).

## Stato epistemico

- **PROVED (specifica):** la valutazione diretta (q_{\rm poly}(H_yv)) riproduce la definizione QArena dei target.
- **EXACT_CERTIFICATE:** istogramma 4095×585 completato; identità e cardinalità target controllate.
- **OPEN:** rango dello spazio delle differenze delle 4095 forme quadratiche; radicale comune delle differenze polari; gruppo di simmetria comune.
- **OPEN:** confronto isometrico fra la forma polinomiale QArena e la forma annidata 06J; identificazione con un settore Majorana o un operatore logico Q6.

Il test 06L, separato, calcola il rango delle differenze quadratiche e il radicale comune delle differenze polari. Il rango delle differenze è la dimensione dell'inviluppo affine della famiglia di forme, non la dimensione di uno spazio di forme quadratiche comuni.


## Estensione 06L — forme quadratiche comuni

L'audit complementare [GEOM-NARESSI-06L](GEOM_NARESSI_06L_COMMON_QUADRATIC_TWISTS.md) è stato eseguito con successo nel workflow [#53203262664](https://github.com/fabianleonaressi95/theorem/actions/runs/53203262664). Per le 4095 forme (q_y(v)=q_{\rm poly}(H_yv)):
- forme distinte: 4095;
- rango di (\operatorname{span}\{q_y+q_0\}): 78 su 78;
- dimensione del radicale comune (\bigcap_y\ker(B_y+B_0)): 0.

Quindi le differenze quadratiche generano tutto lo spazio delle forme quadratiche e non esiste una direzione non nulla nel radicale comune delle differenze polari. Questo esclude una forma quadratica identica comune e un vettore comune nel radicale polare; non esclude ogni possibile simmetria non lineare o equivarianza.


## Ponte 06M — normalizzatore di Singer

L'audit [GEOM-NARESSI-06M](GEOM_NARESSI_06M_SINGER_ORTHOGONAL_INTERSECTION.md) verifica tutti i 49,140 elementi del normalizzatore (\Gamma L(1,4096)), che preserva la spread Fano. Soltanto l'identità preserva anche (q_{\rm poly}). Questo esclude una simmetria comune non banale dentro il normalizzatore di Singer, ma non calcola l'intersezione completa (\Gamma L(4,8)\cap O(q_{\rm poly})).


## Profili per singolo twist — 06N

L'audit [GEOM-NARESSI-06N](GEOM_NARESSI_06N_RELATIVE_FANO_PROFILES.md) calcola il vettore ((n_0,n_2,n_4,n_6)) per ciascuno dei 4095 twist. Risultano 142 profili distinti; ogni profilo soddisfa (n_0+n_2+n_4+n_6=585) e (2n_2+4n_4+6n_6=2016). Questo raffina l'istogramma aggregato 06K, ma non costituisce una classificazione completa delle orbite.
