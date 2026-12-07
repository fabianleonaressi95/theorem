# Ponte Q6–PSU–Vesica–Kristall: trasformazione centrale/relativa

Data: 2026-12-07  
Stato: audit algebrico esatto di identità; interpretazione fisica aperta.

## 1. Costruzione PSU da preservare

La costruzione PSU non è una generica superficie a clessidra. È composta da due settori di cono di Minkowski, PSU e Anti-Twin, collegati da un wormhole con gola in (l=0):
- (l<0): settore PSU;
- (l>0): settore Anti-Twin;
- (l=0): gola/transizione.

L'ansatz metrico è
[
g^pm=g^cpm g^r.
]
La conservazione proposta è (
abla_mu J^mu=0). L'orientazione dinamica PSU (	o) Anti-Twin non è dimostrata e resta aperta.

Il tripletto toroidale è
[
A_1=rac1r,qquad A_2=rac1{R+r},qquad
A_3=rac{R}{r(R+r)}.
]
Identità esatta:
[
A_1=A_2+A_3.
]
La condizione Vesica è (R<r), equivalente a (A_1/2<A_2<A_1). Per (R=r/2):
[
(A_1:A_2:A_3)=(3:2:1).
]
Per due settori (A^pm=A^cpm A^r), la legge è conservata se e solo se le componenti centrali e relative soddisfano separatamente (A_1^{c,r}=A_2^{c,r}+A_3^{c,r}).

## 2. Q6 come somma ortogonale di due trigrammi

Scriviamo (Q_6=T	imes T), con
[
a,bin{-1,+1}^3,qquad h=(a,b).
]
Allora (|a|^2=|b|^2=3) e (|h|^2=6). La decomposizione dei due fattori è ortogonale:
[
mathbb R^6=mathbb R^3_aoplusmathbb R^3_b.
]

La trasformazione centrale/relativa ortonormale è
[
c=rac{a+b}{sqrt2},qquad
r=rac{a-b}{sqrt2},
]
con inversa
[
a=rac{c+r}{sqrt2},qquad
b=rac{c-r}{sqrt2}.
]
È la trasformazione di Hadamard a blocchi. Verifica:
[
|c|^2+|r|^2
=|a|^2+|b|^2=6.
]
Il fattore (sqrt2) è quindi il fattore di normalizzazione necessario per passare dai due blocchi trigrammatici alle coordinate centrale/relativa senza cambiare la norma euclidea.

Attenzione: (c,r) sono coordinate di blocco del Q6, non sono già i campi metrici (g^c,g^r). L'identificazione richiede una mappa geometrica aggiuntiva.

## 3. Coerenza con l'ansatz PSU

La somma/differenza PSU è
[
A^pm=A^cpm A^r,qquad
A^c=rac{A^++A^-}{2},quad
A^r=rac{A^+-A^-}{2}.
]
Il fattore (1/2) nell'inversa è corretto per questa convenzione non normalizzata. Se si vuole una trasformazione ortonormale nello spazio prodotto, si usa invece
[
widehat A^pm=rac{A^cpm A^r}{sqrt2}.
]
Non bisogna confondere le due convenzioni.

La legge lineare (A_1=A_2+A_3) è preservata da somma e differenza: se vale per (A^c) e (A^r), allora vale per (A^+) e (A^-), e viceversa.

## 4. Dove entrano Vesica e Kristall

### Vesica

Per due cerchi congruenti di raggio (R_V) con centri separati da (R_V), la semialtezza della lente è (sqrt3 R_V/2). È un rapporto di sezione euclidea.

Nel tripletto PSU, la condizione (R<r) individua il regime Vesica. Nel caso classico (R/r=1/2), il tripletto è (3:2:1). Queste sono due caratterizzazioni geometriche distinte; non si assume che il parametro (R) della formula toroidale sia automaticamente il raggio dei cerchi della costruzione planare: la mappa tra i due parametri va definita.

### Kristall e rapporto argenteo

Il fattore diagonale ortogonale è (sqrt2). Il rapporto argenteo
[
delta_S=1+sqrt2
]
è la radice positiva di
[
x^2-2x-1=0,
]
e soddisfa (delta_S^2=2delta_S+1). Una matrice di ricorrenza è
[
M_S=egin{pmatrix}2&1\1&0end{pmatrix},
]
con autovalori (1pmsqrt2).

Il fatto che un trigramma abbia otto configurazioni non dimostra da solo una simmetria geometrica ottagonale. Per parlare di inflazione argentea nel Kristall/Q6 occorre specificare l'azione ciclica geometrica e verificarne l'invarianza.

## 5. Relazione con le due triplette Hodge–Whitney del PR #846

Il PR #846 riporta due blocchi spettrali tripli nel sottospazio di sei modi. Il piccolo accoppiamento numerico tra i blocchi è un dato del calcolo FEEC; non dimostra che essi siano i settori PSU centrale e relativo.

Il test da fare è costruire una mappa indipendente
[
mathcal T:mathbb R^3_coplusmathbb R^3_r
longrightarrow {	ext{campi geometrici PSU}}
]
e verificare:
1. compatibilità con la metrica e l'orientazione dei due coni;
2. comportamento alla gola (l=0);
3. conservazione della legge del tripletto;
4. equivarianza rispetto all'antipodalità Q6;
5. corrispondenza con i due autospazi FEEC senza adattare (mathcal T) a posteriori.

Per lo shear in (3+1), (dimoperatorname{Sym}^2_0(mathbb R^3)=5), mentre le due triplette hanno dimensione 6. Il sesto modo deve essere identificato come vincolo, gauge, variabile distinta (ad esempio un settore scalare/di gola) oppure la mappa non può essere iniettiva verso il solo shear.

## 6. Audit riproducibile

Lo script `scripts/audit_q6_psu_vesica_kristall.py` verifica:
- tutte le 64 configurazioni Q6 e l'invarianza della norma sotto la trasformazione centrale/relativa;
- la legge lineare PSU (A_1=A_2+A_3) sotto somma/differenza;
- il tripletto toroidale esatto nel caso classico (R/r=1/2);
- la ricorrenza argentea.

Questi test certificano le identità algebriche dichiarate, non l'identificazione con i modi Hodge–Whitney, né una soluzione delle equazioni di Einstein o una dinamica del wormhole.

## 7. Stato epistemico e prossimi gate

**Esatto:** decomposizione ortogonale (3+3) del Q6; trasformazione centrale/relativa con fattore (1/sqrt2); identità del tripletto PSU; conservazione della legge lineare sotto somma/differenza; relazione argentea.

**Numerico già riportato:** due triplette Hodge–Whitney del PR #846 e piccolo accoppiamento nel test pubblicato.

**Aperto:** identificazione dei sottospazi FEEC con i settori PSU; costruzione della mappa metrica (g^c,g^r); condizioni al throat; dinamica PSU/Anti-Twin; corrispondenza tra parametri della Vesica planare e (R,r) toroidali; ruolo geometrico effettivo del Kristall; risoluzione del difetto dimensionale (6	o5) per lo shear 3+1.

Conclusione: il ponte matematico non è la sola uguaglianza (sqrt6=sqrt2sqrt3). È la trasformazione ortogonale (T	imes T	o(c,r)), che fornisce la normalizzazione (sqrt2), da confrontare con la decomposizione centrale/relativa PSU e con il tripletto toroidale Vesica.
