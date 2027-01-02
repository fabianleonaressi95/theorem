# GEOM-NARESSI-02C — Tangenti, esagono circoscritto e certificato di Brianchon

## 1. Conica e tangenti

Lavoriamo sulla conica non singolare
\[
\mathcal C: Q(X,Y,Z)=XZ-Y^2=0
\]
su un campo commutativo di caratteristica diversa da 2. La parametrizzazione completa è
\[
A([s:t])=[s^2:st:t^2].
\]
Il gradiente di Q in A([s:t]) è
\[
\nabla Q(A([s:t]))=(t^2,-2st,s^2),
\]
perciò la tangente è
\[
\boxed{\tau_{[s:t]}:t^2X-2stY+s^2Z=0.}
\]
Nella carta s=1, con parametro x=t/s:
\[
A(x)=[1:x:x^2],\qquad \tau_x:x^2X-2xY+Z=0.
\]
La formula omogenea include il parametro infinito [0:1], la cui tangente è X=0. Lo script di audit verifica inoltre esplicitamente il caso di bordo in cui il primo parametro è [0:1] e gli altri cinque sono generici e finiti, controllando con identità polinomiali esatte la proporzionalità polare e la concorrenza.

## 2. Vertici consecutivi dell'esagono circoscritto

Siano sei parametri distinti [s_i:t_i] sulla retta proiettiva. Poniamo
\[
\ell_i=\tau_{[s_i:t_i]},\qquad
V_i=\ell_i\cap\ell_{i+1},\quad i\pmod 6.
\]
Il prodotto vettoriale dei coefficienti delle due tangenti dà
\[
\boxed{
V_i=[2s_is_{i+1}:s_it_{i+1}+t_is_{i+1}:2t_it_{i+1}].
}
\]
Il fattore comune non nullo s_i t_{i+1}-t_i s_{i+1} è stato eliminato. È non nullo perché i parametri consecutivi sono distinti.

Nella carta finita:
\[
\boxed{V_i=[2:t_i+t_{i+1}:2t_it_{i+1}].}
\]
Questi sono i vertici dell'esagono circoscritto alle sei tangenti della stessa conica.

## 3. Le diagonali principali

Le tre diagonali principali sono
\[
d_1=V_1V_4,\qquad d_2=V_2V_5,\qquad d_3=V_3V_6.
\]
Per due punti omogenei U,V, la retta UV è rappresentata dal prodotto vettoriale U×V. Quindi:
\[
\begin{aligned}
d_1&=V(t_1,t_2)\times V(t_4,t_5),\\
d_2&=V(t_2,t_3)\times V(t_5,t_6),\\
d_3&=V(t_3,t_4)\times V(t_6,t_1),
\end{aligned}
\]
dove V(a,b)=[2:a+b:2ab].

Il certificato simbolico allegato verifica
\[
\boxed{\det\begin{pmatrix}d_1^T\\d_2^T\\d_3^T\end{pmatrix}=0.}
\]
Pertanto le tre diagonali sono concorrenti.

## 4. Identificazione esatta con la dualità di Pascal

Sia
\[
M=\begin{pmatrix}0&0&1/2\\0&-1&0\\1/2&0&0\end{pmatrix}.
\]
Per un punto P, la sua polare ha coefficienti MP. Per il punto di Pascal
\[
P_1=L_{t_1t_2}\cap L_{t_4t_5}
\]
si ha
\[
M P_1\sim d_1,
\]
e analogamente MP_2\sim d_2, MP_3\sim d_3. Qui \sim significa proporzionalità non nulla di vettori omogenei.

Il certificato verifica queste tre proporzionalità direttamente, oltre al determinante delle diagonali. La concorrenza è dunque esattamente la duale della collinearità di Pascal, non una proprietà numerica osservata su un campione.

Se r è la retta di Pascal per P_1,P_2,P_3, il suo polo C=M^{-1}r è il punto di concorrenza delle tre diagonali principali. La definizione è indipendente dalla scelta del rappresentante omogeneo di r.

## 5. Parametro infinito

La costruzione è proiettiva e le formule omogenee precedenti includono [0:1]. Non è necessario trattare il punto all'infinito come un caso geometrico distinto. La condizione di caratteristica diversa da 2 resta necessaria per la polarità simmetrica non degenere adottata.

## 6. Configurazioni degeneri e limiti

Per sei parametri distinti:
- le sei tangenti sono distinte;
- ogni coppia consecutiva definisce un vertice V_i;
- nessuna terna di tangenti distinte alla conica è concorrente, perché una retta duale non degenere non può contenere tre punti distinti della conica duale;
- le diagonali principali sono quindi rette ben definite.

Se alcuni parametri coincidono, due tangenti possono coincidere e un vertice consecutivo non è più definito come intersezione di due rette distinte. Tali casi richiedono una definizione di limite o una configurazione con tangenti multiple; non sono inclusi nel certificato ordinario.

## 7. Stato epistemico

- **PROVED:** formula omogenea della tangente e dei vertici consecutivi.
- **EXACT_CERTIFICATE:** proporzionalità tra le diagonali principali e le polari dei punti di Pascal.
- **EXACT_CERTIFICATE:** determinante delle tre rette diagonali identicamente nullo.
- **PROVED:** Brianchon per esagono circoscritto non degenere, come duale di Pascal.
- **OPEN:** costruzione sintetica da soli assiomi di Hilbert; caratteristica 2; configurazioni con parametri coincidenti; raccordo alla Vesica trifase sferica.

## Riproduzione

Eseguire:
\`python scripts/audit_naressi_02c_brianchon.py\`

Dipendenza: SymPy. Lo script usa aritmetica simbolica esatta e non floating point.
