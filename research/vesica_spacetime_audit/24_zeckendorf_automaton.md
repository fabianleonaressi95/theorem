# Zeckendorf come automa per Q6 — PR #1370

Script: `scripts/audit_zeckendorf_automaton.py` →
`audits/ZECKENDORF_AUTOMATON.json`.

## Domanda

Le 8 zone ciclopiche (F₆=8 stringhe Fibonacci di lunghezza
4 senza 1 consecutivi) possono essere attraversate da un
**trasduttore a stati finiti** che preservi la struttura
di gruppo di Q6 = T×T?

## Test di influenza

Per input che differiscono solo nell'ultimo bit, la
propagazione verso sinistra nella stringa di output è
**massima (6 posizioni)**: un flip minimo cambia
completamente la rappresentazione di Zeckendorf del
risultato.

## Verdetto onesto

- La codifica **value-based** di Zeckendorf **non**
  preserva la legge di gruppo — coerente con
  l'ostruzione degli esponenti di #1365 (F₂³ vs Z₆₄).
- L'addizione in base Fibonacci è classicamente
  **non automatica**: il carry propaga senza bound.
- L'automa cercato sarebbe un **recoder** (traduttore
  fra codifiche), non un preservatore di legge.

## Alternative ancora aperte

1. Una codifica *diversa* dalle stringhe value-based
   potrebbe rendere l'operazione finite-state — OPEN.
2. Accettare che la legge di gruppo viva sulle etichette
   F₂⁶ e che l'automa lavori solo sulla presentazione
   percettiva — la formulazione più promettente.
3. La domanda corretta potrebbe essere: esiste una
   codifica delle 8 zone per cui il trasduttore è
   finito **e** i settori ANOVA sono union di classi
   di equivalenza dell'automa?

## Stato M8 aggiornato

NO-GO per la codifica canonica; OPEN per codifiche
alternative. Il problema è ora netto: trovare una
rappresentazione delle 8 zone ciclopiche per cui
l'operazione di gruppo è riconoscibile da automa a
stati finiti.
