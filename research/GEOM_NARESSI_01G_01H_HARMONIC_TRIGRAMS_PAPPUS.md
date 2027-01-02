# GEOM-NARESSI-01G/01H — Quadrangolo armonico, trigrammi e Pappo

**Repository:** `fabianleonaressi95/theorem`  
**Status:** dossier documentale; branch dedicato; nessun merge richiesto.  
**Ambito:** fondazione geometrica e combinatoria, senza identificazioni fisiche non dimostrate.

## 0. Correzione di orientamento della rotazione

Si fissa la rotazione ciclica già usata nella convenzione dei trigrammi:
\[
U(b_1,b_2,b_3)=(b_3,b_1,b_2).
\]
Con questa convenzione:
\[
110\longmapsto011\longmapsto101\longmapsto110.
\]
Quindi, con l'etichettatura \(\alpha=110,\ \beta=101,\ \gamma=011\), la coniugazione ciclica è
\[
\alpha\longmapsto\gamma\longmapsto\beta\longmapsto\alpha.
\]
La direzione opposta si ottiene usando \(U^{-1}\). L'identificazione astratta con \(C_3\) e il risultato \(V_4\rtimes C_3\simeq A_4\) non cambiano.

---

# Parte I — GEOM-NARESSI-01G: quadrangolo e gruppo armonico

## 1. Quadrangolo completo e punti diagonali

Siano \(P_1,P_2,P_3,P_4\) quattro punti distinti di un piano proiettivo, senza tre allineati. I tre punti diagonali del quadrangolo completo sono
\[
D_1=P_1P_2\cap P_3P_4,\quad
D_2=P_1P_3\cap P_2P_4,\quad
D_3=P_1P_4\cap P_2P_3.
\]
Le tre coppie di lati opposti definiscono le tre doppie trasposizioni sui quattro vertici:
\[
\alpha=(P_1P_2)(P_3P_4),\quad
\beta=(P_1P_3)(P_2P_4),\quad
\gamma=(P_1P_4)(P_2P_3).
\]
Come permutazioni dei quattro vertici:
\[
V_4=\{e,\alpha,\beta,\gamma\},\qquad
\alpha^2=\beta^2=\gamma^2=e,\qquad
\alpha\beta=\gamma.
\]
In particolare \(V_4\cong C_2\times C_2\). Le tre doppie trasposizioni costituiscono il nucleo di Klein dentro \(S_4\).

**Precisazione:** \(V_4\) è il gruppo delle tre doppie trasposizioni. Non coincide con l'intero stabilizzatore proiettivo della quaterna armonica.

## 2. Costruzione d'incidenza del coniugato armonico

Siano \(A,B,C\) tre punti distinti della retta \(r=AB\), e siano \(P,Q\) punti ausiliari in posizione generale. Definiamo
\[
X=AP\cap BQ,\qquad Y=AQ\cap BP,\qquad D=XY\cap AB.
\]
La costruzione è puramente d'incidenza. Nella normalizzazione omogenea
\[
A=(1,0,0),\quad B=(0,1,0),\quad C=(1,1,0),
\]
\[
P=(0,0,1),\quad Q=(1,1,t),\quad t\ne0,
\]
si ottiene
\[
X=(1,0,t),\qquad Y=(0,1,t),\qquad D=(1,-1,0).
\]
Pertanto, se la caratteristica del campo è diversa da \(2\),
\[
(A,B;C,D)=-1.
\]
La posizione di \(D\) non dipende dal parametro ausiliario \(t\ne0\): la costruzione restituisce il coniugato armonico di \(C\) rispetto ad \(A,B\).

In caratteristica \(2\), \(-1=1\), dunque \(D=C\) nella normalizzazione. La quaterna armonica non degenere collassa: non si deve trasferire senza ipotesi il risultato di caratteristica diversa da \(2\).

## 3. Stabilizzatore della quaterna armonica: distinzione necessaria

Su una retta proiettiva sopra un **campo commutativo** di caratteristica diversa da \(2\), la quaterna normalizzata
\[
\{\infty,0,1,-1\}
\]
ha stabilizzatore setwise in \(PGL(2,K)\) di ordine \(8\), isomorfo al gruppo diedrale \(D_8\) (con la convenzione che \(D_8\) abbia otto elementi). Il sottogruppo delle doppie trasposizioni è \(V_4\), normale in \(D_8\).

Non si identifica questo \(D_8\) con \(V_4\), né si estende automaticamente questa descrizione a un corpo con divisione non commutativo senza fissare una convenzione per la retta e il birapporto.

---

# Parte II — Realizzazione dei trigrammi

## 4. Il gruppo di Klein come sottogruppo pari di tre bit

