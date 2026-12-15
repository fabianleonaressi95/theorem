# Audit — 09: Sintesi unificata di tutti i filoni

Tutti i fili della ricerca convergono nella stessa presentazione. Questo documento è la **mappa di connessione**: ogni filone, il suo stato epistemico, e il punto in cui si aggancia agli altri. Regola invariata: PROVED / EXACT / NUMERIC / CONDITIONAL / OPEN / HYPOTHESIS.

## La catena narrativa e i suoi anelli

```
Punto P₀ ──relazioni──▶ distanza/metrica ──▶ circonferenze ──▶ Vesica ──▶
   ▲                                                                  │
   │                    pallone C60/A5/2I ◀── Q6 = T×T ◀── 1+7+7+49  │
   │                         │                                        │
   │                    spinori 360°/720°                             │
   │                         │                                        │
   └── PSU–Anti-Twin ◀── spacetime/mondi ◀── due osservatori/binoculare
```

## Registro di stato per filone

| # | Filone | Stato | Aggancio | Prossimo test |
|---|--------|-------|----------|---------------|
| F1 | Punto ontologico→metrica (AX-POINT, POM) | PROVED (kernel Lean) | fondamento di tutto | — |
| F2 | Costruibilità riga-e-compasso (ψ, φ, √3) | PROVED | slide Sez.2 | — |
| F3 | Vesica: L=√3R, h=R, r=(√3/2)R | PROVED/EXACT | Sez.3–4 | — |
| F4 | Sfera: piano radicale, sezioni=cerchi | PROVED | Sez.4 | correggere "ellissi"→proiezioni |
| F5 | Pallone: 60/90/32, difetto 720°=4π | PROVED | Sez.5 | — |
| F6 | A₅: 60 elementi, biiezione non canonica | CONDITIONAL | Sez.6 | canonizzare con vertice base |
| F7 | 2I→A₅ doppio ricoprimento | PROVED | Sez.7 | tavola T1 inserita |
| F8 | Spinori 360°→−1, 720°→+1 | PROVED (gruppo) | Sez.7 | NON attribuire al pallone |
| F9 | Q6=T×T, 64=1+7+7+49 | CONDITIONAL | Sez.8 | specificare T=1⊕V e l'azione |
| F10 | Fibonacci/Zeckendorf 6+7 | PROVED | da aggiungere | dove finisce il 6° Fibonacci? |
| F11 | Due osservatori/binoculare | EXACT (modello ottico) | NUOVO Sez. | matching + calibrazione |
| F12 | Sfera: infiniti cerchi/ellissi | PROVED (geometria) | addendum 07 | — |
| F13 | Vieth–Müller/horopter | EXACT (ideale) | addendum 07 | orizzonte empirico ≠ modello |
| F14 | Zernike 7 modi | CONDITIONAL | NUOVO | "7" non è taglio naturale (n≤2→6) |
| F15 | Occhio: 4 canali S/M/L/R | HYPOTHESIS→modello | EYE-Q6-001 | errore ricostruzione 49 modi |
| F16 | Doppia fenditura/decoerenza γ | NUMERIC (T1–T3) | Q6-DOUBLE-SLIT | C generici, non rank-1 |
| F17 | Albero frattale Q6 | NEGATIVE-result | T4 | serve ambiente o quantum walk |
| F18 | C60↔Q6: biiezione I, embedding impossibile | PROVED/PROVED-neg | C60-Q6-KINEMATIC | 60 stati residui con adiacenza non-iperb. |
| F19 | PSU–Anti-Twin g±=g_c±g_r | HYPOTHESIS | Sez.9 | modello minimo in A7 |
| F20 | Momenti N^μ, T^μν | CONDITIONAL | Sez.10 | — |
| F21 | FEEC Theorem 7 (anisotropia) | CONDITIONAL | catalogo 08 | verifica numerica su matrici Q6 |
| F22 | Olografia/Orch-OR | HYPOTHESIS | — | scale e predizioni mancanti |

## I tre bivi scientifici che decidono tutto

1. **T in Q6**: quale azione a 8 elementi produce 1⊕7? Se non si fissa, 1+7+7+49 resta numerologia. → F9, F14, F15.
2. **60↔60 non canonico**: la biiezione V(C60)↔A₅ esiste ma richiede vertice base. → F6, F18.
3. **Ambiente per la decoerenza**: il sistema Q6 chiuso non decoerisce (T4 negativo). → F16, F17.

## Direzioni esplorate e loro esito onesto

- **Embedding C60→Q6**: IMPOSSIBILE (bipartito vs 5-cicli) — PROVED negativo.
- **Partizione stati {60,3,1}**: assi diagonali (w,w) uniche simmetriche sotto swap → candidata per direzioni nulle. OPEN.
- **49 = correlazioni A–B**: interferenza riprodotta (V: 0.87→0), dualità D²+V²≤1 verificata. Ma rank-1 collassa le 49 → servono C generici.
- **Frattale**: N_eff saturo, ||γ|| cresce — nessun frattale in sistema chiuso. Serve ambiente.
- **Occhio**: 4 canali funzionali ≠ 4 dimensioni; 49 modi = ipotesi di troncamento.
- **PSU–AT**: ansatz corretto come schema, non come fisica; serve modello calcolabile (A7) e poi equazioni di campo.

## Stato delle PR

- #1333 MERGED — canon + ricerca Q6
- #1334 MERGED — ponte sfera/vesica
- #1335 MERGED — stack link/spin transport
- #1336 MERGED — Pellis GSR
- #1337 MERGED — foundations point→sphere
- #1338 MERGED — fix spectral_spread
- #1339 MERGED — audit vesica (01–08)
- #1340 OPEN — nota binoculare/spettrale/coni/FEEC (altro agente)

## Prossimi test in ordine di priorità

1. **T esplicito per Q6** (F9): costruire l'azione a 8 elementi con orbite {1,7} e verificare T=1⊕V.
2. **Canonizzazione 60↔60** (F6): scegliere vertice base e verificare compatibilità con partizione {60,3,1}.
3. **Theorem 7 su matrici Q6 reali** (F21): rango Y, M>0, basi coerenti, ||dev(T)||.
4. **C generici per le 49 correlazioni** (F16): rompere il rank-1, verificare pattern di interferenza ricco.
5. **Ambiente tracciato** (F17): estendere T4 con dissipazione modellata.
