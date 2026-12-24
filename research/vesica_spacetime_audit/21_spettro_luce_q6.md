# Spettro–luce–informazione–visione–Q6: la catena completa — PR #1367

Script: `scripts/audit_optical_spectrum_q6.py` →
`audits/OPTICAL_SPECTRUM_Q6.json`.

## I quattro "spettri" — distinzione rigorosa

| Spettro | Oggetto | Spazio |
|---------|---------|--------|
| **Elettromagnetico** | `L(λ)` distribuzione energetica | funzioni su λ ∈ [380,780]nm |
| **Ottico** | `L(λ,x,θ,t)` campo radiativo completo | funzioni su (λ,x,θ,t) |
| **Matematico** | autovalori/modi propri operatori | spettro di operatori su H |
| **Modale** | coefficienti Zernike `a_nm` | base di polinomi su pupilla |

**Non sono lo stesso oggetto.** La catena li collega tramite
operatori espliciti, non per identificazione.

## La catena degli operatori

```
L(λ,x,θ,t)                    spazio: funzioni su R+^4
   │  O  (integrale spettrale + geometrico)
   ▼
(c_L, c_R) ∈ R^6               3 coni × 2 occhi
   │  B  (proiezione a coordinate di devianza)
   ▼
(f_L, f_R) immagini retiniche  2 × N_src punti (h,v)
   │  S  (8 zone/occhio → T×T)
   ▼
Q6: 64 stati, settori {1,7_L,7_R,49}
```

### Operatore O: luce → coni

```
c_j^eye = Σ_i ∫ L_i(λ) S_j(λ) dλ · (1/r_i²)
```

- **Dominio**: spettri discreti delle sorgenti
- **Codominio**: R³ per occhio (L,M,S)
- **Kernel**: le funzioni S_j(λ) — **modellate** come lognormali
  (picchi 570/540/445nm), NON le Smith–Pokorny primarie
- **Perdita**: estrema — tutta l'informazione spaziale e spettrale
  collassa in 3 numeri per occhio

### Operatore B: coni → immagini retiniche

Proiezione prospettica: ogni sorgente → coordinate di devianza
`(h,v)` per occhio. **Iniettiva** sulle posizioni (fino alla
precisione numerica).

### Operatore di fusione

`f = w_L f_L + w_R f_R`, `w_L+w_R=1`. Con pesi costanti
(0.5/0.5) è esatto; con pesi dipendenti dal segnale
(Georgeson–Wallis) perde la linearità.

### Operatore S: immagini → Q6

La regola a 8 zone di PR #1364, applicata a ogni occhio
separatamente → stato `(a,b) ∈ T×T`.

## Audit numerico — cosa è stato verificato

| Test | Esito |
|------|-------|
| Integrale spettrale con S normalizzate | ~1.0 per cono su spettro piatto ✓ |
| Rank di O | ≤6 — compressione estrema, **perdita massiccia** |
| Suriettività Q6 | 34/40 sorgenti → settore 49; 5 → 7_R; 1 → 1; **0 → 7_L** |
| Zernike | 3,6,10,15,21 — nessun 7 naturale ✓ |
| Tensore H_spec⊗H_spat⊗H_binoc | **solo formale** — le mappe non si fattorizzano |
| FEEC/anisotropo (#1363) | compatibile per pesi costanti; **leaky** per pesi segnale-dipendenti |

## Il risultato onesto sull'asimmetria 7_L=0

Con una scena simmetrica e la regola zone simmetrica, il
settore 7_L non è popolato mentre 7_R sì — **asimmetria della
regola di campionamento, non della scena**. Questo è un
finding importante: la decomposizione ANOVA è algebrica,
la sua realizzazione percettiva dipende dalla zone-rule.

## Le quattro perdite informative (quantificate)

1. **L → coni**: campo continuo → 6 numeri. Perdita: ~100%.
2. **coni → immagini**: lo spettro è già collassato; resta
   solo la posizione. Perdita: spettrale totale.
3. **fusione**: se `w_L=w_R` fisso, la disparità (informazione
   di profondità) è **mediata via** — serve tenere i canali
   separati per preservarla.
4. **immagini → Q6**: continuo → 6 bit. Perdita: quantizzazione
   delle devianze in 3 bit/occhio.

**Q6 non è una quantità conservata**: è la rappresentazione
più grossolana della catena, il cui scopo è organizzare
l'informazione, non preservarla integralmente.

## Compatibilità con la letteratura validata (#1366)

- Il modello `R_LH_L+R_RH_R=I` è l'**ideal observer** per
  fusione pesata — corretto come approssimazione del primo
  ordine dentro Panum.
- I coni forniscono 3 canali spettrali **sovrapposti**, non
  3 lunghezze d'onda discrete — la "spettro" dei coni è una
  proiezione a 3 dimensioni dello spettro elettromagnetico.
- La corrispondenza binoculare (settore 49) è un problema di
  **ottimizzazione** (Marr–Poggio), non una somma lineare —
  la mappa Q6 lo discretizza.

## Cosa resta aperto (dichiarato)

- **Hodge/massa/spettro**: CONDITIONAL — serve la teoria
  spettrale vera dell'Hodge de Rham discreto, non un modello.
- **Zone-rule canonica**: la regola a 8 zone è una scelta;
  la canonicalità richiede un principio algebrico (M8/Zeckendorf).
- **Zeckendorf-gruppo**: codifica che rispetti la legge di
  gruppo resta OPEN (ostruzione esponenti).
- **Coni reali**: le S_j sono modelli lognormali, non i
  primari misurati — l'audit è strutturale, non metrologico.
- **Tensore esatto**: la scomposizione `H_spec⊗H_spat⊗H_binoc`
  non si realizza esattamente perché l'integrale spettrale
  precede il campionamento spaziale — la fattorizzazione è
  approssimata, non esatta.
