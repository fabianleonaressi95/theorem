# Dinamica del pallone: modello ODE progressivo B0–B4 — PR #1387

Script: `scripts/audit_ball_dynamics.py` →
`audits/BALL_DYNAMICS.json`.

## Modello

```
m·r̈ = m·g + F_D + F_M (+ collision)
F_D = -k_d·|v|·v        (drag quadratico, k_d = ½ρC_dA)
F_M = S·(ω×v)           (Magnus, S = ½ρC_lAR²)
```

Integrazione RK4, dt=1ms, pallone da tennis
(m=57g, R=33mm, ρ=1.225).

## Risultati per stadio

| Stadio | Verifica | Esito |
|--------|----------|-------|
| B0 ballistica | range analitico 42.69m vs numerico 42.70m | errore 3.5e-4; energia conservata a 2e-15 |
| B1 drag | range 42.7→28.95m; decadimento energetico monotono | ✓ |
| B2 Magnus | devianza laterale 7.7mm (sidespin) | ✓ segno corretto |
| B3 spin decay | laterale 5.8mm vs 7.7mm senza decadimento | Magnus svanisce ✓ |
| B4 urto | rapporto restituzione 0.802 ≈ e=0.8; inversione momento | ✓ |

## Hold-out

Due traiettorie indipendenti con gli **stessi parametri
fisici** (nessun fit): A range 25.1m, B range 26.9m +
deviazione laterale 5.9mm — il modello è consistente,
non fittato.

## Il punto per Q6 — onestà

La dinamica qui è **continua**: posizioni, velocità, forze.
Il collegamento con Q6 (posizione→stato, velocità→transizione,
urto→settore) **non è ancora fatto** — è il vero problema
aperto: *come si codifica un'evoluzione continua in una
struttura discreta da 64 stati?*

## Stato issue #764 — problema 1 (pallone)

**MODello ODE B0–B4: COSTRUITO e verificato** contro
riferimenti analitici/numerici. Mancano:
- validazione su dati sperimentali reali di traiettoria
- la mappatura Q6 delle traiettorie (il cuore del problema)
