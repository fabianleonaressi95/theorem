# Audit — Registro delle verifiche matematiche

Il catalogo esteso dei teoremi utilizzabili è in `08_catalogo_teoremi_utili.md`. Le verifiche qui sotto sono quelle direttamente legate ai dati della presentazione; la sezione V11 aggiunge il trasporto FEEC anisotropo.

## V1 — Vesica Piscis (Sez. 3–4) — PROVED

Due cerchi di raggio R, centri a distanza d ≤ 2R. La corda comune è la linea dei punti equidistanti dai due centri: l'asse radicale. Lunghezza:
\[
L = 2\sqrt{R^{2}-\frac{d^{2}}{4}}.
\]
Dimostrazione: triangolo rettangolo con cateti d/2 e L/2, ipotenusa R. Per d=R: L=√3R — EXACT. L è la corda comune, non l'altezza; h=2R−d e per d=R h=R.

## V2 — Dalla vesica piana alla sfera — PROVED

Due sfere congruenti di raggio R con centri a distanza d si intersecano in un cerchio nel piano radicale, perpendicolare alla congiungente dei centri e passante per il punto medio M. Il raggio è r=√(R²−d²/4)=L/2. Per d=R: r=√3R/2 e 2r=√3R.

## V3 — Pallone: conteggi e difetto angolare — PROVED

Icosaedro troncato: V=60, E=90, F=32 (12 pentagoni + 20 esagoni), V−E+F=2. A ogni vertice: δ=360°−(108°+120°+120°)=12°. Totale 720°=4π, coerente con Gauss–Bonnet per una superficie sferica.

## V4 — A₅ e 60 vertici — PROVED / CONDITIONAL

A₅ ha ordine 60; conteggi per ordine: 1 identità, 15 elementi di ordine 2, 20 di ordine 3, 24 di ordine 5. Le classi di coniugio sono 1,15,20,12,12. Se l'azione sui 60 vertici del troncato è transitiva con stabilizzatore banale, orbit-stabilizer dà una biiezione non canonica tra vertici e gruppo.

## V5 — Spinori — PROVED

1→{±1}→2I→A₅→1, con |2I|=120 e |A₅|=60. Il doppio ricoprimento SU(2)→SO(3) manda una rotazione di 2π in −1 e una di 4π in +1. Questo non attribuisce proprietà spinoriali al pallone.

## V6 — Q6: 64=1+7+7+49 — CONDITIONAL

Se T_L=1⊕V_L e T_R=1⊕V_R, con dim V_L=dim V_R=7, allora:
\[
T_L\otimes T_R=1\oplus V_L\oplus V_R\oplus(V_L\otimes V_R)
\]
e le dimensioni sono 1+7+7+49=64. Resta da specificare l'azione che produce 1⊕7; la rappresentazione regolare di Z₂³ si decompone in otto caratteri 1-dimensionali.

## V7 — Fibonacci/Zeckendorf — PROVED

Con convenzione F₁=1,F₂=2: G_F={1,2,3,5,8,13}, G_Z={4,6,7,9,10,11,12}. È una partizione 6+7 di {1,…,13}. Zeckendorf: 4=3+1, 6=5+1, 7=5+2, 9=8+1, 10=8+2, 11=8+3, 12=8+3+1. Non è una partizione 7+7.

## V8 — Pallone nello spazio-tempo — CONDITIONAL

La linea di universo X^μ(τ) e i momenti N^μ,T^{μν} sono strumenti standard della teoria cinetica relativistica, una volta specificata la misura sullo spazio dei momenti. La loro applicazione al pallone è un modello, non una derivazione necessaria. Coefficienti della forza di Magnus dipendono dal regime aerodinamico.

## V9 — PSU–Anti-Twin — HYPOTHESIS

g±=g_c±g_r, la riflessione l→−l e il trasferimento di quadrimomento sono un programma di modello. Mancano equazioni di campo e soluzione regolare con bilancio alla gola.

## V10 — Numero plastico ψ — EXACT

ψ è la radice reale positiva di x³−x²−1=0. Dall'identità ψ³=ψ²+1, dividendo per ψ²:
ψ−1=ψ⁻²≈0,465571. ψ⁻¹≈0,682328, valore da non confondere con ψ⁻².

## V11 — Trasporto FEEC e persistenza dell'anisotropia — CONDITIONAL

Sia Y_{s,r} una matrice a colonne indipendenti che parametrizza il sottospazio trasportato/restritto al prefisso r. Siano M_{1,r} SPD e A_{1,r} simmetrica. Definire:
\[
G_{s,r}=Y_{s,r}^{T}M_{1,r}Y_{s,r},\quad
K_{s,r}=Y_{s,r}^{T}A_{1,r}Y_{s,r},\quad
T_{s,r}=G_{s,r}^{-1}K_{s,r}.
\]
Per un sottospazio tridimensionale, porre:
\[
\operatorname{dev}(T)=T-\frac{1}{3}\operatorname{tr}(T)I_3.
\]
Fissato un livello di riferimento *, la linearità di dev e la disuguaglianza triangolare inversa danno:
\[
\|\operatorname{dev}(T_{s,r})\|_F
\geq
\|\operatorname{dev}(T_{s,*})\|_F-
\|\operatorname{dev}(T_{s,r}-T_{s,*})\|_F.
\]
Pertanto, se il difetto deviatorico è strettamente minore dell'anisotropia deviatorica di riferimento, la parte anisotropa non può annullarsi al livello r.

**Ipotesi da verificare nei dati:** (i) rango pieno di Y; (ii) M SPD; (iii) stessa dimensione 3 dei compressi confrontati; (iv) norma del difetto deviatorico effettivamente controllata. Il risultato non dice che ogni trasporto FEEC preservi l'anisotropia: è una stima condizionale di persistenza sotto perturbazione controllata.

**Distinzione FEEC:** il commuting d_f I=I d_c preserva la struttura di complesso; l'isometria I_kᵀM_k^{(n)}I_k=M_k^{(1)} preserva il prodotto interno sul sottospazio trasferito; nessuna delle due, da sola, implica compatibilità del codifferenziale o convergenza spettrale. Va misurato D_δ=δ_f I_k−I_{k−1}δ_c.

Per ipotesi, dimostrazioni e fonti, vedere T25–T32 in `08_catalogo_teoremi_utili.md`.
