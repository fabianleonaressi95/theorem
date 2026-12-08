# PSU–Anti-Twin: sorgente dinamica al secondo ordine e selezione Q6

**Stato epistemico:** DERIVAZIONE PERTURBATIVA GENERALE + PROBE ALGEBRICO; NON è una soluzione Einstein del modello PSU.

## 1. Obiettivo e convenzioni

Si considerano due fogli (s\in\{+1,-1\}), con coordinata radiale propria comune (l), gola a (l=0), e fondo statico

\[
ds_0^2=N(l)^2dt^2-dl^2-R_0(l)^2(d\theta^2+\sin^2\theta\,d\varphi^2),
\quad R_0(l)=\sqrt{l^2+r_0^2}.
\]

La perturbazione assialsimmetrica è organizzata come

\[
g^{(s)}_{t\varphi}=\varepsilon h^{(s)}_{t\varphi}+O(\varepsilon^3),
\qquad
h^{(s)}_{t\varphi}=R_0^2\sin^2\theta\,\omega_s(l,\theta),
\]

con deformazioni pari in \(\varepsilon\) al secondo ordine. L'orientamento di \(\varphi\) deve essere fissato globalmente sui due fogli prima di interpretare il segno di \(\omega_s\).

Definiamo

\[
\omega_\pm=\omega_c\pm\omega_r.
\]

## 2. Equazioni di Einstein ordinate per perturbazione

Per ciascun foglio si espande

\[
g_s=g_0+\varepsilon h_s^{(1)}+\varepsilon^2 h_s^{(2)}+O(\varepsilon^3),
\quad
T_s=T_0+\varepsilon T_s^{(1)}+\varepsilon^2T_s^{(2)}+O(\varepsilon^3).
\]

La parte lineare soddisfa

\[
\delta G_{\mu\nu}[h_s^{(1)}]
=8\pi G\,T_{s,\mu\nu}^{(1)}.
\]

In gauge fissata, il problema al secondo ordine è

\[
\boxed{
\delta G_{\mu\nu}[h_s^{(2)}]
=8\pi G\,T_{s,\mu\nu}^{(2)}
- G_{\mu\nu}^{(2)}[h_s^{(1)},h_s^{(1)}]
}
\]

dove \(G^{(2)}[h,h]\) denota il coefficiente quadratico dell'espansione del tensore di Einstein, non il tensore di Einstein valutato su una metrica autonoma. È utile raccogliere i termini noti in una sorgente efficace

\[
S_s^{(2)}:=8\pi G T_s^{(2)}-G^{(2)}[h_s^{(1)},h_s^{(1)}],
\qquad
\mathcal L_2 q_s=S_s^{(2)}.
\]

La conservazione \(\nabla^\mu T_{\mu\nu}=0\) e le identità di Bianchi impongono le condizioni di compatibilità della sorgente; non è lecito scegliere \(T^{(2)}\) indipendentemente da \(T^{(1)}\) e dal fondo.

## 3. Separazione comune/relativa della sorgente

Supponiamo che, dopo aver specificato il modello di materia e fissato il gauge, la parte quadratica della sorgente rotazionale sia rappresentabile da una forma bilineare simmetrica \(B\). Allora

\[
B(\omega_c+\omega_r,\omega_c+\omega_r)
=B(\omega_c,\omega_c)+2B(\omega_c,\omega_r)+B(\omega_r,\omega_r),
\]

\[
B(\omega_c-\omega_r,\omega_c-\omega_r)
=B(\omega_c,\omega_c)-2B(\omega_c,\omega_r)+B(\omega_r,\omega_r).
\]

Pertanto

\[
\boxed{S_c^{(2)}=B(\omega_c,\omega_c)+B(\omega_r,\omega_r)}
\]
\[
\boxed{S_r^{(2)}=2B(\omega_c,\omega_r).}
\]

Queste identità si applicano al settore bilineare gravitazionale e a ogni contributo di materia che abbia la stessa struttura bilineare. Se la materia contiene termini non quadratici, termini dispari, accoppiamenti diretti tra fogli o parametri diversi sui due fogli, tali contributi vanno aggiunti esplicitamente: la formula non li assorbe automaticamente.

Nel caso di rotazione puramente relativa,

\[
\omega_c=0,\quad\omega_+=\omega_r,\quad\omega_-=-\omega_r,
\]

segue

\[
S_c^{(2)}=B(\omega_r,\omega_r),\qquad S_r^{(2)}=0.
\]

Se inoltre il fondo, l'operatore \(\mathcal L_2\), le condizioni al contorno e la materia pari sono identici sui due fogli, la soluzione comune è ammessa e la soluzione relativa forzata è nulla, a meno di modi omogenei consentiti dalle condizioni al contorno. Non segue che la soluzione comune sia non nulla: può essere annullata da cancellazioni nella sorgente o dal nucleo/proiettore del problema.

## 4. Quadrupolo e condizioni alla gola

La componente angolare pari può essere espansa in armoniche assialsimmetriche:

