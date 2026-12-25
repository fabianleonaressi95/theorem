# Q6 Green–Kubo, trifase e polinomio H3

**Stato:** LEAN-CHECKED (formalizzazione astratta) / CONDITIONAL (applicazione al generatore Q6 concreto). Il workflow GitHub Actions ha compilato con successo il file `H3Polynomial.lean` al commit `313450a930852270e0f25efffa5fff9fcbef6166`.

## 1. Scopo

Questa nota organizza il ponte tra:
1. legge Green–Kubo incrociata PSU–Anti-Twin;
2. risolvente causale del generatore;
3. decomposizione in ideali della rappresentazione trifase di C3;
4. polinomio dell'operatore H3;
5. futura connessione con Green retarded ondulatoria, Huygens e campionamento spaziale.

Non si identifica automaticamente il risolvente di un generatore dissipativo con il Green retarded dell'equazione delle onde.

## 2. Legge Green–Kubo e risolvente

Poniamo
\[
C_{QJ}(t;a)=\langle \delta I_Q(t)\delta I_J(0)\rangle_a,
\qquad
L_{QJ}(a)=\frac{1}{Vk_BT}\int_0^\infty C_{QJ}(t;a)\,dt.
\]

Per il generatore \(\mathscr L_a\), assumendo una dinamica stazionaria e la rappresentazione
\[
C_{QJ}(t;a)=
\langle \delta I_Q,e^{t\mathscr L_a}\delta I_J\rangle_{\mathrm{eq},a},
\]
per \(\Re s>0\):
\[
\widehat C_{QJ}(s;a)=
\langle \delta I_Q,(s-\mathscr L_a)^{-1}\delta I_J\rangle_{\mathrm{eq},a}.
\]
Se l'integrale converge:
\[
L_{QJ}(a)=\frac{1}{Vk_BT}\lim_{s\to0^+}
\langle \delta I_Q,(s-\mathscr L_a)^{-1}\delta I_J\rangle.
\]

La reciprocità di Onsager–Casimir da mantenere, quando valgono le ipotesi fisiche appropriate, è
\[
L_{QJ}(a)=-L_{JQ}(-a).
\]
La sua applicabilità al modello concreto va verificata rispetto alle parità temporali delle correnti e alle variabili che cambiano segno sotto inversione.

## 3. Ideali della rappresentazione trifase

Sia
\[
A=\mathbb R[C_3]\cong\mathbb R[z]/(z^3-1).
\]
Definiamo
\[
e_0=\frac{1+z+z^2}{3},\qquad
e_\perp=1-e_0=\frac{2-z-z^2}{3}.
\]
Sono idempotenti ortogonali:
\[
e_0^2=e_0,\quad e_\perp^2=e_\perp,\quad
e_0e_\perp=0,\quad e_0+e_\perp=1.
\]
Pertanto
\[
A=Ae_0\oplus Ae_\perp,
\]
con dimensioni rispettivamente 1 e 2.

Per una rappresentazione reale \(\rho:C_3\to GL(V)\), i proiettori sono
\[
P_0=\frac{I+\rho(z)+\rho(z)^2}{3},\qquad
P_\perp=I-P_0.
\]
Se \(\mathscr L\) commuta con \(\rho(z)\), allora commuta con entrambi i proiettori e i due sottospazi sono invarianti. La simmetria del solo blocco trifase non basta: va verificata anche per tutti i blocchi di accoppiamento con Q6.

Su \(\mathbb C\), con \(\omega=e^{2\pi i/3}\), la decomposizione si raffina nei tre caratteri
\[
e_j=\frac13\sum_{r=0}^2\omega^{-jr}z^r,\quad j=0,1,2.
\]
I caratteri non banali sono complessi coniugati e insieme formano il piano reale equilibrato.

## 4. Polinomio H3