Poniamo
\[
T=\mathbb F_2^3,\qquad
H=\{000,110,101,011\}.
\]
Con la somma bit-a-bit \(\oplus\), \(H\) è un sottogruppo di \(T\) e
\[
H\cong V_4.
\]
Fissiamo l'etichettatura
\[
\alpha\leftrightarrow110,\quad
\beta\leftrightarrow101,\quad
\gamma\leftrightarrow011.
\]
L'azione di \(H\) sui trigrammi è per traslazione:
\[
h\cdot b=b\oplus h.
\]
Ogni elemento non nullo di \(H\) cambia esattamente due bit e preserva la parità del peso di Hamming.

Le due orbite sono
\[
T_0=\{000,110,101,011\},\qquad
T_1=\{111,001,010,100\}.
\]
L'azione è libera e transitiva su ciascuna orbita. Dunque ciascuna tetrade è un torsore regolare di \(V_4\); non è corretto dire che tutti gli otto trigrammi costituiscano il gruppo \(V_4\).

## 5. Rotazioni, \(A_4\) e \(S_4\)

La rotazione
\[
U(b_1,b_2,b_3)=(b_3,b_1,b_2)
\]
preserva \(H\), \(T_0\) e \(T_1\), e induce un automorfismo di ordine tre su \(V_4\). Con la scelta di etichette del §4:
\[
110\to011\to101\to110,
\]
ossia \(\alpha\to\gamma\to\beta\to\alpha\).

Ne segue
\[
V_4\rtimes C_3\cong A_4.
\]
Ammettendo tutte le permutazioni delle tre posizioni, il gruppo lineare indotto su \(H\) è
\[
GL(2,\mathbb F_2)\cong S_3,
\]
e quindi
\[
V_4\rtimes S_3\cong AGL(2,\mathbb F_2)\cong S_4.
\]
Su ciascuna delle due tetradi \(T_0,T_1\), questa è l'azione affine naturale su quattro elementi.

**Confine interpretativo:** \(A_4\) e \(S_4\) qui descrivono automorfismi della struttura combinatoria dei trigrammi. Non si afferma che ogni elemento sia una trasformazione proiettiva della retta che preserva la quaterna armonica: lo stabilizzatore proiettivo del §3 è \(D_8\).

---

# Parte III — GEOM-NARESSI-01H: aritmetica geometrica e Pappo

## 6. Dalla geometria alle operazioni coordinate

Nel piano desarguesiano coordinatizzato su un corpo con divisione \(K\), le costruzioni d'incidenza fissano le operazioni coordinate una volta scelta una convenzione coerente per coordinate omogenee e ordine dei fattori.

La convenzione già adottata nel dossier 01E è:
\[
a\star b=ba.
\]
Il prodotto geometrico così scritto è il prodotto nel corpo opposto \(K^{op}\). Nel caso non commutativo non è lecito scambiare l'ordine dei fattori.

La costruzione armonica realizza l'opposto
\[
a\longmapsto-a
\]
quando la quaterna armonica è non degenere (in particolare, nella normalizzazione precedente, caratteristica diversa da \(2\)). Le costruzioni di traslazione/prospettività del piano desarguesiano forniscono somma e prodotto coordinati. Queste operazioni non richiedono già la commutatività.

| Struttura | Fondamento | Stato |
|---|---|---|
| Opposto \(a\mapsto-a\) | Coniugio armonico | **PROVED**, con ipotesi di non degenerazione |
| Somma | Costruzione d'incidenza nel piano coordinatizzato | **PROVED** nel quadro desarguesiano di 01E |
| Prodotto ordinato \(a\star b=ba\) | Costruzione proiettiva/Talete con convenzione fissata | **PROVED** nel quadro di 01E |
| Commutatività | Pappo | **EQUIVALENZA CLASSICA** |

## 7. Pappo e commutatività

Per un piano desarguesiano coordinatizzato su un corpo con divisione \(K\), vale il teorema classico:
\[
\boxed{\text{Piano pappiano}\iff K\text{ è commutativo}.}
\]
Quindi Pappo è precisamente il passaggio dal corpo con divisione generale al campo commutativo. Non è un requisito per definire le operazioni coordinate in un piano desarguesiano.

Con la convenzione \(a\star b=ba\), la commutatività equivale a
\[
a\star b=b\star a\qquad\forall a,b\in K,
\]
ossia \(ab=ba\) per ogni coppia.

Il dossier non dichiara ancora una specifica configurazione coordinata non commutativa come certificato autonomo del commutatore: la derivazione esplicita delle tre intersezioni di Pappo e l'isolamento del termine \(ab-ba\), con tutte le convenzioni di lato fissate, costituiscono il prossimo audit algebrico.

---

# Sintesi strutturale e stato epistemico

\[
\text{quadrangolo completo}
\longrightarrow V_4
\longrightarrow
\text{due torsori di trigrammi}
\longrightarrow
V_4\rtimes C_3\simeq A_4
\]
\[
\longrightarrow
\text{aritmetica del piano desarguesiano}
\longrightarrow
\text{Pappo}\iff\text{commutatività}.
\]

