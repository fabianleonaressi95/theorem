# Verifica del blocco dinamica — M10–M13 + appendice M17–M18

Script: `scripts/audit_spacetime_dynamics.py` → `audits/SPACETIME_DYNAMICS.json`.
Parametri: pallone da calcio m = 0.43 kg, r = 0.11 m, ρ = 1.2 kg/m³,
C_D = 0.45, lancio 25 m/s a 45°, spin 9 rev/giro.

## M13 — Impulso: PROVED

`Δp = ∫F dt = m·v₀`: verificato numericamente con impulso
`F(t) = F₀ sin²(πt/T_c)`, T_c = 8 ms → ∫F dt = 10.75 = m·v₀
(esatto). È la seconda legge di Newton: nessuna novità, ma la
formula della slide è corretta.

## M11–M12 — Modello dinamico e Magnus

**Analisi dimensionale**: `F_D = −½C_DρA|v|v` è dimensionalmente
corretta. Per `F_M = k(ω×v)`: `[ω×v] = m/s²`, quindi **k ha
dimensioni di massa** — è una massa efficace, non un coefficiente
puro. Coerente col risultato classico per sfera
`F_M = ½ρC_LAv²` con `C_L` funzione dello spin parameter:
k_eff = ½ρC_LAv/|ω|.

**Direzioni**: `F_M ⊥ v` e `F_M ⊥ ω` (verificato: prodotti nulli);
`F_D` antiparallela a v. La slide dice "perpendicolare sia alla
velocità sia allo spin" — **corretto**.

**Simulazione** (k_eff ≈ 0.0035 kg, |k_eff/m| ≈ 0.8%,
accelerazione Magnus ~ 1.2 g a V₀):

| caso | gittata | apice |
|------|---------|-------|
| senza Magnus | 31.6 m | 10.4 m |
| topspin | 24.8 m | 6.7 m |
| backspin | 30.3 m | 16.2 m |

Topspin accorcia e appiattisce, backspin allunga l'apice: segni
corretti. La deviazione laterale richiede sidespin attorno
all'asse verticale (non simulata: il modello resta bidimensionale).

**Verdetto: CONDITIONAL.** La forma lineare `k(ω×v)` è esatta solo
se `C_L·A·v/ω` è costante; lungo una traiettoria reale v varia e
k_eff varia del ~194% (da 0.0006 a 0.0035 kg). Il modello è utile
come approssimazione a banda di velocità stretta; per previsione
quantitativa serve `F_M = ½ρC_L(S)Av²` con C_L dallo spin
parameter. Il parametro k va misurato — la slide lo dice già.

## M10 — Campionare la traiettoria

Descrittivo e corretto: il campionamento temporale non altera la
linea di universo `X(t) = (ct, x(t), y(t), z(t))` (DIMOSTRATO).

## M17 — Momento angolare

- "Momento orbitale cresce con la distanza": **verificato** —
  L = r×p cresce linearmente col braccio (10.75 kg·m²/s a 1 m
  per il nostro lancio). È un fatto geometrico banale, non un
  limite fisico particolare.
- "S = Iω si conserva senza coppie esterne": **PROVED** per un
  corpo rigido libero (S = 0.118 kg·m²/s per il pallone pieno,
  I = ⅖mr²). Con Magnus/drag aria c'è coppia esterna: la
  conservazione vale solo per il sistema isolato.

## M18 — Distribuzione dei quadrimomenti

Corrente `N^μ` e tensore `T^μν` come momenti della distribuzione
f: formalizzazione standard (momento zero e primo momento).
L'applicazione al pallone resta **MODELLO** — la slide lo dichiara.

## Esito blocco

| Etichetta | Esito |
|-----------|-------|
| M10 campionamento | CORRETTO (descrittivo) |
| M11 modello dinamico | STANDARD + k libero → CONDITIONAL |
| M12 Magnus | FORMULA CORRETTA, k da misurare, forma lineare approssimata |
| M13 impulso | PROVED |
| M17 momento angolare | PROVED con precisazione (solo sistema isolato) |
| M18 quadrimomenti | FORMALIZZABILE, applicazione = modello |
