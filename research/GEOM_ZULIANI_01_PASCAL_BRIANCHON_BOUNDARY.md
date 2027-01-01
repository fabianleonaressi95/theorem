# GEOM-ZULIANI-01 — Deformazione della singolarità e bordo conico Pascal–Brianchon

**Stato:** nucleo simbolico esatto; equivarianza Fano/Singer e trasporto BBGN ancora aperti.  
**Etichette:** **PROVED** per le identità simboliche certificate dallo script; **OPEN** per i ponti verso Fano/Singer, BBGN e Q6.

## 1. Oggetto

Si considera la famiglia (denominata famiglia di Zuliani nella nomenclatura di progetto)
\[
F_{a,b}(x,y,z)=x^2+yz-ax-b.
\]
La fibra affine è \(S_{a,b}=\{F_{a,b}=0\}\subset\mathbb A^3\). La fibra centrale \(a=b=0\) è il cono quadrico con vertice nell'origine.

La formalizzazione registra esplicitamente la formula di lavoro recuperata nelle note di progetto; non sostituisce silenziosamente la famiglia con una variante.

## 2. Punto critico, Jacobiano e discriminante

\[
\nabla F_{a,b}=(2x-a,z,y),\qquad
\operatorname{Hess}_{x,y,z}(F)=
\begin{pmatrix}2&0&0\\0&0&1\\0&1&0\end{pmatrix},
\quad \det\operatorname{Hess}=-2.
\]
L'unico punto critico affine è
\[
p_{a,b}=(a/2,0,0).
\]
Il suo valore è
\[
F_{a,b}(p_{a,b})=-\frac{a^2+4b}{4}.
\]
Pertanto la fibra è singolare esattamente sul discriminante
\[
\boxed{\Delta(a,b)=a^2+4b=0.}
\]
Se \(\Delta\ne0\), non esistono punti singolari affini. Se \(\Delta=0\), il punto \(p_{a,b}\) appartiene alla fibra ed è il suo vertice singolare.

La traslazione \(x'=x-a/2\) dà
\[
F_{a,b}=x'^2+yz-\left(b+\frac{a^2}{4}\right).
\]
Quindi \(a\) è una direzione eliminabile per traslazione e il parametro essenziale è \(\mu=b+a^2/4\). Il discriminante è \(\mu=0\). La Hessiana non degenere certifica che la singolarità centrale è un nodo quadratico ordinario (tipo \(A_1\)).

## 3. Compattificazione proiettiva e conica fissa

L'omogeneizzazione in \(\mathbb P^3_{[X:Y:Z:W]}\) è
\[
\overline F_{a,b}=X^2+YZ-aXW-bW^2=0.
\]
La matrice simmetrica della forma quadratica ha determinante
\[
\det Q_{a,b}=\frac{a^2+4b}{16}.
\]
Di conseguenza la quadrica proiettiva è liscia esattamente fuori dal discriminante. Sul piano all'infinito \(W=0\), per ogni parametro,
\[
\boxed{\mathcal C_\infty:\ X^2+YZ=0\subset\mathbb P^2.}
\]
La conica è indipendente da \((a,b)\): la deformazione modifica la parte affine ma lascia fisso il bordo proiettivo.

Una parametrizzazione razionale densa è
\[
P(t)=[t:-t^2:1],\qquad X^2+YZ=0.
\]
Il punto mancante dalla carta è \(P(\infty)=[1:0:0]\).

## 4. Certificato di Pascal per sei parametri

Siano \(t_1,\ldots,t_6\) sei parametri simbolici e \(P_i=P(t_i)\). La corda \(P(s)P(t)\) ha coordinate di retta proporzionali a
\[
\ell(s,t)=(s+t,\ 1,\ -st).
\]
Per l'esagono ordinato \(P_1P_2P_3P_4P_5P_6\), i tre punti di Pascal sono
\[
A=\ell_{12}\cap\ell_{45},\quad
B=\ell_{23}\cap\ell_{56},\quad
C=\ell_{34}\cap\ell_{61}.
\]
Il certificato è l'identità polinomiale esatta
\[
\boxed{\det[A\ B\ C]\equiv0\quad\text{in }\mathbb Q[t_1,\ldots,t_6].}
\]
Lo script costruisce i prodotti vettoriali e verifica che il determinante si riduca esattamente a zero. Non usa campionamento numerico. L'identità vale anche come identità algebrica nelle configurazioni degeneri; l'interpretazione come esagono non degenere richiede parametri distinti e intersezioni ben definite.

Poiché \(\mathcal C_\infty\) non dipende da \((a,b)\), le stesse sei configurazioni e la stessa retta di Pascal sono conservate lungo tutta la deformazione, mantenendo la medesima identificazione del piano all'infinito.

## 5. Certificato duale di Brianchon

La tangente a \(\mathcal C_\infty\) nel punto \(P(t)\) è
\[
\tau(t)=(2t,\ 1,\ -t^2).
\]
Per sei tangenti \(\tau_i\), si considerano i vertici consecutivi \(V_{ij}=\tau_i\cap\tau_j\). Il teorema duale di Brianchon afferma la concorrenza dei tre connettori fra vertici opposti:
\[
V_{12}V_{45},\quad V_{23}V_{56},\quad V_{34}V_{61}.
\]
Lo script certifica l'identità esatta del determinante delle tre rette:
\[
\boxed{\det[d_1\ d_2\ d_3]\equiv0
\quad\text{in }\mathbb Q[t_1,\ldots,t_6].}
\]
Anche questo è un certificato simbolico, non un test su sei valori numerici.

## 6. Invarianza lungo la deformazione

Il contenuto dimostrato è la combinazione di tre fatti:
1. il discriminante descrive esattamente la persistenza della singolarità affine;
2. la compattificazione ha sempre la stessa conica all'infinito;
3. Pascal e Brianchon sono identità di incidenza costruite esclusivamente su quella conica e quindi non dipendono da \((a,b)\).

La conclusione corretta è: **la struttura proiettiva di bordo Pascal–Brianchon è costante lungo la famiglia**, mentre la geometria affine della superficie attraversa la fibra singolare.

## 7. Cosa non è ancora dimostrato

- **Fano/Singer equivarianza — OPEN.** Occorre costruire un'azione esplicita sul piano conico o sullo spazio dei parametri e verificare che preservi la conica e le configurazioni. Non basta la sola esistenza di \(\mathrm{GL}(3,2)\) sul piano di Fano.
- **Compatibilità BBGN — OPEN.** Occorre definire una mappa/intertwiner tra dati di bordo e fibre/torsione BBGN e verificare la covarianza rispetto ai trasporti certificati. La conservazione della conica non implica da sola la parallelità BBGN.
- **Collegamento Q6 — OPEN.** Non si identifica qui la conica con il piano Fano, né i sei parametri con sei Majorana o coordinate Q6. Serve una costruzione canonica e verificabile.
- **Famiglia geometrica più generale — OPEN.** Il certificato copre esattamente la famiglia quadratica del §1, non ogni possibile famiglia attribuita a Zuliani.

## 8. Riproducibilità

Installare SymPy e lanciare:
- python -m pip install sympy
- python scripts/audit_zuliani_pascal_brianchon.py

L'audit termina con status: PASS solo se tutte le identità simboliche e i controlli matriciali sono verificati.

## 9. Nota bibliografica e di provenienza

Il dossier non attribuisce a una fonte bibliografica esterna la formula della famiglia: documenta la formula di lavoro del progetto e ne certifica le conseguenze. Pascal e Brianchon sono usati nella loro forma classica, come teoremi duali di incidenza sulle coniche.