- **PROVED / EXACT_COMBINATORIAL:** \(H\cong V_4\), due orbite regolari di quattro trigrammi, azione ciclica \(C_3\), gruppi \(A_4\) e \(S_4\) sulle tetradi.
- **PROVED / PROJECTIVE (char \(\ne2\)):** la costruzione ausiliaria restituisce il coniugato armonico \(D=(1,-1,0)\).
- **CLASSICAL THEOREM:** stabilizzatore proiettivo \(D_8\) della quaterna armonica su campo commutativo di caratteristica diversa da \(2\); Pappo equivale alla commutatività del corpo coordinatizzante di un piano desarguesiano.
- **EXACT_COORDINATE_CERTIFICATE:** il §8 calcola le intersezioni di Pappo su un corpo con divisione arbitrario e dimostra che la chiusura equivale a \\(ab=ba\\). Il test quaternionico è un witness esatto di non-chiusura.
- **OPEN:** qualsiasi identificazione ulteriore fra questi automorfismi combinatori e operatori fisici/Q6 richiede un intertwiner e una verifica separata; non è implicata dal presente dossier.

## Riproducibilità

L'audit combinatorio associato controlla:
1. chiusura di \(H\) e tavola di gruppo di \(V_4\);
2. le due orbite e la libertà/transitività dell'azione;
3. l'azione della rotazione \(U\) e il suo verso esatto;
4. la chiusura dei gruppi generati e le cardinalità \(12\) e \(24\) sulle tetradi.

Questi controlli certificano la parte finita combinatoria, non sostituiscono le dimostrazioni proiettive o il teorema di Pappo.


## 8. Configurazione coordinata: il residuo è il commutatore

Questa sezione fissa un sistema di coordinate omogenee valido su un corpo con divisione \(K\), senza usare la commutatività. I punti sono colonne, le rette sono righe, e l'incidenza è
\[
[\ell_1,\ell_2,\ell_3]\,(x,y,z)^T=0.
\]
Le coordinate di un punto possono essere moltiplicate a destra per uno scalare non nullo; i coefficienti di una retta possono essere moltiplicati a sinistra.

Scegliamo come riferimento proiettivo i quattro punti in posizione generale
\[
A_1=(1,0,0),\quad A_2=(0,1,0),\quad
A_3=(0,0,1),\quad B_3=(1,1,1).
\]
Le rette \(A_1B_3,A_2B_3,A_3B_3\) hanno equazioni rispettivamente
\[
[0,1,-1],\quad[1,0,-1],\quad[1,-1,0].
\]
Scegliamo due parametri \(a,b\in K\), con \(a\ne1\), \(b\ne1\), e poniamo
\[
C_2=(a,1,1)\in A_1B_3,\qquad
C_1=(1,b,1)\in A_2B_3.
\]
Le rette ausiliarie risultano
\[
A_3C_2=[1,-a,0],\quad A_3C_1=[b,-1,0],
\]
\[
A_1C_1=[0,1,-b],\quad A_2C_2=[1,0,-a].
\]
Definiamo le prime due intersezioni incrociate:
\[
B_1=A_1C_1\cap A_3C_2=(ab,b,1),
\]
\[
B_2=A_2C_2\cap A_3C_1=(a,ba,1).
\]
Le due uguaglianze sono ottenute sostituendo nelle equazioni delle rette, mantenendo l'ordine dei fattori. In particolare \(B_1\) contiene \(ab\), mentre \(B_2\) contiene \(ba\).

Le rette che definiscono la terza intersezione sono
\[
A_1B_2=[0,1,-ba],\qquad
A_2B_1=[1,0,-ab].
\]
Pertanto
\[
C_3=A_1B_2\cap A_2B_1=(ab,ba,1).
\]
La terza retta della configurazione è
\[
A_3B_3=[1,-1,0].
\]
La sua incidenza con \(C_3\) è dunque
\[
[1,-1,0]\,(ab,ba,1)^T=ab-ba.
\]
Otteniamo la formula esatta
\[
\boxed{C_3\in A_3B_3\iff ab=ba.}
\]

Non è stata usata la commutatività in nessuna intersezione: è precisamente l'ultima incidenza a richiederla. Poiché \(a,b\) sono arbitrari (con le esclusioni di posizione generale indicate), la proprietà di Pappo per tutte le configurazioni equivale alla commutatività del corpo coordinatizzante.

### Traduzione nella convenzione del dossier 01E

Nel dossier 01E il prodotto geometrico è scritto
\[
a\star b=ba.
\]
La formula del residuo, scritta con il prodotto originario di \(K\), diventa quindi
\[
ab-ba=b\star a-a\star b.
\]
Il difetto di chiusura è l'opposto del commutatore rispetto alla convenzione \(\star\); il suo annullamento è indipendente dal segno e equivale a
\[
a\star b=b\star a.
\]

