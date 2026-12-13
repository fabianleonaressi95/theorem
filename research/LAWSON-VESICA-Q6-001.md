# LAWSON-VESICA-Q6-001 — Superfici di Lawson come candidato strutturale per la golatura

**Stato**: ipotesi geometrica; nessuna identificazione dimostrata.
**Collegamento**: issue #1332; TCREST-VESICA-001;
SOLAR-CIRCLE-CHAIN-001; PSU–Anti-Twin.

## Oggetto matematico (PROVED — letteratura)

Le superfici di Lawson `ξ_{m,k} ⊂ S³` (Lawson 1970):

- superfici **minime** compatte e embedded nella 3-sfera;
- **genere g = m·k** (attenzione: esiste la convenzione
  alternativa `ξ_{m−1,k−1}` di genere `(m−1)(k−1)` — verificare
  sempre);
- gruppo di simmetrie ⊇ `ℤ_{m+1} × ℤ_{k+1}`;
- `ξ_{m,k} ≅ ξ_{k,m}`; `ξ_{1,1}` = toro di Clifford (genere 1);
- per `k` grande: desingularizzazione di `m+1` grandi sfere
  incidenti lungo un equatore comune a angoli uguali.

Costruzione: soluzione di Plateau per un poligono geodetico su
due grandi cerchi ortogonali, poi **riflessioni ripetute** lungo i
bordo geodetici.

## Corrispondenza candidata (OPEN)

| Vesica / nostro modello | Superficie di Lawson | Ipotesi Q6/PSU |
|---|---|---|
| Due regioni circolari | Pezzi di superficie riflessi | fogli PSU e Anti-Twin |
| Intersezione comune (lente) | Curve di raccordo | golatura condivisa |
| Asse di simmetria | Trasformazioni involutive | dualità |
| Simmetrie ℤ_{m+1}×ℤ_{k+1} | gruppo finito | Q6 = T×T (64 stati) |

La golatura `l=0` di TCREST-VESICA-001 è candidata a essere
realizzata dalle curve fisse delle involuzioni, **non** da un
wormhole: serve metrica dinamica + equazioni di campo.

## Test matematico richiesto

Ricostruire la figura come intersezione di due superfici o sfere
simmetriche, calcolare l'intersezione, verificare se la golatura
conserva le simmetrie richieste da Q6:

1. Generare due copie di una superficie/sezione con simmetria di
   riflessione e calcolarne l'intersezione numerica.
2. Estrarre la curva di intersezione: genere atteso, numero di
   componenti, simmetrie residue.
3. Verificare se il gruppo di simmetria dell'intersezione è
   compatibile con `T×T` (8×8) o un suo quoziente.
4. Misurare area e curvatura media della gola vs. sezione centrale
   della vesica euclidea.

## Ponte differenziale (candidato)

Il metodo **DPW** (Dorfmeister–Pedit–Wu) descrive le superfici a
curvatura media costante tramite potenziale olomorfo e curva
spettrale (CANON-DIF-062). È un possibile collegamento con il
formale di Cartan/connessioni del programma Q6 — ma la connessione
spettrale non è la connessione metrica: non confonderle.

## Cosa non è dimostrato

- che la golatura PSU–Anti-Twin sia una superficie di Lawson;
- che le 64 configurazioni Q6 realizzino il gruppo di simmetria;
- che l'intersezione di due copie produca la struttura `1+7+7+49`.

Tutto ciò è da verificare con calcoli, non da assumere.
