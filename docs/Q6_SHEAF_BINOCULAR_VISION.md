# Q6 — Sheaf discreta e rete neurale per la visione binoculare

**Stato:** MODELLO DA VERIFICARE. Prototipo matematico finito; nessuna validazione fisiologica o psicofisica.  
**Dipendenza:** PR #1394, che contiene già l'audit Hodge cubicale.  
**Ambito:** 1-scheletro del 6-cubo: 64 vertici, 192 spigoli; 240 quadrati per l'olonomia.

## 1. Scopo e separazione dei livelli

L'audit Hodge della PR #1394 costruisce già il complesso cubicale troncato e i quattro Laplaciani cellulari con aritmetica esatta. Questo contributo non li ricostruisce e non modifica i relativi script. Aggiunge un fascio cellulare di rango due sul grafo Q6. Il nucleo algebrico è feature-agnostico; l'adapter D6 successivo interpreta i due componenti degli stalk come coordinate orizzontale e verticale della disparità binoculare in un frame tangente locale.

La scelta di due coordinate nel gambo (stalk) è una convenzione di modellazione. Non afferma che la retina abbia due soli gradi di libertà, né che le coordinate Q6 siano recettori anatomici. Il significato concreto è assegnato dall'adapter D6, che conserva separatamente le osservazioni dei due occhi e la disparità 2D. Il modello non sostituisce ottica, fisiologia, geometria di Panum o dati psicofisici.

La partizione di riferimento è conservata:
\[
Q6=\mathbb F_2^3\times\mathbb F_2^3,\qquad
64=1+7_L+7_R+49_{LR}.
\]
I 49 stati misti restano esplicitamente presenti.

## 2. Fascio cellulare sul grafo Q6

Si usa il grafo ipercubico sui vertici v in F_2^6. A ogni vertice si assegna uno stalk
\[
\mathcal F(v)=\mathbb R^2,
\]
con coordinate il cui significato è fornito dall'adapter osservativo. Nell'integrazione D6 sono le componenti della disparità tangente 2D. A ogni spigolo e=(u,v), orientato da u<v, si assegna
\[
\mathcal F(e)=\mathbb R^2.
\]
Le mappe di restrizione sono
\[
\rho_{u,e}=U_e,\qquad \rho_{v,e}=I,
\]
dove U_e appartiene a O(2). Il cobordo del fascio è
\[
(\delta_0x)_e=U_ex_u-x_v.
\]
L'energia di Dirichlet del fascio è
\[
E_{\mathcal F}(x)=\|\delta_0x\|^2
=\sum_{e=(u,v)}\|U_ex_u-x_v\|^2.
\]
Il Laplaciano di grado zero è
\[
L_{\mathcal F}=\delta_0^*\delta_0.
\]
Per costruzione
\[
\langle x,L_{\mathcal F}x\rangle=E_{\mathcal F}(x)\geq0.
\]
Il codice applica L_F senza materializzare una matrice densa 128 per 128.

Una sezione globale è una scelta x_v in F(v) per ogni vertice tale che U_e x_u=x_v su ogni spigolo. Le sezioni globali sono quindi ker(delta_0)=ker(L_F).

## 3. Connessione e curvatura discreta

Il trasporto inverso è U_{v verso u}=U_{u verso v}^T, poiché i trasporti sono ortogonali. Per ogni quadrato orientato v0→v1→v2→v3→v0, l'olonomia è
\[
H_f=U_{v_3v_0}U_{v_2v_3}U_{v_1v_2}U_{v_0v_1}.
\]
La curvatura discreta viene misurata dal residuo
\[
\kappa_f^2=\|H_f-I\|_F^2,\qquad
K=\sum_{f\in Q6^{(2)}}\kappa_f^2.
\]
Questa è curvatura della connessione discreta scelta, non curvatura anatomica o metrica dello spazio visivo.

