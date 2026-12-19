# SOLAR-CIRCLE-CHAIN-001 — Catena di sfere lungo la linea di universo solare

**Stato**: specifica di ricerca; la condizione di intersezione è
PROVED (geometria elementare), la catena come struttura del
programma è OPEN.
**Collegamento**: issue #1332; TCREST-001; BARYCENTER-GRADIENT-001;
ZECKENDORF-Q6-TWIN-001.

## Idea

Il baricentro solare non è un punto statico: è una **linea di
universo** `X_⊙(τ) = (ct(τ), r_⊙(τ))`. A ogni evento della
traiettoria associamo il cono luminoso e le sue sezioni spaziali:
sfere `S_τ(t)` che, in una sezione piana, diventano circonferenze
`C_τ(t)`.

Non si postulano infiniti Soli materiali: sono infiniti **eventi**
di un'unica linea di universo.

## Catena costruttiva

1. Punto iniziale: baricentro solare `P_⊙`.
2. Traiettoria: successione continua di eventi `X_⊙(τ)`.
3. Famiglia di coni: uno passato e uno futuro per evento.
4. Famiglia di sfere: sezioni spaziali dei coni luminosi,
   `|x−r_⊙(τ)| = c|t−t(τ)|`.
5. Cerchi concatenati: intersezioni delle sezioni con un piano
   di osservazione.
6. Struttura discreta Q6: campionamento con 64 stati, conservando
   `64 = 1+7+7+49`.

## Geometria delle intersezioni (PROVED)

Per due sfere/circonferenze di raggi `R_i, R_{i+1}` con centri a
distanza `d_{i,i+1} = |r_⊙(t_{i+1}) − r_⊙(t_i)|`:

```
|R_i − R_{i+1}| ≤ d_{i,i+1} ≤ R_i + R_{i+1}
```

è la condizione necessaria e sufficiente di intersezione non
vuota (CANON-GEO-061). L'intersezione è una sfera/circonferenza di
dimensione minore.

## Criterio di verifica (non assunto)

La concatenazione **non** va imposta a priori. Per ogni coppia di
eventi consecutivi si deve stabilire:

- **garantita**: la disuguaglianza è soddisfatta per ogni scelta
  ammessa di parametri;
- **possibile**: soddisfatta solo per range di parametri;
- **rotta**: violata — la catena si interrompe.

## Tre oggetti da non confondere

| Oggetto | Significato |
|---|---|
| `P_⊙(t)` | baricentro solare istantaneo |
| `X_⊙(t) = (ct, r_⊙(t))` | linea di universo (moto fisico) |
| `c(τ)` | baricentro dei landmark riponderati (BARYCENTER-GRADIENT-001) |

`X_⊙` e `c(τ)` sono modelli distinti: la loro eventuale
corrispondenza tramite landmark solari è una domanda aperta, non
un'identificazione.

## Attenzioni

- Il cono luminoso è **struttura causale**, non la luce fisica
  emessa dal Sole: la luce solare è un insieme di raggi che
  viaggia all'interno del cono.
- La concatenazione circonferenze→grafo discreto è una mappa di
  osservazione; Zeckendorf codifica gli **indici** degli eventi
  o gli intervalli di campionamento, non il tempo fisico.
- Catena continua → famiglia di sfere → cerchi → grafo discreto:
  ogni freccia richiede la sua condizione (vedi TCREST-001).

## Prossimo passo

Verifica numerica della condizione di intersezione per famiglie di
eventi campionati lungo `X_⊙`, poi modulo Lean/Python per la
catena discreta.
