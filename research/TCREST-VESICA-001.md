# TCREST-VESICA-001 — Compatibilità vesica piscis / struttura causale

**Stato**: teorema candidato **OPEN** — da dimostrare in tre parti.
**Collegamento**: issue #1332; TCREST-001
(`research/TCREST-001-relational-spacetime.md`); CANON-GEO-026…030;
CANON-DIF-057 (diamante causale).

## Idea

La vesica piscis può essere studiata come **struttura di
intersezione** in due realizzazioni diverse:

1. **euclidea**: intersezione di due cerchi (CANON-GEO-026);
2. **causale**: intersezione di due coni di luce in Minkowski —
   il diamante causale / intervallo di Alexandrov
   (CANON-DIF-057).

Minkowski offre una **seconda realizzazione** della struttura di
intersezione della vesica, in cui separazione spaziale e temporale
sono unite dalla causalità. Non si afferma che Minkowski "dimostri"
la vesica: si propone una mappa tra le due geometrie e lo studio
dei loro invarianti.

## Corrispondenza

| Vesica euclidea | Diamante causale (Minkowski) |
|---|---|
| due centri | due eventi `A,B` |
| due circonferenze | due coni luminosi |
| intersezione dei cerchi | `J⁺(A) ∩ J⁻(B)` |
| lente | diamante causale |
| raggio `R` | scala temporale `cT` |
| sezione centrale | sezione spaziale massima |

Esempio: `A=(−T/2,0,0,0)`, `B=(T/2,0,0,0)`; le sezioni spaziali a
tempo `t` sono palle di raggio `r(t)=c(T/2−|t|)`, `−T/2≤t≤T/2`.

## Le tre parti da dimostrare

1. **Ricavare la vesica euclidea** come intersezione di due regioni
   metriche (lenti di due palle euclidee).
2. **Ricavare il diamante di Minkowski** come intersezione di due
   regioni causali (futuro di A ∩ passato di B).
3. **Stabilire quali proprietà si conservano** nella costruzione
   lorentziana e quali cambiano: intersezione, simmetria tra
   "fogli", orientamento temporale, relazioni di scala,
   curvatura.

## Vincoli onesti

- La frontiera del diamante è fatta di **superfici nulle**
  (`s²=0`), non di cerchi euclidei: la geometria è lorentziana,
  non euclidea. La "vesica causale" non è isometrica alla
  vesica classica.
- Non si può ancora identificare il diamante con un wormhole o
  con la gola PSU–Anti-Twin del repository: servono una metrica
  dinamica e le equazioni di campo (CANON-DIF-048). La domanda —
  se una sezione della gola possa essere letta come sezione della
  vesica causale — è un **problema aperto**, non un risultato.
- La scala `cT` e il raggio `R` vanno confrontati tramite la
  costante di conversione dichiarata in TCREST-001.

## Possibili invarianti da studiare

- numero di componenti della frontiera e loro tipo (spaziale/
  nullo/temporale);
- simmetria temporale `t ↔ −t` del diamante;
- volume dello spazio-tempo interno vs area della lente;
- comportamento sotto boost di Lorentz;
- degenerazione: `A→B` (diamante che si chiude), `T→∞`.

## Dipendenze

- TCREST-001 (metrica + causalità + scala);
- CANON-DIF-041…045 (Minkowski, Lorentz);
- CANON-DIF-051…057 (causalità, Alexandrov);
- CANON-GEO-026…030 (vesica classica, audit φ del repo).
