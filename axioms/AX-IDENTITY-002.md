# AX-IDENTITY-002 — Principio di distinzione dei punti (candidato)

- **ID**: `AX-IDENTITY-002`
- **Tipo**: **teorema di logica classica**, non assioma geometrico
- **Stato**: FORMALIZED (kernel-checked) come lemma logico;
  la sua portata geometrica è OPEN
- **Collegamento**: issue #1332; estende la catena da AX-POINT-001

## Enunciato

```
∀ x y ∈ U :  x = y  ∨  x ≠ y
```

Per ogni coppia di oggetti dell'universo, essi sono identici oppure
distinti. In Lean:

```lean
theorem identity_or_distinction (x y : U) : x = y ∨ x ≠ y :=
  Classical.em (x = y)
```

## Perché non è un assioma

La formula è un'istanza del terzo escluso applicato all'uguaglianza:
`Classical.em (x = y)`. Non aggiunge contenuto geometrico — è vera in
qualunque linguaggio con logica classica, indipendentemente da che
cosa siano `x` e `y`. Non produce:

- un secondo punto (l'alternativa `x ≠ y` non è realizzata da
  alcun termine);
- una distanza (uguaglianza/disuguaglianza non è una metrica);
- una nozione di spazio o di separazione.

## Il passo genuinamente aperto

Ciò che *sarebbe* un contributo originale non è la distinzione in sé,
ma la **legge che costruisce spazio e tempo dalle relazioni tra
punti ed eventi**. La gerarchia candidata:

```
Punti → Identità/Distinzione → Distanza → Tempo → Evento
      → Spazio-tempo → Geometria multiscala
```

| Passo | Struttura | Derivabilità |
|---|---|---|
| distinzione | `x=y ∨ x≠y` | logica classica (fatto) |
| distanza | `d:P×P→ℝ≥0`, `d=0 ⇔ =` | richiede EXT-GEOM-* |
| tempo | `Δt=d/v` o relazione temporale | OPEN — non universale |
| evento | `E=(P,t)` | richiede entrambe le strutture |
| spazio-tempo | intervallo di Minkowski | EXT-REL-001/002 |
| multiscala | POM-001 | EXT-SCALE-001 |

**Precisazione relativistica**: in relatività generale la distanza
spaziale dipende dalla metrica e dalla sezione temporale; il tempo
proprio dipende dalla metrica dello spazio-tempo. La relazione
distanza→tempo non è una semplice divisione per `c`: va verificata
come teorema, non assunta.

## Domande aperte

1. La distinzione tra punti fonda lo **spazio**; la distinzione tra
   eventi fonda il **tempo**? Quale legge le lega?
2. Qual è il numero minimo di strutture aggiuntive per una
   costruzione spazio-temporale coerente?
3. Il "primo grande teorema" candidato: *costruzione gerarchica
   dello spazio-tempo da esistenza + distinzione dei punti* —
   OPEN, dipendenze in `axioms/EXTENSIONS.md`.

## Collegamenti

- `axioms/AX-POINT-001.md` — assioma della sola esistenza
- `axioms/EXTENSIONS.md` — roadmap delle estensioni
- `formalization/Point/AXPoint.lean` — `identity_or_distinction`
- `research/HIERARCHICAL_SPACETIME_CONSTRUCTION.md` — programma
