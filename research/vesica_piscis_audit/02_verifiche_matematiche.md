# Audit — Registro delle verifiche matematiche

## V1 — Vesica Piscis (Sez. 3–4) — PROVED

Due cerchi di raggio R, centri a distanza d ≤ 2R. La corda comune è la linea dei punti equidistanti dai due centri: il piano (o retta) a distanza d/2 da ciascun centro. Lunghezza della corda:

\[
L = 2\sqrt{R^{2}-\frac{d^{2}}{4}}.
\]

Dimostrazione: il triangolo formato da un centro, il punto medio della corda e un estremo della corda è rettangolo in M; cateti d/2 ed L/2, ipotenusa R → (L/2)²+(d/2)²=R². ∎

Per d=R: L = 2√(R²−R²/4) = 2·(√3/2)R = **√3·R ≈ 1,732 R** — EXACT.

**Distinzioni da correggere nella slide:**
- L è la **corda comune** (=diametro del cerchio di sezione), non "l'altezza".
- Altezza della vesica (assegnata): h = 2(R−d/2); per d=R → h=R.
- Sagitta di ciascun arco: s = R−d/2 = R/2.

## V2 — Dalla vesica piana alla sfera (Sez. 4) — PROVED

Due sfere di raggio R con centri C₁,C₂ a distanza d: l'intersezione è il **cerchio**

\[
\{x : |x-C_1|=|x-C_2|=R\} = \{x : |x-M|^{2}=R^{2}-d^{2}/4,\ x\perp \overrightarrow{C_1C_2}\},
\]

con M punto medio di C₁C₂. Il piano dei punti equidistanti è il **piano radicale**; il cerchio ha raggio

\[
r=\sqrt{R^{2}-\frac{d^{2}}{4}}=\frac{L}{2}.
\]

Per d=R: r=(√3/2)R e L=2r=√3R — la corda della vesica **è il diametro** del cerchio di sezione. EXACT. Le "due calotte emisferiche" della slide sono le porzioni delle sfere tagliate dal piano radicale. (Per sfere di raggi diversi R₁≠R₂ il piano radicale resta, ma r² = R₁²−a₁² con a₁ distanza del centro C₁ dal piano — formula diversa: NON usare la formula simmetrica.)

## V3 — Pallone: conteggi e difetto angolare (Sez. 5) — PROVED

Icosaedro troncato: V=60, E=90, F=32 (12 pentagoni + 20 esagoni). Verifica di Eulero: 60−90+32=2 ✓.

Per vertice: 1 pentagono (angolo interno 108°) + 2 esagoni (120° ciascuno) → difetto δ = 360−(108+240) = **12°**. Totale: 60·12° = 720° = 4π sr — Gauss–Bonnet per la sfera (∫K dA = 4π, K=1/R²). La slide cita correttamente il totale; integrare il riferimento a Gauss–Bonnet oltre a Descartes.

## V4 — A₅ e la corrispondenza 60↔60 (Sez. 6) — PROVED (testo) / OPEN (corrispondenza)

Classi di coniugio di A₅: {e}=1, 15 elementi di ordine 2, 20 di ordine 3, 24 di ordine 5 → 60 ✓.
Azioni di rotazione sull'icosaedro: 6 assi di ordine 5 (4 rotazioni non banali ciascuno = 24), 10 assi di ordine 3 (2 ciascuno = 20), 15 assi di ordine 2 (1 ciascuno = 15) ✓.

**Corrispondenza vertici↔elementi**: l'azione di A₅ sui 60 vertici del troncato è transitiva; lo stabilizzatore di un vertice è banale (nessuna rotazione icosaedrica fissa un vertice). Quindi esiste una biiezione V↔A₅, ma **non canonica**: dipende dalla scelta del vertice base (60 scelte) e della composizione. Per una corrispondenza canonica servirebbe una struttura aggiuntiva (es. vertice marcato, o azione su bandiere/archi con stabilizzatori). — CONDIZIONALE.

## V5 — Spinori e doppio ricoprimento (Sez. 7) — PROVED

