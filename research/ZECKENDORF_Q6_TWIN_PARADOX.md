# ZECKENDORF-Q6-TWIN-001 — Codifica discreta del paradosso dei gemelli

**Stato**: programma di ricerca; nessun risultato è PROVED come
codifica discreta. Le componenti fisiche sono standard
(CANON-DIF-043…045), la codifica Zeckendorf è un teorema
classico, la rappresentazione Q6 è OPEN.
**Collegamento**: issue #1332; TCREST-001; BARYCENTER-GRADIENT-001.

## Idea

Usare il **diamante causale** come unità geometrica discreta
(l'area in 1+1 è proporzionale a `c²Δτ²`, invariante Lorentz),
codificare le configurazioni con **Zeckendorf**, e descrivere gli
stati con **Q6 = T×T** (64 configurazioni).

Non si identificano numeri di Fibonacci con tempi fisici: serve
una scala e una regola di quantizzazione dichiarate.

## Componenti

| ID | Componente | Contenuto | Stato |
|---|---|---|---|
| A | Lorentz kernel | boost, coordinate nulle `u=ct+x`, `v=ct−x`, intervalli, `det Λ=1` | PROVED (matematica esatta) |
| B | Twin trajectories | `τ[γ]=∫√(1−v²/c²)dt`, confronto gemelli | PROVED in Minkowski |
| C | Zeckendorf encoder | `N=ΣaᵢFᵢ`, `aᵢaᵢ₊₁=0` | teorema classico; encoder da implementare |
| D | Q6 state engine | 64 stati, `64=1+7+7+49` | OPEN: rappresentazione fisica da dimostrare |

## Invarianti chiave

Coordinate nulle: `u=ct+x`, `v=ct−x`; intervallo
`c²Δτ² = Δu·Δv`. Boost: `u'=e^{−η}u`, `v'=e^{η}v` ⇒
`Δu'Δv' = ΔuΔv`. `det Λ=1` conserva l'area orientata in 1+1.

**Attenzione**: conservare l'area non conserva il tempo proprio di
ogni traiettoria; per il viaggio completo si sommano i tempi
propri dei segmenti, non le aree.

## Test obbligatori (prima versione)

1. Boost di Lorentz: `det Λ = 1` esatto.
2. Invarianza di `Δu·Δv` sotto boost.
3. Ricostruzione esatta del tempo proprio `τ`.
4. Gemelli: stesse traiettorie esterne, tempi propri diversi;
   `τ_terrestre > τ_viaggiatore`.
5. Codifica Zeckendorf senza Fibonacci consecutivi (unicità).
6. Corrispondenza 64 configurazioni Q6 ↔ stati discreti.
7. Conservazione dei **49 modi misti** (`7×7`): non eliminarli.
8. Confronto modello continuo vs discreto con **errore misurato**.

## Esempio esatto: β = 3/5

`v = 3c/5` ⇒ `γ = 5/4`, `√(1−β²) = 4/5`, rapidità `e^η = 2`.

Per un tempo coordinato `T`:

```
Δu = 8/5 cT,   Δv = 2/5 cT     (somma = 2cT ✓)
Δu·Δv = 16/25 c²T²
c²Δτ² = ΔuΔv  ⇒  Δτ = 4/5 T
```

Rapporto esatto `√(16/25) = 4/5`. Con scala comune, incrementi
interi `8·2 = 16` (viaggiatore) vs `5·5 = 25` (terrestre): il
rapporto `16/25` restituisce `(4/5)²` — primo esempio di interi
che codificano una relazione relativistica esatta.

**Prossimi β**: `4/5`, poi terne pitagoriche razionali — cercare
una legge discreta comune prima delle geometrie PSU–Anti-Twin.

## Cautela sulla scala

64 stati bastano per un registro finito di configurazioni, **non**
per un tempo illimitato: serve un contatore esterno o una
struttura gerarchica di blocchi Zeckendorf.

## Ipotesi di ricerca

Zeckendorf = codifica gerarchica dei tick relativistici;
Q6 = struttura finita di configurazioni e transizioni.
Da verificare se esiste una rappresentazione che conservi
esattamente la struttura di Lorentz — questo è il risultato da
cercare, non un'assunzione.

## Congettura collegata (OPEN)

`Tempo proprio ↔ radice dell'area causale`:
in 1+1, `A_◇ ∝ c²Δτ²`, quindi `Δτ ∝ √A_◇`.
Valida per il diamante di due eventi temporalmente separati;
per traiettorie spezzate si sommano i segmenti, non le aree.
