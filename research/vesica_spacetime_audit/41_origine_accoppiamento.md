# Origine dell'accoppiamento Q6 — fisica, geometria o codifica?

Script: `scripts/audit_q6_coupling_origin.py` →
`audits/Q6_COUPLING_ORIGIN.json`.
Follow-up di #1397, sulle tre correzioni della review:
la partizione degli eventi {1,7_L,7_R,49} non è la
decomposizione ANOVA ortogonale, e «7_L/7_R vuoti» non
prova né vincolo fisico né componenti nulle.

## Disegno: tre ipotesi, quattro livelli di misura

- **H_phys**: i due osservatori sono fisicamente
  vincolati a muoversi insieme.
- **H_geom**: la geometria di traiettoria + baseline
  produce cambiamenti correlati (ma perturbazioni
  indipendenti dovrebbero romperla).
- **H_enc**: variazioni mono-occhio esistono in continuo
  ma sono nascoste dalla quantizzazione a 8 zone.

Misura a livelli: **L1** continuo (h,v per occhio,
correlazioni, attraversamenti di bordo per passo) →
**L2** quantizzato certificato (partizione eventi) →
**L3** proiezioni ANOVA vere (J=(1/8)11ᵀ, Q=I−J per
occhio; P00=J⊗J, P10=Q⊗J, P01=J⊗Q, P11=Q⊗Q su istogramma
di d ∈ R⁶⁴: energie ‖P_S h‖²) → **L4** risoluzione
rinfittita (8 bande → 16 zone/occhio → 256 stati).

## Ensemble perturbato

A, B (baseline) + **LATP/LATM** (offset laterale y0=±1.5
→ |h|~0.1–0.3,Attraversamento prolungato dei bordi di
banda) + **VERT** (lancio alto z0=2.4) + **OFF** (CI
generiche) + **BASYM** (stessa palla di B, occhio destro
spostato +1cm y, +3cm z — osservazione asimmetrica).

## Risultati

### L1 — continuo: gli occhi si muovono insieme

corr(Δh_L, Δh_R) ≈ **±1.0**, corr(Δv_L, Δv_R) = **1.0**
su tutte le traiettorie: a livello continuo le devianze
angolari dei due occhi sono quasi perfettamente
correlate — atteso, la baseline produce una parallasse
piccola rispetto al moto comune. I passi con
attraversamento asimmetrico di bordo sono rari:
A=0, LATP=6/1750 (0.34%), BASYM=8/1750 (0.46%).

### L2 — quantizzato: i perturbati popolano 7_L/7_R

| Traj | 7_L | 7_R | 49 | L4 single-eye |
|------|-----|-----|-----|---------------|
| A    | 0    | 0    | 0.33% | 0     |
| LATP | 0.17%| 0.17%| 0.11% | 0.69% |
| LATM | 0.17%| 0.17%| 0     | 0.69% |
| VERT | 0    | 0    | 0.23% | 0     |
| OFF  | 0.13%| 0.13%| 0.13% | 0.53% |
| BASYM| 0.23%| 0.23%| 0.06% | 0.57% |

Con perturbazioni asimmetriche i settori 7_L/7_R **si
popolano** — ma sempre in coppie esatte (7_L=7_R): ogni
attraversamento differenziale fra i due occhi appare
come una coppia L-only/R-only a step adiacenti (un occhio
attraversa il bordo uno step prima dell'altro). Non è un
vincolo: è la struttura temporale degli attraversamenti.

### L3 — proiezioni ANOVA su R⁶⁴ (il criterio decisivo)

Energie dell'istogramma di d (normalizzate):

| Traj | V₀ | V_L | V_R | V_M |
|------|-----|------|------|------|
| A    | 1.6% | 10.9% | 10.9% | 76.6% |
| LATP | 1.6% | 11.0% | 11.0% | 76.5% |
| BASYM| 1.6% | 11.0% | 11.0% | 76.5% |

(e quasi identiche condizionate ai soli d≠0: V_L=V_R
~8–14%, V_M ~62–79%). Le componenti V_L,V_R **non sono
nulle**: portano ~11% dell'energia dell'istogramma —
la loro sorgente è in gran parte il picco di d=0 che si
proietta su tutti i settori, ma restano presenti anche
se si esclude. V_L=V_R esattamente perché gli
eventi asimmetrici arrivano in coppie speculari.

### L4 — risoluzione rinfittita

A parità di traiettoria, la quantizzazione a 16 zone
raddoppia~triplica il tasso di eventi mono-occhio
(LATP: 0.34% → 0.69%): **una parte delle variazioni
mono-occhio esiste ma è sotto la risoluzione delle 8
zone** → supporto parziale per H_enc.

## Verdetto sulle tre ipotesi

- **H_phys (vincolo fisico)**: **rifiutata come
  proprietà generale** — perturbazioni e osservatore
  asimmetrico producono eventi 7_L/7_R non nulli. Resta
  vera *nei regimi testati al baseline*: correlazione
  continua ~1.
- **H_geom (geometria)**: **parzialmente confermata** —
  la baseline mantiene gli occhi correlati; i cambi
  asimmetrici compaiono solo quando la traiettoria
  straddle i bordi di banda o l'osservatore è asimmetrico.
- **H_enc (codifica)**: **parzialmente confermata** —
  la risoluzione rinfittita rivela ~2× eventi mono-occhio;
  la quantizzazione a 8 zone ne nasconde una frazione.

## Conclusione onesta

1. I 49 «modi misti» **non sono l'unica dinamica
   possibile**: la popolazione di 7_L/7_R è piccola ma
   non nulla quando si perturba il sistema — coerente
   con la decisione di non abbandonarli.
2. Il vuoto osservato in #1397 era **soprattutto un
   artefatto di campionamento** (traiettorie baseline
   simmetriche e rarefatte), con un contributo di
   risoluzione quantizzata.
3. Il vincolo osservato ha origine **geometrica e di
   codifica**, non dinamica: stessa palla, stessa
   fisica, ma il campionamento deve includere
   traiettorie eccentriche e/o osservatori asimmetrici
   per popolare i settori singoli.

Status: **ORIGINE = GEOMETRIA+CODIFICA (non fisica) —
settori 7_L/7_R popolabili con perturbazioni; risoluzione
8-zone ne nasconde una frazione**.
