# Dossier 25 — Confronto dei difetti di curvatura: trasporto Fano di rango 7 e connessione BGTD di rango 2

**Scopo.** Confrontare in modo tipizzato il difetto esatto del trasporto ciclico Fano su (B_7) con l'ostruzione numerica della connessione BGTD già costruita su (B_7). Il confronto non identifica i due modelli e non deduce una riduzione (7\to2) dalla sola dimensione delle fibre.

## 1. I due oggetti da confrontare

### 1.1 Trasporto ciclico Fano, fibra (\mathbb R^7)

Sulla bipiramide (B_7), con vertici (A_+,A_-,e_0,\ldots,e_6), si scelgono
[
T_{A_\pm\to e_i}=I_7,\qquad T_{e_i\to e_{i+1}}=P,
qquad Pe_i=e_{i+1},quad P^7=I_7.
]
Le convenzioni dei cobordi covarianti sono quelle dello script
`scripts/audits/q6_b7_curved_transport_audit.py`:
[
(D_0^\nabla x)_{uv}=x_v-T_{uv}x_u,qquad
(D_1^\nabla y)_{abc}=T_{bc}y_{ab}+y_{bc}-y_{ac}.
]
Su ogni faccia ((A_\pm,e_i,e_{i+1})),
[
(D_1^\nabla D_0^\nabla x)_{(A_\pm,e_i,e_{i+1})}
=(I_7-P)x_{A_\pm}.
]
Il difetto locale è quindi (I_7-P). Poiché (P) è il ciclo di lunghezza sette, il suo spazio fissato è
[
\ker(I_7-P)=\mathbb R(1,1,1,1,1,1,1),
]
e
[
\operatorname{rank}(I_7-P)=6.
]
Le sette facce superiori ripetono lo stesso blocco sull'apice (A_+); le sette inferiori ripetono lo stesso blocco, indipendentemente, sull'apice (A_-). Pertanto il rango del difetto globale è
[
\boxed{\operatorname{rank}(D_1^\nabla D_0^\nabla)=6+6=12.}
]
Lo script calcola su (\mathbb Q), con eliminazione esatta, anche
[
\operatorname{rank}D_0^\nabla=62,quad
\operatorname{rank}D_1^\nabla=91,quad
\|D_1^\nabla D_0^\nabla\|_F^2=196,quad
\|D_1^\nabla D_0^\nabla\|_F=14.
]
Questi sono certificati del **modello ciclico scelto**; non sono invarianti già attribuiti a una connessione BBGN canonica.

### 1.2 Connessione BGTD, fibra (\mathbb R^2)

Nel modello BGTD su (B_7), il fibrato associato è
[
\mathcal E(\sigma)=\mathcal F(\sigma)\otimes\mathbb R^2\cong\mathbb R^2,
]
con spazi
[
C^0\cong\mathbb R^{18},\qquad
C^1\cong\mathbb R^{42},\qquad
C^2\cong\mathbb R^{28}.
]
I trasporti sono rotazioni (R_e=\exp(\alpha_eJ)\in SO(2)). Per la connessione BGTD Levi-Civita calcolata sulla bipiramide eptagonale, l'audit riporta
[
\|D_1^\alpha D_0^\alpha\|_F
=187.16180230089878
]
e, nel regime con torsione antisimmetrica sugli apici,
[
\|D_1^\alpha D_0^\alpha\|_F
=275.3666975302308.
]
Sono **valori numerici** prodotti dagli script BGTD; non sono ranghi. L'audit attuale non certifica il rango della matrice globale (D_1^\alpha D_0^\alpha\), quindi tale rango resta **OPEN**.

## 2. La distinzione cruciale: rango della fibra, rango locale e rango globale

Le tre nozioni seguenti non vanno confuse:

1. **Rango della fibra:** BGTD ha fibra reale di dimensione 2; il trasporto Fano qui scelto ha fibra reale di dimensione 7.
2. **Rango del difetto di olonomia locale:** per una rotazione (R(\theta)\in SO(2)),
   [
   \det(R(\theta)-I_2)=4\sin^2(\theta/2).
   ]
   Se (\theta\not\equiv0\pmod{2\pi}), allora
   [
   \operatorname{rank}(R(\theta)-I_2)=2.
   ]
   Nel modello Fano, invece, (\operatorname{rank}(P-I_7)=6).
3. **Rango dell'ostruzione globale (D_1D_0):** dipende da come i difetti locali sono assemblati, dalle incidenze, dalle identificazioni delle fibre e dalle dipendenze tra facce. Non coincide automaticamente con il rango della fibra né con il rango di un singolo blocco locale.

Quindi la locuzione “BGTD di rango 2” indica innanzitutto il **rango del fibrato associato**. Non autorizza a scrivere (\operatorname{rank}(D_1^\alpha D_0^\alpha)=2). Per il modello BGTD corrente il rango globale non è ancora stato calcolato.

## 3. Un ponte rappresentazionale esatto: decomposizione reale di (P)

