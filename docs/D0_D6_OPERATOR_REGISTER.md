# D0–D6 — Registro degli operatori

## Schema obbligatorio

Per ogni operatore si registra:
- **ID**
- sorgente e destinazione
- dominio/codominio
- definizione
- ipotesi e unità
- proprietà da dimostrare
- perdita d'informazione
- test/certificato
- stato epistemico
- dipendenze documentali

## Registro iniziale

| ID | Operatore | Mappa | Proprietà/obblighi | Stato |
|---|---|---|---|---|
| G01 | distanza euclidea | (d: D0\times D0\to\mathbb R_{\ge0}) dopo scelta metrica | positività, simmetria, disuguaglianza triangolare | PROVED sotto assiomi metrici |
| G02 | parametrizzazione di retta | (\gamma:\mathbb R\to\mathbb R^n) | regolarità, orientamento, iniettività se richiesta | CONDITIONAL |
| G03 | sezione sferica | (S_R\cap\{z=z_0\}\to\) cerchio | raggio (\sqrt{R^2-z_0^2}) | PROVED |
| G04 | limite poligonale | (P_n=2nR\sin(\pi/n)\to2\pi R) | convergenza per (n\to\infty) | PROVED |
| G05 | intersezione Vesica | due dischi congruenti in (\mathbb R^2) | formula corda comune per distanza centri assegnata | PROVED |
| Q01 | prodotto Q6 | (T_L\times T_R\), (T=\mathbb F_2^3) | cardinalità 64 e partizione rispetto a (0,0) | EXACT_CERTIFICATE / combinatorio |
| Q02 | scambio dei fattori | ((x,y)\mapsto(y,x)) | fissa il riferimento, scambia i settori singoli, preserva il misto | EXACT_CERTIFICATE |
| Q03 | adiacenza Q6 | grafo/complesso definito sulle coordinate | rango, boundary identities, invarianti dipendono dal complesso dichiarato | EXACT_CERTIFICATE per ciascun audit |
| O01 | propagazione Maxwell | dati iniziali/sorgenti → campi ((\mathbf E,\mathbf B)) | esistenza/unicità nel regime e con condizioni dichiarate | CONDITIONAL |
| O02 | interazione luce-materia | campo + modello materiale → campo uscente | dipendenza da materiali, geometria, condizioni al contorno | CONDITIONAL |
| P01 | proiezione pinhole | (\Pi:(X,Y,Z)\mapsto(fX/Z,fY/Z)) in convenzioni camera standard | definita per (Z\ne0); dipende da frame e calibrazione | PROVED nel modello |
| P02 | proiezione oculare | scena → coordinate retiniche | richiede anatomia/ottica, rifrazione e geometria del recettore | MODELLO DA VERIFICARE |
| P03 | fusione binoculare | ((I_L,I_R)\to I_C) o rappresentazione ciclopica | non identificare fusione percettiva con media geometrica semplice | MODELLO DA VERIFICARE |
| P04 | codifica osservativa | (Phi:(I_L,I_R,context)\to Q6) | soglie, equivarianza, robustezza, copertura, hold-out | NUMERIC/OPEN secondo task |
| P05 | ricostruzione inversa | (Q6\to\widehat O) o stima | identificabilità, ambiguità, risoluzione | OPEN |
| I01 | canale binoculare | (S\to Z=(z_L,z_R)) | MI dipende da ensemble, rumore e partizione | NUMERIC per audit specifico |
| I02 | previsore temporale | storia/stato → (q_{t+1}) | confronto out-of-sample con baseline; non inferire da transizioni descrittive | OPEN |

## Note di rigore

1. Il modello pinhole è una proiezione prospettica ideale, non un modello completo dell'occhio.
2. La correzione a globo sferico è un confronto geometrico circoscritto: non sostituisce cornea, cristallino, retina curva, rifrazione e fisiologia.
3. Le mappe di codifica verso Q6 sono dipendenti da soglie e convenzioni. Il loro status deve seguire l'audit preciso, non essere generalizzato a tutte le scene.
4. Un operatore che perde informazione non può essere invertito senza ipotesi aggiuntive, prior o dati supplementari.
5. L'equivarianza (T(gx)=\rho(g)T(x)) deve essere distinta dalla semplice compatibilità visiva o da una corrispondenza numerica.

## Template per nuovi operatori

```yaml
id: X00
source_level: D?
target_level: D?
domain: "..."
codomain: "..."
definition: "..."
assumptions: []
units: "..."
properties_to_prove: []
information_loss: "..."
verification:
  method: "proof | exact_certificate | numeric | experiment"
  artifact: null
epistemic_status: "OPEN"
limitations: []
references: []
```
