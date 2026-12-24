# VPF/H8: criterio esatto per autovettori a supporto tre

**Obiettivo.** Estendere il test dei 35 indicatori uniformi al problema generale dei vettori con supporto esattamente tre e coefficienti non uniformi.

**Stato:** criterio algebrico derivato; script scritto con aritmetica razionale esatta; esecuzione e risultati numerici non ancora verificati.

## 1. Modello

Si usa la riduzione sulle funzioni costanti sulle otto fibre:
\[
H_8=2\lambda L_{Q_3}+8\mu\widehat{MM^T}+8\nu\widehat{L_7},
\]
con etichetta 0 per la fibra nulla e 1,...,7 per i punti non nulli di Fano. Il cappello estende le matrici 7x7 con una riga e colonna nulle. Le righe di M sono punti e le colonne rette \(L_j=\{j,j+1,j+3\}\), indici modulo 7. \(L_7\) è il Laplaciano del ciclo \(C_7\). L'ordine delle coordinate del cubo \(Q_3\) è quello della base polinomiale \((1,\alpha,\alpha^2)\) di \(\mathbb F_8\), con \(\alpha^3+\alpha+1=0\).

Il test copre \(\lambda>0,\mu>0,\nu\geq0\), con pesi razionali scelti al momento dell'esecuzione.

## 2. Criterio necessario e sufficiente

Fissiamo \(T\subset\{1,\ldots,7\}\), \(|T|=3\). Riordinando le coordinate come \(T,T^c\), scriviamo
\[
H_8=\begin{pmatrix}H_T&H_{T,T^c}\\E_T&H_{T^c}\end{pmatrix},
\qquad E_T=H_8[T^c,T].
\]
Un vettore con supporto contenuto in T ha forma \(y=(z,0)\), con \(z\in\mathbb R^3\), e soddisfa
\[
E_Tz=0,\qquad(H_T-rI_3)z=0,\qquad z\ne0.
\]
Equivalentemente,
\[
\operatorname{rank}
\begin{pmatrix}
E_T\\H_T-rI_3
\end{pmatrix}<3.
\]
La matrice ha 8 righe e 3 colonne, con entrate polinomiali di grado al più uno in r. Il rango è minore di 3 se e solo se tutti i minori 3x3 si annullano.

Sia \(g_T(r)\) il massimo comune divisore monico di tutti questi minori in \(\mathbb Q[r]\). Allora:
- se \(g_T=1\), non esiste alcun autovettore con supporto contenuto in T;
- se \(\deg g_T>0\), esiste almeno un autovalore comune e quindi un autovettore non nullo supportato in T.

Tra i minori compare \(\det(H_T-rI_3)\). Essendo \(H_T\) reale simmetrica, tutte le sue radici sono reali. Una radice comune annulla tutti i minori, quindi la matrice impilata ha nucleo non nullo.

Per ottenere supporto **esattamente** T, e non un sottoinsieme proprio, occorre inoltre controllare che il nucleo contenga un vettore con tutte e tre le coordinate non nulle. Lo script attuale individua i supporti candidati, ma non esegue ancora quest'ultimo controllo: non è quindi una classificazione definitiva dei supporti esatti.

## 3. Script riproducibile

Il programma scripts/audits/vpf_h8_sparse_eigenvector_audit.py:
- costruisce \(H_8\) dalle definizioni di \(Q_3\), Fano e \(C_7\);
- usa Fraction e polinomi razionali, senza dipendenze esterne;
- visita tutte le 35 triple di coordinate non nulle;
- calcola il gcd di tutti i minori 3x3 della matrice impilata;
- stampa i supporti candidati e il polinomio comune degli autovalori.

Esempio d'uso:

    python3 scripts/audits/vpf_h8_sparse_eigenvector_audit.py --lambda 1 --mu 1 --nu 1

Ogni esecuzione tratta un punto razionale dello spazio dei parametri; non è una classificazione simbolica simultanea per tutti i pesi.

## 4. Relazione con il test degli indicatori

Il precedente audit degli indicatori uniformi studia soltanto \(z=(1,1,1)\). Il criterio presente non impone uguaglianza fra le tre coordinate. Il risultato precedente resta circoscritto: per \(\lambda>0\), nessuno dei 35 indicatori uniformi è autovettore. Non ne segue che nessun vettore non uniforme a supporto tre possa esserlo.

## 5. Limiti e prossimi controlli

1. Eseguire lo script con pesi razionali rappresentativi e conservare l'output esatto.
2. Per ogni supporto candidato, calcolare il nucleo sopra il campo algebrico definito da \(g_T\) e verificare se esiste un vettore con tre coordinate tutte non nulle.
3. Separare i casi in cui il nucleo produce supporto due o uno.
4. Estendere l'analisi ai 56 modi ortogonali al sottospazio delle funzioni costanti sulle fibre.
5. Non confondere la classificazione 8-dimensionale con lo spettro completo dell'operatore 64x64.

## 6. Stato epistemico

| Affermazione | Stato |
|---|---|
| Equivalenza autovettore/supporto e rango impilato | PROVED |
| Criterio gcd dei minori per esistenza di un autovettore con supporto contenuto in T | PROVED |
| Costruzione del codice razionale | IMPLEMENTED, NOT RUN |
| Classificazione dei 35 supporti per pesi specifici | OPEN |
| Controllo delle tre coordinate non nulle | OPEN |
| Classificazione simultanea per tutti i pesi | OPEN |
| Modi complementari e spettro 64x64 | OPEN |