### Witness esatto nei quaternioni

Nel corpo con divisione dei quaternioni \(\mathbb H\), scegliamo \(a=i\), \(b=j\). Allora
\[
ab=ij=k,\qquad ba=ji=-k,
\]
e il residuo è
\[
ab-ba=2k\ne0.
\]
Questa configurazione di Pappo non chiude nel piano proiettivo quaternionico. Il calcolo è esatto, non numerico, e fornisce un controesempio concreto alla proprietà pappiana per \(\mathbb H\).

**Stato:** la derivazione simbolica nel corpo con divisione è **PROVED**; il witness quaternionico è **EXACT_CERTIFICATE**. Il test automatico allegato controlla tutte le incidenze della configurazione e verifica il residuo \(2k\).



## 9. Raccordo esatto fra il gruppo armonico \\(D_8\\) e le tetradi di trigrammi

Sia \\(X=\\{x_0,x_1,x_2,x_3\\}\\) la quaterna armonica su un campo commutativo di caratteristica diversa da \\(2,3\\), e su un campo di caratteristica diversa da \\(2,3\\), e sia \\(G_X\\cong D_8\\) il suo stabilizzatore proiettivo setwise, nel quadro del §3. La sua azione fedele su \\(X\\) identifica \\(G_X\\) con un sottogruppo di \\(S_4\\). Il sottogruppo delle tre doppie trasposizioni è
\\[
V=\\{e,(x_0x_1)(x_2x_3),(x_0x_2)(x_1x_3),(x_0x_3)(x_1x_2)\\},
\\]
ed è normale in \\(G_X\\).

Sia ora \\(T_0=H\\) una delle tetradi del §4, vista come torsore regolare per \\(H\\cong V_4\\). Per trasferire l'azione da \\(X\\) a \\(T_0\\) occorre scegliere:
1. un isomorfismo di gruppi \\(\\varphi:V\\to H\\);
2. un punto base \\(x_*\\in X\\) e un punto base \\(t_*\\in T_0\\).

Queste scelte definiscono un'unica biiezione equivarante
\\[
F:X\\to T_0,\\qquad F(vx_*)=\\varphi(v)t_*.
\\]
La formula è ben definita perché entrambe le azioni di \\(V\\) e \\(H\\) sono libere e transitive. Trasportando per coniugio l'azione di \\(G_X\\), otteniamo un'immersione
\\[
\\rho_F:G_X\\hookrightarrow\\operatorname{Sym}(T_0)\\cong S_4.
\\]

La struttura è più precisa di una semplice uguaglianza di ordini. Poiché \\(V\\triangleleft G_X\\), l'azione per coniugio induce
\\[
G_X/V\\longrightarrow\\operatorname{Aut}(V)\\cong GL(2,\\mathbb F_2)\\cong S_3.
\\]
Il nucleo è \\(V\\), e l'immagine è un sottogruppo di ordine due. Quindi l'immagine affine su \\(T_0\\) è
\\[
H\\rtimes\\langle s\\rangle,
\\]
dove \\(s\\) è una specifica involuzione non banale di \\(\\operatorname{Aut}(H)\\). È un sottogruppo di ordine otto, isomorfo a \\(D_8\\), dentro
\\[
\\operatorname{AGL}(2,\\mathbb F_2)=H\\rtimes GL(2,\\mathbb F_2)\\cong S_4.
\\]

**Conclusione:** il gruppo armonico proiettivo può essere realizzato come un sottogruppo affine \\(D_8\\) che agisce su una tetrade di trigrammi, ma l'identificazione richiede la scelta di \\(\\varphi\\) e dei punti base. Non è canonica senza tali dati. Il gruppo completo \\(S_4\\) della tetrade è più grande; il gruppo ciclico \\(C_3\\) del §5 non appartiene a questo particolare \\(D_8\\) come sottogruppo, perché \\(D_8\\) non contiene elementi di ordine tre. L'azione \\(A_4=V_4\\rtimes C_3\\) e quella armonica \\(D_8\\) sono dunque due estensioni diverse dello stesso nucleo di Klein.

La stessa costruzione si applica a \\(T_1\\), scegliendo un suo punto base. Le due realizzazioni sono isomorfe, ma nessuna identificazione fra \\(T_0\\) e \\(T_1\\) è selezionata dai soli dati del gruppo armonico.

**Stato epistemico:** **PROVED**, dato il gruppo armonico \\(D_8\\) del §3 e la struttura di torsore dei §§4–5. **NON CANONICO** rispetto alle scelte di identificazione. Non viene affermata una trasformazione proiettiva che agisca direttamente sui bit senza passare per il trasporto di struttura.
