# Domini numerici — catalogo delle capability

Ogni dominio numerico è un **backend** per il motore geometrico. Non
tutti i domini supportano le stesse operazioni: questo catalogo
dichiara, per ciascuno, che cosa è esatto, che cosa è approssimato,
che cosa è impossibile. La geometria su un dominio usa solo le
operazioni che quel dominio ammette davvero — mai per analogia.

Legenda capability:

- **exact**: operazione esatta (simbolica o certificata);
- **approx**: solo numerica floating-point;
- **—**: operazione non definita/inesistente nel dominio;
- **MV**: multi-valore (più risultati possibili, es. radici complesse coniugate);
- **ND**: non definita per alcuni input (es. `1/0`, `sqrt` di negativi);
- **ord**: esiste un ordinamento naturale compatibile.

## Campi e anelli classici

| Dominio | Tipo | +,−,× | ÷ | ord | sqrt | completezza | Note |
|---|---|---|---|---|---|---|---|
| `ℕ` | semianello | exact | — | ord | — | — | solo +,×; no sottrazione |
| `ℤ` | anello | exact | ND (solo divisori) | ord | — | — | no divisione esatta |
| `ℚ` | campo | exact | exact (x≠0) | ord | ND (solo quadrati) | — | non completo: `√2` assente |
| `ℝ` | campo | approx (IEEE) / exact (simbolico) | approx/exact | ord | exact su ≥0 | sì | `ℝ` come tipo computazionale = reali calcolabili o intervalli |
| `ℂ` | campo | approx/exact | approx/exact | — | MV | — | nessun ordinamento; `i²=−1` |
| `𝔽_p`, `𝔽_q` | campo finito | exact | exact (x≠0) | — | parziale | — | `p` primo o `q=p^n`; wrap-around |
| `ℚ_p` | campo p-adico | exact | exact | — | parziale | — | ultrametrica: `|a+b|≤max(|a|,|b|)` |
| `*ℝ` iperreali | campo non arch. | exact (simbolico) | exact | ord | ND | — | infinitesimi/infiniti; non calcolabile in generale |
| `No` surreali | campo (proper class) | exact | exact | ord | parziale | — | classe propria; formalmente distinto da `*ℝ` |
| `ℚ(ε)` duali | anello | exact | ND | — | — | — | `ε²=0`; nilpotenti |
| `ℂ'` split-complex | anello | exact | ND | — | MV | — | `j²=+1`; zero divisors |
| `𝔹` bicomplessi | anello | exact | ND | — | MV | — | `ij=ji`; 4 componenti idempotenti |
| `ℍ` quaternioni | anello (division) | exact | exact | — | ND | — | non commutativo; `i²=j²=k²=ijk=−1` |
| `𝕆` ottetti | anello (non assoc.) | exact | exact | — | ND | — | non associativo; `H`-moduli |
| `Cl_n` Clifford | algebra | exact | ND | — | ND | — | `e_i e_j + e_j e_i = −2δ_{ij}` |
| tropicale `(ℝ∪{∞},max,+)` | semianello | exact | ND | ord | — | — | `a⊕b=max(a,b)`, `a⊗b=a+b` |
| serie formali `K[[x]]` | anello locale | exact | ND | — | — | — | solo operazioni formali; no valutazione |
| serie di Hahn `K((G))` | corpo | exact | exact | — | — | — | esponenti in `G` ordinato |

## Strutture derivate

| Dominio | Base | Capacità | Note |
|---|---|---|---|
| `M_n(D)` matrici | `D` campo/anello | +,×,det, autovalori | autovalori: `ℝ`→reali, `ℂ`→complessi; `M_n(ℚ)` solo simbolico |
| operatori bounded `B(H)` | `H` Hilbert | norma, aggiunto, spettro | spettro solo approssimato in genere |
| `Ball`/`Interval` | `ℝ` o `ℚ` | +,× arrotondato | **certificato**: contiene il valore vero; arrotondamento controllato |
| `ℝ_alg` reali algebrici | `ℚ` | esatto via polinomi | `√2` esatto; `π`, `e` non inclusi |
| `ℚ̄` numeri algebrici | `ℚ` | esatto | include `ℂ`-algebrici; non include `π` |
| `ℚ_computable` | `ℚ`+algoritmi | esatto | solo numeri con procedura finita; `π` sì, `Ω` no |

## Regole d'uso per il motore

1. **Mai mescolare domini senza morfismo dichiarato.** Una
   proiezione `ℚ→ℝ` è dichiarata; un'identificazione `ℍ≅ℝ⁴` è una
   scelta di rappresentazione, non un'identità algebrica.
2. **Ordine ⇒ geometria.** Le operazioni "distanza", "sfera",
   "confronto" richiedono `ord` o una norma esplicita. Su `ℂ`, `ℍ`,
   `𝕆`, p-adici, tropicali la nozione di sfera euclidea non si
   applica direttamente: serve una riscrittura del concetto.
3. **Non commutatività ⇒ attenzione.** `ℍ`, `𝕆`, `Cl_n`, operatori:
   l'ordine di moltiplicazione conta; "prodotto scalare" e
   "prodotto vettoriale" vanno definiti caso per caso.
4. **Approssimazione dichiarata.** `approx` non è `exact`:
   i risultati floating-point vanno marcati `NUMERIC`, mai
   `EXACT_CERTIFICATE`.
5. **Campi finiti e non archimedei** non supportano il teorema di
   Bolzano–Weierstrass, l'IVT, né la completezza di Dedekind nella
   forma reale: servono versioni alternative (vedi voci del canone
   con `requires: padic-field` o `finite-field`).
6. **Tropicale**: `+` classico diventa `max`, `×` diventa somma —
   la "geometria tropicale" è un programma a parte, non un caso
   limite silenzioso.

## Implementazione

Il kernel del motore (`src/geometry/` — da costruire) deve
rappresentare ogni dominio come un oggetto con:

- operazioni base tipizzate (`add`, `mul`, `neg`, `inv?`, `sqrt?`,
  `compare?`);
- flag di capability (exact/approx/MV/ND);
- morfismi di embedding dichiarati verso altri domini;
- classificatore di degenerazioni (divisore nullo, radice
  multipla, saturazione in campi finiti).

Un dominio senza `ord` rifiuta i test di disuguaglianza; uno senza
`inv` rifiuta la divisione; uno senza `sqrt` rifiuta la
normalizzazione euclidea — con errore tipato, non con `NaN`.