Il caso piatto con U_e=I ha K=0. Anche trasporti costanti per direzione dati da rotazioni in SO(2) hanno olonomia quadrata nulla, perché tali rotazioni commutano e si cancellano sui lati opposti. Trasporti dipendenti dallo spigolo possono invece produrre olonomia non banale.

## 4. Strato neurale di riferimento

Il prototipo implementa una singola diffusione neurale:
\[
h'_v=\operatorname{ReLU}
\left(W_s h_v-W_L(L_{\mathcal F}h)_v+b\right).
\]
I pesi sono condivisi sui vertici. Questo strato serve a verificare che il Laplaciano del fascio possa essere usato come operatore di messaggio geometrico. Non è stato addestrato, non contiene un encoder di immagini e non dimostra un vantaggio rispetto a una GNN ordinaria.

Un modello applicativo successivo dovrà ricevere feature retiniche effettive e confrontare baseline senza fusione binoculare, GNN senza trasporti, rete su fascio e triangolazione geometrica continua.

## 5. Audit e test

Il modulo Python costruisce i 64 vertici, 192 spigoli, 240 facce quadrate, il fascio di rango due, il cobordo, l'energia, il Laplaciano, l'olonomia, la curvatura e uno strato neurale di riferimento.

I test verificano conteggi, identità energia-Laplaciano, sezioni costanti nel caso piatto, olonomia nulla per trasporti costanti per direzione e forma dell'uscita neurale. I controlli numerici usano floating point con tolleranze esplicite: non sono un certificato aritmetico esatto.

Esecuzione:
    python -m pytest tests/test_q6_sheaf_vision.py
    python scripts/audit_q6_sheaf_vision.py

## 6. Stato epistemico e limiti

| Affermazione | Stato | Limite |
|---|---|---|
| Conteggi 64, 192, 240 | EXACT_CERTIFICATE per enumerazione combinatoria | non è un risultato fisiologico |
| Definizione del fascio di rango due | PROVED per costruzione | dipende dalla scelta dei gambi e dei trasporti |
| Semidefinitezza positiva di L_F | PROVED per identità di energia | prodotto interno euclideo dichiarato |
| Curvatura come olonomia quadrata | PROVED per definizione | non equivale a curvatura oculare |
| Strato neurale su Laplaciano del fascio | MODELLO DA VERIFICARE | nessun training o benchmark |
| Miglioramento della ricostruzione binoculare | OPEN | richiede dati, baseline e test indipendenti |
| Interpretazione neurofisiologica dei 49 stati misti | OPEN | nessuna identificazione anatomica dimostrata |

## 7. Prossimi passi

1. Integrare le mappe di osservazione D6 già documentate senza riscrivere gli audit geometrici.
2. Specificare stalk e mappe di restrizione a partire da feature retiniche con unità e calibrazione.
3. Definire un benchmark su dati sintetici controllati e successivamente su dati osservativi autorizzati.
4. Confrontare GNN, sheaf neural network e triangolazione geometrica usando split per scena/traettoria, non frame casuali.
5. Analizzare spettro e nullità del Laplaciano del fascio per famiglie di connessioni; distinguere il kernel da H^3 del complesso cubicale già studiato.

Non si identifica il kernel del Laplaciano del fascio di grado zero con il 49-dimensionale H^3 del 3-scheletro: sono oggetti di grado, complesso e significato differenti.


## Addendum D6 (integrazione successiva)

Il modulo `src/q6_d6_binocular.py` collega le osservazioni continue `(h_L,v_L,h_R,v_R)` alla codifica Q6 e costruisce la connessione sferica di Levi-Civita. Per la semantica concreta degli stalk, le soglie e il benchmark hold-out si veda [Q6_D6_BINOCULAR_SHEAF_INTEGRATION.md](Q6_D6_BINOCULAR_SHEAF_INTEGRATION.md). Il precedente prototipo di rango due resta l'operatore algebrico sottostante; non si devono interpretare i due canali come due recettori oculari.

