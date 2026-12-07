# PSU–Anti-Twin: equazione esatta di frame dragging al primo ordine nel fondo Ellis–phantom

**Stato epistemico:** DERIVAZIONE ANALITICA NEL MODELLO ULTRASTATICO ELLIS–PHANTOM; SOLUZIONE GENERALE DEL SETTORE ASSIALE LINEARE. NON È ANCORA UNA SOLUZIONE ROTANTE COMPLETA AL SECONDO ORDINE.

## 1. Ansatz ADM

Si parte dal fondo

\[
ds_0^2=dt^2-dl^2-R(l)^2(d\theta^2+\sin^2\theta d\varphi^2),
\quad R^2=l^2+r_0^2.
\]

Al primo ordine si introduce lo shift assiale

\[
ds^2=dt^2-dl^2-R^2d\theta^2
-R^2\sin^2\theta(d\varphi-\varepsilon\omega(l)dt)^2.
\]

In forma ADM con firma \((+---)\),

\[
ds^2=N^2dt^2-h_{ij}(dx^i+\beta^i dt)(dx^j+\beta^jdt),
\]

si ha \(N=1\), \(h_{ij}=\operatorname{diag}(1,R^2,R^2\sin^2\theta)\) e \(\beta^\varphi=-\varepsilon\omega\).

## 2. Perché la sorgente di quantità di moto è nulla

Il campo fantasma del fondo è radiale: \(\phi=\phi_0(l)\). Il normale unitario alle ipersuperfici \(t=\mathrm{costante}\) è

\[
n=\partial_t+\varepsilon\omega\partial_\varphi+O(\varepsilon^2).
\]

Poiché \(\partial_t\phi_0=\partial_\varphi\phi_0=0\), vale \(n^\mu\partial_\mu\phi_0=0\). Anche la direzione assiale spaziale è ortogonale al gradiente radiale. Di conseguenza la densità di quantità di moto ADM assiale è

\[
j_\varphi=-T_{\mu\nu}n^\mu(e_\varphi)^\nu=0.
\]

Questo non contraddice il fatto che la componente covariante \(T_{t\varphi}\) sia non nulla: in presenza dello shift, \(T_{t\varphi}\) contiene anche il contributo cinematico proporzionale a \(\beta^\varphi T_{\varphi\varphi}\). La sorgente della *constraint* ADM è la proiezione \(j_\varphi\), non la componente coordinata isolata \(T_{t\varphi}\).

## 3. Constraint di quantità di moto

A primo ordine, la curvatura estrinseca ha come unica componente indipendente

\[
K_{l\varphi}=K_{\varphi l}
=-\frac{\varepsilon}{2}R^2\sin^2\theta\,\omega'(l),
\qquad K=0.
\]

La constraint assiale, con \(j_\varphi=0\), è

\[
D_jK^j{}_{\varphi}=0.
\]

Usando \(\sqrt{h}=R^2\sin\theta\) e \(K^l{}_{\varphi}=K_{l\varphi}\), si ottiene

\[
D_jK^j{}_{\varphi}
=-\frac{\varepsilon\sin^2\theta}{2R^2}
\frac{d}{dl}\left(R^4\omega'\right)=0.
\]

Pertanto

\[
\boxed{\frac{d}{dl}\left[(l^2+r_0^2)^2\omega'(l)\right]=0.}
\]

Questa è l'equazione lineare di frame dragging per il fondo ultrastatico Ellis–phantom e per il campo scalare radiale non perturbato. Non è un'equazione universale per qualunque sorgente PSU o per un lapse non costante.

## 4. Soluzione generale

Integrando:

\[
\omega'(l)=\frac{C}{(l^2+r_0^2)^2},
\]

\[
\boxed{
\omega(l)=\omega_0+C\left[
\frac{l}{2r_0^2(l^2+r_0^2)}
+\frac{1}{2r_0^3}\arctan\left(\frac l{r_0}\right)
\right].
}
\]

La soluzione è regolare alla gola. Scegliendo il riferimento angolare in modo che \(\omega(0)=0\), si ha \(\omega_0=0\) e la funzione è dispari:

\[
\omega(-l)=-\omega(l).
\]

Ai due infiniti:

\[
\omega(+\infty)=+\frac{C\pi}{4r_0^3},\qquad
\omega(-\infty)=-\frac{C\pi}{4r_0^3}.
\]

La differenza è

\[
\boxed{\Delta\omega_{\infty}
=\omega(+\infty)-\omega(-\infty)
=\frac{C\pi}{2r_0^3}.}
\]

Una costante additiva \(\omega_0\) cambia il riferimento rotante globale, ma non elimina questa differenza.

## 5. Conseguenza per PSU e Anti-Twin

Identificando i due lati con \(l=+x\) e \(l=-x\), \(x>0\), e mantenendo lo stesso orientamento globale di \(\varphi\), la soluzione dispari dà

\[
\omega_{\mathrm{AT}}(x)=+\Omega(x),\qquad
\omega_{\mathrm{PSU}}(x)=-\Omega(x),
\]

dove \(\Omega(x)=\omega(x)\) per \(x>0\). Quindi

\[
\boxed{\omega_c(x)=0,\qquad \omega_r(x)=\Omega(x).}
\]

Nel modello di prova, il settore assiale lineare ammette dunque una configurazione puramente relativa, regolare alla gola, con trascinamento opposto sui due lati.

**Condizione al contorno cruciale:** se si richiede che entrambi gli infiniti siano simultaneamente in sistemi non rotanti rispetto alla stessa coordinata angolare globale, allora \(\omega(+\infty)=\omega(-\infty)=0\), e la differenza impone \(C=0\). Una soluzione non banale richiede quindi di ammettere una rotazione relativa tra i due riferimenti asintotici, oppure di precisare una struttura di identificazione angolare più ricca. Questa è una previsione/condizione del modello, non un dettaglio di gauge da ignorare.

## 6. Limiti e prossimi passaggi

- **DERIVATO:** ODE assiale lineare, soluzione chiusa, regolarità alla gola e differenza angolare asintotica nel modello specificato.
- **CONDIZIONALE:** interpretazione di \(\Delta\omega_\infty\) come twist fisico PSU–Anti-Twin, subordinata alle condizioni di identificazione dei frame asintotici.
- **NON DIMOSTRATO:** backreaction di secondo ordine, deformazione quadrupolare, perturbazione \(\phi_2\), matching completo dei due fogli, proiezione Q6 e coefficiente \(\kappa_{49}\).

Il prossimo calcolo è l'equazione hamiltoniana/settore pari al secondo ordine, con sorgente costruita dalla soluzione \(\omega(l)\) appena ottenuta e dalla risposta \(\phi_2\). Solo dopo si applica la mappa geometrica Q6.
