# Teorema di trasporto anisotropo — PR #1363

Script: `scripts/audit_q6_anisotropic_transport.py` →
`audits/Q6_ANISOTROPIC_TRANSPORT.json`.

## Domanda

Quali pesature sugli archi preservano la decomposizione
ANOVA {1, 7_L, 7_R, 49} a livello vertice e la graduatoria di
purezza {same,mixed}×{L,R} a livello archi (k=1, FEEC)?

## Famiglie di pesi testate

| Famiglia | Definizione | Esito atteso |
|----------|-------------|--------------|
| U | uniforme | preserva |
| D | costante per direzione (6 parametri) | preserva |
| F | dipende solo dai bit dello stesso fattore | preserva |
| O | dipende dai bit dell'altro fattore | **LEAK** |
| R | casuale per arco | **LEAK** |

## Risultati (commutatori `[L_w, P_settore]` in norma F)

**Livello vertice** (Laplaciano 64×64 con pesi per posizione):

- U, D, F: commutatore ≤ 5e-15 → **preservano esattamente**
- O: max 3.39 → leak (7_L, 7_R, 49 tutti violati)
- R: max 3.55 → leak

**Livello k=1** (Laplaciano FEEC `M₁⁻¹(d₀M₀d₀ᵀ + d₁ᵀM₂d₁)`,
12 proiettori di purezza):

- U, D, F: commutatore ≤ 1.2e-15 → **preservano**
- O: 1.63 → leak; R: 6.33 → leak

## Teorema di trasporto anisotropo

> La decomposizione settoriale è trasportata **esattamente**
> dall'anisotropia che rispetta la graduatoria di fattore
> (pesi costanti nelle coordinate dell'altro fattore);
> l'anisotropia generica dipendente dalla posizione
> **perde** tra i settori.
>
> Il difetto di trasporto è **precisamente** la dipendenza
> dei pesi dalle coordinate dell'altro fattore.

Coerente con la letteratura FEEC (Arnold–Falk–Winther): i
tensori di diffusione anisotropi preservano la graduatoria
prodotto se e solo se sono block-diagonali rispetto ai
fattori.

## Conseguenza per il dossier FEEC

La "persistenza dell'anisotropia" non è un teorema universale:
vale **esattamente** per anisotropia strutturata per fattore.
Questo chiude il gap condizionale di #1358: il criterio è ora
un teorema con controesempi numerici (famiglie O, R).
