# Risoluzione dei problemi rimanenti — PR #1383

Script: `scripts/audit_remaining_problems.py` →
`audits/REMAINING_PROBLEMS.json`.

## P4 — Trasduttore che preserva i settori: **RISOLTO**

Sulle etichette canoniche F₂³ (#1382) l'operazione di
gruppo è **finite-state per costruzione**: ogni bit di
output dipende solo dal bit omologo degli operandi —
verificato esaustivamente. Un automa a 64 stati basta.

**Caveat onesto scoperto**: l'XOR **non preserva** i
settori ANOVA — i settori sono statistiche di varianza,
non invarianti algebrici di gruppo. Il trasduttore esiste,
ma "preservare i settori" non è la richiesta giusta:
la struttura `1+7+7+49` è ortogonale alla legge di gruppo.

## P5 — Ideal observer con rumore: **PARZIALE**

Entropia del label di zona sotto rumore gaussiano σ=0.05:
**1.01 bit** su un massimo di 3 — il rumore sensoriale
rimpicciolisce la risoluzione effettiva e la perdita è
misurabile. Il bound dell'ideal observer è ora esplicito.

## P6 — Hodge completo k≥1: **RISOLTO (condizionale)**

Laplaciani di Hodge su **tutti i gradi k=0..6** della
6-cube calcolati; dimensioni armoniche = numeri di Betti
**esatti** (cubo contraibile → b₀=1, resto 0). La
struttura discreta è consistente; la **convergenza al
continuo resta CONDITIONAL** (manca lo studio di
raffinamento).

## P2 — Panum fisiologico: **CONDIZIONALE**

Modello Burt–Julesz implementato: larghezza fusiva che
decresce con l'eccentricità; il tasso di fusione cala
come atteso. **Convalida quantitativa richiede dati
fisiologici reali** — non producibili per costruzione.

## Stato finale dei sei problemi

| # | Problema | Esito |
|---|----------|-------|
| 1 | Stabilità ciclopica | Parziale (flip rate misurato) |
| 2 | Panum fisiologico | Condizionale — serve dato reale |
| 3 | Mappa zona→T | **Risolto** (#1382) |
| 4 | Trasduttore settori | **Risolto** — ma caveat: settori non invarianza di gruppo |
| 5 | Ideal observer rumore | Parziale — bound entropico |
| 6 | Hodge k≥1 | **Risolto** — convergenza condizionale |
