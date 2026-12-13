# Q6-DOUBLE-SLIT-FRACTAL-001 — 49 correlazioni, interferenza e albero Q6

**Stato**: modello matematico falsificabile implementato e testato.
T1–T3 SUPERATI; T4 dato un esito **negativo informativo**.
**Collegamento**: issue #1332; C60-Q6-KINEMATIC-001.

## Modello (implementato)

`H = C⁷ ⊕ C⁷`, `ρ = γ|ψ⟩⟨ψ| + (1−γ)·diag(p,q)` — miscela convessa
PSD per γ∈[0,1] (la forma `C_ij = γ√(p_iq_j)e^{i(α_i−β_j)}` da sola
**non** è PSD: verificato, autovalore min −0.857; la miscela è la
costruzione corretta).

Su schermo: 7 modi per settore con posizioni di fenditura effettive
`±d/2 + spread`, ampiezze con fasi di propagazione. La formula
operativa `P(x) = diag + 2γ Re[A(x)B*(x)]` è quella del documento
di specifica: le 49 correlazioni collassano in `Re[A B*]` per la
scelta rank-1 — onestà: modelli C non-rank-1 darebbero pattern più
ricchi, da esplorare.

## Risultati (`scripts/q6_double_slit_decoherence.py`)

| γ | V central | D²+V² | |inter|max |
|---|---|---|---|---|
| 1.0 | 0.869 | 0.755 | 2.30 |
| 0.7 | 0.609 | 0.880 | 1.61 |
| 0.4 | 0.348 | 0.961 | 0.92 |
| 0.0 | 0.000 | 1.000 | 0.00 |

- **T1** struttura 7+7+49: OK.
- **T2** interferenza a γ=1: OK (frange visibili).
- **T3** attenuazione e scomparsa a γ=0: OK.
- **Dualità** `D²+V² ≤ 1` verificata per tutti i γ (D=√(1−γ²)).
- **ρ PSD** per tutti i γ testati (autovalori ≥ −1e-16).

## Albero di ramificazione (`scripts/q6_fractal_branching.py`)

Q6 = ipercubo a 6 bit, evoluzione `s → 6 vicini` con ampiezze a
fase random `T_k(s) = e^{iθ}/√6`, profondità 7, 6 rami iniziali:

| depth | N_eff | support | S (nats) | mean\|γ_ij\| |
|---|---|---|---|---|
| 1 | 6.00 | 6 | 1.79 | 0.000 |
| 3 | 14.00 | 26 | 2.86 | 0.259 |
| 5 | 11.38 | 32 | 2.88 | 0.336 |
| 7 | 12.77 | 32 | 2.89 | 0.402 |

**T4 — esito negativo informativo:**
- `N_eff` **saturo** (~13–17): nessuna crescita esponenziale di
  stati popolati — l'ipercubo è finito e la passeggiata ricorrente.
- `support ≤ 32`: la **bipartizione** dell'ipercubo (parità dei
  bit) limita ogni livello — stessa struttura vista nel test C60.
- `mean|γ_ij|` **cresce** con la profondità (0 → 0.40): i rami
  iniziali **si ricorvergono**, non decordano. Su un sistema chiuso
  finito non c'è ambiente che distingua i percorsi.
- Norma non conservata (drift ~30% a depth 7): `T` non è unitario;
  serve una quantum walk coin+shift per un modello unitario.

**Conclusione T4**: la ramificazione Q6 chiusa **non** produce un
albero frattale né decoerenza persistente. Per ottenere le due cose
servono (a) un ambiente tracciato via, oppure (b) dinamicità
unitaria con dissipazione modellata — è il prossimo esperimento.

## Cosa resta OPEN

- C non rank-1: 49 correlazioni indipendenti → pattern ricchi;
  verificare se la struttura 1+7+7+49 impone vincoli su C.
- Quantum walk unitaria su Q6 (coin+shift) per conservare la
  probabilità e studiare la decoerenza da ambiente esterno.
- Mappatura concreta: quale s ∈ Q6 rappresenta |A⟩/|B⟩?
- Il "pallone" C₆₀ resta collegato solo via la partizione stati,
  non via adiacenza (ostruzione bipartita già dimostrata).
