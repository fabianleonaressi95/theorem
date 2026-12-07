# PSU–Anti-Twin: tetrade ZAMO, connessione di spin e ponte quaternionico

**Stato epistemico:** IDENTITÀ DI FRAME E STRUTTURALE DERIVATE DALL'ANSATZ KERR-LIKE; AUDIT ALGEBRICO RIPRODUCIBILE DELLA TETRADE. NON È ANCORA UNA DERIVAZIONE DI SPIN INTRINSECO, DI TORSIONE PSU O DI GRAVITÀ QUANTISTICA.\n\n**Status: OPEN** — la geometria di tetrade è verificata; la derivazione microscopica dello spin PSU e della torsione resta aperta.

## 1. Perché la scala cambia la domanda

La lunghezza di Planck è
\[
\ell_{\rm P}=\sqrt{\hbar G/c^3}\simeq1.616255\times10^{-35}\;\mathrm m.
\]
Una scala dell'ordine di \(10^{-35}\,\mathrm m\) è quindi planckiana. A tale scala la relatività generale classica non è una teoria controllata completa: la tetrade classica resta un linguaggio geometrico utile, ma non dimostra da sola la struttura microscopica dello spin. Il passaggio da momento angolare macroscopico a spin intrinseco richiede gradi di libertà spinoriali e una legge di accoppiamento materia-geometria.

## 2. Tetrade ortonormale del wormhole Kerr-like

Usiamo firma \((-+++ )\), coordinate \((t,\ell,\chi,\varphi)\) e la metrica a due lati già fissata:
\[
ds^2=-dt^2+A(\ell,\chi)d\ell^2+B(\ell,\chi)d\chi^2
+C(\ell,\chi)[d\varphi-\Omega(\ell)dt]^2,
\]
dove
\[
r^2=\ell^2+r_0^2-a^2,\quad
\Sigma=\ell^2+r_0^2-a^2(1-\chi^2),
\]
\[
A=\frac{\Sigma}{r^2},\quad
B=\frac{\Sigma}{1-\chi^2},\quad
C=(1-\chi^2)(\ell^2+r_0^2).
\]
Nel dominio regolare \(|a|<r_0\), \(-1<\chi<1\), tutti i coefficienti sono positivi.

Una co-tetrade ortonormale naturale è
\[
\boxed{
\begin{aligned}
\vartheta^0&=dt,\\
\vartheta^1&=\sqrt A\,d\ell,\\
\vartheta^2&=\sqrt B\,d\chi,\\
\vartheta^3&=\sqrt C\,(d\varphi-\Omega dt).
\end{aligned}}
\]
E soddisfa esattamente \(g=-(\vartheta^0)^2+(\vartheta^1)^2+(\vartheta^2)^2+(\vartheta^3)^2\).

La tetrade duale è
\[
e_0=\partial_t+\Omega\partial_\varphi,\quad
e_1=A^{-1/2}\partial_\ell,\quad
e_2=B^{-1/2}\partial_\chi,\quad
e_3=C^{-1/2}\partial_\varphi.
\]
Il vettore
\[
\boxed{u_{\rm ZAMO}=e_0=(1,0,0,\Omega)}
\]
è la quadrivelocità ZAMO (lapse \(N=1\)); è unitario, \(g(u,u)=-1\), e ortogonale alla direzione azimutale locale \(e_3\). La tetrade non è una decorazione: è il frame locale in cui proiettare energia, pressioni, flussi e connessioni.

## 3. Equazioni di Cartan: dove compare la connessione

