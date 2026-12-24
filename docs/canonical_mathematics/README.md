# Canone matematico incrociato — `docs/canonical_mathematics/`

Registro dei **teoremi matematici esistenti** usati come materia prima
dal programma fondato su `AX-POINT-001` (`axioms/AX-POINT-001.md`,
issue #1332).

## Principio fondamentale

Il canone è **importato, non derivato**. Nessuna voce `E` (Established)
discende da `AX-POINT-001`: discende dalle matematiche pubblicate.
La derivazione di strutture specifiche (piano euclideo, sfera,
proiezione `Q`) richiede estensioni assiomatiche dichiarate, e ogni
voce dichiara i prerequisiti strutturali nel campo `requires`.

**Non attribuire prove inesistenti**: una voce `E` cita un teorema
noto; non dice che *noi* l'abbiamo dimostrato. Le voci `D`/`N` del
repository indicano invece risultati dimostrati/verificati nel
progetto, con riferimento al file.

## Struttura

| File | Dominio | Voci |
|---|---|---|
| `00-logic-set-theory.md` | Logica, insiemi, modelli | LOG, SET |
| `10-arithmetic-algebra.md` | Aritmetica, campi, Galois | ARI, ALG |
| `20-linear-algebra.md` | Spazi vettoriali, operatori | LIN |
| `30-classical-geometry.md` | Euclidea, proiettiva, analitica, **vesica piscis** | GEO |
| `40-analysis.md` | Analisi reale e complessa | ANA |
| `50-topology.md` | Topologia e topologia algebrica | TOP |
| `60-number-theory.md` | Teoria dei numeri, p-adici, gruppi finiti | NUM |
| `70-combinatorics.md` | Combinatoria, grafi, matroidi | COM |
| `80-probability-dynamics.md` | Probabilità, statistica, dinamica | PRO |
| `90-differential-geometry.md` | Geometria differenziale e riemanniana | DIF |
| `NUMERIC_DOMAINS.md` | Catalogo capability dei sistemi numerici | — |
| `SCHEMA.md` | Formato voci, etichette, prerequisiti | — |
| `PREREQUISITES.json` | Vocabolario controllato `requires` | — |
| `SOURCES.md` | Archivi formali esterni di riferimento | — |
| `MASTER_REGISTER.{csv,json,md}` | Registro generato | — |

## Fonti esterne

Il canone è incrociato con gli archivi di matematica formalizzata
(`SOURCES.md`): Mathlib4 (Lean 4), Metamath `set.mm`, Archive of
Formal Proofs (Isabelle/HOL), Mathematical Components (Rocq/Coq),
HOL Light, più TGTP e TPTP per problemi e benchmark. Ogni voce `E`
puntuale può essere collegata alla formalizzazione esterna
corrispondente quando disponibile.

## Regole

1. **Stati**: `E` established, `AX` schema/assioma, `D` derived here,
   `N` numerically verified, `C` conjectural, `O` open.
2. **`requires`**: tag dallo [vocabolario controllato](SCHEMA.md#vocabolario-dei-prerequisiti);
   dichiara la struttura necessaria, non la sua derivabilità.
3. **`depends`**: ID di altre voci canon o `AX-POINT-001`; il grafo
   delle dipendenze è generato in `MASTER_REGISTER.json`.
4. **Nessun `sorry`**: una voce non può essere marcata `PROVED`/`E`
   se la sua dimostrazione non esiste in letteratura o nel repo.
5. **Vesica piscis**: la configurazione è coperta dalle voci
   CANON-GEO-026…030, inclusa l'audit esatta del repository
   (`audits/VESICA_THREE_CIRCLE_GOLDEN_HOMOTHETY_2026-11-23.md`,
   branch `sphere-streamlit-prototype`), marcata `N` perché è un
   audit esatto di un modello specifico, non un teorema generale.

## Generazione

```
python scripts/build_canon_register.py
```

produce `MASTER_REGISTER.csv|json|md`. I file generati sono
committati; la CI (`canon-register-reproducibility`) verifica che la
rigenerazione sia identica.
