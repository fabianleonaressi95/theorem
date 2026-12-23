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
- **Monodromia Möbius locale: non rilevata nei circuiti testati** — i circuiti di vertice e pentagonali esaminati danno segno Z2 banale. Questo risultato è limitato alla famiglia di circuiti e al trasporto discreto implementati; non confuta una struttura Möbius globale o un'estensione non orientabile.
- Il segno spinoriale globale −I richiederebbe un circuito racchiudente 4π: non costruito qui, dichiarato OPEN.
- I 12° non sono una torsione Möbius: sono curvatura angolare intrinseca.

## Etichette

`NUMERIC_MODEL` trasporto agli spigoli; `NUMERIC_CERTIFICATE` angoli di olonomia e segni Z2; `NUMERIC_CERTIFICATE` assenza di lift Z2 non banale nei circuiti locali testati; `OPEN` circuiti Burgers, monodromia globale ed estensioni non orientabili.
- **Monodromia Z2 non banale: non rilevata** sui circuiti locali testati (vertici, pentagoni) sotto il trasporto discreto scelto. Regola: segno non banale solo se la curvatura racchiusa ≡ 2π (mod 4π); i circuiti C60 racchiudono π/15 o π/3.
- **Correzione T272-R**: la curvatura totale 4π **non** produce olonomia −I. Identità spinoriali verificata: `q(2π)=−1`, `q(4π)=+1`; un circuito che racchiude 2π darebbe −1, uno che racchiude 4π (tutta la sfera C60) darebbe +1. La monodromia globale e le estensioni non orientabili restano OPEN.
- I 12° non sono una torsione Möbius: sono curvatura angolare intrinseca.

## Revisione T272-R

- Identità spinoriali `q(2π)=−1`, `q(4π)=+1` certificate numerico.
- Olonomia canonica = classe di coniugio SO(3) + angolo; asse dipendente dal framing (report-only).
- Covarianza di gauge: spostamento del punto base nel circuito → deriva angolo 0.0, deriva segno Z2 0.0.
- Circuito inverso: errore SO(3) ~1e-16, errore SU(2) ~4e-17.
- Nota onesta: la somma naïve degli angoli diedrali firmati **non** telescopica al deficit (il gruppo strutturale U(1) agisce nei piani tangenti delle singole facce); dati registrati come esplorativi.

## Etichette

`NUMERIC_MODEL` trasporto ai spigoli; `NUMERIC_CERTIFICATE` angoli di olonomia e segni Z2; `NUMERIC_CERTIFICATE` identità spinoriali, covarianza di gauge, circuito inverso; `OPEN` monodromia Z2 globale e circuiti Burgers; nessuna pretesa di struttura Möbius intrinseca.

## Riproduzione

```bash
PYTHONPATH=. python3 scripts/audits/t272_c60_transport_holonomy.py --output research/T272_C60_TRANSPORT_HOLONOMY.json
PYTHONPATH=. python3 -m unittest tests.test_t272_c60_transport_holonomy -v
```
