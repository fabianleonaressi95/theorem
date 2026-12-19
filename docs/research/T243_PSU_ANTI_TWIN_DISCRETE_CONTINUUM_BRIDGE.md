# T243–PSU/Anti-Twin: ponte tra Hodge discreto e dinamica teleparallela

**Status complessivo: OPEN.** Questo documento unifica il percorso discreto e quello continuo, senza identificare connessioni diverse e senza inventare un'azione fisica PSU.

## 1. Catena unica

\[
\text{Hodge covariante }J(6,3)
\to \text{trasporto sulle fibre}
\to \text{connessione interna continua}
\to \text{tetrade PSU--Anti-Twin}
\to S_{\rm materia}
\to T_{\hat a\hat b}
\to \text{equazioni TEGR}
\to N(l)
\to \text{matching Frolov}.
\]

## 2. Dati discreti T243

Sul complesso \(J(6,3)\), con 20 vertici, 90 archi e 60 facce, le fibre di covarianza hanno rango 4. I trasporti sugli archi sono scambi di coordinate; le 60 olonomie di faccia sono riflessioni esatte con spettro \((1,1,1,-1)\).

\[
d_A^0:\mathbb Q^{80}\to\mathbb Q^{360},\qquad
d_A^1:\mathbb Q^{360}\to\mathbb Q^{240},
\]
\[
\Delta_{A,1}=d_A^0(d_A^0)^*+(d_A^1)^*d_A^1.
\]
Il termine di stella accoppia tutte le 720 coppie non ordinate di archi incidenti; il termine di faccia ha 180 coppie fuori diagonale.

Per un arco orientato \(u\to v\), basato in \(u\), la divergenza covariante sulle stelle è costruita localmente:
\[
(\operatorname{Div}_A x)_u\mathrel{+}=-x_{(u,v)},\qquad
(\operatorname{Div}_A x)_v\mathrel{+}=T_{uv}^{-1}x_{(u,v)}.
\]
L'audit aggiornato verifica \(\operatorname{Div}_A=(d_A^0)^*\) e
\(d_A^0\operatorname{Div}_A=d_A^0(d_A^0)^*\). Il residuo è il termine di curl sulle facce, con 180 blocchi fuori diagonale: non è un endomorfismo locale diagonale di sola curvatura. **T243 resta OPEN:** la divergenza completa è costruita, non la formula discreta di Weitzenböck.

## 3. Il ponte e la distinzione delle connessioni

Il coframe PSU \(T^2\) è
\[
e^a{}_\mu=\operatorname{diag}(N(l),1,H_1(l),H_2(l)),\qquad e=NH_1H_2,
\]
\[
ds^2=-N^2dt^2+dl^2+H_1^2dx^2+H_2^2dy^2.
\]
La connessione di Weitzenböck del tetrade è piatta, con torsione non nulla. La connessione interna discreta T243 ha invece olonomia di riflessione su ogni faccia:
\[
H_\tau^2=I,\qquad \det H_\tau=-1.
\]
Non si possono identificare direttamente i trasporti T243 con la connessione di spin teleparallela: su un loop contrattile la connessione teleparallela piatta ha olonomia identità, mentre qui l'olonomia è una riflessione.

Il ponte coerente è trattare T243 come connessione interna sul doppietto PSU/Anti-Twin, distinta dalla connessione di spin del tetrade. La materia si accoppia al tetrade tramite \(e,g^{\mu\nu}\) e alla connessione interna tramite \(D_\mu\). Un'eventuale identificazione/riduzione dei bundle richiede una mappa di fibre e compatibilità delle olonomie, ancora OPEN.

In un raffinamento, per mappe \(\Psi_v:U_v\to E_{x_v}\), andrebbe dimostrato
\[
\Psi_uP_{uv}\Psi_v^{-1}
=\mathcal P\exp\left(-\int_u^v\mathcal A\right)+O(h^2).
\]
È una condizione di convergenza, non un risultato acquisito.

## 4. Azione di prova, correnti e accoppiamento al tetrade

Non essendo ancora specificata l'azione fisica PSU, si introduce solo un proxy efficace condizionale con doppietto reale \(\Phi=(\phi_+,\phi_-)^T\), matrice cinetica \(K(\Phi)\), potenziale \(V(\Phi)\) e connessione interna \(\mathcal A_\mu\):
\[
S_m=-\int d^4x\,e\left[
\frac12K_{AB}g^{\mu\nu}D_\mu\Phi^AD_\nu\Phi^B+V(\Phi)
\right],\qquad D_\mu\Phi=\partial_\mu\Phi+\mathcal A_\mu\Phi.
\]
L'accoppiamento al tetrade avviene tramite \(e\) e
\(g^{\mu\nu}=\eta^{ab}e_a{}^\mu e_b{}^\nu\). \(\mathcal A_\mu\) è una connessione interna, non la connessione di spin di Weitzenböck.

