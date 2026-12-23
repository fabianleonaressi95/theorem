# Corrispondenza 60 vertici ↔ A₅ — M14: COSTRUITA

Script: `scripts/audit_spacetime_c60_a5.py` →
`audits/C60_A5_CORRESPONDENCE.json` + `audits/c60_a5_bijection.csv`.

La slide dichiara «nessuna applicazione tra vertici e rotazioni è
costruita» e il programma di verifica chiede di «dimostrare la
corrispondenza fra i 60 vertici e A₅, o escluderla». **La
corrispondenza esiste ed è stata costruita esplicitamente.**

## Costruzione

1. **A₅** generato come gruppo di rotazioni dell'icosaedro: chiusura
   delle rotazioni 72° (asse 5-fold) e 120° (asse 3-fold) → **60
   matrici**, verificato che permutano i12 vertici icosaedrici.
2. **Icosaedro troncato**: 30 spigoli, vertici a parametrizzazione
   t ≈ 1/3 lungo ogni spigolo → **60 vertici**, spigoli uniformi
   (distanza ai 3 vicini più prossimi costante a ~5e-17).
3. **Azione di A₅ sui 60 vertici**: verificata per tutti i 60
   elementi — libera (nessun elemento non banale fissa un vertice)
   e transitiva (orbita del vertice base = 60). Quindi **regolare**:
   per ogni scelta di vertice base v₀, `g ↦ g·v₀` è una biiezione
   canonica A₅ → V60.
4. **Tabella esplicita**: `audits/c60_a5_bijection.csv` — 60 righe
   (elemento di A₅ → indice vertice).

## Conteggi della slide — verificati

- `1 + 24 + 20 + 15 = 60`: classi per ordine in A₅ = {1:1, 2:15,
  3:20, 5:24} — **esatto**.
- «24 rotazioni di ordine 5 intorno a 6 assi»: 24/4 = 6 assi
  (±72°, ±144° per asse) — **esatto**.
- 12 pentagoni + 20 esagoni, 60 vertici, 90 spigoli, V−E+F=2,
  difetto 12°×60=720° — topologia dell'icosaedro troncato standard.

## Precisazione da aggiungere

In A₅ le 24 rotazioni di ordine 5 formano **due classi coniugate
distinte da 12** (a differenza di S₅, dove sono una classe sola).
La slide le conta insieme: corretto come conteggio, ma se servisse
la struttura coniugata va specificato A₅ vs S₅.

## Esito

| Voce | Esito |
|------|-------|
| Corrispondenza 60↔A₅ | **COSTRUITA** — biiezione esplicita in `c60_a5_bijection.csv` |
| Azione di A₅ sulle configurazioni | ESATTA — regolare, canonica a meno della scelta di v₀ (gauge) |
| Resta | Collegare la biiezione alle sezioni Q6/Fibonacci se si vuole un uso ulteriore |
