# GEOM-NARESSI-06M — intersezione fra normalizzatore di Singer e gruppo ortogonale QArena

## Domanda

La spread Fano Desarguesiana di (PG(11,2)) proviene dall'identificazione di (V=GF(2^{12})) come spazio vettoriale di dimensione 4 su (GF(8)). Il suo stabilizzatore completo è (Gamma L(4,8)).

La forma QArena nella base polinomiale è
\[
q_{\rm poly}(x)=\sum_{j=0}^{5}x_jx_{j+6}.
\]

Si cerca un gruppo di trasformazioni che preservi sia la spread sia (q_{\rm poly}).

## Sottogruppo esaminato

Il normalizzatore del gruppo di Singer è
\[
N=\Gamma L(1,2^{12})
=GF(2^{12})^*\rtimes Gal(GF(2^{12})/GF(2)),
\]
di ordine
\[
|N|=4095\cdot12=49,140.
\]

Gli elementi sono le mappe
\[
T_{c,k}(x)=c\,x^{2^k},
\qquad c\in GF(2^{12})^*,\quad 0\le k<12.
\]

Ogni (T_{c,k}) preserva la spread: la moltiplicazione per (c) permuta le rette (GF(8))-lineari e Frobenius preserva il sottocampo (GF(8)).

## Test esatto

Script: `scripts/audit_geom_naressi_06m_spread_orthogonal_intersection.py`.

Per ogni trasformazione si costruisce la matrice binaria sulle 12 coordinate polinomiali e si calcolano i 78 coefficienti della forma composta (q_{\rm poly}\circ T_{c,k}). Il test confronta tutti i coefficienti con quelli di (q_{\rm poly}), senza campionamento di vettori.

Workflow [#53204447155](https://github.com/fabianleonaressi95/theorem/actions/runs/53204447155) completato con `success`; artefatto `geom-naressi-06klm-exact-results`, SHA-256:
`0e9a3f6a707cbf00b50189a50159787d0cecf8475cf984d3694137e8c873e1a9`.

Risultato:
- trasformazioni testate: **49,140**;
- trasformazioni che preservano esattamente (q_{\rm poly}): **1**;
- unica trasformazione: (c=1, k=0), cioè l'identità.

Quindi:
\[
\boxed{N\cap O(q_{\rm poly})=\{I\}.}
\]

## Interpretazione corretta

**EXACT_CERTIFICATE:** non esiste alcuna simmetria non banale della forma QArena dentro il normalizzatore del Singer, pur essendo ogni elemento di quel normalizzatore una simmetria della spread Fano.

Questo è un risultato forte ma circoscritto. Non calcola l'intersezione completa
\[
\Gamma L(4,8)\cap O(q_{\rm poly}),
\]
perché (Gamma L(1,4096)) è soltanto un sottogruppo di (Gamma L(4,8)). Non dimostra quindi che l'intero stabilizzatore comune sia banale.

## Conseguenza per il ponte Fano–Q6–Majorana

La scelta di un unico ciclo di Singer come simmetria simultanea è incompatibile con la forma QArena: il suo normalizzatore non fornisce alcuna simmetria non identica della forma.

Il ponte corretto deve quindi essere formulato in termini di **trasporto equivarante della coppia** (forma, spread), o cercare un sottogruppo diverso dal normalizzatore di Singer. Non basta identificare i 4095 punti del campo con un'orbita di Singer e poi trattare (q_{\rm poly}) come invariante.

## Stato epistemico

- **PROVED:** ogni (T_{c,k}) preserva la spread Fano.
- **EXACT_CERTIFICATE:** l'unica (T_{c,k}) che preserva (q_{\rm poly}) è l'identità.
- **OPEN:** intersezione completa (Gamma L(4,8)\cap O(q_{\rm poly})); sottogruppi non-Singer comuni; equivarianza della coppia trasportata; intertwiners con il codice CSS Q6 e con Majorana.