Per lo scambio \(S(\phi_+,\phi_-)=(\phi_-,\phi_+)\), la simmetria richiede
\[
K(S\Phi)=SK(\Phi)S^T,\qquad V(S\Phi)=V(\Phi).
\]
Per il caso costante minimo:
\[
K=\begin{pmatrix}k_d&k_o\\k_o&k_d\end{pmatrix},\qquad
\operatorname{spec}K=\{k_d+k_o,k_d-k_o\}.
\]
Le correnti sono definite dalle variazioni:
\[
\tau_a{}^\mu=e^{-1}\frac{\delta S_m}{\delta e^a{}_\mu},\quad
j_I^\mu=e^{-1}\frac{\delta S_m}{\delta\mathcal A_\mu^I},\quad
\mathcal E_A=e^{-1}\frac{\delta S_m}{\delta\Phi^A}.
\]
Per un generatore interno \(T_I\), la corrente scalare è
\[
j_I^\mu=-K_{AB}D^\mu\Phi^A(T_I\Phi)^B,
\]
assorbendo il coupling in \(T_I\).

## 5. Stress tensor, anisotropy and NEC: no-go del proxy radiale

Per profili statici dipendenti solo da \(l\), in gauge \(\mathcal A_l=0\) e senza campo di forza interno, poniamo
\[
X=K_{AB}\phi'^A\phi'^B.
\]
La variazione rispetto al tetrade dà
\[
\rho=\frac12X+V,\qquad p_l=\frac12X-V,\qquad
p_x=p_y=-\frac12X-V.
\]
Quindi \(\rho+p_l=X\). Se \(K\) è positiva semidefinita, \(X\ge0\), mentre la geometria T2 richiede una contrazione nulla strettamente negativa.

Il no-go è più forte del solo segno NEC: il doppietto radiale dà sempre
\[
p_x-p_y=0
\]
anche se \(K\) è indefinita. La sorgente ultrastatica ricostruita dalla geometria richiede invece
\[
\kappa(p_x-p_y)=-\frac{Rr_0^2}{r^4(R+r)}<0\quad(R>0).
\]
Il doppietto radiale non può quindi riprodurre il tensore richiesto neppure accettando un ghost. Occorre un settore con stress toroidale anisotropo (per esempio un flusso vettoriale) oppure accoppiamenti non minimali, da derivare da un'azione completa.

Il ramo ultrastatico \(N=N_0\) ha già una sorgente efficace conservata esattamente:
\[
\begin{aligned}
\kappa\rho&=-r_0^2/r^4-1/[r(R+r)],\\
\kappa p_l&=l^2/[r^3(R+r)],\\
\kappa p_x&=r_0^2/[r^3(R+r)],\\
\kappa p_y&=r_0^2/r^4.
\end{aligned}
\]
La sua contrazione radiale è
\[
\kappa(\rho+p_l)=-\frac{r_0^2(R+2r)}{r^4(R+r)}<0.
\]
Questa chiude esattamente il settore geometrico con sorgente anisotropa conservata, ma non ne fornisce ancora la microfisica PSU.

L'audit del doppietto scalare è un no-go condizionale per il proxy, non una derivazione dell'azione PSU fisica.

Il risultato è stato rafforzato dal teorema generale in
`docs/research/PSU_HEALTHY_MINIMAL_MATTER_NEC_NO_GO.md`: non basta aggiungere
al doppietto campi di gauge Maxwell/Yang--Mills sani. Qualunque somma di
scalari e campi di gauge minimamente accoppiati con metriche cinetiche
positive-semidefinite soddisfa la NEC, mentre la geometria richiede una
contrazione nulla radiale negativa. La via microfisica deve quindi uscire
dalla classe minimale (per esempio mediante accoppiamenti torsionali non
minimali o una modifica delle equazioni gravitazionali); questa è una
necessità logica sotto le ipotesi del teorema, non ancora una scelta del
modello PSU.


## 6. Ricostruzione variazionale esatta con due flussi vettoriali

Il no-go del doppietto scalare radiale non esclude un settore vettoriale anisotropo. Per il ramo ultrastatico si può costruire una realizzazione locale esplicita, ma necessariamente esotica nel modello minimo trovato. Introduciamo uno scalare canonico e due campi Abeliani con azione
\[
S_m=\int d^4x\,e\left[
-\frac12(\partial\phi)^2-V(\phi)
+\frac14 f_x(\phi)(F^{(x)})^2
+\frac14 f_y(\phi)(F^{(y)})^2
\right].
\]
I segni (+f_iF_i^2/4) sono opposti a Maxwell sano nella firma ((-+++)): entrambi i vettori sono phantom. Non è quindi una completazione stabile né la teoria microscopica PSU.

