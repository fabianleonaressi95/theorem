# 50 — Vesica–Binary Completion–Fano–Q6: audit del completamento binario

Script: `scripts/audit_vesica_binary_completion.py` →
`audits/VESICA_BINARY_COMPLETION.json`.

## Il problema

I lavori #1352–#1353 (15 dicembre) hanno fissato il divieto: la
costruzione Vieth–Müller fornisce **4 punti canonici** sulla
circonferenza (E_L, E_R, F, F′), non 7; la Tetraktys non contiene
configurazioni Fano (test esaustivo). La vesica **da sola** non
contiene i dati combinatori per T, Fano e Q6.

La strategia alternativa — proposta e verificata qui — cambia il
tipo di costruzione: la vesica fornisce il **supporto metrico**,
mentre T, Fano e Q6 sono ottenuti come strutture combinatorie da
una procedura indipendente e verificabile:

```
vesica → supporto metrico
   + 3 coordinate binarie per canale → T = F_2^3
   → PG(2,2) per via algebrica (retta(x,y) = {x,y,x+y})
   → Q6 = T × T = F_2^6, 64 = 1+7+7+49
```

## La domanda precisa

*Quale condizione geometrica aggiuntiva, minima e non arbitraria,
permette di ottenere tre coordinate binarie dagli osservabili
della struttura della vesica?*

## Setup

Geometria della nota 07 / ponte binoculare: E_L=(−b/2,0,0),
E_R=(+b/2,0,0), F=(0,0,D), b=0.065, D=2.0. Raggio di fissazione
R=|F−E_L|=|F−E_R|: la vesica è l'intersezione delle due sfere di
raggio R. I due bit base per canale sono i segni delle devianze
angolari `sgn(h_E)`, `sgn(v_E)` dalla direzione di fissazione.

## Screening dell'ottavo bit (terzo osservabile)

Otto candidati, classificati **strutturalmente** (la correlazione
misurata sulla griglia è solo conferma empirica):

| Candidato | Definizione | Classe | Esito |
|-----------|-------------|--------|-------|
| C1_sphere | \|P−E_E\| ≤ R | eye-specific, canonico | **unico superstite** |
| C2_disp | sgn(δ) | shared | collassa a ≤32 stati |
| C3_panum | \|δ\|≤0.02 | shared + soglia | collassa |
| C4_hor | \|P−C_VM\|≤r_VM | shared | collassa |
| C5_near | z_P ≤ D | shared | collassa |
| C6_band | \|h_E\|≤e₁ | eye-specific, **soglia** | CONDITIONAL |
| C7_devc | sgn(h_E−h_cic) | **complementare** | collassa |
| C8_close | sgn(r_E−r_other) | **complementare** | collassa |

### Il risultato chiave: non basta "eye-specific", serve "non degenere"

Dei 4 candidati geometricamente eye-specific, due (C7, C8) sono
**lo stesso osservabile binocolare con segno opposto** per i due
occhi — `h_L−h_cic = −(h_R−h_cic)` esattamente, `r_L−r_R` vs
`r_R−r_L` esattamente. Contribuiscono **un solo** grado di libertà
binoculare: la loro correlazione misurata è −1.0/−0.93 e il
prodotto T_L×T_R collassa a ≤32 stati raggiungibili.

Anche i bit condivisi (C2–C5: δ, Panum, sfera orottera, profondità)
sono scalari di P identici sui due canali → stessa degenerazione.

**Regola emersa**: per riempire 64 stati servono due predicati
genuinamente diversi per occhio — non due misure dello stesso
osservabile binoculare.

### C1_sphere — la condizione minima non arbitraria

`|P − E_E| ≤ R`, R=|F−E_E|: è **il predicato di appartenenza alla
sfera della vesica per quell'occhio**, un bit per occhio, **senza
parametri liberi**. È l'unico candidato che è

- eye-specific (verificato con witness analitici:
  P=(−0.44,0,1.95) → dentro sfera L, fuori sfera R; il punto
  speculare scambia i ruoli),
- canonico (nessuna soglia audit-dipendente),
- letteralmente fornito dalla definizione della vesica.

Nota di campionamento: la correlazione misurata sulla griglia
uniforme è 1.0 perché la "crescent" fra le due sfere è spessa ~b
(6.5 cm) in z e può cadere tra i piani della griglia — artefatto
di risoluzione, non identità. I witness analitici lo dimostrano.

C6_band è l'unica alternativa eye-specific ma è **CONDITIONAL**:
dipende dal bordo certificato e₁=0.17213 (scelta di copertura,
nota 39). Resta come fallback se C1 risultasse fisiologicamente
inverosimile.

## Certificati algebrici (EXACT, indipendenti dalla griglia)

