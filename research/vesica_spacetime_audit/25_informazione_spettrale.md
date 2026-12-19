# Informazione spettrale e ideal observer — PR #1371

Script: `scripts/audit_spectral_information.py` →
`audits/SPECTRAL_INFORMATION.json`.

## Metamerismo dimostrato esattamente

Due spettri **diversi** (differenza L2 non nulla) producono
**esattamente** le stesse eccitazioni LMS (differenza
delle cone-response = 0.0). La costruzione usa il
kernel della matrice di sensibilità (nullità 78 su 81
dimensioni spettrali).

## Budget informativo per stadio

| Stadio | Informazione spettrale superstite |
|--------|-----------------------------------|
| Luce → coni | 3/81 dimensioni (3.7%); 78 dof metametrici |
| Coni → immagini | **zero** — solo geometria sopravvive |
| Immagini → fusione | diff spettrale binoculare persa |
| Immagini → Q6 | 3 bit/occhio; nessuna informazione spettrale |

## Verdetto

**Q6 trasporta informazione geometrica e di disparità,
non spettrale.** Il metamerismo non è un difetto
dell'audit: è una proprietà strutturale della visione
tricromatica — l'ideal observer (Geisler) può
discriminare gli spettri solo attraverso lo spazio
3-dimensionale dei coni.

Questo chiude il quadro: la catena `luce → Q6` preserva
la **struttura spaziale e binoculare**, mentre il contenuto
spettrale si tronca ai coni — esattamente come nella
visione reale.
