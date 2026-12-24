# H8: criterio esatto per supporto di cardinalità tre

**Scopo.** Raffinare il criterio della PR #1927: distinguere un autovettore con supporto contenuto in una terna (T) da un autovettore il cui supporto è esattamente (T), senza imporre coefficienti uguali.

**Stato:** criterio lineare-algebrico PROVED. Implementazione dell'isolamento delle radici e classificazione per pesi specifici OPEN. Nessun risultato numerico nuovo viene dichiarato.

## 1. Matrice del problema

Fissati pesi razionali (lambda>0,mu>0,
ugeq0), si costruisce la matrice simmetrica razionale (H_8). Per una terna (T={i_1,i_2,i_3}subset{1,ldots,7}), definiamo
[
A_T(r)=
egin{pmatrix}
H_8[T^c,T]\
H_8[T,T]-rI_3
end{pmatrix}inmathbb Q[r]^{8	imes3}.
]
Un autovettore (y) di (H_8), con autovalore (r), nullo fuori da (T), corrisponde esattamente a un vettore (z
e0) tale che
[
A_T(r)z=0.
]
Quindi esiste un autovettore non nullo con supporto **contenuto** in (T) se e solo se (operatorname{rank}A_T(r)<3) per qualche (rinmathbb R).

## 2. Criterio per supporto esattamente T

Il supporto è esattamente (T) se e solo se si può scegliere (zinker A_T(r)) con (z_1z_2z_3
e0).

Sia (q=operatorname{rank}A_T(r)), necessariamente (qin{0,1,2}). Per (j=1,2,3), sia (e_j) la j-esima riga della matrice identità e sia
[
A_{T,j}^{+}(r)=egin{pmatrix}A_T(r)\e_jend{pmatrix}.
]
Si ha
[
ker A_T(r)subseteq{z_j=0}
iff e_jinoperatorname{Row}(A_T(r))
iff operatorname{rank}A_{T,j}^{+}(r)=q.
]
Pertanto
[
oxed{quad
exists zinker A_T(r)	ext{ con }z_1z_2z_3
e0
iff
operatorname{rank}A_T(r)=q<3
	ext{ e }
operatorname{rank}A_{T,j}^{+}(r)=q+1
 orall j.
quad}
]
L'ultimo passaggio usa il fatto che, su (mathbb R), uno spazio vettoriale non può essere unione di un numero finito di sottospazi propri: se nessuna coordinata si annulla identicamente su (ker A_T(r)), esiste un vettore per cui tutte e tre le coordinate sono non nulle.

### Forma mediante minori

Per un dato (qin{0,1,2}), il rango richiesto equivale alle condizioni seguenti, tutte valutate nello stesso (r):

1. tutti i minori di ordine (q+1) di (A_T(r)) sono nulli;
2. almeno un minore di ordine (q) di (A_T(r)) è non nullo (per (q=0), il minore vuoto vale 1);
3. per ciascuna coordinata (j), almeno un minore di ordine (q+1) di (A_{T,j}^{+}(r)) è non nullo.

Queste condizioni sono necessarie e sufficienti. La condizione 3 è essenziale: il solo gcd dei minori 3x3 della matrice (A_T), come nel test di contenimento, non dimostra che il nucleo contenga un vettore con tutte le coordinate non nulle.

## 3. Riduzione a un problema algebrico finito

Tutti i minori sono polinomi in (r) a coefficienti razionali. Ogni candidato (r) è inoltre radice di
[
det(H_8[T,T]-rI_3),
]
che compare tra i minori 3x3 di (A_T(r)). Poiché (H_8[T,T]) è reale simmetrica, i candidati sono reali.

Per pesi razionali, una procedura esatta può quindi:

1. isolare le radici reali del polinomio caratteristico cubico;
2. valutare esattamente, in ciascun campo algebrico reale isolato, i ranghi di (A_T(r)) e delle tre matrici (A_{T,j}^{+}(r));
3. accettare (T) come supporto esatto se e solo se per almeno una radice i ranghi sono (q,q+1,q+1,q+1), con (q<3).

L'isolamento razionale delle radici (ad esempio con successioni di Sturm) evita confronti numerici approssimati in prossimità di determinanti nulli.

## 4. Rapporto con gli audit già presenti

- PR #1927: criterio tramite gcd dei minori 3x3; decide l'esistenza di autovettori con supporto **contenuto** in (T).
- Audit degli indicatori uniformi: riguarda soltanto (z=(1,1,1)), e non classifica i coefficienti non uniformi.
- Questo documento: fornisce il test matematico aggiuntivo necessario per passare dal supporto contenuto al supporto esattamente (T).

Non si deduce qui che esistano o non esistano supporti esatti di cardinalità tre per particolari pesi: manca ancora l'esecuzione di una procedura esatta su tutte le 35 terne.

## 5. Stato epistemico

| Affermazione | Stato |
|---|---|
| Equivalenza autovettore e nucleo di (A_T(r)) | PROVED |
| Criterio di rango per supporto esattamente (T) | PROVED |
| Equivalenza del criterio con condizioni sui minori | PROVED |
| Procedura di isolamento delle radici e valutazione dei ranghi | SPECIFIED, NOT IMPLEMENTED |
| Classificazione delle 35 terne per pesi specifici | OPEN |
| Classificazione simultanea per tutti i pesi | OPEN |
| Modi ortogonali alle funzioni costanti sulle fibre e spettro 64x64 | OPEN |
