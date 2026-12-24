# Davenport–Heilbronn di periodo 7: caratteri di Dirichlet e somma di Gauss

Data: 2026-12-07; exact cyclotomic addendum: 2026-12-22  
Stato: coefficienti e fase di Gauss verificati esattamente in Q(ζ₄₂) da uno script standard-library; il completamento analitico e la formalizzazione Lean restano distinti.

## 1. Risultato bibliografico decisivo

Balanzario e Sánchez-Ortiz, *Zeros of the Davenport–Heilbronn counterexample*, Mathematics of Computation 76 (2007), pp. 2045–2049, §4, individuano per periodo 7 la serie

```
f_3(s) = 1
       -(1+alpha)/2^s
       - alpha/3^s
       + alpha/4^s
       +(1+alpha)/5^s
       - 1/6^s
       + 0/7^s + ...
```

con coefficienti periodici modulo 7 e alpha = 0.80194... . Gli autori la classificano come l'unica serie di periodo 7 nella classe di soluzioni uniche delle equazioni funzionali di tipo zeta considerate nel loro teorema. La elencano fra le tre serie non-Euleriane della classificazione. Questo è un risultato pubblicato, non una congettura di questa nota.

Fonte primaria:
- E. P. Balanzario, J. Sánchez-Ortiz, *Zeros of the Davenport–Heilbronn counterexample*, Math. Comp. 76 (2007), 2045–2049, in particolare §4, formula (9): https://doi.org/10.1090/S0025-5718-07-01999-0
- Copia consultabile: https://www.researchgate.net/publication/220576363_Zeros_of_the_Davenport-Heilbronn_counterexample

## 2. Identificazione algebrica del parametro

Il valore numerico indicato dagli autori coincide con

[
alpha = rac{1}{2cos(2pi/7)}
       = 0.801937735804838ldots
]

e quindi soddisfa

[
alpha^3+2alpha^2-alpha-1=0.
]

La relazione segue ponendo x = 2 cos(2 pi/7), radice del polinomio ciclotomico reale
[
x^3+x^2-2x-1=0,
]
e sostituendo x = 1/alpha. La pubblicazione citata stampa il valore decimale di alpha; l'identificazione trigonometrica/algebrica qui riportata è la ricostruzione esatta che va verificata nel test e non va attribuita testualmente agli autori.

## 3. Caratteri di Dirichlet modulo 7

Il gruppo delle unità è ciclico:
[
(mathbb Z/7mathbb Z)^	imes cong C_6.
]
Prendiamo 3 come generatore:
[
3^0,3^1,ldots,3^5 pmod 7 = 1,3,2,6,4,5.
]
Sia (zeta_6=e^{2pi i/6}) e definiamo il carattere primitivo di ordine 6:
[
chi(3^m)=zeta_6^m,qquad chi(7n)=0.
]
È dispari perché (chi(-1)=chi(6)=zeta_6^3=-1). Il coniugato (archi) è anch'esso primitivo e dispari.

I coefficienti periodici di f_3 sui residui 1,...,6 sono
[
(a_1,ldots,a_6)=(1,-(1+alpha),-alpha,alpha,1+alpha,-1),
quad a_7=0.
]

La trasformata di Fourier sul gruppo ciclico C6 dà
[
a_r=sum_{j=0}^{5}c_jchi^j(r),qquad
c_j=rac16sum_{m=0}^{5}a_{3^m}zeta_6^{-jm}.
]
Sostituendo i sei coefficienti si ottiene:
[
c_0=c_2=c_3=c_4=0,
]
[
c_1=rac12+rac{isqrt3(2alpha+1)}6,
qquad
c_5=ar c_1.
]
Pertanto, per Re(s)>1,
[
oxed{
f_3(s)=rac{1+i t_7}{2}L(s,chi)
      +rac{1-i t_7}{2}L(s,archi)
}
]
dove
[
t_7=rac{sqrt3(2alpha+1)}3
   =1.50334820447011ldots.
]
Questa è precisamente la struttura di una combinazione Davenport–Heilbronn di una coppia di caratteri complessi coniugati: i coefficienti di Dirichlet sono reali e periodici, ma in generale non sono completamente moltiplicativi e la serie non possiede un prodotto di Eulero.

## 4. Somma di Gauss e sqrt(7)

La somma di Gauss del carattere scelto è
[
	au(chi)=sum_{r=1}^{6}chi(r)e^{2pi i r/7}.
]
Per un carattere primitivo modulo il primo 7, il teorema classico sulle somme di Gauss dà
[
|	au(chi)|=sqrt7.
]
Essendo (chi) dispari, il numero di radice nella normalizzazione standard è
[
arepsilon(chi)=rac{	au(chi)}{isqrt7},
qquad |arepsilon(chi)|=1.
]

