# Audit — Tavole mancanti

## T1 — Doppio ricoprimento spinoriale 1 → {±1} → 2I → A₅ → 1

| Step | Gruppo | Ordine | Mappa | Nota |
|------|--------|--------|-------|------|
| 1 | {1} | 1 | — | identità |
| 2 | {±1} = Z₂ | 2 | inclusione in SU(2) | nucleo del ricoprimento |
| 3 | 2I ⊂ SU(2) | **120** | inclusione | gruppo binario icosaedrico |
| 4 | A₅ ≅ I ⊂ SO(3) | **60** | 2I → SO(3), π(g)=R_g | 2→1, kernel {±1} |
| 5 | {1} | 1 | proiezione | rotazione banale |

Fattorizzazione: ogni rotazione R∈A₅ ha esattamente due sollevamenti ±g∈SU(2). Un giro 2π in SO(3) → −g (segno); 4π → +g. Nel linguaggio dei pesi: gli spinori stanno nella rappresentazione fondamentale (spin 1/2) di SU(2); le rotazioni stanno in spin 1.

## T2 — Visione binoculare: due osservatori e orizzonte stereoscopico

Osservatori O_L, O_R a distanza interoculare b≈6,5 cm. Oggetto puntiforme P.

| Grandezza | Formula | Significato |
|-----------|---------|-------------|
| Disparità orizzontale | δx ≈ b·X/Z (per piccoli angoli) | differenza di posizione retinica |
| Convergenza | angoli α_L, α_R dagli assi visivi | rotazioni oculari per la fusione |
| Distanza stereoscopica | Z ≈ b·f/δx (f = distanza focale) | profondità percepita |
| Horopter | superficie dei punti a disparità nulla | piani fronto-paralleli solo a Z→∞ |
| Cerchio di Vieth–Müller | curva del piano orizzontale con disparità nulla | singolo punto in più (il "punto cieco" binoculare) |

**Collegamento con la vesica (analogico, NON dimostrato)**: le due proiezioni di un oggetto da due centri formano una configurazione di due "cerchi" visivi; la loro intersezione geometrica (lenti di rivalità/disparità) è una vesica 2D — ma la disparità binoculare NON è una sovrapposizione di superfici: è una differenza di coordinate retiniche. Etichettare come HYPOTHESIS.

## T3 — Zernike: specifica per l'uso proposto

Polinomi di Zernike Z_n^m(ρ,θ), ρ∈[0,1] (pupilla normalizzata), θ∈[0,2π):

- **Dominio corretto**: fronte d'onda W(ρ,θ) sulla pupilla (aberrazioni ottiche), NON intensità dell'immagine.
- **Normalizzazione**: N_n^m = √(2(n+1)/(1+δ_{m0})) con Z_n^m = N_n^m R_n^{|m|}(ρ)·{cos mθ / sin mθ}.
- **Gradi di libertà per canale**: l'espansione W = Σ c_n^m Z_n^m ha coefficienti illimitati; "7 modi" è una **scelta di troncamento** (es. primi 7 Noll-ordered o 7 con n≤2: Z_0^0, Z_1^{±1}, Z_2^{0,±2} = 6… esattamente 7 con n≤2 inclusa Z_2^{±1}? — n≤2 dà 1+2+3+2=… verificare: (n,m) con n≤2: n=0:1, n=1:2, n=2:3 → **6**; per 7 servono n≤3 parziali o un set Noll diverso).
- **Due canali**: I_L(ρ,θ), I_R(ρ,θ) vanno trattati come due superfici di fronte d'onda/pupilla; le differenze (c_n^m)_L − (c_n^m)_R codificano anisocoria/anisometropia, non profondità.

**Avvertenza**: l'identificazione "7 modi Zernike = 7 stati Q6" è una proposta, non un risultato; serve giustificare la base (Noll ordering, energia, o matching con i 7 modi di V).

## T4 — Fibonacci/Zeckendorf: verifica

| n | Zeckendorf | Fibonacci? | Gruppo |
|---|-----------|------------|--------|
| 1–13 | — | 1,2,3,5,8,13 | G_F (6) |
| 4 | 3+1 | no | G_Z (7) |
| 6 | 5+1 | no | G_Z |
| 7 | 5+2 | no | G_Z |
| 9 | 8+1 | no | G_Z |
| 10 | 8+2 | no | G_Z |
| 11 | 8+3 | no | G_Z |
| 12 | 8+3+1 | no | G_Z |

Tutte le rappresentazioni senza addendi Fibonacci consecutivi ✓. |G_F|=6, |G_Z|=7 — partizione 6+7 di {1..13}.

## T5 — Pallone: conteggi e simmetria

V=60, E=90, F=32 (12 P + 20 H). A₅: 60 elementi (1+15+20+24). Relazione vertici-gruppo: biiezione non canonica (serve vertice base). 2I: 120 elementi. Catena completa in T1.

## T6 — Vesica ↔ sfera: tavola di raccordo

| 2D (vesica) | 3D (sfere) | Formula |
|-------------|------------|---------|
| corda comune L | diametro cerchio sezione | L=2r |
| altezza vesica h | distanza tra calotte | h=2(R−d/2) |
| angolo di incrocio 2α | angolo diedro tra piani tangenti | cos α = d/(2R) |
| area vesica | area intersezione proiezioni | A_vesica=2R²cos⁻¹(d/2R)−(d/2)√(4R²−d²) |
