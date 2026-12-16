# Audit di correzione zona→T — PR #1384

Script: `scripts/audit_zone_map_correction.py` →
`audits/ZONE_MAP_CORRECTION.json`.

## Le tre correzioni applicate

### 1. Mappa geometricamente biiettiva — CORRETTO

Il vecchio `idx=(zh%4)*2+v` collassava le 4 bande orizzontali
a 2 (zh%4 perde un bit). La mappa corretta:

```
idx = band*2 + v_sign,  band ∈ {0,1,2,3}
bits = (band_hi, band_lo, v_sign) = F₂³
```

Tutte e 4 le bande di |h| preservate; biiezione genuina
zona↔F₂³.

### 2. Osservazioni binoculari non diagonali — CORRETTO

Prima `zL=zR` (stesse coordinate ciclopiche). Ora ogni
occhio ha le proprie devianze → zone indipendenti:

- **32 stati distinti raggiunti** su 64 possibili
- **35.1% delle coppie off-diagonali** (a≠b) — il prodotto
  T×T è genuinamente esplorato, non solo la diagonale
- istogramma dei settori sulle coppie effettivamente
  raggiunte

### 3. Vera informazione mutua — CORRETTO

Prima: entropia condizionata di un singolo stimolo
(1.01 bit — non era I). Ora: ensemble di 425 stimoli
uniformi + rumore gaussiano, matrice di confusione:

```
I((h,v); Z) = 2.18 bit   (massimo 3)
```

L'ideal observer passa davvero 2.18 bit attraverso la
zone-rule — bound realistico e misurato.

## Panum: la revisione era giusta

Tassi di fusione per eccentricità: **8.0%, 7.0%, 3.6%,
5.5%** — non monotoni (il quarto risale). Il modello
Burt–Julesz semplificato è **inconsistente con i dati
sintetici**; riportato onestamente come tale.

## Stato

La mappa canonica è ora geometricamente onesta: biiettiva,
con osservazioni binoculari reali, e con un bound
informativo vero. I problemi a valle (trasduttore,
fisiologia, Hodge) restano come prima — ma su una base
corretta.