Il calcolo numerico indipendente con la convenzione (chi(3)=e^{2pi i/6}) dà
[
	au(chi)simeq -2.440133358345537
                 +1.022618791871795,i,
]
[
arepsilon(chi)simeq
0.386513572759156+0.922283718859307,i.
]
Con i coefficienti appena ricavati:
[
rac{ar c_1}{c_1}simeq
-0.386513572759155-0.922283718859307,i
=-arepsilon(chi).
]
Il test automatico verifica questa relazione alla tolleranza numerica dichiarata. La sua forma esatta va intesa con le convenzioni di carattere e di completamento qui fissate; un cambio del generatore o della convenzione della somma di Gauss cambia le fasi in modo coerente.

Quindi il ponte aritmetico non è una coincidenza numerica isolata:
[
oxed{
	ext{modulo }7
longrightarrow C_6
longrightarrow (chi,archi)
longrightarrow 	au(chi), |	au|=sqrt7
longrightarrow 	ext{fase funzionale}
longrightarrow f_3(s).
}
]


### 4.1 Forma trigonometrica esplicita della somma di Gauss

Poiché \(\chi(-1)=-1\), accoppiamo i termini \(r\) e \(7-r\):
\[
\begin{aligned}
\tau(\chi)
&=\sum_{r=1}^{6}\chi(r)e^{2\pi ir/7}\\
&=2i\sum_{r=1}^{3}\chi(r)\sin(2\pi r/7).
\end{aligned}
\]
Con \(\chi(1)=1\), \(\chi(2)=e^{2\pi i/3}\), \(\chi(3)=e^{\pi i/3}\), segue l'identità esatta
\[
\boxed{
\tau(\chi)=
-\sqrt3\left(\sin\frac{\pi}{7}+\sin\frac{3\pi}{7}\right)
+i\left(
2\sin\frac{2\pi}{7}
+\sin\frac{\pi}{7}
-\sin\frac{3\pi}{7}
\right).
}
\]
Questa formula deriva direttamente dalla somma finita, senza approssimazioni. Con
\[
t_7=\frac{\sqrt3(2\alpha+1)}3,
\qquad
\alpha=\frac1{2\cos(2\pi/7)},
\]
la relazione di fase del paragrafo 4 è equivalente a
\[
\boxed{
\tau(\chi)=-i\sqrt7\frac{1-it_7}{1+it_7}.
}
\]
La seconda uguaglianza è ora verificata come identità esatta nel campo ciclotomico Q(ζ₄₂), non soltanto numericamente. Il polinomio minimo pertinente è
\[
(2\cos(2\pi/7))^3+(2\cos(2\pi/7))^2
-2(2\cos(2\pi/7))-1=0.
\]
La verifica esatta usa ζ₇=ζ₄₂⁶, ζ₆=ζ₄₂⁷ e la relazione Φ₄₂(X)=X¹²+X¹¹−X⁹−X⁸+X⁶−X⁴−X³+X+1. In questa rappresentazione si certificano sia la trasformata di Fourier dei sei coefficienti sia
\[
\tau(\chi)=-G(\chi_7)\frac{1-i t_7}{1+i t_7},
\qquad G(\chi_7)^2=-7,
\]
con \(i t_7=(\zeta_6-\zeta_6^{-1})(2\alpha+1)/3\). Il test riduce entrambi i membri alla stessa classe in \(\mathbb Q[X]/(\Phi_{42})\), usando coefficienti razionali esatti. Non è ancora una formalizzazione Lean né una derivazione indipendente della continuazione analitica.

## 5. Confronto con il caso classico modulo 5

Per q=5 si ha ((mathbb Z/5mathbb Z)^	imessimeq C_4), un carattere quartico dispari e il parametro classico
[
kappa_5=rac{sqrt{10-2sqrt5}-2}{sqrt5-1}.
]
Per q=7 il gruppo è C6 e la serie periodica f_3 usa il carattere primitivo di ordine 6 e il parametro
[
t_7=rac{sqrt3(2alpha+1)}3.
]
Non si deve identificare (t_7) con il parametro geometrico (kappa_7=0.6651818900ldots) registrato in una nota precedente: sono quantità diverse, definite da costruzioni diverse. Né (t_7) va confuso con (kappa_5).

La generalizzazione di tipo Davenport–Heilbronn da coppie di caratteri complessi coniugati primitivi è discussa anche da L. Ferry, D. Ghisa e F. A. Muscutar, *On Davenport and Heilbronn-Type of Functions* (2016), Theorem 2.1. La serie q=7 specifica è però documentata direttamente da Balanzario–Sánchez-Ortiz.

## 6. Cosa dice e cosa non dice Nardelli

