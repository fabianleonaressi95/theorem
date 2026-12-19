# Audit — Appendice tecnica

## A1 — Notazione e convenzioni
Metriche: firma (+−−−). ψ = numero plastico, radice di x³−x²−1=0, ψ≈1,4655712318767682.

## A2 — Identità plastica
Da x³=x²+1: dividendo per x², x = 1 + 1/x² → x⁻² = x−1. Quindi ψ⁻²=ψ−1≈0,4655712 EXACT.
ψ⁻¹≈0,682328: la tavola ha riportato ψ⁻¹ invece di ψ⁻².

## A3 — Vesica: tutte le grandezze (d≤2R, R uguale)
- Corda comune: L=2√(R²−d²/4)
- Altezza: h=2R−d
- Sagitta: s=R−d/2
- Area: A=2R² arccos(d/2R)−(d/2)√(4R²−d²)
- Per d=R: L=√3R, h=R, s=R/2, A=R²(2π/3−√3/2).

## A4 — Intersezione di sfere
Il piano radicale è il luogo dei punti di uguale potenza rispetto alle due sfere. Per R₁=R₂ è perpendicolare a C₁C₂ e passa per il punto medio M. Per sfere congruenti r²=R²−d²/4; in generale r²=R₁²−a₁², con a₁ distanza del centro C₁ dal piano radicale.

## A5 — Gruppi
- A₅: ordine 60; classi di coniugio 1,15,20,12,12. Conteggi aggregati per ordine 1+15+20+24.
- 2I: 120 elementi; 2I→A₅ con kernel {±1}; spinore cambia segno dopo 2π.
- Q6: 1+7+7+49 richiede una decomposizione dichiarata T=1⊕V; la rappresentazione regolare di Z₂³ non è 1⊕7.

## A6 — Momenti della distribuzione
Per una distribuzione f(x,p), N^μ e T^{μν} sono momenti integrati nello spazio dei momenti. Le formule precise dipendono dalla convenzione di misura relativistica. Il pallone come distribuzione è una scelta di modello, non una derivazione.

## A7 — PSU–Anti-Twin: modello minimo calcolabile
Proposta HYPOTHESIS:
- g±=g_c±g_r; g_c metrica di fondo, g_r perturbazione con parità opposta.
- Coordinata l∈ℝ, gola l=0; settori l<0 e l>0.
- f_AT=ι*f_PSU, con ι:l→−l.
- Da verificare: regolarità alla gola, condizioni di giunzione, equazioni di campo, conservazione in ciascun settore e bilancio alla gola.
- ΔP^μ=∫_{gola}T^{μν}n_νdΣ è una proposta di bilancio, non un risultato GR standard.

## A8 — Visione binoculare
Nel modello pinhole rettificato: Z=fb/d, con baseline b, focale f e disparità d in unità immagine coerenti. La triangolazione richiede calibrazione e corrispondenze. Il cerchio di Vieth–Müller è l'horopter geometrico ideale nel piano orizzontale; l'horopter empirico può discostarsene. Non identificare la sovrapposizione della Vesica con la disparità.

## A9 — Zernike
Z_n^m(ρ,θ), n≥0, |m|≤n, n−|m| pari. I modi sono ortogonali sul disco unitario con normalizzazione dichiarata. Sette coefficienti sono una scelta di troncamento, non una proprietà intrinseca.

## A10 — Fonti
Per il catalogo ragionato dei teoremi e i riferimenti bibliografici, vedere `08_catalogo_teoremi_utili.md`.

## A11 — FEEC: trasporto della struttura anisotropa
Per Y_{s,r} a rango pieno, M_{1,r} SPD e A_{1,r} simmetrica:
G_{s,r}=Y_{s,r}ᵀM_{1,r}Y_{s,r};
K_{s,r}=Y_{s,r}ᵀA_{1,r}Y_{s,r};
T_{s,r}=G_{s,r}^{−1}K_{s,r};
dev(T)=T−(tr(T)/3)I₃.
La disuguaglianza triangolare inversa fornisce:
||dev(T_{s,r})||_F ≥ ||dev(T_{s,*})||_F − ||dev(T_{s,r}−T_{s,*})||_F.
Se il termine di variazione è minore della norma deviatorica al riferimento, l'anisotropia non può annullarsi nel sottospazio ristretto.

**Limite:** è un teorema condizionale di persistenza sotto controllo del difetto; non è una garanzia universale del trasporto FEEC. La commutatività del differenziale e l'isometria di massa non garantiscono da sole il commuting del codifferenziale né la convergenza spettrale. Misurare D_δ=δ_f I_k−I_{k−1}δ_c.

Per l'enunciato completo e il catalogo dei risultati FEEC (cochain maps, isometria di massa, Hodge, perturbazione spettrale, Davis–Kahan), vedere `08_catalogo_teoremi_utili.md`.
