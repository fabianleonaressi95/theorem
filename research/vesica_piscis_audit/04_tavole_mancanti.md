# Audit — Tavole mancanti

## T1 — Doppio ricoprimento spinoriale 1 → {±1} → 2I → A₅ → 1

| Step | Gruppo | Ordine | Mappa | Nota |
|------|--------|--------|-------|------|
| 1 | {1} | 1 | — | identità |
| 2 | {±1} = Z₂ | 2 | inclusione in SU(2) | nucleo del ricoprimento |
| 3 | 2I ⊂ SU(2) | **120** | inclusione | gruppo binario icosaedrico |
| 4 | A₅ ≅ I ⊂ SO(3) | **60** | 2I → SO(3), π(g)=R_g | 2→1, kernel {±1} |
| 5 | {1} | 1 | proiezione | rotazione banale |

Ogni rotazione R∈A₅ ha esattamente due sollevamenti ±g∈SU(2). Un giro 2π in SO(3) → −g; 4π → +g. Il ricoprimento è proprietà del gruppo, non del pallone.

## T2 — Visione binoculare: due osservatori e horopter

O_L,O_R a baseline b. Ogni punto P produce due raggi. In stereo rettificato Z=fb/d, con focale f e disparità d in unità immagine coerenti. La triangolazione richiede calibrazione e corrispondenze. Il Vieth–Müller è il cerchio ideale a disparità nulla nel piano orizzontale; l'horopter empirico può discostarsene.

**Vesica:** sovrapposizione di regioni di visibilità ≠ disparità retinica; la profondità deriva dalla corrispondenza e triangolazione, non dall'area della lente.

## T3 — Zernike

Polinomi Z_n^m(ρ,θ) ortogonali sul disco unitario; dominio d'uso: fronte d'onda sulla pupilla. Il numero di coefficienti (ad esempio sette per canale) è un troncamento da dichiarare con ordinamento, normalizzazione e criterio. Non è un dato fisiologico automatico.

## T4 — Fibonacci/Zeckendorf

| n | Zeckendorf |
|---|---|
| 4 | 3+1 |
| 6 | 5+1 |
| 7 | 5+2 |
| 9 | 8+1 |
| 10 | 8+2 |
| 11 | 8+3 |
| 12 | 8+3+1 |

G_F={1,2,3,5,8,13} ha 6 elementi; G_Z={4,6,7,9,10,11,12} ne ha 7. Partizione 6+7, non 7+7.

## T5 — Pallone e A₅

V=60, E=90, F=32; 60−90+32=2. A₅ ha ordine 60, con classi 1,15,20,12,12. L'eventuale identificazione tra vertici e gruppo è una biiezione dipendente da un vertice base, non canonica.

## T6 — Vesica ↔ sfera

| 2D (vesica) | 3D (sfere) | Formula |
|---|---|---|
| corda comune L | diametro cerchio sezione | L=2r |
| altezza h | altezza lungo asse dei centri | h=2R−d |
| raggio della sezione | raggio cerchio intersezione | r=√(R²−d²/4), sfere congruenti |

## T7 — Trasporto FEEC della struttura anisotropa

**Diagramma da disegnare:** livello di riferimento → mappa di trasporto/restrizione Y_{s,r} → compressione delle forme M e A → pencil generalizzato (G,K) → operatore ridotto T=G⁻¹K → parte deviatorica dev(T) → confronto quantitativo con il livello di riferimento.

**Formula centrale:**
G_{s,r}=Y_{s,r}ᵀM_{1,r}Y_{s,r},  K_{s,r}=Y_{s,r}ᵀA_{1,r}Y_{s,r},  T_{s,r}=G_{s,r}^{−1}K_{s,r}.

Per dimensione ridotta 3:
||dev(T_{s,r})||_F ≥ ||dev(T_{s,*})||_F − ||dev(T_{s,r}−T_{s,*})||_F.

**Condizione di persistenza:** se il difetto deviatorico è minore dell'anisotropia deviatorica al riferimento, la parte anisotropa non si annulla.

**Controlli obbligatori:** rango pieno di Y; M SPD; confronto tra matrici nella stessa base tridimensionale identificata; norma del difetto effettivamente calcolata. Se la base cambia, usare un'identificazione ortogonale comune oppure confrontare G^{-1/2}KG^{-1/2} in un frame ortonormale coerente.

**Non confondere:** commuting del differenziale, isometria di massa, commuting del codifferenziale e convergenza spettrale sono proprietà distinte.
