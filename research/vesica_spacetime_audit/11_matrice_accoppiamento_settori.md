# Matrice di accoppiamento dei settori — PR #1357

Script: `scripts/audit_q6_sector_coupling.py` →
`audits/Q6_SECTOR_COUPLING.json`.

Per ogni coppia di settori (A,B) ∈ {1, 7_L, 7_R, 49}² e ogni
settore di uscita C è stata calcolata la mappa bilineare

```
(f,g) ↦ P_C( (P_A f)·(P_B g) )     (prodotto puntuale)
```

con basi esplicite dei sottospazi settoriali (dim 1,7,7,49) e
proiettori ANOVA esatti. **Ogni canale non nullo ha rango
pieno** (rango = dimensione del settore di uscita).

## Tabella di selezione

| A × B | Canali di uscita | Rango |
|-------|------------------|-------|
| 1 × A | → A | pieno |
| 7_L × 7_L | → **{1, 7_L}** | pieno |
| 7_R × 7_R | → **{1, 7_R}** | pieno |
| 7_L × 7_R | → **{49}** | 49/49 pieno |
| 7_L × 49 | → **{7_R, 49}** | pieno |
| 7_R × 49 | → **{7_L, 49}** | pieno |
| 49 × 49 | → **{1, 7_L, 7_R, 49}** | pieno |

Tutti gli altri canali sono **identicamente nulli**.

## Lettura strutturale

- **1 agisce come unità**: il prodotto con il settore costante
  non cambia settore.
- **7_L × 7_R → solo 49**: il prodotto di due effetti principali
  di fattori diversi atterra *interamente* nel settore misto.
  Non produce costante né effetti marginali — è il canale
  puramente interattivo.
- **7_L × 7_L → {1, 7_L}**: il quadrato di un effetto L resta
  nell'anello delle funzioni di L (coerente con la struttura
  tensoriale del singolo fattore).
- **7 × 49 → {altro 7, 49}**: moltiplicare un effetto L per
  un'interazione produce una *controparte R* — il termine
  `(Δf)(Δg)` del Leibniz attorto ha esattamente questa
  struttura di fuga settoriale.
- **49 × 49 → tutto**: l'interazione completa si diffonde su
  tutti i quattro settori.

## Confronto con la tabella difetto di #1355

I canali del prodotto coincidono con i settori occupati dal
difetto `(Δf)(Δg)` di #1355 (7_L×7_L→{1,7_L}, 7_L×49→{49,7_R},
49×49→tutti): la regola attorta di Leibniz eredita la stessa
algebra di selezione del prodotto puntuale.

## Esito

La decomposizione 1+7+7+49 non è solo una somma ortogonale:
è un'**algebra di selezione** per il prodotto puntuale, con
regole di propagazione esatte e tutti i canali aperti a rango
massimo. Questo è l'oggetto matematico autonomo richiesto:
la matrice di accoppiamento è ora certificata.
