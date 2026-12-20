# T266-C60 — Struttura rotazionale del fullerene C₆₀

**Stato:** `PASS_C60_ROTATIONAL_CERTIFICATES`.
**Branch:** `research/devin-t266-c60-rotational-structure` · **Base:** `main` · **Collegamenti:** #1604 (T265), #1603 (T264), #1602 (T263), issue #398, T262.

## 1. Costruzione esatta

C₆₀ = icosaedro troncato. Vertici: punti a parametro `α = 1/3` lungo ogni spigolo dell'icosaedro ( vicino a ogni estremo). Coordinate esatte in `ℚ(√5)` via `φ`. Lunghezza spigolo C60 = `L/3` con `L` spigolo icosaedro.

**Verificato:** 60 vertici, 90 spigoli, 32 facce (12 pentagoni + 20 esagoni), 3-regolare, ogni spigolo in 2 facce, Eulero = 2, lunghezze uniformi, facce planari (deviazione max `2.2e-16`) ed equiangolari.

## 2. Simmetria icosaedrica

| Gruppo | Ordine | Dettaglio |
|---|---|---|
| I (rotazioni proprie) | **60** | C5: 6 assi × 4 rotazioni; C3: 10 assi × 2; C2: 15 assi × 1; + identità |
| I_h (pieno) | **120** | I ∪ inversione; C60 è centrosimmetrico → **achirale** |

Ogni simmetria rotazionale di C60 preserva i 12 centri pentagonali (= direzioni dei vertici dell'icosaedro) → appartiene a I_h; l'enumerazione sui 31 assi icosaedrici è completa perché si trovano esattamente 60 operazioni. Chiusura del gruppo verificata per composizione delle permutazioni.

**Assi:** C5 (72°) attraverso coppie di pentagoni opposti; C3 (120°) attraverso coppie di esagoni opposti; C2 (180°) attraverso punti medi di spigoli opposti.

## 3. Orbite sotto I

- Vertici: **orbita singola di 60, stabilizzatore banale → azione regolare** (i 60 vertici formano un torsore per I).
- Pentagoni: orbita singola di 12 (stabilizzatore C5).
- Il gruppo I ha ordine 60 = numero di vertici: risultato strutturale notevole.

## 4. Difetti e cariche di Frank

| Quantità | Valore |
|---|---|
| Figura di vertice | 5.6.6 |
| Difetto per vertice | `π/15` (12°) |
| Carica per pentagono | `π/3` (5 × π/15) |
| Carica assegnata a esagoni | 0 |
| Totale | `4π` ✓ Gauss–Bonnet |

Confronto T264/T265: O `6×2π/3`, CO/I `12×π/3`, **C60 `12 pentagoni × π/3`** — stessa carica per difetto elementare π/3 dell'icosaedro, ma distribuita su 12 pentagoni invece che 12 vertici; a livello di vertice C60 ha `π/15` uniforme (60 vertici).

Olonomia: intorno a un vertice `π/15`; intorno al bordo di un pentagono `π/3`; esagoni neutri sotto attribuzione pentagonale.

## 5. Connessione Jitterbug / Q6

- **Coincidenze di direzione esatte (residuo 0.0):** centri pentagonali = direzioni dei vertici dell'icosaedro; centri esagonali = direzioni dei centri faccia dell'icosaedro. C60 condivide I_h con icosaedro, cubottaedro, icosaedro di Jessen.
- **Snub cube:** solo simmetria chirale O (ordine 24) → C60, essendo centrosimmetrico, non ha partner chirale; la chiralità resta proprietà dello snub cube/Jitterbug esteso.
- **Möbius:** monodromia intrinseca di Möbius **REFUTED** per C60 (superficie orientabile di genere 0); solo olonomia rotazionale dai difetti di vertice.
- **Mappa cinematica Jitterbug ↔ C60:** OPEN — esiste coincidenza di simmetria e di direzioni, non una mappa cinematica.
- **Q6:** i 60 vertici formano un torsore regolare per I; mappa canonica C60→64 stati Q6 **OPEN** (60 ≠ 64; le orbite di I su 64 stati richiedono stabilizzatori; costruzioni candidate elencate, nessuna certificata).

## Etichette epistemiche

`EXACT_CERTIFICATE`: costruzione, combinatoria, simmetria I/I_h, assi, coincidenze di direzione.
`NUMERIC_CERTIFICATE`: orbite.
`NUMERIC_EXACT_FORMULA`: cariche Frank.
`REFUTED`: monodromia Möbius intrinseca, chiralità di C60.
`OPEN`: mappa cinematica Jitterbug, circuiti Burgers, mappa C60→Q6, vibrazioni molecolari (tenute distinte da simmetrie grafo/euclidee).

## Riproduzione

```bash
PYTHONPATH=. python3 scripts/audits/t266_c60_rotational_structure.py --output research/T266_C60_ROTATIONAL_STRUCTURE.json
PYTHONPATH=. python3 -m unittest tests.test_t266_c60_rotational_structure -v
```

## Prossimo passo

T267: tentativo di azione di I sui 64 stati Q6 (orbite/stabilizzatori) e circuiti di Burgers su C60; oppure integrazione C60–Jitterbug come configurazione stazionaria del moto esteso.
