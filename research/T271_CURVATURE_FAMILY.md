# T271 — Curvatura discreta della famiglia politopale

**Stato:** `PASS_CURVATURE_FAMILY_AUDIT`.
**Branch:** `research/devin-t271-curvature-family` · **Base:** `research/devin-t269-c60-invariant-triangulation` · **Collegamenti:** #1608 (T269), #1605 (T266), #1603 (T264), issue #398.

## 1. Deficit angolari per vertice (da incidenze reali)

| Solido | Config. vertice | Vertici | δ_v | Totale |
|---|---|---:|---:|---:|
| Ottaedro O | 3.3.3.3 | 6 | 120° | 720° |
| Icosaedro I | 3.3.3.3.3 | 12 | 60° | 720° |
| Cubottaedro CO | 3.3.4.4 | 12 | 60° | 720° |
| Rombicubottaedro RCO | 3.4.4.4 | 24 | 30° | 720° |
| Snub cube SC | 3.3.3.3.4 | 24 | 30° | 720° |
| C60 | 5.6.6 | 60 | 12° | 720° |

Tutti i deficit calcolati dalle incidenze faccia–vertice effettive (angoli interni delle facce piane), non da analogie con solidi regolari. Gauss–Bonnet: `Σδ = 720° = 4π` per tutti (residuo < 1e-8).

**Nota su SC**: coordinate esatte con la costante tribonacci `t³=t²+t+1` (radice reale); facce estratte per inviluppo convesso con fusione di faccette complanari → 6 quadrati + 32 triangoli, configurazione `3.3.3.3.4` verificata.

**Nota su RCO**: vertici = permutazioni di `(±1, ±1, ±(1+√2))`; 8 triangoli + 18 quadrati via hull.

## 2. Identità di ridistribuzione

`6·120° = 12·60° = 24·30° = 60·12° = 720°` verificata sui dati calcolati. **È un fatto di contabilità Gauss–Bonnet, non una mappa geometrica**: non implica trasformazioni fra solidi (v. certificati di incidenza T265).

## 3. Conservazione di curvatura nella suddivisione baricentrica (T269)

Ricalcolo intrinseco dei deficit sul complesso di 182 vertici:

- 60 vertici originali: δ = 12° (errore max ~3e-14°);
- 90 punti medi spigoli: δ ≈ 0 (max ~5e-14°);
- 32 centroidi facce: δ ≈ 0 (max ~1e-13°);
- totale: 720° (residuo ~7e-16).

**La curvatura resta sui 60 vertici originali; i punti di Steiner sono intrinsecamente piatti.** I 182 vertici non sono 182 nuovi difetti fisici.

## 4. Angoli diedrali interni (firma)

| Solido | diedrali interni (min–max) |
|---|---|
| O | 109.47° |
| I | 138.19° |
| CO | 125.26° |
| RCO | 135.00°–144.74° |
| SC | 142.98°–153.23° |
| C60 | 138.19°–142.62° |

## 5. OPEN

- **Jessen icosahedron**:complesso non convesso senza incidenza certificata in questo audit → deficit `OPEN` (non inferiti dall'icosaedro convesso).
- Olonomia/trasporto: demandata a **T272**.
- Olonomia olomorfa/bundle: demandata a **T274**.

## Etichette

`NUMERIC_CERTIFICATE` deficit e diedrali; `EXACT_CERTIFICATE` totali Gauss–Bonnet e identità di ridistribuzione; `NUMERIC_CERTIFICATE` conservazione baricentrica; `OPEN` Jessen.

## Riproduzione

```bash
PYTHONPATH=. python3 scripts/audits/t271_polyhedral_curvature_family.py --output research/T271_CURVATURE_FAMILY.json
PYTHONPATH=. python3 -m unittest tests.test_t271_polyhedral_curvature_family -v
```
