# Ideal observer: misura del canale — PR #1389

Script: `scripts/audit_ideal_observer.py` →
`audits/IDEAL_OBSERVER.json`.

## Cosa è stato costruito

Osservatore sul canale a 64 stati: stimolo
`S=(h_c, δ)` (devianza ciclopica + disparità),
rumore gaussiano per occhio, etichette di zona,
compito decisionale = segno della disparità
(prossima/lontana).

## Risultati — e il finding onesto

| Misura | Valore |
|--------|--------|
| Curva psicometrica | **piatta ~0.5** — il classificatore non legge il segno della disparità |
| **I(δ; Z₆₄) diretto** | **0.24 bit** — informazione debole ma non nulla |
| Distanza L1 fra distribuzioni ±δ | ~0.02 — quasi identiche |

## Interpretazione

La quantizzazione a 8 zone (**bande ~0.1–0.5 rad**)
distrugge la disparità fine: l'acuità stereoscopica
umana (~1e-4 rad) è **3 ordini di grandezza sotto** la
risoluzione delle zone. Il canale discreto è
fondamentalmente troppo grosso per compiti di
stereoacuità — non è un fallimento del classificatore,
è un limite del canale.

## Confronto con i risultati precedenti

- I(S;Z₆₄)=3.02 bit (#1385) misurava informazione su
  (h,v,δ) **congiunta** — la componente δ da sola è
  solo 0.24 bit: la maggior parte del segnale è
  posizionale, non di profondità
- Il settore 49 (2.83 bit) porta informazione fine, ma
  non specificamente di *segno di disparità*

## Stato issue #764 — problema 5

**PARZIALE**: MI del canale misurata (0.24 bit per δ);
prestazione decisionale mostra stereoacuità
quantization-limited. Inferenza bayesiana completa con
dati umani di confronto resta **OPEN**.