Con (r=\sqrt{r_0^2+l^2}), (H_1=c_1r), (H_2=c_2(R+r)), le funzioni sono
\[
\phi=2\sqrt{2/\kappa}\,\operatorname{arsinh}\sqrt{r/R},
\quad
V=-\frac{Rr_0^2+2r^3}{2\kappa r^4(R+r)},
\]
\[
f_x=\frac{\kappa r^4}{c_2^2(R+r)(Rr_0^2+r^3)},
\qquad
f_y=\frac{\kappa(R+r)}{c_1^2r}.
\]
I flussi radiali
\[
F^{(x)}_{lx}=\frac{c_1c_2(Rr_0^2+r^3)}{\kappa r^3},
\qquad
F^{(y)}_{ly}=\frac{c_1c_2}{\kappa}
\]
soddisfano esattamente le due prime integrali di Maxwell:
\[
f_x\frac{H_2}{H_1}F^{(x)}_{lx}=1,
\qquad
f_y\frac{H_1}{H_2}F^{(y)}_{ly}=1.
\]
La variazione scalare dà
\[
\Box\phi-V_{,\phi}
+\frac14f_{x,\phi}(F^{(x)})^2
+\frac14f_{y,\phi}(F^{(y)})^2=0,
\]
anch'essa verificata identicamente. La variazione del tetrade riproduce tutte e quattro le componenti ((\rho,p_l,p_x,p_y)) della sorgente ultrastatica, non solo la NEC. Anche la conservazione radiale è identica a zero.

Questo è un risultato costruttivo: un'azione locale con due flussi anisotropi genera esattamente la sorgente geometrica. Ma i due termini vettoriali sono ghost; la stabilità è esclusa per questa specifica azione. La ricerca di una realizzazione PSU stabile rimane OPEN e deve spiegare come ottenere la NEC radiale negativa senza introdurre gradi di libertà patologici.

L'audit riproducibile è `scripts/audit_psu_anti_twin_vector_source_action.py`; test in `tests/test_psu_anti_twin_vector_source_action.py`; derivazione completa in `docs/research/PSU_ANTI_TWIN_VECTOR_SOURCE_ACTION_RECONSTRUCTION.md`.

## 7. Equazioni TEGR e lapse condizionale

Per la convenzione TEGR equivalente a Einstein:
\[
\begin{aligned}
\kappa\rho&=-(a'+b'+a^2+b^2+ab),\\
\kappa p_l&=A(a+b)+ab,\\
\kappa p_x&=A'+A^2+b'+b^2+Ab,\\
\kappa p_y&=A'+A^2+a'+a^2+Aa,
\end{aligned}
\quad A=N'/N,\quad a=H_1'/H_1,\quad b=H_2'/H_2.
\]
Per \(a+b\ne0\):
\[
A(l)=\frac{\kappa p_l(l)-a(l)b(l)}{a(l)+b(l)},\qquad
N(l)=N(l_*)\exp\int_{l_*}^{l}A(s)\,ds.
\]
È condizionale a \(p_l\) noto. Al throat \(a+b=0\), quindi va imposta l'equazione non divisa; per una soluzione liscia pari è necessario \(p_l(0)=0\), oltre alla regolarità del quoziente. La geometria impone
\[
\rho(0)=-\frac{R+2r_0}{\kappa r_0^2(R+r_0)}<0,\qquad p_l(0)=0.
\]

Per un settore sorgente alternativo, il matching a due estremi richiede \(N(l)\to N_\pm>0\), integrabilità di \(A\), dati di flusso/corrente e condizioni al contorno per il kernel di Green. Se \(A\) fosse noto:
\[
\log\frac{N_+}{N_-}=\int_{-\infty}^{+\infty}A(l)\,dl.
\]
È una condizione di matching, non un valore calcolato: sorgente e kernel Frolov restano OPEN.

## 8. Registro degli stati

| Oggetto | Stato |
|---|---|
| Supporti, trasporti e olonomie T243 | EXACT_CERTIFICATE per il modello finito |
| Divergenza covariante completa sulle stelle | EXACT_CERTIFICATE dopo esecuzione dell'audit aggiornato |
| Formula discreta di Weitzenböck con residuo di ordine zero | OPEN |
| Identificazione diretta T243–spin connection teleparallela | esclusa dai diversi dati di olonomia |
| Equazioni TEGR del tetrade \(T^2\) | EXACT_CERTIFICATE |
| Proxy scalare: stress tensor e no-go NEC sano | EXACT_CERTIFICATE condizionale al proxy |
| Azione fisica PSU/Anti-Twin stabile | OPEN; il proxy a due flussi phantom è un certificato efficace esatto |
| Lapse fisico e matching Frolov | OPEN |

Prossime dimostrazioni: (i) termine ruvido discreto indipendente e caratterizzazione del residuo di faccia; (ii) mappa di fibre e connessione interna continua; (iii) gradi di libertà fisici PSU/Anti-Twin e azione, inclusi eventuali termini torsionali; (iv) variazione completa rispetto a tetrade, connessione e materia; (v) NEC, regolarità del throat e matching Frolov ai due estremi.