Si considera
\[
f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}
=\frac{x^2+2x+120}{240}.
\]
Per l'operatore
\[
L_{H_3}=3I-S_0-S_1-S_2
\]
si definisce
\[
Q_{H_3}=f(L_{H_3})
=\frac{L_{H_3}^2+2L_{H_3}+120I}{240}.
\]

Assumendo uno spazio di dimensione 120 e le identità
\[
\operatorname{tr}(L_{H_3})=360,\qquad
\operatorname{tr}(L_{H_3}^2)=1440,
\]
segue
\[
\operatorname{tr}(Q_{H_3})
=\frac{1440+2\cdot360+120\cdot120}{240}=69.
\]
Questa è una conseguenza aritmetica esatta delle ipotesi sulle tracce. Le due identità sulle tracce devono ancora essere certificate a partire dalle matrici/azioni \(S_i\).

La traccia 69 non implica che \(Q_{H_3}\) abbia rango 69, né che sia idempotente o positivo. Queste proprietà richiedono prove separate.

Se \(L_{H_3}\) commuta con l'azione ciclica, allora anche ogni polinomio in \(L_{H_3}\), in particolare \(Q_{H_3}\), commuta con \(P_0,P_\perp\). La separazione delle tracce sui due settori richiede di calcolare le tracce ristrette.

## 5. Formalizzazione Lean

Il file `H3Polynomial.lean` formalizza:
- l'espansione del polinomio razionale `f`;
- il certificato aritmetico della traccia 69 e la sua dipendenza dalle due identità di momento;
- in un campo di caratteristica zero, per ogni `z` con `z^3 = 1`, le identità dei due elementi valutati `eTrivial(z)=(1+z+z^2)/3` ed `eBalanced(z)=(2-z-z^2)/3`: somma uguale a 1, idempotenza e ortogonalità;
- per endomorfismi lineari `T,L`, se `L*T=T*L`, la commutazione di `L` con il numeratore dell'operatore medio `I+T+T²`. La normalizzazione scalare `1/3` è separata da questo certificato, e la proprietà va applicata al generatore completo, non al solo blocco trifase.

Le identità scalari sono condizionate a `z^3=1`. Il risultato sugli endomorfismi è una commutazione operatoriale condizionata a `L*T=T*L`; non prova ancora idempotenza e decomposizione diretta dei sottospazi immagine/nucleo, né verifica la commutazione per il generatore Q6 concreto. Non formalizza inoltre l'azione H3 concreta, le tracce delle matrici o la dinamica Green–Kubo.

Il workflow `.github/workflows/q6-green-kubo-triphase-h3-lean.yml` compila il file usando il progetto Mathlib già presente in `formalization/incidence` (Lean 4.37.0). Run superato: [51797505160](https://github.com/fabianleonaressi95/theorem/actions/runs/51797505160).

## 6. Stato epistemico e verifiche mancanti

- **EXACT_CERTIFICATE (algebrico, condizionato):** identità della traccia 69 date le due tracce di input.
- **PROVED nel modello astratto, da formalizzare:** decomposizione tramite gli idempotenti di \(\mathbb R[C_3]\).
- **CONDITIONAL:** invarianza degli ideali, subordinata alla commutazione del generatore completo con l'azione \(C_3\).
- **OPEN:** certificazione delle tracce H3 dalle azioni concrete.
- **OPEN:** positività, idempotenza, rango e spettro di \(Q_{H_3}\).
- **OPEN:** costruzione del Green retarded ondulatorio a partire dal generatore dissipativo.
- **OPEN:** embedding geometrico e criterio di campionamento Nyquist/Wapenaar per Q6.

## 7. Ordine di lavoro

1. Ricostruire le matrici/azioni \(S_0,S_1,S_2\) e certificare le tracce.
2. Formalizzare gli idempotenti e la decomposizione 1+2.
3. Verificare la commutazione del generatore completo, inclusi i blocchi Q6–trifase.
4. Calcolare le tracce e gli spettri ristretti.
5. Solo dopo, costruire e confrontare il Green ondulatorio e il criterio di campionamento spaziale.
