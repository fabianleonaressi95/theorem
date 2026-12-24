# T264 — Extended Jitterbug atlas: configurazioni, difetti, stato delle mappe

**Stato:** `PASS_ATLAS_COUNTS_DEBTS_OPEN_MAPS` — conteggi e difetti certificati solo dove il complesso è costruito esplicitamente; mappe e moto continuo `OPEN`.
**Branch:** `research/devin-t264-extended-jitterbug-atlas` · **Base:** `main` · **Collegamenti:** #1597 (T257-GEO, non modificato), #1602 (T263), issue #398, T262.

## Scope corretto

T263 copre solo il ramo Gray–Stachel. T264 registra l'Extended Jitterbug completo come proposta geometrica (ricostruzione In2Infinity): **non** è dimostrato che tutti e cinque i solidi appartengano a un'unica trasformazione cinematica continua.

- Sequenza estesa: `O → I → CO → SC → RCO`
- Ramo classico separato: `CO → I(Jessen) → O` — l'icosaedro di Jessen è **non convesso** e non coincide con l'icosaedro convesso.
- SC ha **due chiralità**; le sfere IN/MID/OUT sono livelli radiali, non fasi temporali; la rotazione `22.5°` resta da verificare cinematicamente.

## Configurazioni registrate

| Config | V | E | F | Euler | Facce | Carica Frank | Stato difetti |
|---|---|---|---|---|---|---|---|
| Ottaedro O | 6 | 12 | 8 | 2 | 8△ | `4π` (6×`2π/3`) | NUMERIC_EXACT |
| Icosaedro I | 12 | 30 | 20 | 2 | 20△ | `4π` (12×`π/3`) | NUMERIC_EXACT |
| Cubottaedro CO | 12 | 24 | 14 | 2 | 8△+6□ | `4π` (12×`π/3`) | NUMERIC_EXACT |
| Snub cube SC | 24 | 60 | 38 | 2 | 6□+32△ | — | OPEN (completo incidenza) |
| Rombicubottaedro RCO | 24 | 48 | 26 | 2 | 8△+18□ | — | OPEN (completo incidenza) |
| Jessen I | 12 | 30 | 20 | 2 | 20△ non convesso | — | OPEN (verifica sorgente) |

## Osservazioni sui difetti

- O, I, CO soddisfano Gauss–Bonnet con carica totale `4π` esatta.
- La distribuzione cambia: O concentra `2π/3` su 6 vertici; I e CO distribuiscono `π/3` su 12 vertici — coerenza con la fusione di difetti opposti nel passaggio "gli spigoli si accoppiano".
- Suddivisione dei quadrati in triangoli (rombo→2△): la somma degli angoli per vertice è invariante — la suddivisione da sola non crea difetti, come atteso.
- Il campo Frank del complesso di 8 pannelli Stachel (T263: carica `16π`, coordinazione 2) non è una sfera chiusa: la carica in eccesso deve essere assorbita dal complesso raffinito — candidato, non teorema.

## Etichette epistemiche

`EXACT_CERTIFICATE` per conteggi/Eulero; `NUMERIC_EXACT_FORMULA` per difetti O/I/CO; `OPEN` per difetti SC/RCO/Jessen, moto continuo esteso, mappe fra configurazioni, trasporto chirale, monodromia Jessen, rotazione 22.5°, immersione Q6/Möbius/Anti-Twin.

## Riproduzione

```bash
PYTHONPATH=. python3 scripts/audits/t264_extended_jitterbug_atlas.py --output research/T264_EXTENDED_JITTERBUG_ATLAS.json
PYTHONPATH=. python3 -m unittest tests.test_t264_extended_jitterbug_atlas -v
```

## Prossimi passi (T265/T266)

- T265: campo di difetti unificato — mappe esplicite fra triangolazioni (suddivisioni, fusioni, flip di diagonali) e circuiti Frank/Burgers.
- T266: immersione nel Q6/complesso cubico e confronto con Möbius/Anti-Twin.
