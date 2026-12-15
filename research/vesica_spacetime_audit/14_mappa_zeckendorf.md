# Mappa Zeckendorf stato→intero — PR #1360

Script: `scripts/audit_q6_zeckendorf_map.py` →
`audits/Q6_ZECKENDORF_MAP.json`.

## Il fatto di conteggio

Stringhe binarie di lunghezza L senza 1 consecutivi: `a(L)=F_{L+2}`.
Per L=4: **F₆ = 8 = |T|** — le 8 stringhe valide valutano
biiettivamente su {0,…,7} con pesi {1,2,3,5}. Corrispondenza
esatta, ma va usata senza tautologie.

## Il risultato onesto

**Tautologia scoperta**: assegnare a ogni stato trigramma la
stringa il cui *valore* Zeckendorf è l'indice dello stato
rende la mappa identità — `phi_Z(a,b) = 8a+b` è la semplice
codifica posizionale binaria. La variante lessicografica
(V′ = {0,5,3,2,7,1,6,4}, una vera permutazione) conferma che
la struttura a settori non dipende da Zeckendorf.

**Il vero finding — ombra posizionale dei settori**: sotto
`n = 8a+b` la partizione di deviazione ha un'ombra aritmetica
esatta:

| Settore | Immagine |
|---------|----------|
| 1 | {0} |
| 7_R | {1,…,7} |
| 7_L | {8,16,24,32,40,48,56} — multipli di 8 |
| 49 | non-multipli di 8 in 8..63 |

Regola: `b=0 ⟺ 8|n` (secondo fattore al riferimento),
`a=0 ⟺ n<8` (primo fattore al riferimento). È una proprietà di
**qualunque** codifica prodotto `8f(a)+g(b)`, non specifica di
Zeckendorf — ma è presentabile come ombra aritmetica esatta
della partizione.

## Ostruzioni certificate

- **Peso di Zeckendorf non è invariante di settore**: i pesi
  1–4 si distribuiscono su tutti e quattro i settori.
- **XOR vs addizione intera**: incompatibile — F₂³ ha esponente
  2, Z₆₄ esponente 64; nessun omomorfismo esiste; solo hit
  parziali (~caso).
- **Nessun codice Zeckendorf a stringa singola per T×T**:
  nessun numero di Fibonacci vale 64.

## Esito M8

La mappa iniettiva esplicita **esiste** (posizionale). Una
codifica canonica di tipo Zeckendorf che rispetti la legge di
gruppo o la partizione settoriale in modo non banale resta
**OPEN** — il problema è ora formulato con precisione: qualunque
candidato deve superare le due ostruzioni certificate sopra.
