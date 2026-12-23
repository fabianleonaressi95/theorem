# C60-Q6-KINEMATIC-001 — C₆₀ + 3 assi + 1 vincolo radiale = 64 stati Q6

**Stato**: ipotesi numerica e geometrica; OPEN.
**Collegamento**: issue #1332; Q6 = T×T; TCREST-VESICA-001;
LAWSON-VESICA-Q6-001.

## La decomposizione proposta

```
64 = 60 (vertici C₆₀) + 3 (assi x,y,z) + 1 (vincolo radiale)
```

da confrontare con la decomposizione consolidata di Q6:

```
64 = 1 + 7 + 7 + 49
```

Non basta che le somme combacino: serve una mappa che rispetti
adiacenze, simmetrie e trasformazioni. `⊔` è un'unione di etichette,
non un'identificazione di oggetti geometrici.

## Fatto di simmetria candidato (da verificare)

Il gruppo delle rotazioni icosaedriche ha **esattamente 60
elementi** e C₆₀ ha **60 vertici**: un candidato naturale per la
corrispondenza vertice↔stato è l'azione del gruppo di rotazione
sui propri vertici (4 orbite di stabilizzatore: 12 vertici di
tipo pentagono, 20+... da classificare). Verificare se l'azione è
libera o ha stabilizzatori non banali — determina se la mappa è
biiettiva o solo G-equivaria.

## Legge cinematica candidata

Per ogni vertice `i`:

```
r_i(t) = c(t) + R·R(t)·u_i ,   ||r_i(t) − c(t)|| = R
```

- `c(t)`: centro del pallone (collegabile a X_⊙ o al baricentro);
- `R(t)`: rotazione;
- `u_i`: 60 direzioni radiali iniziali;
- i 3 assi etichettano il riferimento; il vincolo radiale fissa
  tutti i vertici sulla sfera di raggio R.

Due istanti `t₁,t₂` con `|c₂−c₁| = R` producono la condizione di
vesica sulle proiezioni (vedi LAWSON-VESICA-Q6-001).

## Infrastruttura esistente nel repo (da riusare)

- `scripts/audit_c60_q6_bridge.py` + `tests/test_c60_q6_bridge.py`:
  complessi cellulari — C₆₀ ha 60/90/32 celle (β = 1,0,1);
  Q6 ha 64/192/240 celle (β₂ = 111); Kathara uccide la classe
  fondamentale di C₆₀.
- `scripts/audit_q6_c60_v4_equivariance.py`, `_v4_locality.py`:
  audit di equivarianza V4.
- `tests/test_c60_stone_wales.py`, `test_c60_sw_orbits.py`:
  orbite di Stone–Wales (i difetti che muovono i vertici).
- `tests/test_c60_graph_huckel_bridge.py`: ponte grafo–Hückel.

## Test 1 eseguito — risultato (audit `c60_q6_vertex_bijection`)

**A) Simmetria: PROVED.** Il gruppo di rotazione icosaedrico I
(ord. 60) agisce sui 60 vertici in modo **semplamente transitivo**:
orbita unica di dimensione 60, tutti gli stabilizzatori banali.
Quindi esiste una biiezione canonica (a meno di scelta del
puntobase) `V(C₆₀) ↔ I`. I 12 pentagoni sono confermati
(24 5-cicli orientati).

**B) Ostruzione adiacenza: PROVED (negativa).** Nel repo Q6 è
l'ipercubo a 6 bit: 64 vertici, 192 archi Hamming-1, grafo
**bipartito** (32/32). Poiché C₆₀ contiene 5-cicli, **nessuna
mappa iniettiva V(C₆₀) → V(Q6) può preservare l'adiacenza**:
un 5-ciclo non si immerge in un grafo bipartito.

**Conseguenza per l'ipotesi `64=60+3+1`:** la corrispondenza
vertici↔stati non può essere un embedding di grafo. O la
corrispondenza non preserva l'adiacenza ipercubica, oppure la
nozione di adiacenza pertinente per gli stati Q6 non è il flip
di bit. La biiezione `V(C₆₀)↔I` resta valida come
corrispondenza di simmetria, non come mappa di grafo.

## Test 5 eseguito — partizione degli stati (audit `q6_state_partition`)

**Aritmetica: verificata.** Con `RADIAL={(0,0)}`, `ASSI` = 3 stati,
`VERTICI` = rimanenti 60, la partizione `{60,3,1}` è coerente in
cardinalità per ogni scelta.

**Intersezione con i blocchi canonici `1+7+7+49`:**
- Assi nel primo fattore `(w,0)`: intersezione `{0,4,7,49}` —
  i 60 vertici = B01(7) + B11(49) + 4 residui di B10.
- **Tutte e 35 le scelte** di 3 trigrammi fra i 7 non nulli danno
  lo stesso vettore: l'aritmetica non distingue le scelte.

**Simmetria: distingue.**
- Assi in un solo fattore: preservate dalle 12 permutazioni di bit
  ma **non** dallo swap `(t,s)→(s,t)` dei due fattori — rompe la
  simmetria T×T.
- **Assi diagonali `(w,w)`, w∈{1,2,4}**: unica scelta preservata
  anche dallo swap; intersezione `{0,7,7,46}` — i 60 vertici =
  B10(7) + B01(7) + 46 residui di B11. Le 3 assi diagonali cadono
  dentro B11.

**Lettura candidata**: se i due fattori T sono spazio e tempo,
gli assi diagonali `(w,w)` sono direzioni che compaiono in entrambi
i fattori — coerente con direzioni nulle/luminose. Restano OPEN:
se i 60 stati-residuo possano supportare la struttura di C₆₀ con
un'adiacenza non ipercubica, e se la partizione diagonale sia
quella fisicamente rilevante.

## Test decisivi (in ordine)

1. ~~Biiezione esplicita~~ — **fatta**: azione simply-transitive
   di I su V(C₆₀) (60↔60 canonica); embedding in Q6 **impossibile**
   per adiacenza ipercubica (grafo bipartito vs 5-cicli).
2. ~~Adiacenza~~ — **risolta negativamente**: impossibile per
   adiacenza ipercubica (ostruzione bipartita); resta aperta per
   adiacenze alternative (es. mappa di stati non insiemistica).
3. **Simmetria**: l'azione di I_h (ordine 120) su C₆₀ vs
   l'automorfismo di T×T su Q6 — stessi quozienti?
4. **Cinematica**: integrare `r_i(t)` per un `R(t)` dato, proiettare
   su un piano, misurare la condizione di vesica `|c₂−c₁|=R`.
5. **Decomposizione**: classificare i 64 stati Q6 come
   {60 vertici, 3 assi, 1 vincolo} E come {1,7,7,49} — le due
   partizioni devono essere compatibili o la seconda è decorativa.

## Cosa non è dimostrato

- che `60+3+1` sia una partizione naturale di Q6 e non una
  coincidenza numerica;
- che i 4 stati supplementari abbiano un significato geometrico;
- che la legge `r_i(t)` produca le simmetrie di Lawson.
