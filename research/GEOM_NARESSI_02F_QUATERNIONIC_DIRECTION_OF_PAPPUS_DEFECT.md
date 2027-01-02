# GEOM-NARESSI-02F — Direzione quaternionica del difetto di Pappo

## 1. Obiettivo e distinzione epistemica

Il residuo coordinato di Pappo
\[
\Delta_P(a,b)=ab-ba
\]
ha già una nullità geometricamente significativa: il suo annullarsi equivale
all'incidenza richiesta. Il suo valore, invece, non è uno scalare proiettivo
assoluto.

In questo dossier si studia il caso \(K=\mathbb H\). Qui il commutatore
è un quaternione puramente immaginario e quindi, una volta fissata
l'algebra quaternionica, può essere interpretato come un vettore orientato
in uno spazio euclideo tridimensionale.

Il risultato è **intrinseco rispetto alle automorfie interne dell'algebra
quaternionica**, ma non è ancora dimostrato invariante rispetto a tutti i
cambiamenti proiettivi della configurazione di Pappo. Non va quindi chiamato
un invariante proiettivo assoluto.

## 2. Decomposizione scalare-vettoriale

Scriviamo
\[
a=a_0+u,\qquad b=b_0+v,
\]
con \(a_0,b_0\in\mathbb R\) e \(u,v\in\operatorname{Im}\mathbb H\).

Per il prodotto quaternionico,
\[
uv=-u\cdot v+u\times v,
\]
dove il prodotto vettoriale è quello determinato dalla moltiplicazione
quaternionica e dall'orientazione convenzionale \((i,j,k)\).

I termini scalari commutano con tutti i quaternioni. Pertanto
\[
\begin{aligned}
[a,b]
&=ab-ba\\
&=uv-vu\\
&=2u\times v.
\end{aligned}
\]
In particolare,
\[
\boxed{\Delta_P(a,b)=2\,\operatorname{Im}(a)\times
\operatorname{Im}(b)\in\operatorname{Im}\mathbb H.}
\]

Questa identità prova che il difetto quaternionico è un vettore normale
al piano generato dalle parti immaginarie di \(a\) e \(b\).

## 3. Modulo e direzione

Dalla formula del prodotto vettoriale segue
\[
\|\Delta_P(a,b)\|
=2\|u\times v\|
=2\sqrt{\|u\|^2\|v\|^2-(u\cdot v)^2}.
\]

Quindi:
- \(\Delta_P=0\) se e solo se \(u,v\) sono linearmente dipendenti;
- se \(\Delta_P\ne0\), il suo verso orientato è determinato dall'ordine
  \((a,b)\);
- lo scambio \(a\leftrightarrow b\) inverte il verso:
  \(\Delta_P(b,a)=-\Delta_P(a,b)\);
- il modulo misura due volte l'area del parallelogramma generato da \(u,v\).

Il modulo non è un nuovo invariante proiettivo: dipende dalla normalizzazione
dei parametri \(a,b\). È un invariante metrico della coppia quaternionica
una volta fissata la norma standard di \(\mathbb H\).

## 4. Covarianza sotto automorfie interne

Ogni automorfismo reale dell'algebra \(\mathbb H\) è interno: per un
quaternione unitario \(q\), agisce come
\[
a\mapsto qaq^{-1},\qquad b\mapsto qbq^{-1}.
\]
Sulla parte immaginaria questa azione è una rotazione di \(SO(3)\).
Il commutatore si trasforma secondo
\[
\begin{aligned}
\Delta'_P
&=(qaq^{-1})(qbq^{-1})-(qbq^{-1})(qaq^{-1})\\
&=q(ab-ba)q^{-1}\\
&=q\Delta_Pq^{-1}.
\end{aligned}
\]

Dunque:
- la nullità è preservata;
- il modulo è preservato;
- la direzione è trasportata dalla rotazione corrispondente;
- l'orientazione del prodotto vettoriale è preservata perché
  l'azione è in \(SO(3)\), non in \(O(3)\) con determinante negativo.

