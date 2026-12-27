# Dossier 24 — Deformazione polare Kaniadakis della coppia e stabilità del difetto

Dipendenze: Dossier 20 (difetto di composizione), Dossier 22 (funzione esponenziale Kaniadakis), Dossier 23 (deformazione polare rettangolare).
Script: scripts/audits/b7_kaniadakis_pair_deformation.py
Output: audits/B7_KANIADAKIS_PAIR_DEFORMATION.json

## 1. Problema

Siano $V_0,V_1,V_2$ spazi euclidei reali di dimensione finita e
\[
D_0:V_0\to V_1,\qquad D_1:V_1\to V_2.
\]
Il difetto di composizione è
\[
R=D_1D_0:V_0\to V_2.
\]
La questione è se la deformazione polare del Dossier 23, applicata separatamente a $D_0$ e $D_1$, possa modificare il rango o annullare un difetto non nullo.

## 2. Filtro spettrale

Per $\kappa_K\geq0$, $t>0$, poniamo
\[
g_{\kappa_K,t}(\lambda)=1-\exp_{\kappa_K}(-t\lambda),
\qquad
h_{\kappa_K,t}(\lambda)=
\begin{cases}
\sqrt{g_{\kappa_K,t}(\lambda)/\lambda},&\lambda>0,\\
\sqrt t,&\lambda=0.
\end{cases}
\]
Qui
\[
\exp_{\kappa}(x)=
\exp\!\left(\frac{\operatorname{arsinh}(\kappa x)}{\kappa}\right)
\]
per $\\kappa>0$, con limite $e^x$ per $\\kappa=0$. Per ogni $\\lambda>0$, (g_{\kappa_K,t}(\lambda)>0), quindi (h_{\kappa_K,t}(\lambda)>0). Il valore in zero è la continuazione continua.

Definiamo, mediante calcolo funzionale,
\[
T_i=h_{\kappa_K,t}(D_i^*D_i),\qquad
\widetilde D_i=D_iT_i
=U_i\,g_{\kappa_K,t}(D_i^*D_i)^{1/2},
\]
dove $D_i=U_i|D_i|$ è la decomposizione polare, con isometria parziale $U_i$.

Ogni $T_i$ è autoaggiunto definito positivo e invertibile. Inoltre
\[
\ker\widetilde D_i=\ker D_i,
\qquad
\operatorname{im}\widetilde D_i=\operatorname{im}D_i,
\qquad
\operatorname{rank}\widetilde D_i=\operatorname{rank}D_i.
\]

## 3. Teorema di stabilità esatta del difetto (PROVED)

Per ogni coppia (D_0,D_1), per ogni (kappa_K\geq0) e (t>0),
\[
\boxed{\operatorname{rank}(\widetilde D_1\widetilde D_0)
=\operatorname{rank}(D_1D_0).}
\]
In particolare:
\[
\widetilde D_1\widetilde D_0=0
\iff D_1D_0=0.
\]
La deformazione non può dunque creare né cancellare il difetto e ne conserva esattamente il rango.

### Dimostrazione

Poiché $T_0$ è invertibile,
\[
\operatorname{rank}(D_1T_1D_0T_0)
=\operatorname{rank}(D_1T_1D_0).
\]
Sia (K=\ker D_1=\ker(D_1^*D_1)) e sia (H=K^\perp). Il calcolo funzionale (T_1=h(D_1^*D_1)) lascia invariati $K$ e $H$, e la restrizione $T_{1,H}:H\to H$ è invertibile. Indicando con $P_H$ la proiezione ortogonale su $H$, si ha
\[
P_HT_1=T_{1,H}P_H.
\]
La restrizione (D_1|_H) è iniettiva e (D_1) si annulla su $K$. Pertanto, per $W=\operatorname{im}D_0$,
\[
\begin{aligned}
\operatorname{rank}(D_1T_1D_0)
&=\dim(P_HT_1W)\\
&=\dim(T_{1,H}P_HW)\\
&=\dim(P_HW)\\
&=\operatorname{rank}(D_1D_0).
\end{aligned}
\]
Questo prova l'identità. QED.

La dimostrazione non richiede che (D_1D_0=0), né che i singoli operatori siano iniettivi o suriettivi.

## 4. Che cosa è e non è invariante

| Quantità | Esito |
|---|---|
| Rango di ciascun $D_i$ | Invariato |
| Nucleo e immagine di ciascun $D_i$ | Invariati |
| Rango di (D_1D_0) | Invariato |
| Condizione (D_1D_0=0) | Invariata |
| Valori singolari di (D_1D_0) | Non necessariamente invariati |
| Torsione di Cartan | Non identificata con il difetto |

La deformazione non è in generale un semplice cambio di frame: i fattori $T_1$ agiscono nel fattore intermedio e possono modificare i valori singolari della composizione, pur conservandone il rango.

## 5. Controllo numerico elementare (NUMERIC)

Lo script considera due esempi bidimensionali con (kappa_K=0), (t=1):
1. (D_1=\operatorname{diag}(1,2)), (D_0=(1,1)^T): il difetto ha rango uno prima e dopo la deformazione, ma il suo valore singolare cambia.
2. (D_1=(1,0)), (D_0=(0,1)^T): la composizione è zero e resta zero dopo la deformazione.

Sono controlli riproducibili illustrativi; non sostituiscono la dimostrazione generale.

## 6. Conseguenze per BBGN e stato epistemico

- **PROVED:** il filtro polare Kaniadakis, applicato separatamente ai due operatori con lo stesso spazio intermedio, conserva esattamente il rango del difetto.
- **PROVED:** la condizione di complesso (D_1D_0=0) è preservata in entrambe le direzioni.
- **NUMERIC:** gli esempi finiti dello script illustrano la stabilità del rango e la possibile variazione dei valori singolari.
- **OPEN:** identificazione del difetto con una quantità di torsione; non segue dal teorema.
- **OPEN:** applicazione quantitativa ai dati completi della famiglia BBGN (D_0^{\alpha},D_1^{\alpha,\kappa}), che richiede le matrici e i relativi certificati di input.

La distinzione tra trasformazione polare e cambio di frame è essenziale. Il risultato è più forte del solo fatto che le mappe individuali conservino rango: dimostra che anche la composizione conserva il proprio rango, pur non essendo in generale la stessa matrice né avendo lo stesso spettro singolare.
