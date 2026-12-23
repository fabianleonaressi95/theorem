# 51 — Supporto congiunto e identificabilità dei 49 modi: audit per disparità

Collegato alla nota [50 — Vesica–Binary Completion–Fano–Q6](50_completamento_binario_vesica.md).

## Domanda

A geometria e griglia fissate, il supporto congiunto \((T_L(P),T_R(P))\) e l'identificabilità empirica dei 49 modi misti crescono passando da bersagli a bassa disparità a bersagli ad alta disparità?

Questo audit non modifica Q6 e non interpreta i tre regimi come categorie cliniche o soglie di fusione.

## Protocollo riproducibile

Eseguire:

\`python3 scripts/audit_vesica_disparity_support_rank.py\`

L'output è \`audits/VESICA_DISPARITY_SUPPORT_RANK.json\`.

- Geometria invariata rispetto alla nota 50: baseline 0.065 m, fissazione a 2.0 m.
- Griglia comune invariata: 25 × 17 × 25 = 10.625 punti, \(x\in[-0.45,0.45]\), \(y\in[-0.30,0.30]\), \(z\in[0.40,4.00]\) m.
- Nessun parametro geometrico viene cambiato fra regimi.
- I punti vengono ordinati per \(|\delta|\), disparità orizzontale geometrica, e divisi in tre terzili di uguale numerosità: bassa, intermedia, alta. Sono fasce descrittive del campionamento, non etichette fisiologiche.
- Codifica primaria: \((\operatorname{sgn}h_E,\operatorname{sgn}v_E,C1_{sphere,E})\).
- \(C6_{band}\) è riportato soltanto come sensibilità condizionale, perché dipende dalla soglia \(e_1\).

## Quantità misurate

Per ciascun regime e codifica:

1. supporto congiunto \(|S|\), frazione su 64, e supporti marginali dei due occhi;
2. entropia congiunta \(H(T_L,T_R)\) in bit ed esponenziale \(2^H\), supporto effettivo che distingue copertura uniforme da copertura concentrata;
3. matrice di disegno dei modi misti con 49 colonne;
4. rango numerico dopo centratura e spettro completo dei 49 valori singolari, con tolleranza SVD standard esplicitata dal codice;
5. distanza dal punto di fissazione ed eccentricità angolare massima dei due occhi, per descrivere come cambia la composizione spaziale dei terzili.

Per costruire le 49 colonne si usano sette contrasti ortonormali a somma zero per ciascuno degli otto pattern monoculari. Il prodotto tensoriale dei contrasti sinistro e destro dà \(7\times7=49\) coordinate miste. La matrice è centrata prima della SVD.

## Vincolo matematico da non perdere

Se nel regime sono presenti \(m\) stati congiunti distinti, allora il rango centrato non può superare

\[
\operatorname{rank}(X-\bar X)\leq \min(49,m-1).
\]

Il vincolo è un limite superiore necessario, non una previsione di rango effettivo. Il rango può essere più basso per dipendenze geometriche o per frequenze/campionamento. Lo spettro singolare serve a distinguere rango formale e quasi-degenerazioni numeriche.

**Questo non riduce la dimensione algebrica dei modi misti.** La decomposizione \(1+7+7+49\) e \(Q6=\mathbb F_2^6\) restano \`EXACT_CERTIFICATE\`. Supporto, entropia, rango e spettro misurati sulla griglia sono \`NUMERIC\`. L'esistenza di una varietà continua di osservazione, un suo limite dimensionale fisiologico e la validazione su soggetti restano \`OPEN\`.

## Criterio di lettura

- Supporto crescente ma rango invariato: compaiono nuove coppie, ma non necessariamente nuove direzioni indipendenti nei 49 modi.
- Rango crescente e spettro meno concentrato: evidenza numerica di maggiore identificabilità nel campionamento ad alta disparità.
- Supporto crescente con entropia quasi costante o decrescente: nuove combinazioni possono essere rare; la sola cardinalità sovrastima la copertura effettiva.
- Nessuna crescita: risultato limitato a questa griglia e a questa codifica, non prova di inaccessibilità fisiologica.

I terzili cambiano anche la distribuzione spaziale dei punti: perciò le statistiche di distanza ed eccentricità sono incluse e vanno lette insieme agli indicatori di supporto. Per separare causalmente disparità, eccentricità e profondità servirà un disegno fattoriale controllato e, successivamente, dati binoculari reali.

## Stato

- \`EXACT_CERTIFICATE\`: algebra di Q6 e dimensione astratta 49.
- \`NUMERIC\`: diagnostiche sul reticolo sintetico comune.
- \`OPEN\`: interpretazione fisiologica, varietà continua, raggiungibilità ecologica delle 64 coppie e generalizzazione a dati reali.


## Risultato numerico del reticolo fissato

Esecuzione deterministica del protocollo (10.625 punti, terzili da
3.542 / 3.542 / 3.541 punti). I valori sono diagnostiche sintetiche,
non dati oculari umani.

| Regime | `|δ|` mediana (rad) | C1 supporto /64 | C1 H (bit) | C1 rango centrato /49 | C6 supporto /64 | C6 rango /49 |
|---|---:|---:|---:|---:|---:|---:|
| Bassa disparità | 0.004867 | 12 | 3.1681 | 11 | 16 | 15 |
| Intermedia | 0.012564 | 12 | 2.8241 | 11 | 12 | 11 |
| Alta disparità | 0.031053 | 12 | 2.9480 | 11 | 16 | 15 |

Intervalli di (|δ|): bassa 0.000106–0.009301 rad;
intermedia 0.009301–0.015621 rad; alta 0.015621–0.129647 rad.

**Esito principale:** per la codifica canonica C1, il supporto congiunto
resta 12/64 in tutti e tre i terzili e il rango centrato resta 11/49.
L'entropia non è monotona (3.1681 → 2.8241 → 2.9480 bit). Quindi
questo audit non mostra un aumento della dimensione identificabile
con la disparità nel campionamento considerato.

**Sensibilità C6:** supporto e rango seguono 16/15 → 12/11 → 16/15,
anch'essi non monotoni. Questo risultato è inoltre condizionato dalla
soglia (e_1), quindi non sostituisce C1.

La conclusione non è che la copertura piena sia impossibile: la griglia
e la distribuzione spaziale dei terzili non sono un disegno fattoriale
che isoli disparità, eccentricità e profondità. La domanda scientifica
resta aperta; il prossimo passo corretto è un campionamento controllato
che vari separatamente profondità e posizione retinica, seguito da
dati binoculari reali.
