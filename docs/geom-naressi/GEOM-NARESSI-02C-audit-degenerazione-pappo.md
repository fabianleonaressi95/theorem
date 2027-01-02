# GEOM-NARESSI-02C — Audit di degenerazione della configurazione detta di Pappo

## Esito principale

La configurazione coordinata usata in GEOM-NARESSI-01G/01H e ripresa in 02B **non è una configurazione classica di Pappo con sei punti distinti su due rette distinte**. Le due terne iniziali condividono il punto \(B_3\), che è precisamente l'intersezione delle due rette portanti.

Il calcolo del residuo \(ab-ba\) resta algebricamente corretto per la costruzione d'incidenza scritta. Va però riclassificato: è il residuo dell'ultima incidenza di una costruzione degenere a cinque punti, non un certificato autonomo del teorema di Pappo né un controesempio alla proprietà pappiana di un piano su un corpo con divisione.

## 1. La configurazione usata

I punti iniziali sono
\[
A_1=(1,0,0),\quad A_2=(0,1,0),\quad A_3=(0,0,1),\quad
B_3=(1,1,1),
\]
\[
C_2=(a,1,1),\qquad C_1=(1,b,1).
\]

Le due rette portanti dichiarate sono
\[
L=A_1B_3,\qquad M=A_2B_3.
\]
Le terne dichiarate sono
\[
(A_1,B_3,C_2)\subset L,\qquad
(A_2,B_3,C_1)\subset M.
\]

Per definizione \(B_3\in L\cap M\). Poiché \(L\ne M\), la loro intersezione è proprio \(B_3\). Dunque le due terne non sono disgiunte: il loro insieme complessivo contiene al massimo cinque punti distinti.

Con \(a\ne1\) e \(b\ne1\), \(C_2\ne B_3\) e \(C_1\ne B_3\); in condizioni non degeneri si hanno esattamente i cinque punti distinti \(A_1,A_2,B_3,C_1,C_2\), non sei. Inoltre, se \(a=0\), il punto \(B_2=(a,ba,1)\) coincide con \(A_3\); se \(b=0\), \(B_1=(ab,b,1)\) coincide con \(A_3\). Quindi, per evitare anche queste ulteriori coincidenze interne, la carta richiede almeno \(a,b\notin\{0,1\}\). Tali esclusioni non eliminano però il punto condiviso \(B_3\), che è la degenerazione strutturale decisiva.

## 2. Cosa resta esatto

Le identità di incidenza intermedie restano valide nella convenzione di coordinate destra/sinistra già fissata. In particolare, la costruzione definisce
\[
B_1=(ab,b,1),\quad B_2=(a,ba,1),\quad C_3=(ab,ba,1),
\]
e la valutazione sulla retta \(A_3B_3\), di equazione \(x-y=0\), è
\[
\Delta_{\mathrm{deg}}(a,b)=ab-ba.
\]

Per \(a=i,b=j\) nei quaternioni, \(\Delta_{\mathrm{deg}}=2k\ne0\). Questo resta un **EXACT_CERTIFICATE** del mancato annullamento di quella valutazione nella costruzione specifica.

Non è invece lecito concludere da questo solo calcolo che si sia verificato il difetto del teorema classico di Pappo: una delle ipotesi geometriche fondamentali della configurazione non è soddisfatta.

## 3. Teorema classico: cosa non è confutato

Il teorema strutturale resta:
\[
\text{un piano desarguesiano coordinatizzato su un corpo con divisione è pappiano}
\iff
\text{il corpo coordinatizzante è commutativo}.
\]

Il witness quaternionico è coerente con questo teorema generale, ma la configurazione condividente \(B_3\) non ne costituisce la dimostrazione. Per dimostrare la direzione “pappiano implica commutativo” tramite coordinate occorre una configurazione valida di Pappo, con due rette portanti distinte e due terne di punti distinti e disgiunti; occorre poi derivare il residuo mantenendo l'ordine dei fattori.

## 4. Correzione obbligatoria della nomenclatura epistemica

Per i dossier 01G/01H e 02B:

- **PROVED:** le identità d'incidenza elencate nella carta fissata e la formula della valutazione finale \(ab-ba\).
- **EXACT_CERTIFICATE:** la specializzazione quaternionica \(2k\ne0\) per quella costruzione.
- **NOT ESTABLISHED BY THIS CONFIGURATION:** che tale residuo sia il difetto di una configurazione classica di Pappo a sei punti.
- **OPEN:** una derivazione non commutativa corretta per una configurazione classica non degenere di Pappo.
- **CLASSICAL THEOREM (independent):** l'equivalenza pappianità/commutatività per piani desarguesiani coordinatizzati su corpi con divisione.

## 5. Requisiti della ricostruzione valida

La nuova derivazione deve dichiarare esplicitamente:
1. due rette portanti distinte \(L\ne M\);
2. tre punti distinti su \(L\) e tre punti distinti su \(M\);
3. disgiunzione delle due terne, quindi nessuno dei sei punti coincidente con \(L\cap M\);
4. non degenerazione di tutte le rette e intersezioni costruite;
5. coordinate omogenee destre e righe di retta sinistre, con ordine dei prodotti esplicito;
6. verifica simbolica di ogni incidenza intermedia e del residuo conclusivo;
7. witness quaternionico solo dopo aver verificato tutte le ipotesi geometriche.

Non si deve “riparare” la configurazione cambiando silenziosamente le etichette: va costruita e auditata una nuova configurazione da zero.

## 6. Relazione con GEOM-NARESSI-39

Il commutatore \(ab-ba\) è un dato algebrico anti-simmetrico nello scambio dei due parametri. Questo non fornisce automaticamente un vettore nel settore standard \(W_{\mathrm{std}}\) delle tre direzioni B di Q6. Sono oggetti con spazi d'azione differenti.

Quindi il difetto coordinato di questa costruzione non risolve il no-go \(S_3^B\) di GEOM-NARESSI-39. Un ponte richiede una mappa equivarante definita da una configurazione non degenere e da dati geometrici aggiuntivi, non una semplice identificazione del commutatore con un asse.

## 7. Stato

- **PROVED:** degenerazione della configurazione per il punto condiviso \(B_3\).
- **PROVED:** il residuo \(ab-ba\) è la valutazione finale della costruzione scritta.
- **EXACT_CERTIFICATE:** \(a=i,b=j\Rightarrow2k\ne0\).
- **OPEN:** ricostruzione e certificazione di Pappo con sei punti distinti.
