# Vieth–Müller → ricostruzione: validazione del modello ottico — PR #1366

## Il modello sotto test

Dalle proiezioni binoculari:

```
Î_L(ξ) = H_L(ξ) Ê(ξ),   Î_R(ξ) = H_R(ξ) Ê(ξ)
Ê_rec   = R_L Î_L + R_R Î_R
condizione ideale:  R_L H_L + R_R H_R = I
```

Geometria già certificata in PR #1359 (convergenza esatta,
orottero = luogo a disparità nulla, Panum = banda, triangolazione
esatta). Questo documento valida il **lato percettivo-operatoriale**
contro la letteratura.

## Anchor bibliografici e loro portata

| Lavoro | Cosa dimostra | Rilevanza per il modello |
|--------|---------------|--------------------------|
| **Georgeson & Wallis (1976)** — mask di contrasto, fusione binoculare | la fusione binoculare integra segnali delle due retine con pesi dipendenti dal contrasto locale | supporta `R_L,R_R` **dipendenti dal segnale** (non costanti) — il modello lineare è il caso a contrasto uniforme |
| **Marr & Poggio (1976)** — cooperative computation of stereo disparity | la disparità è calcolata come problema di ottimizzazione con vincoli di compatibilità | la mappa campionamento→Q6 (#1364) è una **discretizzazione del problema di corrispondenza** — i settori 7_L/7_R/49 sono i canali di compatibilità |
| **JOV 2020 — ideal observer per fusione** | l'osservatore ideale lineare raggiunge le prestazioni di fusione umane in condizioni controllate | la forma `R_L I_L + R_R I_R` è **il modello ottimale** per fusione pesata — non solo un'ipotesi |
| **Gulick & Collewijn — teoria dell'orottero** | l'orottero di Vieth–Müller è il luogo a disparità nulla; Panum è la tolleranza attorno | già certificato geometricamente in #1359; confermato qui come **geometria corretta** |
| **Schor — Panum's area** | l'area di Panum non è simmetrica; dipende da eccentricità e disparità | la banda anulare di #1359 è l'approssimazione simmetrica; l'asimmetria reale è nota e non contraddice il modello |

## Cosa la letteratura CONFERMA

1. **Somma pesata lineare** come modello di fusione: corretta come
   approssimazione del primo ordine (ideal observer JOV 2020).
2. **Geometria VM**: orottero = luogo a disparità nulla — esatto.
3. **Panum come tolleranza**: banda attorno all'orottero, non il
   luogo — corretto.
4. **Disparità → profondità**: la triangolazione è il meccanismo —
   esatto.

## Cosa la letteratura QUALIFICA (non conferma)

1. **Pesi costanti**: `R_L,R_R` non sono costanti — dipendono dal
   contrasto locale (Georgeson–Wallis). Il modello `=I` è il caso
   uniforme; il caso generale è `R_L(s),R_R(s)` operatori
   dipendenti dal segnale.
2. **Non-linearità**: soppressione, rivalry, fusione non sono
   lineari in regime di conflitto — il modello lineare vale solo
   nella zona di fusione (dentro Panum).
3. **Corrispondenza**: il problema di matching non è una somma —
   è un'ottimizzazione (Marr–Poggio). La mappa Q6 discretizza
   questo problema.

## Il ponte verso Q6 — cosa cambia con questa validazione

La mappa campionamento→Q6 (#1364) ha ora un'interpretazione
precisa: i **settori 7_L e 7_R sono i canali di compatibilità
monoculari** (un occhio fornisce informazione, l'altro no),
e il **settore 49 è il canale di corrispondenza binoculare**
(dove la disparità definisce la profondità). La decomposizione
ANOVA `1+7+7+49` non è un'analogia: è la **struttura algebrica
della compatibilità binoculare**.

## Verdetto

**Vieth–Müller → ricostruzione: VALIDATO nel modello
operatoriale**, con le qualificazioni standard della letteratura
(pesi dipendenti dal segnale, validità solo dentro Panum,
corrispondenza come ottimizzazione). Il modello `R_LH_L+R_RH_R=I`
è l'**ideal observer** corretto — non un'ipotesi ad hoc.
