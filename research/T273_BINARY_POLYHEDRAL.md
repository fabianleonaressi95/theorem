# T273 — Gruppi politopali binari, 600-cell/H4, ponte A4–A5

**Stato:** `PASS_BINARY_POLYHEDRAL_AUDIT`.
**Branch:** `research/devin-t273-binary-polyhedral` · **Base:** `research/devin-t272-c60-holonomy` · **Collegamenti:** #1611 (T272), #1607 (T268), #1605 (T266), issue #398.

## 1. Doppia copertura SU(2)→SO(3)

Quaternion unitari `q=(w,x,y,z)`; `x ↦ qxq⁻¹`; `q` e `−q` danno la stessa rotazione (errore ~1e-16).

## 2. Gruppi binari

| Gruppo | Ordine | Chiusura | Immagine SO(3) | Quoziente | Classi proiettive (elementi/2) |
|---|---:|---|---:|---|---|
| 2T | 24 | ✓ | 12 | A4 | 1, 3, 8 |
| 2O | 48 | ✓ | 24 | S4 | 1, 9(6+3), 8, 6 |
| 2I | 120 | ✓ | 60 | A5 | 1, 15, 20, 24 |

Istogramma ordini grezzi di 2I: `{1:1, 2:1, 3:20, 4:30, 5:24, 6:20, 10:24}` — firma classica del gruppo icosaedrico binario. **Nota**: l'istogramma proiettivo conta ogni classe {q,−q} due volte; i quozienti sono identificati per dimensione immagine e struttura d'ordine, non per azione sull'icosaedro di riferimento (la 2I costruita è una coniugata del 2I standard — dichiarato nel JSON).

## 3. 600-cell e H4

I 120 elementi di 2I **sono** i 120 vertici del 600-cell in ℝ⁴:
- norma unitaria (min=max=1);
- accoppiamento antipodale completo;
- spettri di distanze multiple registrate (8 valori distinti — il 600-cell non è un two-distance set; la regolarità è data dalla chiusura di gruppo, non dal numero di distanze);
- relazione H4: 120 radici = vertici 2I ✓.

**C60 ≠ 600-cell**: dimensioni 3 vs 4, 60 vs 120 vertici; solo il sottogruppo icosaedrico è condiviso. Nessuna identificazione.

## 4. Ponte A4–A5 e pentagonale

- `2T ⊂ 2I` verificato elemento per elemento → proiezione `A4 ⊂ A5`: riproduce **quaternionicamente** il sottogruppo comune di T267.
- `2O ⊄ 2I` (atteso: S4 non si immerge in A5; O∩I = A4 in SO(3)).
- Elementi di **ordine 10** in 2I: 24 — sono i lift binari delle rotazioni C5; `q⁵=−1` proietta a identità. Il sollevamento di I₂(5) ha ordine 20 (gruppo diadico binario).

## 5. Etichette

`NUMERIC_CERTIFICATE`: chiusura, ordini, dimensioni immagine, 600-cell, inclusioni. `OPEN`: arithmetiche esatte in ℚ(√5) (coordinate con φ irrazionali), azione su icosaedro di riferimento dopo allineamento di coniugio, operatore di Dirac discreto (T272-Weitzenböck).

## Riproduzione

```bash
PYTHONPATH=. python3 scripts/audits/t273_binary_polyhedral_groups.py --output research/T273_BINARY_POLYHEDRAL.json
PYTHONPATH=. python3 -m unittest tests.test_t273_binary_polyhedral_groups -v
```
