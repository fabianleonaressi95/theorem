# Audit — Appendice tecnica

## A1 — Notazione e convenzioni
Metriche: firma (+−−−). ψ = numero plastico, radice di x³−x²−1=0, ψ≈1,4655712318767682.

## A2 — Identità plastica
Da x³=x²+1: dividendo per x², x = 1 + 1/x² → x⁻² = x−1. Quindi ψ⁻²=ψ−1≈0,4655712 ✓ EXACT.
La "tavola" che riporta 0,682328 è errata: probabilmente confonde con ψ⁻¹−… (ψ⁻¹≈0,682328! Verificato: 1/1,4656≈0,6823 — la tavola ha riportato ψ⁻¹ invece di ψ⁻²).

## A3 — Vesica: tutte le grandezze (d≤2R, R uguale)
- Corda comune: L=2√(R²−d²/4)
- Altezza: h=2(R−d/2)
- Sagitta: s=R−d/2
- Area: A=2R²arccos(d/2R)−(d/2)√(4R²−d²)
- Per d=R: L=√3R, h=R, s=R/2, A=2R²·(π/3)−(R/2)·R√3 = R²(2π/3−√3/2)≈1,228R².

## A4 — Intersezione di sfere
Piano radicale: {x: 2x·(C₂−C₁)=|C₂|²−|C₁|²−R₂²+R₁²}; per R₁=R₂: piano ⊥ C₁C₂ per M. r²=R²−d²/4 (congruenti) o formula generale r²=R₁²−a₁².

## A5 — Gruppi
- A₅: 60=1+15+20+24 (classi: 1, doppie trasposizioni, 3-cicli, 5-cicli). Stabilizzatore di un vertice del troncato: banale → azione su 60 vertici libera e transitiva → biiezione V↔A₅ non canonica (60 scelte di base).
- 2I: 120 elementi; 2I→A₅ con kernel {±1}; spinori: segno − dopo 2π.
- Q6=T_L⊗T_R: decomposizione 1+7+7+49 richiede T=1⊕V; la rappresentazione di permutazione a 8 elementi con orbite {1,7} è la candidata naturale (stabilizzatore di indice 7); da specificare.

## A6 — Momenti della distribuzione (standard, GR idrodinamica)
Per distribuzione f(x,p):
N^μ=∫ f p^μ/E d³p (corrente), T^μν=∫ f p^μp^ν/E d³p (energia-impulso), con E=√(p²+m²). Non sono "tempi della traiettoria" — sono integrali sulla distribuzione di momento. Il pallone come fluido: ok come modello, NON come derivazione.

## A7 — PSU–Anti-Twin: modello minimo calcolabile
Proposta (HYPOTHESIS):
- g± = g_c ± g_r, dove g_c = metrica di fondo nota (Minkowski o Schwarzschild) e g_r = perturbazione con simmetria opposta: g_r(−l)=−g_r(l).
- Coordinate: l∈ℝ radiale, gola in l=0; settori l<0 (PSU) e l>0 (Anti-Twin).
- f_AT = ι*f_PSU dove ι: l→−l (pullback della distribuzione).
- Condizioni necessarie: (i) regolarità di g± in l=0 (g±|_{l=0}=g_c|_0, altrimenti singolarità); (ii) condizioni di giunzione delle metriche e delle equazioni di campo; (iii) conservazione ∇_μT^μν=0 in ogni settore e bilancio alla gola.
- Equazione di trasferimento proposta: ΔP^μ = ∫_{gola} T^μν n_ν dΣ — da verificare; NON è un risultato GR standard.
- Test minimo: risolvere le equazioni di campo con questa simmetria e vedere se esistono soluzioni regolari con scambio non nullo di quadrimomento.

## A8 — Visione binoculare (formule)
δx ≈ b sinθ/Z; Z≈b·f/δx; horopter: piano frontoparallelo a Z→∞; Vieth–Müller: curva nel piano orizzontale con dispersione nulla (equazione: per piccoli angoli, iperbole/cerchio a seconda della distanza). Dominanza direzionale (occhio che fissa) vs sensoriale (occhio che fornisce l'immagine fuse) — distinzione presente in letteratura, da citare.

## A9 — Zernike
Z_n^m(ρ,θ), n≥0, |m|≤n, n−|m| pari. Noll ordering per troncamento. Per 7 coefficienti: set minimo coerente = {(0,0),(1,±1),(2,0),(2,±2)} → sono **6**; per 7 serve estendere a (3,±1) o (4,0) — **attenzione: "7 modi" non è un taglio naturale**; alternative: set di 7 Noll ordinati (Z_1^0…Z_4^{-1} in ordering Noll: 7 coefficienti coprono piston, tilt, astigmatismo, coma, sferica parziale). Da decidere e dichiarare.

## A10 — Fonti da citare
Gauss–Bonnet (difetto angolare); Descartes (teorema del difetto); Weyl (perturbazione spettrale); Sakurai/Georgi (2I⊂SU(2)); Noll (Zernike ordering); Vieth–Müller/horopter (testi di fisiologia della visione); Landau-Lifshitz Fisica dei fluidi relativistica (N^μ, T^μν); Penrose Orch-OR (solo se si vuole il collegamento olografico — HYPOTHESIS).

## A11 — Stato finale per etichetta
- PROVED: vesica L, h, s, A; r sfera; conteggi pallone; Gauss–Bonnet; A₅/2I; ψ e identità ψ⁻²=ψ−1; Zeckendorf; partizione 6+7.
- CONDITIONAL: Q6=1+7+7+49 (dipende da T); corrispondenza 60↔60 (non canonica); N^μ/T^μν come modello.
- HYPOTHESIS: PSU–AT, trasferimento, olografia/Orch-OR.
- OPEN: sezioni binoculare/Zernike/Fibonacci (verificare immagini); mappa occhi↔settori Q6; fonte delle tavole numerate.
