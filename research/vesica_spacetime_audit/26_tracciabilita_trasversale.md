# Audit trasversale #1367–#1376 — matrice di tracciabilità

Script: `scripts/audit_traceability_matrix.py` →
`audits/TRACEABILITY_MATRIX.json` (genera dai JSON delle
singole PR; eseguire con `AUDIT_DIR` puntata agli audit
dei branch interessati).

## Le tre precisazioni applicate

1. **Metamerismo**: rango-3 LMS è esatto *per il modello
   discretizzato*; le immagini conservano informazione
   cromatica — la perdita è la **non ricostruibilità
   univoca**, non zero informazione.
2. **Coordinate ciclopiche**: `zone_L==zone_R` è *per
   costruzione*; la domanda aperta è stabilità sotto
   perturbazione e compatibilità Panum oltre la scena test.
3. **NO-GO Zeckendorf**: vale per la codifica value-based
   e l'operazione testata; non è un'impossibilità generale.

## Matrice di tracciabilità

| Stadio | Conservato | Perdita | Tipo |
|--------|-----------|---------|------|
| Spettro→LMS | 3 dimensioni coniche | metamerismo (kernel 78) | perdita informazione |
| LMS→immagini | cromatica + spaziale | spettro non ricostruibile | perdita informazione |
| Immagini→disparità | geometria binoculare | dettagli non rappresentati | perdita risoluzione |
| Disparità→zone ciclopiche | coerenza coordinate | quantizzazione (8 zone) | perdita risoluzione |
| Zone→Q6 | struttura combinatoria | mappa zona→T da fissare | gap di rappresentazione |
| Q6→Zeckendorf | codifica discreta | automa canonico NO-GO | non-rappresentabilità automatica |

## Verifiche di coerenza incrociata

- rango coni = 3, nullità 78 su 81 ✓
- metamerismo esatto (cone-diff = 0) ✓
- zone ciclopiche: match 1.000 vs 0.361 indipendente,
  costo quantizzazione +7.7% ✓
- Hodge: fattorizzato leak ~1e-16 vs generico ~0.03 ✓
- Zeckendorf: propagazione max 6 posizioni → non
  automatico ✓
- Q6: 63/64 stati raggiunti su scena casuale (mappa
  suriettiva in linea di principio) ✓

**Tutte le conclusioni locali sono mutuamente coerenti.**

## Proposizione centrale

> **Q6 è un modello di trasporto dell'informazione
> geometrica e combinatoria della visione, non una
> codifica integrale dello spettro luminoso.**

Tre fenomeni distinti, non da confondere: **perdita di
informazione** (metamerismo), **perdita di risoluzione**
(quantizzazione), **mancata rappresentabilità automatica**
(NO-GO Zeckendorf).