La rappresentazione reale regolare di (C_7=\langle P\rangle) su (\mathbb R^7) si decompone come
[
\boxed{\mathbb R^7=\mathbb R\mathbf 1\oplus E_1\oplus E_2\oplus E_3,}
]
dove (\mathbf 1=(1,\ldots,1)) e ciascun (E_k) è un piano reale invariante di dimensione 2. Su (E_k), (P) agisce come una rotazione di angolo (2\pi k/7) (a seconda della convenzione di orientazione, il segno dell'angolo può invertirsi). Ne segue
[
(I-P)|_{\mathbb R\mathbf1}=0,qquad
\operatorname{rank}((I-P)|_{E_k})=2
quad(k=1,2,3),
]
e quindi
[
\operatorname{rank}(I-P)=2+2+2=6.
]

**Conseguenza.** Il difetto Fano di rango 6 non è un blocco irriducibile di dimensione 6: è la somma di tre difetti rotazionali reali di dimensione 2, uno per ciascuna frequenza non banale di (C_7). Questa è una compatibilità rappresentazionale esatta con il tipo di fibra (\mathbb R^2) usato da BGTD.

**Limite.** Non è ancora una riduzione del trasporto Fano alla connessione BGTD. Per ottenere una riduzione effettiva occorre scegliere una frequenza (k\in\{1,2,3\}), costruire proiettori (C_7)-equivarianti sulle componenti (E_k) in tutte le fibre e verificare che le mappe di trasporto, le restrizioni e gli operatori (D_0,D_1) rispettino tali proiettori. Inoltre le rotazioni (2\pi k/7) del modello ciclico non coincidono, in generale, con gli angoli BGTD dipendenti dalla geometria e dalla connessione.

La scelta di (k) non è canonica: le tre componenti (E_1,E_2,E_3) sono tre rappresentazioni reali non isomorfe di (C_7). Un ponte verso BGTD deve dichiarare quale componente seleziona e perché.

## 4. Tabella comparativa

| Quantità | Fano ciclico (\mathbb R^7) | BGTD (\mathbb R^2) |
|---|---:|---:|
| Complesso | (B_7=(9,21,14)) | (B_7=(9,21,14)) |
| Dimensioni (C^0,C^1,C^2) | (63,147,98) | (18,42,28) |
| Gruppo di trasporto | (C_7\subset SO(7)) | (SO(2)) |
| Difetto locale | (I_7-P), rango 6 | (R(\theta)-I_2), rango 2 se non banale |
| Rango globale (D_1D_0) | 12, esatto su (\mathbb Q) | non ancora certificato |
| Norma di Frobenius | 14, esatta | 187.1618 (BGTD-LC, numerica); 275.3667 (torsione anti-apice, numerica) |
| Natura epistemica | EXACT_CERTIFICATE per il modello ciclico | NUMERIC per gli osservabili BGTD citati |

## 5. Proposizioni e stato epistemico

**Proposizione A — rango del difetto ciclico.** Per il ciclo (P) di ordine 7 sulla base canonica di (\mathbb R^7), (\operatorname{rank}(I-P)=6).  
**Stato:** PROVED / EXACT_CERTIFICATE; segue dal fatto che il sottospazio fissato è esattamente quello delle coordinate costanti e dall'audit razionale.

**Proposizione B — decomposizione reale.** La rappresentazione regolare reale di (C_7) si decompone in una componente banale e tre piani rotazionali (E_1,E_2,E_3).  
**Stato:** PROVED; conseguenza della decomposizione di Fourier discreta su (C_7).

**Proposizione C — difetto locale SO(2).** Se (R(\theta)\ne I_2), allora (R(\theta)-I_2) è invertibile e ha rango 2.  
**Stato:** PROVED; (\det(R(\theta)-I_2)=4\sin^2(\theta/2)>0).

**Congettura/programma D — riduzione Fano–BGTD.** Esiste una scelta di frequenza (k), insieme a mappe di fibra compatibili con le incidenze di (B_7), che realizza un sottosistema di rango 2 del trasporto Fano e lo confronta con la connessione BGTD.  
**Stato:** OPEN. Non è conseguenza automatica della decomposizione (7=1+2+2+2).

## 6. Audit successivi necessari

1. Aggiungere allo script BGTD il calcolo del rango numerico di (D_1^\alpha D_0^\alpha), riportando tutti i valori singolari e una soglia esplicita; non etichettarlo come esatto.
2. Costruire le tre proiezioni di Fourier (\Pi_k\) su (E_k\subset\mathbb R^7) con coefficienti algebrici e verificare (P\Pi_k=\Pi_kP), (\Pi_k^2=\Pi_k), (\sum_k\Pi_k=I-\Pi_0).
3. Verificare se il trasporto su ogni spigolo preserva ciascun (E_k). Se sì, restringere (D_0^\nabla,D_1^\nabla) a ogni componente; se no, documentare il mescolamento tra frequenze.
4. Solo dopo, confrontare gli angoli (2\pi k/7) con le olonomie BGTD e cercare un intertwiner che preservi connessione e incidenze, non soltanto la dimensione 2.
5. Calcolare separatamente il rango numerico globale BGTD e non confonderlo con il rango 2 del fibrato.

## 7. Riferimenti interni riproducibili

- `scripts/audits/q6_b7_curved_transport_audit.py` — difetto Fano esatto.
- `scripts/audits/b7_bgtd_sheaf_torsion_bridge.py` — operatori BGTD e osservabili numerici.
- `scripts/audits/q6_b7_bgtd_connection_spectrum.py` — connessione BGTD e angoli.
- `audits/B7_BGTD_SHEAF_TORSION.json` — output numerico BGTD.
- `bibliography/fano-q6-bbgn/10_fascio_B7_connessione_BGTD_torsione.md` — dati BGTD.
- `bibliography/fano-q6-bbgn/21_q6_fibratura_fano_b7.md` — costruzione Fano su (B_7).

**Conclusione.** Il confronto mette in luce un ponte matematico preciso ma limitato: il difetto Fano (I-P) si scompone in tre blocchi reali bidimensionali, mentre BGTD usa fibre bidimensionali. Questo rende sensata una ricerca di riduzione per frequenze, ma non dimostra ancora che una delle tre componenti sia la connessione BGTD, né che il rango globale dell'ostruzione BGTD sia 2.


## 8. Proiettori di Fourier esatti e riduzione in tre settori reali

Sia \(\zeta=\exp(2\pi i/7)\) e sia \(P e_j=e_{j+1}\). Per \(k=1,2,3\), definiamo
\[
Q_k=\frac17\sum_{j=0}^6\zeta^{-kj}P^j,\qquad
\Pi_k=Q_k+Q_{7-k}
=\frac17\sum_{j=0}^6(\zeta^{kj}+\zeta^{-kj})P^j.
\]
Inoltre
\[
\Pi_0=\frac17\sum_{j=0}^6P^j.
\]
Questi sono proiettori reali: \(\Pi_k\) è il proiettore sul piano reale \(E_k\), mentre \(\Pi_0\) proietta sulle coordinate costanti.

La verifica è esatta nel campo reale ciclotomico
\[
K=\mathbb Q(t),\qquad t=\zeta+\zeta^{-1},\qquad
t^3+t^2-2t-1=0.
\]
I coefficienti necessari sono
\[
c_0=2,\quad c_1=t,\quad c_2=t^2-2,\quad
c_3=1-t-t^2,\quad c_{7-j}=c_j,
\]
con \(\Pi_k=\frac17\sum_j c_{kj}P^j\). Nel group algebra \(K[C_7]\), l'audit verifica
\[
\Pi_k^2=\Pi_k,\qquad
\Pi_k\Pi_\ell=0\ (k\ne\ell),\qquad
\Pi_0+\Pi_1+\Pi_2+\Pi_3=I_7.
\]
Poiché \(\operatorname{tr}(\Pi_k)=2\), ogni \(\Pi_k\) ha rango 2 e
\[
\mathbb R^7=\operatorname{im}\Pi_0\oplus
\operatorname{im}\Pi_1\oplus\operatorname{im}\Pi_2\oplus\operatorname{im}\Pi_3
=\mathbb R\mathbf1\oplus E_1\oplus E_2\oplus E_3.
\]

### Compatibilità con i trasporti e con i cobordi

Ogni trasporto di spigolo del modello è (I_7), (P) o (P^{-1}). Ogni blocco di incidenza usato in (D_0^\nabla,D_1^\nabla) è una combinazione di (I_7) e (P). Poiché (\Pi_k) è un polinomio in (P), commuta con tutti questi blocchi. Quindi i proiettori agiscono coerentemente su ogni copia di fibra in (C^0,C^1,C^2), e
\[
D_0^\nabla\Pi_k^{(0)}=\Pi_k^{(1)}D_0^\nabla,\qquad
D_1^\nabla\Pi_k^{(1)}=\Pi_k^{(2)}D_1^\nabla.
\]
La stessa identità vale per la composizione (D_1^\nabla D_0^\nabla). La riduzione per frequenze è pertanto un'invarianza effettiva del **modello ciclico scelto**, non soltanto una decomposizione astratta della fibra.

Su ciascun piano (E_k), (P) è una rotazione di angolo (2\pi k/7) (a segno vicino secondo convenzione), perciò (I-P) è invertibile su (E_k). Ogni faccia ha difetto locale di rango 2 su ciascun settore. I due apici sono indipendenti; pertanto
\[
\boxed{\operatorname{rank}\big((D_1^\nabla D_0^\nabla)|_{E_k}\big)=4
\quad(k=1,2,3),}
\]
e la somma dei tre contributi dà il rango globale 12 già calcolato. Il modo costante (E_0=\mathbb R\mathbf1) non contribuisce al difetto.

**Stato:** PROVED / EXACT_CERTIFICATE per le identità nel campo ciclotomico; la compatibilità con tutti i trasporti segue dalla loro forma (I,P,P^{-1}). Il calcolo è implementato in `scripts/audits/q6_b7_fourier_reduction_audit.py`.

### Cosa è stato e non è stato ridotto

Abbiamo ora tre sottosistemi reali invarianti bidimensionali (E_1,E_2,E_3) per il trasporto Fano ciclico. Non abbiamo ancora identificato nessuno di essi con BGTD: i trasporti BGTD dipendono dagli angoli geometrici della connessione e non sono, per definizione, le rotazioni costanti (2\pi k/7). La compatibilità d'intertwining tra una componente (E_k) e BGTD resta **OPEN** e richiede il confronto degli olonomi su tutti i cicli e delle mappe di restrizione, non soltanto la coincidenza della dimensione della fibra.


## 9. Confronto delle olonomie BGTD con le frequenze di Fourier

L'audit `scripts/audits/q6_b7_bgtd_fourier_holonomy_comparison.py` ricostruisce le olonomie BGTD sulle nove stelle duali dei vertici, derivando i segni direttamente dalle mappe di adiacenza tra facce `face_adj` definite in `q6_b7_bgtd_connection_spectrum.py`.

Sia `alpha=(e_0,...,e_6,a_0,...,a_6,b_0,...,b_6)` la lista degli angoli BGTD Levi-Civita. Per il ciclo duale orientato
`U_(i-1) -> U_i -> L_i -> L_(i-1) -> U_(i-1)`,
i quattro contributi sono rispettivamente `+a_i, -e_i, +b_i, +e_(i-1)`. Le olonomie sono:
- `h_A = Σ_i a_i`;
- `h_B = Σ_i b_i`;
- `h_(v_i) = e_(i-1) − e_i + a_i + b_i (mod 2π)`.

Questa convenzione per le rotazioni di trasporto non va confusa con la formula della torsione come 1-cocatena primale usata in un altro audit.

Per ogni settore di Fourier Fano, l'olonomia reale è una rotazione con angolo `θ_k = 2πk/7`, per `k = 1, 2, 3`, a meno del segno dovuto all'orientazione del ciclo. Il test confronta le classi di coniugio angolari, ammettendo entrambi i segni.

### Esito numerico dell'audit

Run GitHub Actions **52081644807**, conclusione `success`.

| Ciclo duale BGTD | Olonomia (rad) | Olonomia (gradi) |
|---|---:|---:|
| Stella dell'apice A | +1.029843300773 | +59.0056746941° |
| Stella dell'apice B | +1.029843300773 | +59.0056746941° |
| Ciascuna stella equatoriale vᵢ | −1.500954858973 | −85.9983786588° |

Le tre famiglie di angoli BGTD sui sette spigoli equatoriali, sui sette raggi superiori e sui sette raggi inferiori sono ciclicamente costanti modulo 2π, con dispersione massima numerica 4.45×10⁻¹⁶ radianti.

| Settore Fano | Angolo candidato ±θₖ (rad) | Distanza massima sulle 9 stelle |
|---|---:|---:|
| E₁ | ±0.897597901026 | 0.603356957948 rad |
| E₂ | ±1.795195802051 | 0.765352501278 rad |
| E₃ | ±2.692793703077 | 1.662950402304 rad |

Le due famiglie di stelle preferiscono frequenze diverse:
- apici A e B: il candidato più vicino è E₁, con errore 0.132245399747 rad;
- vertici equatoriali vᵢ: il candidato più vicino è E₂, con errore 0.294240943078 rad.

Il miglior compromesso globale è E₁, ma conserva un errore massimo di 0.603356957948 rad. L'esito è quindi `NO_MATCH_WITHIN_TOLERANCE` alla soglia 1e-8.

### Interpretazione e limite

Per la connessione BGTD Levi-Civita e il trasporto Fano ciclico scelto, **nessun singolo settore Eₖ riproduce simultaneamente le due classi di olonomie BGTD**. È un'ostruzione numerica alla semplice identificazione per frequenza.

Non è ancora un teorema di non-equivalenza tra connessioni su complessi diversi: il modello Fano ha 14 olonomie facciali primali, mentre BGTD ha 9 olonomie sulle stelle duali. Non è stata costruita una mappa cellulare che identifichi questi cicli. La corrispondenza completa richiede una dualizzazione esplicita e un intertwiner che preservi trasporti e incidenze.

**Stato epistemico:** NUMERIC_DIAGNOSTIC, non EXACT_CERTIFICATE. I tre audit precedenti (combinatorio, trasporto curvo e proiettori di Fourier) restano esatti e superati. L'output JSON del confronto è conservato nell'artifact GitHub Actions `q6-b7-bgtd-fourier-holonomy`, ID `17964089755`.


## 10. Cellulazione duale comune e test di equivalenza per olonomia

Per evitare il confronto tra cicli primali e duali non corrispondenti, si passa alla **cellulazione duale di Poincaré** della triangolazione (B_7). Essa ha:
- 14 vertici duali, uno per ciascuna faccia triangolare primale;
- 21 spigoli duali, uno per ciascuno spigolo primale;
- 9 facce duali, una per ciascun vertice primale.

La caratteristica di Eulero è (14-21+9=2), come richiesto per la sfera. In questa base comune le nove olonomie BGTD sono precisamente olonomie di facce duali.

### 10.1 Candidato Fano dualizzato, definito esplicitamente

Per ciascun settore reale (E_k), (k=1,2,3), si definisce una connessione (SO(2)) sullo stesso 1-scheletro duale:
- sullo spigolo duale che attraversa un lato equatoriale (e_i), si assegna (R(2pi k/7));
- sugli spigoli duali che attraversano i raggi (a_i,b_i), si assegna l'identità.

Questa è una **regola esplicita di dualizzazione edgewise del candidato Fano**, non un'identificazione tacita con la connessione primale originaria a fibra (mathbb R^7). È quindi un candidato ben definito da testare, non l'unica dualizzazione matematicamente possibile.

Sulle stelle degli apici A e B, tutti i sette trasporti sono identità. Sulla stella equatoriale (v_i), i contributi sono
`+a_i - e_i + b_i + e_(i-1)`.
I due lati equatoriali portano la stessa rotazione (R(2pi k/7)) con orientazioni opposte; i raggi sono identità. Ne segue che **tutte le nove olonomie duali Fano di questo candidato sono identità**, per ogni k.

### 10.2 Invariante di gauge e criterio

Per connessioni (SO(2)), il gruppo è abeliano: l'angolo di olonomia modulo (2pi), equivalentemente la traccia (2cos h), è invariante per coniugio di gauge. Un intertwiner ortogonale che preservi i trasporti deve quindi preservare la traccia dell'olonomia su ogni faccia duale corrispondente.

Il nuovo script `scripts/audits/q6_b7_common_dual_holonomy_audit.py` calcola per tutte le nove facce:
- l'olonomia BGTD dalla lista `alpha_LC` e dall'orientazione di `face_adj`;
- l'olonomia del candidato Fano dualizzato per ciascun (E_k);
- distanza angolare e differenza delle tracce, che forniscono un test gauge-invariante.

**Portata logica:** un mismatch esclude un'equivalenza di gauge per questa precisa dualizzazione edgewise, ma non esclude altre dualizzazioni, mappe di base o intertwiners non ortogonali. La conclusione non va estesa oltre il candidato effettivamente costruito.


### 10.3 Esito del test sul complesso duale comune

Il run GitHub Actions **52082138516** è concluso con `success`; lo step del confronto duale e il caricamento dell'output JSON sono entrambi riusciti. L'audit conferma i conteggi esatti delle celle duali ((14,21,9)) e (chi=2).

Le olonomie BGTD calcolate sulle nove facce duali sono:
- stelle A e B: (h_A=h_B=1.029843300773) rad (=59.0056746941^\circ);
- tutte le stelle equatoriali: (h_{v_i}=-1.500954858973) rad (=-85.9983786588^\circ).

La dispersione tra le sette stelle equatoriali è (8.88\times10^{-16}) rad, quindi la classe è numericamente costante sotto (C_7).

Per ciascuno dei tre candidati (E_1,E_2,E_3), il prodotto dei trasporti del candidato Fano dualizzato lungo **ognuna delle nove facce duali è l'identità**. Questo segue anche simbolicamente dalla cancellazione dei due lati equatoriali con angolo uguale e orientazione opposta, mentre i due raggi hanno trasporto identità.

Poiché la traccia dell'olonomia (SO(2)) è gauge-invariante, il confronto dà:
- stelle A e B: traccia Fano (2), traccia BGTD (1.029906353475), differenza (0.970093646525);
- stelle equatoriali: traccia Fano (2), traccia BGTD (0.139569405052), differenza (1.860430594948).

Il massimo errore angolare è (1.500954858973) rad, identico per i tre settori. Il risultato è `NO_GAUGE_EQUIVALENCE_FOR_THIS_DUALIZATION` per (E_1,E_2,E_3).

**Conclusione precisa.** Abbiamo ora un test su una base cellulare comune, non più un confronto tra 14 facce primali e 9 stelle duali. Esso esclude un'intertwining ortogonale gauge-covariante che preservi le olonomie per la regola di dualizzazione edgewise dichiarata in §10.1. Non esclude una diversa dualizzazione, un diverso assegnamento dei trasporti Fano al duale, una mappa di base non identica o un intertwiner non ortogonale. La questione generale dell'equivalenza resta quindi **OPEN**.

**Stato:** conteggi e caratteristica di Eulero **EXACT_COMBINATORIAL**; angoli, tracce e mismatch BGTD **NUMERIC_DIAGNOSTIC**. Artifact: `q6-b7-common-dual-holonomy`, ID `17965036434`, run `52082138516`.


### 10.4 Certificato esatto del complesso cellulare duale

Lo script ora costruisce esplicitamente le matrici di bordo intere del CW duale, invece di limitarsi a dichiararne i conteggi. Si orientano gli spigoli duali come
- (e_i:L_i\to U_i);
- (a_i:U_{i-1}\to U_i);
- (b_i:L_i\to L_{i-1}).

Le nove facce duali hanno bordi
- (A: \sum_i a_i);
- (B: \sum_i b_i);
- (v_i: a_i-e_i+b_i+e_{i-1}).

Le matrici risultano
[
\partial_1\in M_{14\times21}(\mathbb Z),\qquad
\partial_2\in M_{21\times9}(\mathbb Z),
\]
e l'audit verifica con aritmetica razionale esatta:
[
\partial_1\partial_2=0,\qquad
\operatorname{rank}_{\mathbb Q}\partial_1=13,\qquad
\operatorname{rank}_{\mathbb Q}\partial_2=8.
]
Di conseguenza:
[
(b_0,b_1,b_2)=(14-13,\ 21-13-8,\ 9-8)=(1,0,1).
]
Il complesso duale è dunque una decomposizione cellulare della sfera a livello di catene: connessione, assenza di (H_1) e una classe fondamentale in (H_2). Questo certificato è **EXACT_COMBINATORIAL**; non dipende dai dati metrici BGTD.

L'esecuzione GitHub Actions **52082407925** è conclusa con `success`; anche lo step `Compare Fano and BGTD on the common dual cellulation` e il caricamento dell'artifact sono superati. L'audit include inoltre il controllo intero `c^T\partial_2=0` per il vettore dei coefficienti angolari Fano `c=(1,1,1,1,1,1,1,0,...,0)`: la piattezza del candidato Fano sulle nove facce duali è quindi verificata esattamente, per ogni k. Artifact aggiornato: `q6-b7-common-dual-holonomy`, ID `17964528219`. Il confronto delle olonomie BGTD resta invece **NUMERIC_DIAGNOSTIC**, perché gli angoli BGTD derivano dall'embedding e dalla geometria numerica.


## 11. Problema inverso con simmetria C7: costruzione esplicita

Il test negativo della §10 riguarda soltanto la scelta particolare (x_e=2\pi k/7), (x_a=x_b=0). Non esaurisce le connessioni Fano-like sullo scheletro duale. Consideriamo ora tutte le assegnazioni di angoli (SO(2)) costanti sulle tre orbite cicliche degli spigoli:
\[
\alpha(e_i)=x_e,\qquad \alpha(a_i)=x_a,\qquad
\alpha(b_i)=x_b\quad (i\in\mathbb Z/7).
\]
Dalle nove frontiere duali già certificate in §10.4 seguono le olonomie
\[
h_A=7x_a,\qquad h_B=7x_b,\qquad
h_{v_i}=x_a-x_e+x_b+x_e=x_a+x_b\pmod{2\pi}.
\]
Pertanto, se le olonomie target sono costanti sulle sette stelle equatoriali, una soluzione C7-invariante esiste se e solo se
\[
\boxed{7h_v\equiv h_A+h_B\pmod{2\pi}.}
\]
La condizione è necessaria moltiplicando la terza equazione per 7, ed è sufficiente perché si possono scegliere opportuni sollevamenti degli angoli (x_a,x_b) modulo (2\pi/7); (x_e) è libero e si può porre a zero.

### 11.1 Applicazione ai dati BGTD Levi-Civita

I dati BGTD hanno (h_A=h_B\simeq1.029843300773) rad e (h_v\simeq-1.500954858973) rad. Il residuo della congruenza, calcolato come angolo principale di (7h_v-h_A-h_B), è numericamente nullo entro la tolleranza dell'audit. Questo è il controllo decisivo: la condizione corretta **è soddisfatta**, non violata.

Una scelta esplicita di ramo è
\[
x_e=0,\qquad
x_a=\frac{h_A-2\pi}{7},\qquad
x_b=\frac{h_B-2\pi}{7}.
\]
Con i valori numerici BGTD, (x_a=x_b\simeq-0.750477429486) rad. Ne segue
\[
7x_a\equiv h_A,\quad 7x_b\equiv h_B,\quad
x_a+x_b\equiv h_v\pmod{2\pi}.
\]
L'assegnamento è costante su ciascuna delle tre famiglie di sette spigoli, quindi è C7-equivarante e riproduce le due olonomie apicali e tutte e sette quelle equatoriali.

### 11.2 Portata e distinzione epistemica

Questo risultato corregge e amplia la conclusione della §10:
- **NO_MATCH** resta corretto per il candidato ristretto (x_e=2\pi k/7, x_a=x_b=0);
- **MATCH_ON_ALL_NINE_DUAL_FACE_HOLONOMIES** è invece ottenuto per la famiglia più ampia di assegnamenti (C_7)-invarianti, con i parametri sopra costruiti.

Il match riguarda le nove olonomie facciali (SO(2)) sulla stessa cellulazione duale. Non dimostra da solo equivalenza di gauge globale dei sistemi di trasporto su tutti gli spigoli, equivalenza dei cobordi (D_0,D_1), compatibilità dei pesi del fascio, isometria delle metriche o identificazione con la connessione BBGN completa. In particolare, la corrispondenza delle olonomie facciali è un criterio necessario per un'intertwining che le preservi, ma non è in generale sufficiente.

**Stato epistemico:** NUMERIC_DIAGNOSTIC con costruzione esplicita e residui controllati; la cellulazione e le sue matrici di bordo restano EXACT_COMBINATORIAL. Audit riproducibile: `scripts/audits/q6_b7_c7_equivariant_inverse_audit.py`; output `audits/Q6_B7_C7_EQUIVARIANT_INVERSE.json`.


## 12. Intertwining gauge-covariante sul grafo duale comune

Il fit della §11 è stato ulteriormente sottoposto a un problema più forte del solo confronto delle nove olonomie. Sul grafo duale con 14 vertici e 21 spigoli si cerca una fase di gauge \(\phi_w\in\mathbb R/2\pi\mathbb Z\) per ogni vertice tale che, per ogni spigolo orientato \(u\to v\),

\[
\alpha_{\mathrm{BGTD}}(u v)
\equiv \alpha_{C_7}(u v)+\phi_v-\phi_u
\pmod{2\pi}.
\]

La convenzione è quella del trasporto da fibra sorgente a fibra bersaglio: la trasformazione di gauge è \(U_{uv}\mapsto g_vU_{uv}g_u^{-1}\), con \(g_w=R(\phi_w)\). Lo script
\texttt{scripts/audits/q6_b7_c7_gauge_intertwining_audit.py}
costruisce un albero ricoprente del grafo duale, determina le 14 fasi a partire da una fase radice fissata a zero e verifica il residuo su tutti i 21 spigoli, inclusi quelli non appartenenti all'albero.

Questo controllo distingue tre livelli:
1. **Olonomie facciali:** il fit C7 riproduce le nove classi di olonomia (§11).
2. **Intertwining dei trasporti sul grafo duale:** il nuovo audit verifica direttamente l'equazione di gauge spigolo per spigolo; il suo esito quantitativo è registrato nell'artifact CI.
3. **Cobordi e metriche del fascio:** non sono identificati automaticamente dal precedente intertwiner. La matrice BGTD pubblicata nel relativo script è un fascio di rango due sul complesso primale, con \(D_0\in M_{42\times18}\) e \(D_1\in M_{28\times42}\), mentre il fit appena costruito vive sul grafo duale. Per confrontare i cobordi occorre ancora definire mappe di identificazione degli stalk primali/duali, i trasporti indotti su ogni stalk e verificare le identità di commutazione. Analogamente, l'ortogonalità delle rotazioni \(R(\phi_w)\) preserva la metrica euclidea standard sui singoli stalk \(\mathbb R^2\), ma non certifica l'isometria dei pesi/metriche globali usati nei Laplaciani BGTD.

**Stato epistemico:** il codice fornisce un test numerico esplicito di gauge-intertwining delle 21 matrici di trasporto \(SO(2)\); il risultato è da considerare **NUMERIC_DIAGNOSTIC** fino al completamento CI. L'equivalenza dei complessi di co-catene pesati e l'equivalenza metrica globale restano **OPEN**.



## 13. Intertwining matriciale del cobordo duale D0

L'audit `scripts/audits/q6_b7_dual_graph_d0_gauge_audit.py` costruisce i cobordi di grafo di rango due sullo scheletro duale comune, con stalk \(\mathbb R^2\) ai 14 vertici e ai 21 spigoli. Gli stalk degli spigoli sono espressi nel frame del vertice di arrivo. Le fasi di gauge \(\phi_w\) ottenute nell'audit spigolo-per-spigolo definiscono matrici ortogonali a blocchi \(G_0\) e \(G_1\), e il controllo CI verifica

\[
D_{0,\mathrm{BGTD}}G_0=G_1D_{0,C_7},
\qquad D_0\in M_{42\times28}.
\]

Il residuo massimo e quello di Frobenius sono inferiori a \(10^{-8}\); sono inoltre controllate le identità ortogonali \(G_0^TG_0=I_{28}\) e \(G_1^TG_1=I_{42}\). L'esito è **NUMERIC_MATRIX_IDENTITY_VERIFIED**: è una verifica numerica di matrici costruite dagli angoli BGTD, non un certificato simbolico degli angoli.

## 14. Intertwining matriciale del cobordo cellulare duale D1

Il duale cellulare di \(B_7\) ha 14 vertici duali, 21 spigoli duali e 9 facce duali. Le nove facce corrispondono ai nove vertici primali. Per fissare senza ambiguità orientazioni e frame, i bordi orientati sono:

\[
\partial A=\sum_i a_i,\qquad
\partial B=\sum_i b_i,\qquad
\partial v_i=a_i-e_i+b_i+e_{i-1}.
\]

L’orientazione duale indotta dalla superficie inverte i due bordi apicali rispetto alla percorrenza ciclica positiva: \(\partial A=-\sum_i a_i\) e \(\partial B=-\sum_i b_i\); i bordi equatoriali mantengono \(\partial v_i=a_i-e_i+b_i+e_{i-1}\). Per ogni faccia duale si sceglie un vertice duale base: \(U_0\) per \(A\), \(L_0\) per \(B\), e \(U_{i-1}\) per \(v_i\). Ogni stalk di spigolo resta nel frame del suo vertice di arrivo canonico; prima di sommare al cobordo di faccia, il valore viene trasportato lungo il tratto restante del bordo fino al frame base. Questa convenzione determina una matrice

\[
D_{1,\mathrm{dual}}\in M_{18\times42}(\mathbb R).
\]

Lo script `scripts/audits/q6_b7_dual_graph_d1_gauge_audit.py` costruisce separatamente la matrice per il fit \(C_7\) e quella per BGTD, quindi verifica

\[
\boxed{D_{1,\mathrm{BGTD}}G_1=G_2D_{1,C_7}},
\]

dove \(G_2\) è la somma diretta delle nove rotazioni di gauge nei frame base delle facce. L'audit controlla anche \(G_2^TG_2=I_{18}\), oltre all'ortogonalità di \(G_1\). L'output JSON registra i nove bordi, le lunghezze 7,7,4,...,4 e i residui delle identità.

**Interpretazione corretta.** Insieme alla §13, questo completa l'intertwining gauge-covariante delle due mappe cellulari del complesso duale:
\[
\mathbb R^{28}\xrightarrow{D_0}\mathbb R^{42}
\xrightarrow{D_1}\mathbb R^{18}.
\]
Le due identità di intertwining sono compatibili con la curvatura: non si conclude \(D_1D_0=0\). In particolare, la composizione può essere non nulla e il diagramma gauge-commutativo non trasforma automaticamente il sistema curvo in un complesso di co-catene. Il risultato non identifica ancora il complesso duale con il fascio primale BGTD \((18,42,28)\), né dimostra l'isometria dei Laplaciani con pesi globali o l'equivalenza con il modello BBGN completo.

**Stato epistemico:** NUMERIC_MATRIX_IDENTITY_VERIFIED dopo il superamento CI; la dualità combinatoria e le orientazioni sono esatte, mentre i coefficienti delle connessioni e i residui di intertwining sono numerici.


## 15. Ponte primale-duale: ricerca vincolata dell'operatore di Hodge

Il duale cellulare di una triangolazione orientata di \(S^2\) scambia le dimensioni dei gradi: il fascio primale BGTD ha dimensioni \((18,42,28)\), mentre il duale ha dimensioni \((28,42,18)\). La dualità cellulare suggerisce due identità di trasposizione pesata. Con \(S_0,S_1,S_2\) mappe di Hodge diagonali per blocchi, una per ogni stalk e della forma \(s_c I_2\), si cercano

\[
D_{0,\mathrm{dual}}S_2=S_1D_{1,\mathrm{primale}}^T,
\qquad
D_{1,\mathrm{dual}}S_1=S_0D_{0,\mathrm{primale}}^T.
\]

Gli stalk sono identificati mediante le corrispondenze cellulari: facce primali ↔ vertici duali, spigoli ↔ spigoli duali, vertici primali ↔ facce duali. Le basi delle nove facce duali sono scelte in modo coerente con le facce di riferimento usate nella costruzione primale. Le connessioni e gli angoli sono quelli BGTD dello script `q6_b7_bgtd_connection_spectrum.py`; gli operatori primali sono ricostruiti indipendentemente da `b7_bgtd_sheaf_torsion_bridge.py`.

Lo script `scripts/audits/q6_b7_primal_dual_hodge_star_audit.py` usa l’orientazione duale indotta (segno meno sulle due facce apicali) e non assume a priori i pesi: assembla un sistema lineare omogeneo per i 44 scalari (9 in grado 0, 21 in grado 1, 14 in grado 2), imponendo entrambe le identità blocco per blocco. La positività di tutti i coefficienti, la nullità numerica unidimensionale (scala globale) e i residui sono controllati separatamente. Il test è deliberatamente restrittivo: ogni blocco di Hodge è uno scalare positivo per \(I_2\), senza rotazioni aggiuntive né accoppiamenti tra celle.

**Esito del primo test (cobordo duale ottenuto seguendo il bordo):** il sistema non ammette una soluzione scalare positiva esatta con quel particolare \(D_{1,\mathrm{dual}}^{\partial}\) (nullità numerica 0, residuo relativo circa \(4.86\cdot10^{-3}\)). Questo non esclude la dualità Hodge: in presenza di curvatura, il cammino lungo il bordo può differire dal cammino nello star primale per olonomia. La costruzione corretta con trasporto coerente è sviluppata nella §16.

In entrambi i casi non si deduce automaticamente \(D_1D_0=0\): il modello BGTD considerato è curvo e la composizione primale resta l’ostruzione già misurata.

**Stato del test iniziale:** NO_POSITIVE_SCALAR_HODGE_STAR per la scelta di trasporto lungo il bordo; non è un no-go per una dualità Hodge generale.


## 16. Hodge dualità primale-duale con orientazione indotta e trasporto coerente

Il primo tentativo numerico della §15 ha mostrato che il cobordo duale ottenuto trasportando ogni coefficiente lungo il resto del bordo della faccia non coincide, in presenza di curvatura, con il trasposto del cobordo primale: i cammini possono differire per olonomia. L'audit ha anche isolato il segno d'orientazione necessario sulle due facce duali apicali. Non si deve confondere quel cobordo di bordo-percorso con il cobordo duale Hodge.

La costruzione corretta del duale Hodge usa, per ogni incidenza vertice-spigolo primale, lo stesso trasporto nello star del vertice che compare in \(D_{0,\mathrm{primale}}\), invertito per passare dal frame dello spigolo al frame del vertice. Il cobordo duale di grado 1 è quindi definito dalla trasposizione pesata:
\[
D_{1,\mathrm{dual}}^{H}=S_0D_{0,\mathrm{primale}}^TS_1^{-1}.
\]
Questa scelta non è una scorciatoia: esplicita il dato di cammino necessario quando la connessione è curva. La differenza rispetto al cobordo ottenuto seguendo il bordo della faccia è misurata separatamente dallo script.

Per i pesi scalari del fascio BGTD, indicando con \(q_i=q(v_i)\), \(q_A=q_B=3\), e con \(c>0\) una scala globale, la soluzione attesa è:
\[
\begin{aligned}
s_0(A)=s_0(B)&=c, &
s_0(v_i)&=c\,q_i/3,\\
s_1(e_i)&=c\,q_iq_{i+1}/3, &
s_1(a_i)=s_1(b_i)&=c\,q_i,\\
s_2(U_i)=s_2(L_i)&=c\,q_iq_{i+1}.
\end{aligned}
\]
La relazione \(q_iq_{i+1}/(q_{i-1}q_i)=q_{i+1}/q_{i-1}\) assicura la compatibilità ciclica. L'audit `q6_b7_primal_dual_hodge_star_audit.py` ricava i pesi dal sistema di intertwining, verifica positività e consistenza delle nove scale vertexali, quindi controlla entrambe le identità matriciali e l'ortogonalità di ogni blocco di trasporto.

L'orientazione duale indotta è \(\partial A=-\sum_i a_i\), \(\partial B=-\sum_i b_i\), mentre \(\partial v_i=a_i-e_i+b_i+e_{i-1}\). Con questa convenzione, il segno delle due facce apicali è coerente con il cobordo primale trasposto.

**Distinzione essenziale.** Il cobordo \(D_{1,\mathrm{dual}}^{H}\) è il duale Hodge costruito con i cammini di trasporto primali; il cobordo \(D_{1,\mathrm{dual}}^{\partial}\) costruito lungo il bordo duale è un'altra scelta in presenza di curvatura. La loro differenza non è un errore numerico, ma una diagnostica della dipendenza dal cammino. Il nuovo audit misura
\(\|D_{1,\mathrm{dual}}^{H}-D_{1,\mathrm{dual}}^{\partial}\|_F\).
L'equivalenza Hodge primale-duale è verificata solo per il primo operatore e per i pesi esplicitati; non si afferma che la connessione sia piatta o che \(D_1D_0=0\).

**Stato:** la dualità Hodge è da etichettare NUMERIC_MATRIX_IDENTITY_VERIFIED dopo il superamento CI con residui sotto soglia; le formule dei pesi sono algebriche in \(q_i\), mentre gli operatori di trasporto BGTD sono numerici.


## 17. Curvatura e Laplaciani pesati nella dualità Hodge

Si considerino gli operatori primali
\[
D_{0,p}:C^0_p\to C^1_p,\qquad D_{1,p}:C^1_p\to C^2_p,
\]
e le mappe Hodge positive \(S_0,S_1,S_2\) della §16. Gli operatori duali sono
\[
D_{0,d}=S_1D_{1,p}^{T}S_2^{-1},\qquad
D_{1,d}=S_0D_{0,p}^{T}S_1^{-1}.
\]

### 17.1 Curvatura: trasposizione, non annullamento

Definiamo
\[
F_p=D_{1,p}D_{0,p}:C^0_p\to C^2_p,\qquad
F_d=D_{1,d}D_{0,d}:C^0_d\to C^2_d.
\]
Per sostituzione algebrica,
\[
\boxed{F_d=S_0F_p^TS_2^{-1}.}
\]
La dualità Hodge scambia sorgente e bersaglio e trasporta la curvatura nel suo trasposto pesato. Non ne implica l'annullamento. In particolare, \(F_p\ne0\) è compatibile con le identità Hodge.

### 17.2 Metriche duali indotte e aggiunti

Si parte dalle metriche euclidee primali e si definiscono le metriche duali
\[
W_{d,0}=S_2^{-2},\qquad W_{d,1}=S_1^{-2},\qquad
W_{d,2}=S_0^{-2}.
\]
Esse rendono \(S_2,S_1,S_0\) isometrie nei gradi invertiti. Gli aggiunti duali sono
\[
D_{0,d}^{*}=W_{d,0}^{-1}D_{0,d}^{T}W_{d,1},\qquad
D_{1,d}^{*}=W_{d,1}^{-1}D_{1,d}^{T}W_{d,2}.
\]
I Laplaciani normali sono
\[
\begin{aligned}
L_{p,0}&=D_{0,p}^{T}D_{0,p},\\
L_{p,1}&=D_{0,p}D_{0,p}^{T}+D_{1,p}^{T}D_{1,p},\\
L_{p,2}&=D_{1,p}D_{1,p}^{T}.
\end{aligned}
\]
Definendo analogamente quelli duali con gli aggiunti pesati, le identità attese sono
\[
\boxed{
L_{d,0}=S_2L_{p,2}S_2^{-1},\quad
L_{d,1}=S_1L_{p,1}S_1^{-1},\quad
L_{d,2}=S_0L_{p,0}S_0^{-1}.}
\]
Sono similitudini: gli spettri coincidono con inversione dei gradi, \(0\leftrightarrow2\), mentre il grado \(1\) resta invariato. La positività dei Laplaciani normali non richiede \(D_{1,p}D_{0,p}=0\).

### 17.3 Audit numerico

Lo script di audit ricostruisce gli operatori BGTD, riusa i pesi positivi della §16, assembla le metriche duali indotte e controlla:
- l'identità di curvatura \(F_d=S_0F_p^TS_2^{-1}\);
- l'invarianza della norma di Frobenius pesata della curvatura;
- le tre similitudini dei Laplaciani;
- la coincidenza degli spettri ordinati nei gradi invertiti;
- la consistenza dei pesi vertexali.

L'audit non impone né usa \(D_1D_0=0\), e non identifica il cobordo Hodge con quello ottenuto seguendo il bordo duale.

**Esito CI — NUMERIC_MATRIX_IDENTITY_VERIFIED.** Run 52121108429, commit f99ebb029a6e207dedc465f3989e5ae67a82735d, conclusione `success`. L'artifact `q6-b7-primal-dual-curvature-laplacians` (ID 17980472611) registra:
- residuo relativo dell'identità di curvatura: \(4.9600\cdot10^{-14}\);
- differenza tra le norme di curvatura, con la metrica duale indotta: \(6.2528\cdot10^{-13}\);
- ranghi numerici di \(F_p\) e \(F_d\): entrambi 14;
- residui delle tre similitudini dei Laplaciani: \(1.4050\cdot10^{-14}\), \(8.7647\cdot10^{-15}\), \(1.7989\cdot10^{-16}\);
- massimi scarti spettrali nei gradi invertiti: \(5.1159\cdot10^{-12}\), \(3.7517\cdot10^{-12}\), \(1.1937\cdot10^{-12}\).

La curvatura primale ha norma di Frobenius euclidea \(187.1618\), mentre quella duale ha norma euclidea \(5.4705\): non sono confrontabili senza le metriche. La norma duale pesata coincide con quella primale entro il residuo riportato. Nessuna piattezza o condizione \(D_1D_0=0\) è stata dedotta.
