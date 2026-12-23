# Zeckendorf non-tautologico: codifica (a,b) → stringhe Fibonacci — PR #1365

Script: `scripts/audit_zeckendorf_nontautological.py` →
`audits/ZECKENDORF_NONTAUTOLOGICAL.json`.

## Costruzione

Ogni `a ∈ {0..7}` → la sua rappresentazione di Zeckendorf
(unica, senza 1 consecutivi); la coppia `(a,b)` →
`reverse(Z(a)) | reverse(Z(b))`. Iniettività **garantita per
costruzione** (rappresentazione unica + separatore esplicito).

## Risultati onesti

- **NON tautologica**: la struttura di bit non collassa su
  `φ(a,b)=8a+b` — il codice è genuinamente diverso dalla
  codifica posizionale.
- **NON settoriale**: le lunghezze dei codeword si
  sovrappongono fra settori (1, 7_L, 7_R, 49); il peso di
  Zeckendorf non è un invariante di settore — confermato
  anche in PR #1360.
- **NON compatibile col law di gruppo**: XOR sulle stringhe ≠
  addizione in Z₆₄ (l'ostruzione degli esponenti 2 vs 64
  resta).

## Stato M8

Esiste una codifica iniettiva non tautologica. Una codifica
che rispetti la legge di gruppo O la partizione in settori
resta **OPEN** — il problema è ora formulato con ostruzioni
precise (esponenti, non invarianza di peso) invece di analogie.
