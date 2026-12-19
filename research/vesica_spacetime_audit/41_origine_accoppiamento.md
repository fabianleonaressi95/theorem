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

| Traj | 7_L | 7_R | 49 | L4 single-eye (16 zone/eye) |
|------|-----|-----|-----|----------------------------|
| A    | 0    | 0    | 0.33% | 0      |
| B    | 0.114% | 0.114% | 0.171% | 0.343% |
| LATP | 0.171% | 0.171% | 0.114% | 0.800% |
| LATM | 0.171% | 0.171% | 0      | 0.800% |
| VERT | 0    | 0    | 0.229% | 0      |
| OFF  | 0.133% | 0.133% | 0.133% | 0.533% |
| BASYM| 0.229% | 0.229% | 0.057% | 0.571% |

Con perturbazioni asimmetriche i settori 7_L/7_R **si
popolano**. In questo ensemble i conteggi marginali sono
uguali per ogni traiettoria (ad esempio LATP: 3 eventi
7_L e 3 eventi 7_R), ma il controllo esplicito degli
indici temporali trova **zero coppie opposte a passi
adiacenti**. La distanza minima tra un evento 7_L e un
evento 7_R è 2–6 passi, quando entrambi sono presenti.
Quindi l'uguaglianza dei conteggi non autorizza a parlare
di coppie temporali speculari: è una simmetria aggregata
del campione scelto.

### L3 — proiezioni ANOVA su R⁶⁴ (il criterio decisivo)

Energie dell'istogramma di d (normalizzate; attenzione:
l'istogramma include il grande atomo di persistenza d=0):

| Traj | V₀ | V_L | V_R | V_M |
|------|-----|------|------|------|
| A    | 1.6% | 10.9% | 10.9% | 76.6% |
| LATP | 1.6% | 11.0% | 11.0% | 76.5% |
| BASYM| 1.6% | 11.0% | 11.0% | 76.5% |

(e quasi identiche condizionate ai soli d≠0: V_L=V_R
~8–14%, V_M ~62–79%). Le componenti V_L,V_R **non sono
nulle**: portano ~11% dell'energia dell'istogramma —
una parte rilevante della loro energia nell'istogramma
completo deriva dal picco d=0, che si proietta anche sui
settori Q⊗J e J⊗Q. Per questo la misura più informativa
per gli eventi dinamici è anche quella condizionata a d≠0:
nel campione corrente V_L e V_R sono circa 7.8–14.3% e
V_M circa 61.7–79.3%. Questi valori sono descrittivi e
fragili: il numero di cambi non nulli è soltanto 4–9 per
traiettoria. V_L=V_R nei risultati riportati perché gli istogrammi
marginali L/R hanno energie uguali in questo ensemble;
il controllo temporale non mostra coppie adiacenti.
L'uguaglianza ANOVA è quindi una proprietà aggregata
dei dati campionati, non una legge di accoppiamento
istantaneo dei due occhi.

### L4 — risoluzione rinfittita

Correzione di riproducibilità: la prima versione del codice
aggiungeva soltanto sei soglie, quindi implementava 14
zone/occhio (196 stati), non le 16 dichiarate. Mancava
la soglia mediana della banda esterna [0.5186, π/2].
Ora L4 divide tutte e quattro le bande: sette soglie,
otto bande, 16 zone/occhio e 256 stati binoculari.
I valori L4 della tabella sono stati ricalcolati con la
soglia esterna inclusa. Per LATP e LATM gli eventi
mono-occhio passano da 0.171% a 0.800% (circa 4.7×);
per B da 0.229% a 0.343% (1.5×). Il rapporto dipende
dalla traiettoria: non esiste un unico fattore universale.
Questo sostiene H_enc nel modello e nell'ensemble testati,
ma non quantifica una perdita fisiologica generale.

## Verdetto sulle tre ipotesi

- **H_phys (vincolo fisico)**: **non supportata come
  proprietà generale** — perturbazioni e osservatore
  asimmetrico producono eventi 7_L/7_R non nulli nel
  modello. Non è una confutazione di ogni possibile
  vincolo fisico: il test riguarda un modello pinhole
  sintetico e un ensemble finito.
- **H_geom (geometria)**: **parzialmente confermata** —
  la baseline mantiene forti correlazioni tra le
  osservabili; gli eventi asimmetrici compaiono in
  traiettorie eccentriche e con geometria osservatore
  asimmetrica. Correlazione non significa identità
  cinematica né accoppiamento causale.
- **H_enc (codifica)**: **parzialmente confermata** —
  la risoluzione rinfittita rivela più eventi mono-occhio
  per alcune traiettorie (LATP/LATM: 0.171% → 0.800%);
  il fattore varia e dipende dal campionamento.

## Conclusione onesta

1. I 49 «modi misti» **non sono l'unica dinamica
   possibile**: la popolazione di 7_L/7_R è piccola ma
   non nulla quando si perturba il sistema — coerente
   con la decisione di non abbandonarli.
2. Il vuoto osservato in #1397 era **soprattutto un
   artefatto di campionamento** (traiettorie baseline
   simmetriche e rarefatte), con un contributo di
   risoluzione quantizzata.
3. Nel modello testato, geometria e risoluzione
   contribuiscono alla popolazione osservata dei settori
   singoli. Non è identificata una causa fisica generale,
   né è dimostrato che geometria e codifica siano le
   sole cause possibili.

Status: **GEOMETRIA+CODIFICA contribuiscono nel modello sintetico testato —
settori 7_L/7_R popolabili con perturbazioni; risoluzione
8-zone ne nasconde una frazione**.


## Nota di audit sulla risoluzione L4

La prima implementazione L4 ometteva la divisione della banda angolare esterna e quindi non realizzava la cardinalità dichiarata. La correzione è stata applicata a `scripts/audit_q6_coupling_origin.py` e i risultati L4 in `audits/Q6_COUPLING_ORIGIN.json` sono stati ricalcolati indipendentemente con 7 soglie, 8 bande per occhio e 256 stati binoculari. Il confronto L2→L4 va riferito a questi nuovi valori, non alla precedente tabella a 14 zone.


## Controllo temporale 7_L / 7_R

L'audit ora registra gli indici dei passi in cui si verificano gli eventi mono-occhio. I conteggi 7_L e 7_R sono uguali in ciascuna traiettoria, ma non esistono coppie opposte a passi adiacenti. Le distanze minime osservate sono: B=2, LATP=3, LATM=3, OFF=6, BASYM=2 passi. Questo corregge la precedente interpretazione secondo cui gli eventi arriverebbero sempre in coppie adiacenti. È una proprietà aggregata del campione, non una regola temporale.

