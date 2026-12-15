# Verifica del blocco binoculare — M2–M7

Script: `scripts/audit_spacetime_binocular.py` → `audits/SPACETIME_BINOCULAR.json`.
Modello: occhi pinhole in `(±b/2, 0, 0)`, b = 0.065 m, fissazione F a D = 2 m.

## M2 — Disparità e convergenza

- **Convergenza** `θ = 2·arctan(b/2D)`: **EXACT**. Differenza numerica
  6e-15 rad. Vale perché F sta sulla bisetrice del segmento oculare:
  ogni occhio ruota di `arctan((b/2)/D)`.
- **Disparità** `δ = x_L − x_R`: nulla esattamente in F (6.9e-18).
  Legge di profondità verificata: `δ ≈ b·(1/Z_P − 1/D)` con pendenza
  misurata 0.0646 ≈ b (scarto 0.6%), residuo massimo 5.7e-5 su
  Z ∈ [1,5] m — approssimazione lineare corretta.
- **Luogo a δ = 0**: nel modello pinhole simmetrico coincide con il
  **cerchio di Vieth–Müller** per E_L, E_R, F (scarto massimo
  4.4e-16). Conferma la correzione già applicata in
  `vesica_piscis_audit/07`: non è "solo F", è l'orottero; la slide
  è corretta come affermazione locale (δ cresce allontanandosi da F
  lungo la linea di vista) ma il zero-set completo è l'orottero.

## M3 — Dominanza oculare

`w_L(c) + w_R(c) = 1` è una partizione di unità: formalmente coerente.
I valori restano **OPEN-ESPERIMENTO**: nessuna verifica computazionale
possibile senza dati percettivi.

## M4 — Integrazione binoculare

`P(c,t) = w_L·P_L + w_R·P_R`: **EXACT** come combinazione convessa —
ogni miscela resta sul segmento P_L–P_R (errore di ricostruzione
4.4e-16). È una semplificazione dichiarata dalla slide stessa; la
fusione retinica reale (non lineare, dipendente da disparità/contrasto)
è fuori modello.

## M5 — Zernike su disco

Espansione `I = Σ a_nm Z^m_n` standard e corretta come base sul disco.
Resta **non una base 4D** — la slide lo dichiara già.

## M6 — Confronto coefficienti

La metrica di confronto (correlazione a^L vs a^R) è ben definita
ma richiede **immagini reali**: OPEN-ESPERIMENTO.

## M7 — "Sette modi per canale"

Conteggio Noll per ordine radiale n:

| n | modi (incl. ±m) | cumulativo |
|---|-----------------|------------|
| 0 | 1 (piston)      | 1          |
| 1 | 2 (tip/tilt)    | 3          |
| 2 | 3 (defocus+ast) | 6          |
| 3 | 4 (coma+sfera)  | 10         |

Nessun troncamento canonico dà 7: `n≤2` dà 6 (5 senza pistone),
`n≤3` dà 10 (9 senza). **Verdetto**: il "7" non è un taglio Zernike
naturale — coincide con il numero del settore Q6 (1+7+7+49), quindi
è una scelta di modello da giustificare a posteriori, non un fatto
fisiologico. Coerente con la nota di sintesi del deck precedente.

## Esito blocco

| Etichetta | Esito |
|-----------|-------|
| M2 convergenza | PROVED (EXACT) |
| M2 disparità/legge profondità | NUMERIC (linearizzata verificata) |
| M2 orottero | EXACT = Vieth–Müller nel modello pinhole |
| M3 dominanza | OPEN-ESPERIMENTO |
| M4 fusione pesata | EXACT (convessità) |
| M5 Zernike base | STANDARD |
| M6 confronto | OPEN-ESPERIMENTO |
| M7 sette modi | NON GIUSTIFICATO — non è taglio naturale |
