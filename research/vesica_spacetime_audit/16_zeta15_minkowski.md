# Q6–Eisenstein–Penrose–Cyclotomic: passo A certificato — Z[ζ₁₅] in C⁴

Script: `scripts/audit_zeta15_minkowski.py` →
`audits/ZETA15_MINKOWSKI.json`.

## La strategia (corretta rispetto all'ostruzione #1361)

Non si cerca un omomorfismo C₆→C₅. Si cercano **rappresentazioni
comuni in dimensione superiore**: il campo ciclotomico composto

```
K = Q(ζ₃, ζ₅) = Q(ζ₁₅),   [K:Q] = φ(15) = 8
```

contiene entrambe le simmetrie: ζ₃ = ζ₁₅⁵ (ordine 3, unità C₆
del sottocampo) e ζ₅ = ζ₁₅³ (ordine 5). Verificato
numericamente.

## Certificationi esatte

| Oggetto | Esito |
|---------|-------|
| ordini delle radici | ζ₁₅→15, ζ₃→3, ζ₅→5 **EXACT** |
| gruppo di Galois | (Z/15)* = 8 unità, 4 coppie coniugate → **C⁴** |
| rango del reticolo | 8 (base {1,…,ζ⁷}) in R⁸ |
| covolume | **70.3125 = 2⁻⁴·√1265625** — coincide con la formula Minkowski standard `2^{-r₂}√|disc|` |
| discriminante | 1265625 = 3⁴·5⁶ |
| Q(ζ₃) covolume | √3/2 = 0.866025… **match** |
| Q(√5) covolume | √5 = 2.236067… **match** |

## Cosa questo NON è ancora

- Non è una tassellazione di Penrose costruita.
- Non c'è ancora una proiezione fisicolo/spazio interno.
- Non c'è una mappa verso i 64 stati di Q6.

È **il carrier algebrico certificato** — il passo A del
programma cut-and-project, prima di ogni identificazione.

## Passi successivi (aperti, in ordine)

- **B**: finestra di accettazione (modulo di cut-and-project)
- **C**: scelta del piano fisico fra i 4 embedding complessi
- **D**: modulo quasiperiodico esagonale–pentagonale
- **E**: campionamento finito
- **F**: verifica di compatibilità con Q6/ANOVA
  (settori L/R, regole di accoppiamento #1357, operatori
  d₀,d₁ #1358, simmetrie ciclotomiche)

## Nota epistemica

La promessa della via quasicristallo è corretta: le simmetrie
incompatibili con la periodicità (C₅) possono coesistere in una
struttura aperiodica ottenuta per proiezione da un reticolo
periodico di dimensione superiore — Q(ζ₁₅) fornisce il campo,
C⁴ la rappresentazione. La compatibilità con Q6 resta da
dimostrare, non presupposta.
