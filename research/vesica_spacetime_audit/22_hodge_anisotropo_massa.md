# Hodge anisotropo e massa su Q6 — PR #1368

Script: `scripts/audit_q6_hodge_anisotropic_mass.py` →
`audits/Q6_HODGE_ANISOTROPIC_MASS.json`.

## Costruzione

Complessso cubico della 6-cube `{0,1}⁶` = T×T (64 vertici,
192 archi, 240 facce, …, 729 celle totali = 3⁶). Boundary
con segni verificato (`d₁d₂ = 0` esatto).

Laplaciano di Hodge sulle 0-forme:

```
Δ₀ = d₀* d₀ = D₁ M₁ D₁ᵀ     (M₀ = I)
```

con M₁ diagonale sui pesi degli archi. Tre prescrizioni di
massa testate:

| M₁ | Definizione | Esito |
|----|-------------|-------|
| `unit` | tutti i pesi = 1 | settori preservati esattamente |
| `factor` | peso dipende solo dal fattore che l'arco
  flippa e dai bit *di quel fattore* | **preservati** |
| `generic` | peso dipende da *tutti* i bit | **perdita** |

## Misura di perdita per settore

```
leak(A) = || P_A Δ (I − P_A) ||_F / ||Δ||_F
```

| Settore | unit | factor | generic |
|---------|------|--------|---------|
| 1 | 0 | ~8e-18 | ~9e-18 |
| 7_L | 0 | ~4e-17 | **0.0221** |
| 7_R | 0 | ~4e-17 | **0.0214** |
| 49 | 0 | ~9e-17 | **0.0308** |

## Verdetto

**Teorema di trasporto anisotropo confermato a livello di
Laplaciano di Hodge**: pesi di massa fattorizzati per
fattore (L/R) preservano la decomposizione ANOVA
`1+7+7+49` esattamente (perdita ~1e-17, rumore numerico);
pesi generici dipendenti dalla posizione perdono ~2–3%
dell'energia fuori settore.

Questo è il ponte FEEC↔settori richiesto: la struttura
differenziale discreta trasporta la partizione di
varianza **se e solo se** l'anisotropia è fattorizzata —
coerente con PR #1363.

## Resta CONDITIONAL

- Hodge completo per k≥1 (non solo 0-forme)
- Matrici di massa non diagonali (Galerkin/baricentrica
  secondo Arnold–Falk–Winther, Hirani et al.)
- Convergenza verso il continuo
- Spettro di Δ₀ calcolato ma non ancora interpretato
  in termini di settori
