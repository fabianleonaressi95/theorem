# T268 — A4 incidence bridge: C60 / Heawood / Q6

**Stato:** `PASS_A4_INCIDENCE_BRIDGE`.
**Branch:** `research/devin-t268-a4-incidence-bridge` · **Base:** `research/devin-t267-heawood-c60-incidence` · **Collegamenti:** #1606 (T267), #1605 (T266), issue #398.

## Orbite A4 sulle tre strutture

| Struttura | Orbite | Taglie | Stabilizzatori |
|---|---|---|---|
| C60 (60 vertici) | 5 | 12×5 | tutti banali (azione libera) |
| Heawood (14) | 4 | 1,3,4,6 | 12,2,4,3 |
| Q6 (64) | 12 | 1,1,3,3,4,4,6,6,6,6,12,12 | 12,2,1,4,2,3,2,3,1,4,2,12 |

## Mappe equivarianti costruite

Le tre azioni di A4 sono allineate elemento-per-elemento tramite le permutazioni degli assi C5 (stesso elemento astratto del gruppo).

- **C60 → Heawood**: ogni orbita libera di C60 ammette una mappa equivarante verso **qualsiasi** vertice di Heawood (stabilizzatore banale ≤ qualunque stabilizzatore). Scelte per orbita: `[14,14,14,14,14]` → **537.824 mappe** A4-equivarianti; 5 verifiche esplicite piene OK.
- **C60 → Q6**: analogamente `[64]×5` scelte per orbita.

**Il ponte A4 esiste a livello di azione/orbite, non di incidenza grafo.**

## Preservazione dell'adiacenza: REFUTED

- C60 ha 5-cicli (pentagoni); Heawood e Q6-6-cube sono bipartiti → **nessuna omomorfia di grafo** C60→Heawood o C60→Q6 può esistere (PROVED: ciclo dispari in grafo bipartito).
- Q6→Heawood: non ostruita dalla bipartizione → **OPEN**.

## Tabelle di incidenza orbita-edge

Calcolate per le tre strutture (`orbit_edge_incidence` nel JSON): quali coppie di orbite di vertici contengono spigoli — dati per una futura classificazione delle mappe non equivarianti.

## Etichette epistemiche

`EXACT_CERTIFICATE`: orbite, stabilizzatori, mappe equivarianti, tabelle incidenza.
`REFUTED`: mappe che preservano l'adiacenza C60→Heawood/Q6.
`OPEN`: omomorfia Q6→Heawood, classificazione mappe non equivarianti.

## Riproduzione

```bash
PYTHONPATH=. python3 scripts/audits/t268_a4_incidence_bridge.py --output research/T268_A4_INCIDENCE_BRIDGE.json
PYTHONPATH=. python3 -m unittest tests.test_t268_a4_incidence_bridge -v
```

## Prossimo passo

T269 (triangolazione invariante) e T270 (rappresentazione Fano–Q6) sono in PR separate sullo stesso stack.