La connessione di spin di Levi-Civita \(\omega^a{}_b\) è determinata dalla tetrade imponendo torsione nulla:
\[
T^a=d\vartheta^a+\omega^a{}_b\wedge\vartheta^b=0.
\]
Per la co-tetrade sopra, le derivate esterne assumono la forma:
\[
d\vartheta^0=0,
\]
\[
d\vartheta^1=-\frac{\partial_\chi\ln\sqrt A}{\sqrt B}
\vartheta^1\wedge\vartheta^2,
\quad
d\vartheta^2=\frac{\partial_\ell\ln\sqrt B}{\sqrt A}
\vartheta^1\wedge\vartheta^2,
\]
\[
\begin{aligned}
d\vartheta^3={}&
\frac{\partial_\ell\ln\sqrt C}{\sqrt A}
\vartheta^1\wedge\vartheta^3+
\frac{\partial_\chi\ln\sqrt C}{\sqrt B}
\vartheta^2\wedge\vartheta^3\\
&+\frac{\sqrt C\,\Omega'}{\sqrt A}
\vartheta^0\wedge\vartheta^1.
\end{aligned}
\]
Queste formule rendono esplicito il punto: il frame-dragging \(\Omega'\) entra nei coefficienti di struttura della tetrade e quindi nella connessione di spin. Non è però ancora spin intrinseco della materia: in GR torsione-free la connessione è la connessione geometrica indotta dal frame.

La curvatura locale è
\[
R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b.
\]
Le componenti del tensore di Einstein nella tetrade sono quelle fisicamente interpretabili come densità e pressioni misurate dagli osservatori ZAMO:
\[
T^{\rm eff}_{ab}=\frac{1}{8\pi G}G_{ab}
\quad(c=1).
\]
In particolare \(\rho=T_{00}\), \(p_\ell=T_{11}\), \(p_\chi=T_{22}\), \(p_\varphi=T_{33}\), e \(j_\varphi=-T_{03}\) con la convenzione di segno dichiarata. Il lavoro di riferimento ricostruisce una sorgente anisotropa effettiva; qui non si attribuiscono valori nuovi a queste componenti senza una valutazione indipendente del tensore di Einstein.

## 4. Vierbein, spinori e quaternioni: il ponte corretto

La tetrade identifica lo spazio tangente curvo con uno spazio di Minkowski locale. La connessione \(\omega^{ab}\) è una connessione di Lorentz. Per uno spinore di Dirac:
\[
D\psi=d\psi+\frac14\omega_{ab}\gamma^{ab}\psi,
\qquad
\gamma^{ab}=\frac12[\gamma^a,\gamma^b].
\]
Il gruppo di Lorentz proprio ortocrono ha copertura spinoriale \(SL(2,\mathbb C)\). Nel sottosettore delle rotazioni spaziali, la copertura è
\[
SU(2)\longrightarrow SO(3),
\]
e \(SU(2)\) è isomorfo ai quaternioni unitari \(Sp(1)\). Un quaternione unitario
\[
q=q_0+q_1\mathbf i+q_2\mathbf j+q_3\mathbf k,
\quad \sum q_i^2=1,
\]
agisce sui vettori tridimensionali per coniugazione e rappresenta una rotazione; \(q\) e \(-q\) descrivono la stessa rotazione in \(SO(3)\), ma sono distinti nello spazio spinoriale.

Perciò il collegamento non è semplicemente «tetrade = quaternione»: è
\[
\text{tetrade}\to\mathfrak{so}(1,3)\text{ connection}
\to\mathfrak{spin}(1,3)\text{ lift},
\]
con il settore spaziale che ammette la descrizione quaternionica \(SU(2)\). Per includere boost e spinori relativistici completi serve \(SL(2,\mathbb C)\), non soltanto i quaternioni unitari.

## 5. Dove può nascere lo spin intrinseco: Einstein–Cartan

In relatività generale standard, \(T^a=0\) e \(\omega\) è Levi-Civita. Il campo gravitazionale può avere frame-dragging e carica di Komar senza che ciò implichi una densità locale di spin intrinseco.

In Einstein–Cartan–Sciama–Kibble la connessione è indipendente e la torsione può essere non nulla. La sua equazione di Cartan collega algebricamente la torsione alla corrente di spin della materia:
\[
T^a\sim\kappa\,S^a,
\qquad \kappa=8\pi G/c^4,
\]
dove il coefficiente e la combinazione di indici dipendono dalla convenzione adottata. Questa è la via geometrica standard per accoppiare spin intrinseco e torsione. Non basta però postulare una torsione PSU: occorre specificare un'azione di materia spinoriale, variare rispetto alla connessione indipendente e ricavare la corrente di spin.

## 6. Distinzione fondamentale per il modello PSU

I risultati già ottenuti sui due estremi restano risultati di momento angolare orbitale/gravitazionale:
\[
J_K^{(+)}=+J_{\rm ADM},\qquad
J_K^{(-)}=-J_{\rm ADM}
\]
per un'unica Killing assiale globale e normali uscenti. Il segno opposto è legato all'orientazione dei due estremi; non prova che una particella abbia spin opposto nei due fogli.

Nel frame ZAMO della soluzione effettiva diagonalizzata, \(T_{03}=0\) significa assenza di flusso azimutale locale misurato dallo ZAMO, non assenza di frame-dragging e non assenza di spin microscopico in una teoria futura. Il campo \(\Omega\) entra invece nella connessione attraverso \(\Omega'\).

## 7. Programma di derivazione alla scala di Planck

1. **Geometria classica:** calcolare esplicitamente \(\omega^{ab}\), \(R^{ab}\), \(G_{ab}\) nella tetrade precedente e verificare regolarità a \(\ell=0\), inclusi i limiti agli assi \(\chi=\pm1\).
2. **Materia:** scegliere un campo spinoriale PSU (Dirac o Weyl, con rappresentazione e azione dichiarate), derivare \(T_{ab}\) e la corrente di spin \(S^\mu{}_{ab}\).
3. **Connessione indipendente:** passare da Levi-Civita a una connessione con contorsione \(\omega=\mathring\omega+K\); risolvere l'equazione di Cartan e verificare se la torsione è confinata, regolare e compatibile con entrambi i fogli.
4. **Quantizzazione:** definire osservabili spinoriali e olonomie della connessione; solo qui si può discutere una struttura di spin quantizzata.
5. **Quaternioni/Q6:** costruire una mappa esplicita dalla connessione spinoriale continua alle variabili discrete \(T\times T\). I settori \(1+7+7+49\) devono rimanere separati; nessun coefficiente \(\kappa_{49}\) viene assegnato prima della mappa.
6. **Scala:** introdurre \(\ell_{\rm P}\) come scala di riferimento dimensionale. Non si può semplicemente ridimensionare \(r_0\) a \(\ell_{\rm P}\) e continuare a usare Einstein classico come se fosse controllato.

## 8. Esito

**DERIVATO:** co-tetrade e tetrade duale ZAMO; quadrivelocità unitaria; struttura delle derivate esterne; ingresso di \(\Omega'\) nella connessione; relazione matematica tra vierbein, connessione di Lorentz, lift spinoriale e rappresentazione quaternionica del sottogruppo rotazionale. Audit: `audits/psu_planck_spin_tetrad_quaternion.py`; test: `tests/test_psu_planck_spin_tetrad_quaternion.py`.

**NON DERIVATO:** spin intrinseco PSU; torsione non nulla; dinamica quantistica alla scala di Planck; identificazione fra i quaternioni e i 64 stati Q6; coefficiente di risposta del settore 49.

## Riferimenti

- M. E. Sukaiti, D. Batic, D. Dutykh, *An exact Kerr-like rotating Morris–Thorne wormhole: throat, ergoregion and equatorial shadow slice*, arXiv:2609.22823 (2026), DOI 10.1016/j.aop.2026.170718.
- M. Tecchiolli, *On the Mathematics of Coframe Formalism and Einstein–Cartan Theory—A Brief Review*, Universe 5 (2019), 206, DOI 10.3390/universe5100206.
- Per l'accoppiamento spin-torsione: teoria Einstein–Cartan–Sciama–Kibble; le convenzioni di segno e normalizzazione vanno fissate nell'azione adottata.
