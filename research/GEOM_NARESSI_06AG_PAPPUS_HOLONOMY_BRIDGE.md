# GEOM-NARESSI-06AG — difetto di Pappo, commutatore quaternionico e olonomia BGTD

## Scopo

Raccordare il certificato esatto di Pappo in PR #2037 con la decomposizione Hodge/spettrale B7 in PR #2028, senza identificare oggetti algebrici di tipo diverso.

Riferimenti:
- PR #2037, `GEOM-NARESSI-01H-FORMAL`: difetto additivo (D_P(a,b)=ab-ba) in (ℕ⟨a,b⟩), con specializzazione quaternionica (a=i,b=j), (D_P=2k).
- PR #2028, `GEOM-NARESSI-06AE`: connessione BGTD reale a valori angolari sul grafo duale B7, decomposizione Hodge dei 21 cochain e otto periodi ciclici.

## 1. Identità esatta: difetto additivo e commutatore di gruppo

In un'algebra associativa unitaria, per elementi invertibili (a,b), definiamo
[
D_P(a,b)=ab-ba,qquad
K(a,b)=aba^{-1}b^{-1}.
]
Allora vale l'identità
[
oxed{K(a,b)-1=(ab-ba)a^{-1}b^{-1}.}
]
È una semplice identità associativa: il secondo termine a destra si espande in
(aba^{-1}b^{-1}-baa^{-1}b^{-1}=K-1).
Quindi il difetto di Pappo e il commutatore moltiplicativo non sono lo stesso oggetto, ma sono collegati esattamente quando (a,b) sono invertibili.

Per i quaternioni unitari (a=i,b=j):
[
D_P(i,j)=ij-ji=2k,qquad
K(i,j)=iji^{-1}j^{-1}=-1,
]
e
[
K(i,j)-1=-2=(2k)(-i)(-j).
]
Il witness quaternionico del dossier 01H soddisfa dunque anche l'identità di commutatore di gruppo, senza approssimazioni.

## 2. Ostacolo: la connessione angolare abeliana non vede il commutatore

Nel 06AE, (α) è un cochain reale sui 21 lati duali e il trasporto elementare è una rotazione scalare
[
U_e=exp(iα_e)in U(1).
]
Poiché (U(1)) è abeliano, per ogni coppia di trasporti
[
U_aU_bU_a^{-1}U_b^{-1}=1.
]
Pertanto il commutatore quaternionico non può essere rappresentato fedelmente dalla sola olonomia (U(1)) di 06AE. L'olonomia abeliana può conservare i periodi ciclici del grafo, ma annulla ogni commutatore di gruppo.

Questo è un **NO-GO esatto** per un'identificazione diretta fra il difetto non commutativo di Pappo e la connessione angolare scalare attualmente usata in 06AE.

## 3. Estensione necessaria: trasporto non abeliano

Per ottenere un ponte effettivo occorre arricchire il trasporto sugli archi con matrici in (SU(2)), equivalentemente con quaternioni unitari:
[
mathcal U_ein SU(2)simeq Sp(1).
]
Per un ciclo orientato (gamma=e_1cdots e_m), l'olonomia diventa il prodotto ordinato
[
operatorname{Hol}_{SU(2)}(gamma)
=mathcal U_{e_m}^{epsilon_m}cdots
 mathcal U_{e_1}^{epsilon_1},
]
con inverso per l'orientazione opposta. Un ciclo a quattro lati può allora rilevare un commutatore (K(a,b)).

La relazione candidata da testare nel B7 è
[
operatorname{Hol}_{SU(2)}(square)
stackrel{?}{=}aba^{-1}b^{-1},
]
con (a,b) derivati da trasporti geometrici canonici, non assegnati arbitrariamente. La scelta di due archi/cammini, l'orientazione, la legge di composizione e l'equivarianza rispetto al gauge devono essere ricavati dalla geometria BGTD.

## 4. Conseguenza per l'anisotropia spettrale

Il risultato 06AE resta valido nel suo ambito: NUMERIC, risposta direzionale del minimo autovalore spiegata dalla componente ciclica della connessione angolare abeliana per la famiglia 06AA/T386.5.

06AG non modifica quel risultato. Formula invece una domanda ulteriore: se una connessione (SU(2)) canonica viene costruita, la sua classe di olonomia non abeliana può contribuire a una decomposizione spettrale più ricca? Per rispondere serviranno:
1. definire i trasporti (SU(2)) dagli stessi dati geometrici B7;
2. certificare i prodotti ordinati sui cicli fondamentali;
3. dimostrare la covarianza di gauge e la compatibilità con (D_0,D_1);
4. confrontare, a geometria fissata, le derivate spettrali abeliane e non abeliane.

Non si assume che il nuovo trasporto produca automaticamente l'anisotropia 06AE.

## 5. Registro epistemico

- **PROVED:** identità (K-1=(ab-ba)a^{-1}b^{-1}) in ogni algebra associativa unitaria per (a,b) invertibili.
- **EXACT_CERTIFICATE:** (a=i,b=j) dà (D_P=2k), (K=-1), (K-1=-2).
- **PROVED (NO-GO):** una connessione con gruppo strutturale abeliano (U(1)) ha commutatori di olonomia identicamente banali.
- **NUMERIC:** risultati spettrali 06AE, limitatamente al modello e alla famiglia di deformazioni già testati.
- **OPEN:** costruzione geometrica canonica della connessione (SU(2)) sul B7; sua integrazione nel complesso sheaf; relazione con l'anisotropia spettrale.
 
Nessun risultato di 06AG promuove i dati numerici 06AE a teorema generale. PR #2028 e PR #2037 restano aperte e non merged.