Nel documento di Nardelli consultato, la formula Davenport–Heilbronn riportata è quella classica modulo 5, con il carattere (chi(2)=i), il parametro (kappa) e una serie di confronti numerici con potenze del rapporto aureo aventi esponenti con denominatore 7. La pagina non costruisce la serie (f_3) modulo 7 e non dimostra il collegamento fra il suo parametro e una somma di Gauss modulo 7.

Quindi:
- il ponte modulo 7–caratteri di Dirichlet–somma di Gauss è documentato indipendentemente da Balanzario–Sánchez-Ortiz e dalla teoria classica dei caratteri;
- i confronti di Nardelli con potenze auree e denominatore 7 sono un filone distinto, da citare come osservazioni numeriche degli autori;
- non attribuire a Nardelli la costruzione q=7 qui ricostruita.

Riferimento Nardelli consultato: https://emps.local.ex.ac.uk/people/staff/mrwatkin/zeta/nardelli2009b.pdf

## 7. Collegamento con Q6: tre occorrenze da non confondere

Nel modello Q6 già documentato:
[
64=1+7+7+49,qquad M_{49}=S	imes S,quad |S|=7.
]
La norma del vettore uniforme su sette stati è (sqrt7). Ora abbiamo due ulteriori fatti aritmetici:
1. il modulo primo 7 ha gruppo delle unità C6 e caratteri primitivi complessi coniugati;
2. la somma di Gauss di ciascun carattere primitivo ha modulo (sqrt7).

La coincidenza dello stesso fattore (sqrt7) in:
- normalizzazione euclidea del blocco a sette stati;
- norma della somma di Gauss modulo 7;
è esatta, ma non dimostra da sola un'identificazione fra i due spazi. La connessione Q6 deve essere costruita tramite una mappa esplicita tra il blocco di sette stati e il gruppo ciclico C6 (per esempio mediante una scelta di base e un'azione), poi verificando compatibilità di operatori e forme quadratiche. Non identificare automaticamente i sette stati con i sei elementi del gruppo delle unità.

## 8. Stato epistemico e verifiche successive

**Documentato in letteratura:** esistenza e forma della serie periodica q=7 f_3; proprietà di equazione funzionale nella classificazione citata; assenza di prodotto di Eulero.

**Derivato qui:** identificazione di alpha con (1/(2cos(2pi/7))); espansione di f_3 come combinazione dei due L-caratteri primitivi di ordine 6; formula di (t_7); relazione numerica fra il rapporto dei coefficienti e il numero di radice.

**Verificato esattamente dallo script associato:** polinomio di α, supporto Fourier soltanto sui due caratteri coniugati, coefficienti \((1\pm it_7)/2\), quadrato della somma di Gauss quadratica \(-7\), e identità esatta della fase per \(\tau(\chi)\) nel campo \(\mathbb Q(\zeta_{42})\).

**Ancora da formalizzare/derivare:** completamento gamma con tutte le convenzioni; ricostruzione autonoma dell'equazione funzionale completa a partire dalle L-serie e dai fattori gamma; formalizzazione Lean delle identità algebriche.

**Aperto:** mappa strutturale Q6 (M_{49}) ↔ dati ciclotomici modulo 7 e compatibilità con gli operatori Hodge/Kirchhoff. Nessuna interpretazione fisica è promossa a teorema in questa nota.


## 9. Certificato ciclotomico esatto (2026-12-22)

Lo script `scripts/audits/t301_mod7_gauss_phase_exact.py` ricostruisce il campo
\[
\mathbb Q(\zeta_{42})=\mathbb Q(\zeta_7,\zeta_6)
=\mathbb Q[X]/(\Phi_{42}(X))
\]
con aritmetica esatta su coefficienti razionali. Pone \(\zeta_7=X^6\),
\(\zeta_6=X^7\), riduce ogni prodotto modulo \(\Phi_{42}\), e usa
eliminazione gaussiana razionale per gli inversi.

Il test certifica esattamente:
1. \(\alpha^3+2\alpha^2-\alpha-1=0\);
2. la trasformata di Fourier su \(C_6\), con \(c_0=c_2=c_3=c_4=0\) e
   \(c_1=(1+it_7)/2,\ c_5=(1-it_7)/2\);
3. \(G(\chi_7)^2=-7\);
4. \(\tau(\chi)=-G(\chi_7)(1-it_7)/(1+it_7)\).

Tutti i confronti sono uguaglianze di vettori razionali di lunghezza 12:
non vengono usati float, tolleranze o librerie esterne. Esecuzione locale:
`python scripts/audits/t301_mod7_gauss_phase_exact.py`.

**Stato aggiornato:** la relazione di fase è EXACT_CERTIFICATE. La relazione con la serie
\(f_3\) è quindi esplicitata al livello finito dei caratteri e delle somme di Gauss.
Il completamento analitico e la mappa verso Q6 restano problemi separati.
