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

## Due stati cinematici → vesica → Lawson

Costruzione candidata: due configurazioni di un oggetto esteso
(pallone di raggio `R`) in due istanti `t₁,t₂` danno due sfere
occupate `B₁,B₂` con centri `C₁=x(t₁)`, `C₂=x(t₂)`.

- Intersezione non vuota: `|C₂−C₁| < 2R` (sfere in ℝ³).
- **Vesica classica**: `|C₂−C₁| = R` esatto.
- Separazione dei centri legata al momento:
  `C₂−C₁ = ∫ c²p(t)/E(t) dt`.
- Non è il pallone che occupa due posizioni: è un'intersezione
  fra configurazioni confrontate.

**Passaggio a S³ (verificato)**: in `S³ ⊂ ℝ⁴` due grandi sfere
(intersezioni con iperpiani) si intersecano lungo una **grande
circonferenza** — il sotto-spazio comune ha dimensione 2, quindi
la intersezione è `S¹` (verifica numerica: SVD dei due normali,
`dim U₁∩U₂ = 2`). La "lente" di ℝ³ diventa una **circonferenza di
incrocio** in S³.

Questo è esattamente il punto di aggancio con Lawson: le `ξ_{m,k}`
sono desingularizzazioni di `m+1` grandi sfere incidenti lungo un
equatore comune. La golatura `l=0` candidata non è una lente
euclidea ma la curva di incrocio `S¹` residue dopo la
risoluzione delle singolarità.

## Cosa non è dimostrato

- che la golatura PSU–Anti-Twin sia una superficie di Lawson;
- che le 64 configurazioni Q6 realizzino il gruppo di simmetria;
- che l'intersezione di due copie produca la struttura `1+7+7+49`.

Tutto ciò è da verificare con calcoli, non da assumere.
