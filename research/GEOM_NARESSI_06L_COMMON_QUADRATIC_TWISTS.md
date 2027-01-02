# GEOM-NARESSI-06L — rango delle forme quadratiche QArena e radicale polare comune

## Oggetto

Per l'istanza QArena `b12-n70), siano (H_y\in GL(12,2)), (y\in GF(2^{12})^*\), le 4095 matrici rigenerate dalla specifica SplitMix64. Si considera la famiglia di forme quadratiche nella base polinomiale:
\[
q_y(v)=q_{\rm poly}(H_yv),\qquad
q_{\rm poly}(x)=\sum_{j=0}^{5}x_jx_{j+6}.
\]

Lo spazio delle forme quadratiche su (mathbb F_2^{12}) ha dimensione
\[
12+\binom{12}{2}=78.
\]

## Auditor esatto

Script: `scripts/audit_geom_naressi_06l_common_quadratic_twists.py`.

Per ogni (H_y), lo script calcola i 12 coefficienti diagonali e i 66 coefficienti misti di (q_y), impacchettandoli in un vettore binario di 78 bit. Rispetto a una forma di riferimento (q_0), calcola:
\[
D=\operatorname{span}_{\mathbb F_2}\{q_y+q_0:y\ne0\}.
\]
Inoltre, dalle parti miste ricava le matrici polari (B_y) e calcola
\[
W=\bigcap_y\ker(B_y+B_0).
\]

La dimensione (78-\dim D) è la dimensione dello spazio delle funzionali lineari sui coefficienti che restano costanti sulla famiglia affine. **Non** è la dimensione di uno spazio di forme quadratiche comuni. Una forma identica per tutti i twist esisterebbe soltanto se (D=0).

## Risultato

GitHub Actions run [#53203262664](https://github.com/fabianleonaressi95/theorem/actions/runs/53203262664) completato con `success`. Artefatto `geom-naressi-06kl-exact-results`, SHA-256:
`a9ba5ef1d592aa1b287ee9bf2ea90abfa5800e4f64130aa2736973c5fb759648`.

Risultati esatti:
- matrici rigenerate: **4095**;
- forme quadratiche distinte: **4095**;
- dimensione dello spazio dei coefficienti: **78**;
- (dim D=78): le differenze (q_y+q_0) generano l'intero spazio delle forme quadratiche;
- dimensione delle funzionali lineari costanti sulla famiglia: **0**;
- rango delle righe raccolte dalle differenze polari: **12**;
- dimensione del radicale polare comune (W): **0**.

## Interpretazione

1. **Nessuna forma quadratica comune identica:** i 4095 twist producono 4095 forme distinte; le differenze hanno rango massimo 78.
2. **Nessun vettore non nullo nel radicale polare comune:** non esiste (v\ne0) tale che ((B_y+B_0)(v,w)=0) per ogni (w) e per ogni twist (y).
3. La famiglia dei twist non conserva una direzione comune individuata da questo criterio lineare-polare.

Questi risultati non dicono che ogni singola forma (q_y) sia priva di simmetrie: ogni forma è trasportata da una matrice invertibile e conserva il tipo di Arf. Dicono che non c'è una forma quadratica identica o una direzione nel radicale comune delle differenze, per l'insieme completo dei twist rigenerati.

## Stato epistemico

- **EXACT_CERTIFICATE:** rango 78, 4095 forme distinte, radicale comune di dimensione zero.
- **PROVED:** il rango massimo esclude una forma quadratica identica comune.
- **PROVED:** il radicale comune nullo esclude un vettore comune non nullo per le differenze polari.
- **OPEN:** gruppo di simmetria comune dei 4095 twist; eventuali invarianti non lineari o strutture equivarianti; confronto isometrico con la forma annidata 06J; intertwiners con Majorana/Q6.

Questo audit non prova che ogni possibile struttura geometrica comune sia assente: esclude precisamente i due tipi di invariante lineare-quadratico testati qui.