2I ⊂ SU(2): gruppo binario icosaedico, |2I|=120. Omomorfismo 2I→SO(3) con nucleo {±1} e immagine I≅A₅; successione esatta

\[
1\to\{\pm1\}\to 2I\to A_5\to1.
\]

Spinore ψ e −ψ sono lo stesso stato proiettivamente; una rotazione di 2π in SO(3) solleva a −1 in SU(2); serve 4π per tornare a +1. Verificato standard — PROVED. **Cautela**: niente nella slide dimostra che il pallone sia spinoriale; il ricoprimento è una proprietà del gruppo, non del poliedro.

## V6 — Q6: 64 = 1+7+7+49 (Sez. 8) — CONDITIONAL

La decomposizione richiede specificare T. Se T è la **rappresentazione di permutazione** dell'azione di Z₂³ (o del gruppo di simmetria delle 3 coppie di Settori?) su un insieme di 8 elementi con orbite {1,7}: T = 1 ⊕ V, dim V=7. Allora

\[
T_L\otimes T_R=(1\oplus V_L)\otimes(1\oplus V_R)=1\oplus V_L\oplus V_R\oplus(V_L\otimes V_R),
\]

dimensioni 64 = 1+7+7+49 ✓. I 49 modi misti sono V_L⊗V_R (prodotto tensoriale, dim 7·7). **Problema aperto**: quale azione definisce T? Se T fosse la regolare di Z₂³, si decomporrebbe in otto irriducibili 1-dim (1+7 non si otterrebbe). La slide deve dichiarare l'azione. — OPEN minore.

## V7 — Fibonacci/Zeckendorf (richiesta, non presente nel testo) — PROVED

G_F={1,2,3,5,8,13} (Fibonacci ≤13), G_Z={4,6,7,9,10,11,12}: partizione di {1,…,13} in 6+7 ✓ (numeri Fibonacci vs non-Fibonacci). Rappresentazioni di Zeckendorf:

4=3+1, 6=5+1, 7=5+2, 9=8+1, 10=8+2, 11=8+3, 12=8+3+1 — tutte senza addendi consecutivi ✓ PROVED.

**Attenzione**: i gruppi hanno cardinalità **6 e 7**, NON due gruppi da 7. Qualsiasi mappatura a Q6 (settori da 7) deve specificare dove finisce il 6° elemento Fibonacci.

## V8 — Pallone nello spazio-tempo (Sez. 10–11, App. B) — CONDITIONAL

Linea di universo X^μ(t)=(ct,x,y,z); separazione posizione/velocità/quadrimomento L=p·x è corretta come impostazione. Momenti della distribuzione: N^μ=∫f p^μ d³p/…, T^μν=∫f p^μp^ν/E d³p/E — CORRETTO come definizione standard idrodinamica relativistica. **Non dimostrato**: che il pallone richieda questa descrizione; è una scelta di modello. Magnus: F Magnus ∝ ρ R³ (ω×v)·(r̂) — formula qualitativa ok, coefficiente dipendente dal regime.

## V9 — PSU–Anti-Twin (Sez. 9) — HYPOTHESIS

Vedi `06_appendice_tecnica.md` §A7 per il modello calcolabile minimo. g_c, g_r non definiti; nessuna equazione di campo specificata; trasferimento di quadrimomento non dimostrato (la slide lo dichiara correttamente).

## V10 — Numero plastico ψ (Sez. 2) — PROVED

ψ≈1,4655712 radice di x³−x²−1=0 non è costruibile con riga e compasso (polinomio irriducibile di grado 3 → estensione di grado 3 ∤ 2^k) ✓. Identità ψ⁻¹=ψ−1? No: ψ²=ψ+1… verificare: da x³=x²+1, x⁻¹=x²−x? Controllo numerico: ψ⁻²=1/2.147899=0,465571=ψ−1 ✓ (identità algebrica: ψ−1=ψ⁻² ⇔ ψ³−ψ²−1=0 dopo moltiplicazione per ψ²… verificata numericamente; derivazione esatta in appendice §A2).
