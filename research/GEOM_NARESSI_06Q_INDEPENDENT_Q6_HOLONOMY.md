# GEOM-NARESSI-06Q — connessione indipendente e olonomia del difetto Q6

## Obiettivo e separazione dei dati

Il gruppoide 06O usa le matrici QArena (H_y) e le frecce
\[
A_{z\leftarrow y}=H_z^{-1}H_y.
\]
Il prodotto lungo ogni ciclo chiuso telescopa all'identità. Non è una connessione con olonomia non banale.

Qui costruiamo invece una connessione discreta indipendente, definita sul complesso cubicale Q6 e non ricavata da alcuna matrice (H_y). Il dato è già presente nel certificato esatto Q6 di PR #2014:
`dossiers/Q6_Z2_DEFECT_TRANSPORT_EXACT_CERTIFICATE.md`.

## 1. Complesso e cochain

Sia (K) lo scheletro bidimensionale del cubo ([0,1]^6). Ha
[
|V|=64,quad |E|=192,quad |F_2|=240,
quad dim Z_1=192-64+1=129.
]

Orientiamo ogni spigolo dal vertice minore al maggiore. Definiamo una cochain
(ain C^1(K;mathbb F_2)) ponendo
[
a(e_*)=1,qquad a(e)=0quad(e
e e_*),
]
dove (e_*) è lo spigolo sull'asse 0 da (000000) a (100000).

La curvatura discreta è
[
f=delta ain C^2(K;mathbb F_2).
]
Esattamente cinque quadrati contengono (e_*), quindi
[
|operatorname{supp}f|=5.
]
Rimuoviamo questi cinque quadrati non piatti e conserviamo i restanti 235: (K_{m flat}).

## 2. Oloconomia e classe coomologica

La matrice dei bordi dei 240 quadrati ha rango 129 su (mathbb F_2). Quella dei 235 quadrati piatti ha rango 128. Pertanto
[
dim H_1(K_{m flat};mathbb F_2)=129-128=1.
]

Un generatore esplicito è il ciclo di sei spigoli
[
000000	o100000	o110000	o111000
	o011000	o001000	o000000.
]
Esso attraversa (e_*) una sola volta, dunque
[
langle a,Cangle=1,qquad
W(C)=(-1)^{\langle a,C\rangle}=-1.
]
Aggiungere il ciclo alla matrice dei bordi piatti porta il rango da 128 a 129: è quindi un certificato diretto che il ciclo non è un bordo in (K_{m flat}).

La connessione è piatta su ogni faccia conservata ma ha olonomia non banale sul generatore:
[
oxed{\operatorname{Hol}_a(C)=-1.}
]
La doppia copertura associata è connessa e ha 128 vertici.

## 3. Indipendenza dal gruppoide 06O

Questa connessione non usa (H_y), né (H_z^{-1}H_y), né i 142 profili 06N. È un dato geometrico distinto, costruito sul complesso Q6 con una regola di difetto esplicita.

Sul prodotto formale (K_{m flat}	imes Y), dove (Y) è il grafo degli indici QArena, possiamo tirare indietro (a) mediante la proiezione su (K_{m flat}): gli archi nella direzione (Y) hanno trasporto identità. Il ciclo (C) conserva olonomia (-1), mentre i cicli puramente (Y) hanno olonomia (+1). Questa estensione di prodotto è una connessione definita, ma non costituisce ancora un'intertwiner geometrico tra (Y) e Q6.

La distinzione è importante:
- il cociclo 06O è una cobordatura globale e ha olonomia banale;
- la cochain 06Q è non esatta sul complemento del difetto e ha olonomia (-1);
- non abbiamo ancora una mappa canonica che identifichi un ciclo QArena con (C).

## 4. Gauge e doppio rivestimento

Per una funzione (g:V(K)	omathbb F_2), il cambio di gauge è
[
amapsto a+delta g.
]
La curvatura sulle facce e l'olonomia su ogni ciclo chiuso restano invarianti.

La copertura associata ha vertici ((v,t)), (tinmathbb F_2), e ogni arco (e=(u,v)) collega
[
(u,t)longleftrightarrow(v,t+a(e)).
]
Poiché (W(C)=-1), la monodromia agisce transitivamente sulle due fibre: la copertura è connessa.

## 5. Collegamento Spin/Spin^c: risultato e limite

Il carattere (mathbb Z_2) del ciclo può essere rappresentato su una fibra complessa tramite la matrice scalare (-I). Nel dossier 06E esiste inoltre il candidato Spin^c
[
widehat R=[\gamma_3\gamma_4,i],qquad
widehat R^2=1,qquad
det_{Spin^c}(widehat R)=-1.
]
Questa coincidenza di caratteri è compatibile con il Wilson sign, ma non basta a identificare il trasporto: occorre ancora costruire una rappresentazione del gruppo fondamentale del complesso sul modulo Majorana e verificare un diagramma d'intertwining sul Q6 CSS.

In particolare non affermiamo che la connessione 06Q selezioni già il piano Majorana ((3,4)), né che il difetto sia canonico sotto il gruppo Fano. Lo spigolo scelto rompe la simmetria cubicale.

## 6. Registro epistemico

- **PROVED:** il cociclo piatto sul complemento definisce un carattere non banale di (H_1(K_{\rm flat};\mathbb F_2)).
- **EXACT_CERTIFICATE:** 64 vertici, 192 spigoli, 240 quadrati; cinque facce non piatte; rango 128; generatore a sei spigoli; Wilson (-1); gauge invariance; doppia copertura connessa.
- **CONDITIONAL:** il prodotto (K_{\rm flat}\times Y) porta la connessione tirata indietro e conserva la classe, ma non fornisce un accoppiamento non banale tra i due fattori.
- **OPEN:** scelta canonica/Fano-equivarante del difetto; mappa QArena–Q6; intertwiner con la fibra CSS rank-two; identificazione del lift Spin^c con il trasporto lungo (C).

## 7. Riproduzione

```bash
python scripts/audit_geom_naressi_06q_independent_q6_holonomy.py
```

Solo libreria standard Python; eliminazione esatta su (mathbb F_2). Nessuna dipendenza da dati o matrici QArena.
