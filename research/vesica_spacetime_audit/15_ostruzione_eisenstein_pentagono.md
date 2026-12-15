# Ostruzione Eisenstein–pentagono — PR #1361

Script: `scripts/audit_eisenstein_pentagon_obstruction.py` →
`audits/EISENSTEIN_PENTAGON_OBSTRUCTION.json`.

## Teorema di ostruzione (dimostrato, non solo osservato)

Una mappa che preservi gli invarianti dichiarati tra Z[ω]
(interi di Eisenstein = reticolo triangolare/esoagonale) e il
pentagono regolare (simmetria C₅) **non può esistere**.

### Le prove certificate

1. **Unità di Z[ω]**: {±1, ±ω, ±ω²} — gruppo ciclico **C₆**
   (ω = e^{2πi/3}).
2. **Pentagono**: simmetria rotazionale **C₅** (72°).
3. **Restrizione cristallografica** (verificata
   algebricamente): una rotazione di ordine k preserva un
   reticolo solo se `trace = 2cos(2π/k)` è intero.
   Ordini ammessi: **{1,2,3,4,6}**. Per k=5:
   `2cos72° = (√5−1)/2 ≈ 0.618` — non intero → **vietato**.
   (Il numero aureo stesso è l'ostruzione.)
4. **Simmetria comune**: gcd(6,5)=1 → solo l'identità.
5. **Campi ciclotomici diversi**: Q(ζ₃)=Q(√−3) grado 2 vs
   Q(ζ₅) grado 4 — strutture algebriche distinte.

### Le due ramificazioni corrette

| Oggetto | Simmetria | Campo | Categoria |
|---------|-----------|-------|-----------|
| Eisenstein Z[ω] | C₆ | Q(ζ₃) | reticolo periodico |
| Pentagono | C₅ | Q(ζ₅) | quasicristallo / Z[φ] / A₅ |

### Riformulazione del ponte

Qualunque collegamento Eisenstein–pentagono deve essere:

- una mappa **non simmetria** (es. coincidenze aritmetiche di
  siti, overlapping di modelli — i "multiple planar
  coincidences" della letteratura su Z[ω]), oppure
- **spezzata** nelle due ramificazioni corrette.

Il partner giusto del pentagono è **Z[φ]** (sezione aurea,
tiling di Penrose, simmetria icosaedrica A₅) — non Z[ω].

## Letteratura

- Teorema di restrizione cristallografica (Joyce–Monaghan,
  *Symmetry in Nature*; Senechal, *Quasicrystals and Geometry*)
- Interi di Eisenstein come ring of integers di Q(ζ₃)
- Multiple planar coincidences su Z[ω] (arXiv:math/0511306)
  — unico canale residuo per un ponte non simmetrico
