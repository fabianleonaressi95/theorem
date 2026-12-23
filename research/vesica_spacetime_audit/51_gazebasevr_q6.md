# 51 — GazeBaseVR × Q6: protocollo di validazione e primi risultati

Script: `scripts/audit_gazebasevr_inventory.py` →
`audits/GAZEBASEVR_INVENTORY.json`;
`scripts/audit_gazebasevr_q6.py` → `audits/GAZEBASEVR_Q6.json`;
test: `tests/test_gazebasevr_q6.py` (fixture sintetica, 14 test).
Issue #1424, blocchi 1–5. **Nessun dato grezzo nel repository**:
gli script leggono lo zip direttamente, i output sono solo
aggregati. `.gitignore` aggiornato.

## 1. Provenienza e integrità — verificata

| Controllo | Esito |
|-----------|-------|
| Path | `~/Scaricati/gazebasevr.zip`, 2.470.601.975 byte (~2.3 GB) |
| SHA-256 | `b0df185a…720759a` |
| **MD5 vs Figshare ufficiale** | **`048c04b00fd64347375cc8d37b451a22` — MATCH esatto** (DOI 10.6084/m9.figshare.21308391, Lohr et al., Sci Data 2023) |
| Integrità zip | `testzip()` CRC su tutti i membri: **PASS** |
| Contenuto | `data/` + 5020 CSV + `participant_details.xlsx` — archivio **completo**, non pilota |
| Schema | header a 16 colonne verificato sul data dictionary pubblicato |

**Inventario**: 5020 registrazioni = 502 subject-round × 5 task
(VRG, PUR, VID, TEX, RAN) × 2 sessioni; **407 partecipanti
unici** in `participant_details.xlsx` (503 righe incl. header) —
corrisponde alla cifra pubblicata. Task VRG/PUR/RAN hanno canale
stimolo (xT,yT,zT); VID/TEX hanno stimolo NaN.

## 2. Preprocessing documentato

- Timestamp `n` in ms, 250 Hz nominale (dt mediano 4.0 ms);
  transizioni solo tra campioni validi consecutivi con
  dt ≤ 24 ms — mai interpolazione attraverso blink/gap.
- Maschera di validità: lx,ly,rx,ry + xT,yT,zT + posizioni
  oculari tutti finiti.
- Deviazione per occhio: `(h_E,v_E) = (lx,ly) − stimolo_dva_E`,
  con stimolo ricostruito come `zT·d(xT,yT)` nel riferimento
  testa e parallasse per occhio via `cl*,cr*` — l'analogo
  GazeBaseVR dell'(h,v) del modello palla (deviazione dalla
  direzione di fissazione istantanea).
- **Limitazione dichiarata**: il dva è rotazione del bulbo
  oculare, non direzione del raggio (κ-angle trascurato,
  approssimazione al primo ordine); i bordi delle zone sono
  quelli certificati per la distribuzione |h| delle traiettorie
  — il trasferimento è un'assunzione `CONDITIONAL`.

## 3. Encoding: mappa zona→T certificata, invariata

`zone = band(|h|)·2 + sign(v)` con EDGES certificate → T=F₂³
per occhio; stato congiunto `s = t_L·8 + t_R` ∈ 0..63 calcolato
**solo da campioni accoppiati** — mai da prodotti marginali.

## 4. Risultati (24 subject, 144 registrazioni, 3.8M transizioni; 17 train / 7 test per partecipante)

### Occupazione congiunta

- **63/64 stati occupati** (VRG 39, RAN 58, PUR 61)
- H_congiunto = 2.26 bit; H_L ≈ H_R ≈ 1.24 bit; **MI(T_L;T_R) =
  0.22 bit** — i canali sono quasi indipendenti nell'occupazione
- I 49 modi misti sono ampiamente popolati (top states: 0, 9, 8,
  1, 18, 27, 45, 36…)

### Predizione next-state (accuracy / log-loss)

| Predittore | Tutte le transizioni | Solo cambiamenti (s′≠s) |
|------------|---------------------:|-----------------------:|
| Persistenza | 0.887 / — | 0.000 / — |
| Prodotto marginale | 0.420 / 1.656 | 0.287 / 1.608 |
| **Markov congiunto Q6** | 0.887 / **0.446** | 0.000 / 2.928 |
| Markov fattorizzato (non-Q6) | 0.887 / 0.458 | 0.000 / 2.989 |
| **Markov gated (Q6, solo cambi)** | — | **0.517 / 0.905** |
| Persistenza continua | 0.887 / — | 0.000 / — |
| Lineare continua | 0.822 / — | 0.144 / — |

Controllo negativo: Markov congiunto con tempo mescolato →
accuracy 0.371 ≈ prodotto marginale 0.420 — la struttura
temporale è reale, non artefatto.

### Lettura onesta

1. **Sulle transizioni complete** il Markov congiunto Q6 batte
   marginale (ll 0.446 vs 1.656) e il baseline fattorizzato
   (0.446 vs 0.458) — ma il vantaggio è quasi tutto nel predire
   *che resterai nello stato attuale* (self-loop ~89%).
2. **Dato che un cambiamento avviene** (subset s′≠s), il
   predittore naive "resta" è identicamente zero e il Markov
   non gated collassa: la sua massa è sul self-loop. Il
   **predittore gated** — Markov addestrato solo sulle
   transizioni di cambiamento — raggiunge **accuracy 0.517,
   log-loss 0.905**, largamente superiore al prodotto
   marginale (0.287/1.608) e al lineare continuo (0.144).
3. **Conclusione misurata**: la codifica Q6 congiunta conserva
   informazione predittiva reale sulla *dinamica delle
   transizioni binoculari* — ma il segnale vive quasi tutto
   nella previsione del cambiamento, non nella posizione
   continua fine. È un risultato `NUMERIC` su un ensemble
   seminato di 24 soggetti: generalizzazione e interpretazione
   fisiologica restano `OPEN`.

## 5. Cosa NON si afferma

- Non si afferma validazione fisiologica: è un test
  computazionale su un ensemble seminato.
- Non si usa la codifica Vesica/C1 (braccio separato, OPEN).
- Non si estrapola ai task VID/TEX (nessun canale stimolo).
- Non si è ancora dimostrato Markov di ordine superiore o
  prevedibilità oltre l'istante successivo.

## Status

| Componente | Status |
|------------|--------|
| Provenienza/integrità archivio | `EXACT_CERTIFICATE` (MD5 ufficiale + CRC) |
| Schema/encoding | `EXACT_CERTIFICATE` |
| Occupazione congiunta, entropie, MI | `NUMERIC` |
| Predizione vs baseline, split per partecipante | `NUMERIC` |
| Interpretazione fisiologica, generalizzazione piena | `OPEN` |
