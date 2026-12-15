# Trasporto FEEC della decomposizione settoriale — PR #1358

Script: `scripts/audit_q6_feec_sector_transport.py` →
`audits/Q6_FEEC_SECTOR_TRANSPORT.json`.

Il 6-cubo cubico ha 64 vertici = esattamente i stati T_L×T_R
(6 bit = due trigrammi). I coboundary d₀ (64→192) e d₁ (192→240)
sono incidenza firmata esatta (`audit_q6_cubical_chain_complex`);
`d₁d₀ = 0` verificato (max = 0.0).

## Q1 — graduatoria di d₀: EXACT

Ogni settore vertice produce solo i canali attesi:

| Settore | Direzioni | Purezza edge | Esito |
|---------|-----------|--------------|-------|
| 1 | — | — | ucciso (d₀ costanti = 0) |
| 7_L | solo L (bit 0-2) | solo `same` | **EXACT** |
| 7_R | solo R (bit 3-5) | solo `same` | **EXACT** |
| 49 | L **e** R | solo `mixed` | **EXACT** |

In particolare: `d₀` di un elemento del 49 ha **componente
`same` esattamente zero** — il misto resta misto; e gli effetti
principali non generano mai componenti miste. La graduatoria per
fattore L/R è **preservata esattamente** da d₀.

## Q2 — graduatoria di d₁: purezza preservata, LR solo per mixed

Con cochain edge generici per classe di purezza (testati su 4
estrazioni casuali per direzione × purezza):

| Input edge | Facce raggiunte |
|------------|-----------------|
| L-directions, `same` | **solo LL** |
| R-directions, `same` | **solo RR** |
| L-directions, `mixed` | LL + **LR** |
| R-directions, `mixed` | RR + **LR** |

Le facce miste LR (9 su 15) ricevono **solo** cochain misti:
un cochain puro ha valori uguali sui due lati paralleli di una
faccia mista e il contributo si cancella esattamente. Il
complesso cubico Q6 = Q3□Q3 **rispetta la graduatoria di
purezza** a tutti i livelli testati — coerente con la
do-decomposizione di Künneth del prodotto di complessi.

## Cosa resta condizionale (non promosso a teorema)

- **Matrice di massa e codifferenziale**: non testati qui; la
  preservazione della graduatoria sotto δ = d* richiede la
  Hodge star, che mescola le direzioni. La compatibilità
  anisotropia/settori resta subordinata al difetto di trasporto
  del dossier FEEC.
- **Spettro e parte deviatorica**: la graduatoria è una
  proprietà dei mappe differenziali, non ancora del Laplaciano
  discreto.

## Esito per la tesi a strati

La decomposizione 1+7+7+49 non è un artefatto statico: **il
complesso di cochain Q6 la trasporta con graduatoria esatta**.
I tre livelli del teorema stratificato (simmetrie → ANOVA →
operatori) sono compatibili: d₀ e d₁ preservano la separazione
L/R e la purezza. Le domande aperte si spostano correttamente
su Hodge/massa/spettro — dove la simmetria metrica B₃ gioca il
suo ruolo.
