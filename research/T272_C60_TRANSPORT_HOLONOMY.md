# T272 — Trasporto, olonomia e lift quaternionico su C60

**Stato:** `PASS_C60_TRANSPORT_HOLONOMY`.
**Branch:** `research/devin-t272-c60-holonomy` · **Base:** `research/devin-t271-curvature-family` · **Collegamenti:** #1610 (T271), #1608 (T269), #1605 (T266), issue #398.

## Modello

Trasporto parallelo discreto sulla superficie politopale: attraversando uno spigolo si ruota il piano tangente attorno all'asse dello spigolo dell'angolo fra le normali delle due facce. L'olonomia di un circuito chiuso = prodotto ordinato delle rotazioni di attraversamento (SO(3)); il lift SU(2) = prodotto dei quaternion unitari; il segno Z2 = segno del prodotto rispetto al lift canonico dell'elemento SO(3).

## Risultati

### Circuiti di vertice (60)
- 3 attraversamenti ciascuno; olonomia SO(3) = rotazione di **12° = π/15** (= deficit del vertice) per tutti i 60 vertici; errore massimo ~8e-16.
- Segno Z2: `+1` su tutti.

### Circuiti pentagonali (12)
- Costruzione: anello dei 5 esagoni adiacenti al pentagono, attraversamento dei 5 spigoli "spi"; racchiude esattamente i 5 vertici del pentagono → curvatura racchiusa `5·π/15 = π/3 = 60°`.
- Olonomia SO(3) = rotazione di **60°** per tutti i 12 pentagoni; errore ~2e-16.
- Lift SU(2): rotazione proiettata 60° (angolo quaternion 30°); **segno Z2 = +1 su tutti**.

### Nota sull'asse olonomo
L'angolo è l'invariante canonico (= curvatura racchiusa, Gauss–Bonnet). L'asse della rotazione dipende dalla scelta del framing nel punto-cono (stabilizzatore banale in I); riportato come dato numerico, non certificato come direzione radiale. Verificato su ottaedro e cubo: l'angolo riproduce sempre il deficit, l'asse varia con il framing.

## Interpretazione

- La rete pentagonale di C60 è una rete di difetti Frank con carica elementare π/15 per vertice e π/3 per pentagono; l'olonomia misura esattamente la curvatura racchiusa.
- **Monodromia Möbius locale: REFUTED** — tutti i circuiti locali (vertice, pentagono) danno segno Z2 banale. La regola è: segno non banale solo se la curvatura racchiusa ≡ 2π (mod 4π); i circuiti C60 racchiudono π/15 o π/3.
- Il segno spinoriale globale −I richiederebbe un circuito racchiudente 4π: non costruito qui, dichiarato OPEN.
- I 12° non sono una torsione Möbius: sono curvatura angolare intrinseca.

## Etichette

`NUMERIC_MODEL` trasporto ai spigoli; `NUMERIC_CERTIFICATE` angoli di olonomia e segni Z2; `REFUTED` struttura Möbius intrinseca locale; `OPEN` circuiti Burgers e circuito globale 4π.

## Riproduzione

```bash
PYTHONPATH=. python3 scripts/audits/t272_c60_transport_holonomy.py --output research/T272_C60_TRANSPORT_HOLONOMY.json
PYTHONPATH=. python3 -m unittest tests.test_t272_c60_transport_holonomy -v
```