- **PG(2,2)**: dai 7 vettori non nulli di F₂³, le rette
  `{x,y,x+y mod 2}` per coppie indipendenti danno esattamente
  7 punti, 7 rette, ogni coppia in esattamente una retta, ogni
  punto su 3 rette — assiomi di Fano verificati. La retta Fano è
  una **relazione algebrica**, non una retta euclidea (coerente
  col non-rappresentabilità del matroide di Fano fuori da
  caratteristica 2).
- **Q6 = F₂³×F₂³ = F₂⁶**: 64 stati; partizione attorno all'origine
  `{1, 7_L, 7_R, 49}` = `{1,7,7,49}` verificata per conteggio.

Entrambi valgono **per costruzione** una volta fissate le tre
coordinate binarie: la novità di questo audit è a monte — quale
terzo bit.

## Confronto con la mappa zona→T certificata (nota 28)

La mappa certificata per la pipeline delle traiettorie usa bit
`{band_hi(|h|), band_lo(|h|), sgn(v)}` — **modulo orizzontale** a
2 bit, **nessun segno orizzontale**, nessun bit di profondità.
Il completamento proposto `{sgn(h), sgn(v), sphere_E}` è un
**sistema di coordinate F₂³ diverso**: due bit di posizione
retinica (sopra/sotto, sinistra/destra) più un bit di
appartenenza alla sfera di fissazione. L'audit non dichiara
nessuno dei due canonico per la fisiologia; la mappa zona→T resta
il riferimento certificato per le analisi Q6 esistenti.

## Attenzione alla formulazione

Tre precisioni che l'audit impone:

1. **Non «statisticamente indipendenti»**: la griglia verifica che
   ogni occhio realizza tutti gli 8 pattern e che il terzo
   predicato è strutturalmente eye-specific, ma la total
   correlation è **non nulla** e l'indipendenza fisiologica non è
   dimostrata.
2. **Non «64 stati raggiunti»**: `patterns_L × patterns_R` è un
   upper bound *se i canali fossero indipendenti*. L'audit
   congiunto conta le coppie effettive `(T_L(P),T_R(P))` sugli
   **stessi** punti P.

## Audit congiunto dei 64 stati

Coppie `(T_L,T_R)` effettivamente osservate sulla griglia
(10.625 punti, ensemble vicino-alla-fissazione):

| Terzo bit | Coppie giunte /64 |
|-----------|-------------------|
| C1_sphere | **12** |
| C2_disp | 12 |
| C3_panum | 14 |
| C4_hor | 12 |
| C5_near | 12 |
| C6_band | **20** |
| C7_devc | 12 |
| C8_close | 10 |

**Q6=F₂⁶ e la partizione 1+7+7+49 restano `EXACT_CERTIFICATE`**
per costruzione algebrica; la **copertura congiunta** è
`NUMERIC` e bassa su questo ensemble: i bit base `sgn(h),sgn(v)`
sono quasi determinati l'uno dall'altro tra i due occhi
(disparità piccola vicino alla fissazione), quindi le coppie si
concentrano su una diagonale sottile. La copertura piena
delle 64 combinazioni richiede ensemble con disparità grandi
(bersagli periferici o prossimi) — audit futuro.

## Cosa resta OPEN

0. **Copertura congiunta**: su questo ensemble si osservano
   12–20 coppie (T_L,T_R) su 64; serve un audit con bersagli a
   disparità grande per stabilire se le 64 combinazioni siano
   raggiungibili in condizioni ecologiche.
1. Se `{sgn(h), sgn(v)}` siano i bit base giusti o se la
   convenzione zona `{band(|h|), sgn(v)}` sia preferibile —
   domanda di codifica, non di geometria.
2. Validazione fisiologica del bit sfera-membresia come
   osservabile neurale.
3. La crescent di C1 è spessa ~b: verificare se psicofisicamente
   risolvibile rispetto alle soglie Panum/disparità.

## Posizione nel programma

Questo audit **non riapre** la generazione vietata Fano-da-vesica:
la Fano non viene disegnata nella figura geometrica, emerge per
via algebrica da T=F₂³. La vesica fornisce (a) il supporto
metrico e (b) **un bit canonico** (C1_sphere). La domanda aperta
è se il terzo bit possa essere promosso da `NUMERIC`/`OPEN` a
certificato con un argomento fisiologico o geometrico
aggiuntivo.

Status: `EXACT_CERTIFICATE` per la parte algebrica e per la
classificazione strutturale; `NUMERIC` per copertura per-occhio,
correlazioni e **copertura congiunta** (12–20/64 su questo
ensemble); `OPEN` per la scelta fisiologica del terzo bit e per
la raggiungibilità piena degli stati Q6.