\[
q_s(l,\theta)=q_{s,0}(l)+q_{s,2}(l)P_2(\cos\theta)+\cdots,
\quad P_2(z)=\tfrac12(3z^2-1).
\]

La componente \(q_{s,2}\) è determinata risolvendo l'equazione radiale ottenuta proiettando \(\mathcal L_2q_s=S_s^{(2)}\) sul settore \(\ell=2\). Non si assegna un valore a \(q_{s,2}(0)\) prima di specificare operatore, sorgente e condizioni al contorno.

Per una gola liscia e riflessa in coordinata propria comune, si possono imporre

\[
q_+(0)=q_-(0),\qquad
\partial_l q_+(0)=\partial_l q_-(0)=0
\]

per i campi pari sotto riflessione, insieme alla regolarità di lapse e metrica indotta. Queste condizioni non vanno confuse con un raccordo thin-shell: in quel caso si devono invece imporre le condizioni di Israel, con salto della curvatura estrinseca fissato dal tensore energia-impulso superficiale. La scelta tra gola liscia e shell è un input del modello, non una conseguenza dell'ansatz.

## 5. Proiezione Q6: criterio corretto per il settore 49

La decomposizione trigrammatica è

\[
\mathcal H_T=\mathcal H_0\oplus\mathcal H_7,
\qquad
\mathcal H_6=(1\otimes1)\oplus(7\otimes1)\oplus(1\otimes7)\oplus(7\otimes7).
\]

Con \(P_7=I_8-|0\rangle\langle0|\), il proiettore misto è \(P_{49}=P_7\otimes P_7\), di rango 49. Per un campo Q6 rappresentato come vettore nei 64 stati, il coefficiente misto è \(Q_{49}=P_{49}Q\). Per una matrice 8×8 con ordinamento T×T equivalente, è \(P_7 Q P_7\).

**Prerequisito non ancora soddisfatto:** la mappa geometrica tra i 64 stati esagrammatici T×T e i campi/armoniche sullo spazio continuo deve essere dichiarata e testata. Il cubical 2-skeleton a sei bit usato dagli operatori FEEC esistenti non è, da solo, una dimostrazione di tale identificazione geometrica.

Una volta definita la mappa \(\mathcal I\), la risposta mista va calcolata come

\[
Q_{49}^{c}=P_{49}\,\mathcal I(q_c),\qquad
\mathcal L_2q_c=S_c^{(2)}.
\]

La previsione falsificabile è

\[
P_{49}\,\mathcal I\!\left(\mathcal L_2^{-1}B(\omega_r,\omega_r)\right)\ne0.
\]

Se l'operatore ha un nucleo, \(\mathcal L_2^{-1}\) indica una soluzione scelta con gauge e condizioni al contorno fissati; occorre verificare le condizioni di Fredholm e l'unicità modulo modi omogenei.

Non si definisce ancora un numero fisico \(\kappa_{49}\). Esso potrà essere definito solo se, per una famiglia di profili e una normalizzazione specificata, la risposta proiettata è proporzionale a un funzionale quadratico della rotazione. In tal caso la proporzionalità deve essere verificata su profili indipendenti, non su un solo seed sintetico.

## 6. Piano di chiusura e criteri di falsificazione

1. Specificare il settore di materia/campo che sostiene il fondo wormhole e calcolare \(T^{(1)}\), \(T^{(2)}\).
2. Derivare \(\delta G[h^{(1)}]\) e \(G^{(2)}[h^{(1)},h^{(1)}]\) per la metrica scelta; fissare gauge e orientamento comune di \(\varphi\).
3. Risolvere il problema lineare rotazionale al primo ordine e il problema monopolo/quadrupolo al secondo ordine con condizioni regolari alla gola e all'infinito.
4. Definire e verificare la mappa \(\mathcal I:T\times T\to\) campi angolari/radiali; solo dopo calcolare le norme nei settori \(1,7_A,7_B,49\).
5. Verificare convergenza al raffinamento, indipendenza dal gauge e stabilità rispetto a profili rotazionali distinti.

Esiti:
- \(Q_{49}^{c}=0\): nessuna eccitazione mista per quella sorgente/mappa/condizione; non è prova universale di assenza.
- \(Q_{49}^{c}\ne0\): eccitazione mista numerica; per una conclusione fisica servono convergenza e soluzione delle equazioni.
- risposta che cambia sotto trasformazione di gauge: osservabile non ben definita o implementazione errata.
- mancata regolarità/raccordo: ansatz o sorgente non ammissibile nella classe di gola scelta.

## 7. Stato

- **DERIVATO:** identità di polarizzazione comune/relativa per ogni sorgente bilineare simmetrica.
- **CONDIZIONALE:** sorgente comune non nulla per \(\omega_c=0\), se \(B(\omega_r,\omega_r)\ne0\).
- **NON DIMOSTRATO:** soluzione Einstein PSU, materia sorgente, coefficiente \(\kappa_{49}\), mappa geometrica T×T, regolarità completa e matching della gola, limite continuo.