**PROVED:** il difetto è un vettore quaternionico covariante sotto
\(\operatorname{Aut}(\mathbb H)\simeq SO(3)\).

## 5. Witness \(i,j\)

Per \(a=i\), \(b=j\):
\[
u=i,\qquad v=j,\qquad
\Delta_P(i,j)=2k.
\]
Il piano orientato generato da \(i,j\) ha normale positiva \(k\), secondo
l'orientazione quaternionica \(i\times j=k\).

Scambiando i due punti-parametro:
\[
\Delta_P(j,i)=-2k.
\]
Il difetto distingue quindi le due orientazioni dell'ordine dei parametri,
mentre la sua nullità non cambia.

Questo è un **EXACT_CERTIFICATE** del fatto che, nel witness quaternionico,
il difetto non è soltanto non nullo: porta una direzione orientata.

## 6. Anti-automorfismo quaternionico

La coniugazione \(q\mapsto\bar q\) inverte l'ordine dei prodotti:
\[
\overline{ab}=\bar b\,\bar a.
\]
Ne segue
\[
\overline{\Delta_P(a,b)}
=-\Delta_P(\bar a,\bar b).
\]
Per \(a=i,b=j\):
\[
\overline{2k}=-2k,\qquad
\Delta_P(-i,-j)=2k.
\]

La coniugazione quaternionica è una riflessione sulle parti immaginarie
(\(u\mapsto-u\)); non è un'automorfia interna. Perciò il comportamento
sotto coniugazione non va confuso con la covarianza rotazionale del §4.

## 7. Limite proiettivo: ciò che manca

La configurazione di Pappo è stata normalizzata per ottenere due parametri
\(a,b\). Una collineazione generale, seguita da una nuova normalizzazione
dei sei punti, può trasformare tali parametri con formule non lineari e
non commutative.

Non è stato dimostrato che
\[
[a',b']=q[a,b]q^{-1}
\]
per qualche \(q\), né che il modulo \(\|[a',b']\|\) resti invariato sotto
tutte le collineazioni ammissibili. La covarianza sotto automorfie interne
non basta a provarlo.

Per chiudere il problema occorre:
1. fissare un insieme di generatori del gruppo di permutazioni della
   configurazione di Pappo;
2. applicare ogni generatore ai sei punti etichettati;
3. ricostruire intersezioni e parametri nella convenzione destra;
4. rinormalizzare la configurazione;
5. calcolare la legge esatta di trasformazione del commutatore;
6. distinguere collineazioni, correlazioni e anti-automorfismi.

Fino a quel momento la direzione quaternionica è un oggetto geometrico
**relativo alla struttura quaternionica e alla normalizzazione**, non un
invariante proiettivo assoluto.

## 8. Stati epistemici

- **PROVED:** \([a,b]=2\,\operatorname{Im}(a)\times\operatorname{Im}(b)\).
- **PROVED:** formula esatta del modulo e criterio di annullamento.
- **PROVED:** covarianza sotto \(\operatorname{Aut}(\mathbb H)\simeq SO(3)\).
- **EXACT_CERTIFICATE:** \(a=i,b=j\Rightarrow\Delta_P=2k\).
- **PROVED:** scambio dei parametri inverte il vettore difetto.
- **OPEN:** legge sotto rinormalizzazione proiettiva generale della configurazione.
- **OPEN:** costruzione di un fibrato associato che incolli le direzioni locali.
- **OPEN:** interpretazione come asse orientato indipendente dal riferimento.

## Riferimenti interni

- GEOM-NARESSI-01G/01H, PR #2037: residuo coordinato di Pappo.
- GEOM-NARESSI-01L, PR #2038: witness quaternionico e quoziente centrale.
- GEOM-NARESSI-02B, PR #2041: covarianza del residuo e coordinate destre.
- GEOM-NARESSI-02E: ostruzione di Pappo alla conica quadratica standard.
