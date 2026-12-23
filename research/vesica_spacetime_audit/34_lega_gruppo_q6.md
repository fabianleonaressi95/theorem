# Legge di gruppo per Q6: NO-GO circoscritto — PR #1388

Script: `scripts/audit_group_law_coding.py` →
`audits/GROUP_LAW_CODING.json`.

## Il teorema

> **Nessun gruppo di ordine 64 che agisce regolarmente
> sugli stati Q6 può preservare la partizione ANOVA
> {1,7,7,49}.**

**Dimostrazione**: la partizione ha un blocco **singleton**
{(0,0)} — lo stato di riferimento K'un. Qualsiasi
permutazione che preserva la partizione deve fissare quel
punto → l'azione ha un punto fisso globale → non è
transitiva → non può essere regolare. ∎

## Perché è un risultato e non un fallimento

- **XOR/F₂⁶**: transitivo (legge di gruppo) ma **non**
  preserva i settori — coerente col NO-GO
- **GL(3,2)×GL(3,2)**: preserva i settori ed è **intransitivo**
  (4 orbite = i settori) — la simmetria massima
- **UT(3,2)×UT(3,2)** (candidato Sylow-2): fallisce perché
  l'azione lineare fissa l'origine — coerente col NO-GO

## La lettura filosofica

Lo stato di riferimento (0,0) è **strutturalmente
necessario**: i settori misurano *deviazione da esso*.
Una legge di gruppo transitiva cancellerebbe la
distinzione riferimento/deviazione — il K'un è il prezzo
algebrico della partizione.

## Vie di fuga registrate

- legge di gruppo su stati × etichetta ausiliaria (|G|>64)
- settori come oggetti statistici (non ammettono legge)
- legge di gruppo sullo **spazio delle funzioni**
  L²(Q6), non sull'insieme degli stati

## Stato issue #764 — problema 2

**NO-GO CIRCOSCRITTO: PROVATO.** L'alternativa "teorema
di esistenza" è impossibile nei termini richiesti —
e la ragione è ora un teorema, non un'assenza.
