# Verifica Fibonacci–Q6 — M8

Script: `scripts/audit_spacetime_fibonacci_q6.py` →
`audits/SPACETIME_FIBONACCI_Q6.json`.

## T1 — Cosa sono davvero G_F e G_Z

**EXACT**: in [1,13], `G_F = {1,2,3,5,8,13}` è esattamente l'insieme
degli interi con rappresentazione di **Zeckendorf a un termine solo**
(i numeri di Fibonacci), e `G_Z = {4,6,7,9,10,11,12}` quelli a
**più termini**. La partizione del deck è una reformulazione del
teorema di Zeckendorf, non un dato nuovo — il che è corretto e va
riconosciuto come tale.

## T2 — Test delle corrispondenze candidate

- **T2a**: |G_F| = 6 = dim Q6 e |G_Z| = 7 = dimensione di ogni
  settore 7 di 1+7+7+49. Coincidenza di conteggi: necessaria,
  non sufficiente.
- **T2b**: nessuno split di {0..63} basato su peso Zeckendorf o
  su Fibonacci "piccoli" ({1,2,3,5}) vs "grandi" riproduce
  {1,7,7,49}. (Incidentale: solo 7 interi su 64 hanno firma
  interamente in {1,2,3,5} — di nuovo solo un conteggio.)
- **T2c**: indicizzando i trigrammi 1..8, il peso Zeckendorf
  ripartisce {5 stati peso 1, 3 stati peso 2} — non 1+7.

## T3 — G_F può indicizzare i trigrammi?

Sotto il vincolo di termini non consecutivi, G_F ammette solo
**21 somme distinte (max 20)**: insufficiente a indicizzare
8 stati + riferimento in modo canonico. In ogni caso la scelta
dell'indicizzazione sarebbe arbitraria.

## Esito

**CONDITIONAL → di fatto OPEN.** La slide dice correttamente che
"non è un'identità già provata". La verifica mostra che:

1. il contenuto Fibonacci/Zeckendorf del deck è esatto;
2. l'unico ponte verso Q6 sono le coincidenze numeriche 6 e 7;
3. nessuna mappa canonica esiste finché non viene *proposta
   esplicitamente* (quale stato di T corrisponde a quale numero,
   quale ruolo gioca il riferimento).

Per chiudere M8 serve una proposta di mappa nel testo o in un
lavoro successivo; a quel punto questo script fornisce il banco
di prova.
