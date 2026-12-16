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
