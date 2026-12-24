# Q6 — audit congiunto √2, √3, φ e settore misto 49

**Esito:** le tre proporzioni geometriche sono EXACT_CERTIFICATE nelle rispettive costruzioni euclidee. Il campo K=Q(√2,√3,√5) ha grado 8 e K⊗Q K ha dimensione 64. Ma la decomposizione uniforme 1+7+7+49 di Q6 non è automaticamente una decomposizione invariante per moltiplicazione nel campo: il test degli operatori mostra accoppiamento tra il modo medio e il complemento. Il ponte geometria–Q6 è CONDITIONAL; l'invarianza del settore 49 sotto i generatori di campo è NEGATA per la rappresentazione testata.

## 1. Tre proporzioni, tre costruzioni distinte

**Quadrato / Krystal scaling.** Per un quadrato di lato a, la diagonale è a√2. Se una griglia viene ruotata di 45° e scalata di √2 ad ogni passaggio, dopo 90° la scala è 2 e dopo 360° è 16. Questa è la legge geometrica riportata per la Krystal Spiral nei materiali Kathara; la fonte descrive l'insegnamento, non costituisce evidenza di una legge fisica universale.

**Vesica piscis.** Per due circonferenze congruenti, ciascuna passante per il centro dell'altra, la geometria classica dà altezza/larghezza della lente = √3. Baldi studia inoltre il rapporto √3 tra i due segmenti specifici della croce interna e dimostra anche il converso per la configurazione di due circonferenze. Non confondere questi due rapporti geometrici: specificare sempre i segmenti misurati.

**Pentagono regolare.** Il rapporto diagonale/lato è φ=(1+√5)/2. Questo è dimostrato da Sparavigna e Baldi con geometria classica; segue anche dall'equazione φ²=φ+1.

## 2. Campo multiquadratico e dimensione 64

Consideriamo K=Q(√2,√3,√5). Le classi quadrate di 2,3,5 sono indipendenti in Q*/Q*²; dunque [K:Q]=2³=8. Una base è {1,√2,√3,√5,√6,√10,√15,√30}. Poiché φ=(1+√5)/2 appartiene a K, i tre numeri √2, √3 e φ sono contenuti nello stesso campo di grado 8.

Come spazio vettoriale su Q, K⊗Q K ha dimensione 8×8=64. Questo rende possibile una codifica a due indici (i,j), ma non identifica da solo tale spazio con il Q6 combinatorio né stabilisce una dinamica.

## 3. Test di compatibilità con 1+7+7+49

Usiamo l'identificazione coordinata R⁸⊗R⁸ e il proiettore uniforme J=(1/8)11ᵀ, Q=I−J. I quattro proiettori sono P₀=J⊗J, P_L=Q⊗J, P_R=J⊗Q, P_M=Q⊗Q, con ranghi 1,7,7,49.

Per testare se il settore misto è stabile rispetto alla moltiplicazione per √2, √3 e φ, costruiamo le matrici regolari L_a della moltiplicazione per a nella base multiquadratica ordinata per sottoinsiemi. Per ogni generatore si calcolano i blocchi Q L_a J e J L_a Q. Se sono non nulli, la linea media e il complemento non sono entrambi invarianti.

Il test esatto dà rank(Q L_a J)=rank(J L_a Q)=1 per a=√2, √3, √5 e φ. Quindi la moltiplicazione per questi elementi mescola la direzione uniforme e il sottospazio a somma nulla. Sul prodotto tensoriale, L_a⊗I accoppia in particolare P₀↔P_L e P_R↔P_M; I⊗L_a accoppia P₀↔P_R e P_L↔P_M. Pertanto P_M di dimensione 49 non è invariante sotto questi operatori.

Questo non invalida il conteggio 64=1+7+7+49: invalida soltanto l'affermazione più forte che i quattro settori siano automaticamente moduli invarianti per la moltiplicazione di campo nella base uniforme scelta. Un diverso embedding o un diverso prodotto interno/proiettore deve essere specificato e testato, non presunto.

## 4. Conseguenza per il programma

- √2, √3 e φ sono tre invarianti geometrici esatti, ma appartengono a costruzioni diverse (quadrato/rotazione, vesica, pentagono).
- K contiene simultaneamente √2, √3 e φ e ha grado 8: è un contenitore algebrico naturale per una codifica a otto coordinate.
- K⊗K ha dimensione 64, ma l'uguaglianza dimensionale non basta a identificare la sua azione con Q6.
- La decomposizione 1+7+7+49 è un'identità di proiettori per la media uniforme sui due fattori; non è automaticamente compatibile con gli operatori di moltiplicazione del campo.
- Il settore 49 può ancora essere usato come settore misto/correlazionale di Q6, ma la sua stabilità dinamica richiede operatori che la preservino o una nuova decomposizione adattata all'azione.

## 5. Classificazione

| Affermazione | Stato |
|---|---|
| Diagonale quadrato/lato = √2 | EXACT_CERTIFICATE |
| Due scale √2 danno fattore 2 | EXACT_CERTIFICATE |
| Vesica standard: rapporto altezza/larghezza = √3 | EXACT_CERTIFICATE |
| Rapporto √3 dei segmenti della croce di Baldi | EXACT_CERTIFICATE (nella configurazione definita nel paper) |
| Pentagono regolare: diagonale/lato = φ | EXACT_CERTIFICATE |
| [Q(√2,√3,√5):Q]=8 | EXACT_CERTIFICATE |
| dim_Q(K⊗K)=64 | EXACT_CERTIFICATE |
| K⊗K è canonicamente Q6 | OPEN |
| I settori 1,7,7,49 sono invarianti per moltiplicazione per √2, √3, φ con J uniforme | FALSE per la rappresentazione testata |
| I 49 modi sono modi Moiré o fisici | OPEN |

## 6. Fonti

- M. M. Baldi, *On a property of the Vesica Piscis* (2020), repository UniMC: https://hdl.handle.net/11393/324790. La scheda indica che il file disponibile è un preprint inviato all'editore.
- A. C. Sparavigna e M. M. Baldi, *A Study of the Regular Pentagon with a Classic Geometric Approach* (2016), repository Politecnico di Torino: https://iris.polito.it/handle/11583/2786013.
- *Spirals of Creation* (Kathara Team / MCEO), scansione del manuale: https://krysthl.org/Docs/SR_KatharaGrid.pdf. Fonte primaria per descrivere la costruzione interna alla tradizione, non per convalidarne le affermazioni fisiche.

## Conclusione

Il risultato più importante dell'audit non è una coincidenza numerica, ma una distinzione strutturale: i tre rapporti √2, √3 e φ possono essere contenuti nello stesso campo di grado 8, e il prodotto di due copie ha dimensione 64; tuttavia il prodotto di campo non rispetta automaticamente la decomposizione Q6 uniforme 1+7+7+49. Il prossimo passo corretto è definire quale algebra di operatori deve agire sui 64 stati e costruire, se possibile, proiettori invarianti per quell'azione.