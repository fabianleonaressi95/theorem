# Dossier 24 — Programma comune: ponte geometrico tra B7 e Q6

**Destinatari:** Alessio Borgi e Francesco Maria Guadagnuolo  
**Quadro:** Baldi–Borgi–Guadagnuolo–Naressi  
**Stato:** problema aperto di compatibilità geometrica; non si assume equivalenza tra i due complessi.

## 1. Obiettivo

Stabilire se B7 e Q6 siano collegati da una costruzione geometrica precisa che preservi, in un senso da definire, fibre, connessioni, cochain, curvatura e operatori.

La relazione intuitiva non basta: occorre specificare una mappa, una categoria e le proprietà che essa conserva.

## 2. Dati di partenza distinti

### B7
- 9 vertici, 21 spigoli, 14 facce;
- fascio scalare di riferimento e successiva estensione a fibre bidimensionali;
- connessioni discrete SO(2);
- coframe discreta e torsione di Cartan;
- blocco Dirac–Hodge–Cartan rettangolare 46×42.

### Q6
- 64 vertici, 192 spigoli, 240 quadrati;
- partizione Fano 1+7+7+49;
- fibre algebriche Λ*(R6) nel modello torsionale;
- trasporto di riferimento SO(6), piatto nel caso U=I6;
- operatore K_T definito dalla 3-forma Hτ=e012−e345.

Le fibre e le dimensioni non coincidono. Non è lecito identificare direttamente le connessioni SO(2) e SO(6), né i due operatori torsionali.

## 3. Programma di costruzione

### P24.1 — Oggetto geometrico comune

Definire una categoria di complessi cellulari dotati di fibre E_σ, mappe di trasporto, prodotti interni, cobordi covarianti, coframe se necessaria, curvature e torsioni definite separatamente.

Precisare quali morfismi sono ammessi: mappe cellulari, mappe di fibrati, chain maps, chain homotopy equivalences o altro.

### P24.2 — Mappa B7–Q6

Cercare una mappa esplicita tra dati di B7 e Q6. Specificare dominio/codominio, azione su vertici/archi/facce, comportamento delle fibre, equivarianza rispetto ai gruppi, compatibilità con orientazioni e prodotti interni.

Se una mappa non può esistere per ragioni dimensionali o combinatorie, dimostrare l'ostruzione e cercare una relazione più debole.

### P24.3 — Trasporto e curvatura

Per ciascun complesso definire trasporto e olonomia sui 2-cicli. Verificare se la mappa proposta preserva piattezza, classe di gauge, olonomia e curvatura discreta. Una corrispondenza tra olonomie non può essere dedotta dalla sola somiglianza dei gruppi strutturali.

### P24.4 — Torsione e coframe

Definire separatamente T_B7=d^αθ e T_Q6=db con spazi e rappresentazioni corretti. Cercare una mappa che colleghi questi oggetti oppure dimostrare che la relazione è soltanto analogica. La torsione di Cartan e la torsione traslazionale discreta non vanno identificate senza una costruzione giustificativa.

### P24.5 — Hodge e Bochner–Weitzenböck

Formulare un diagramma di operatori e verificare se una mappa candidata intertwina i Laplaciani o i Dirac, ad esempio ΦD_B7=D_Q6Φ, oppure se vale una relazione con termini di errore/curvatura. Specificare domini e codomini: le dimensioni diverse impediscono di presumere un intertwining invertibile.

## 4. Livelli possibili di risultato

1. Compatibilità combinatoria.
2. Compatibilità equivarante.
3. Morfismo di complessi ordinari.
4. Morfismo covariante, se i differenziali covarianti definiscono complessi.
5. Intertwining spettrale.
6. Equivalenza omologica.

Un risultato di livello 1 non implica automaticamente i livelli successivi.

## 5. Ruoli suggeriti

- **Guadagnuolo:** fissare e verificare il lato B7: fascio, connessione, curvatura e identità Bochner–Weitzenböck.
- **Borgi:** fissare e verificare il lato Q6: struttura Fano, Hodge, trasporto e operatori su Λ*(R6).
- **Lavoro congiunto:** costruire Φ, verificare i diagrammi e stabilire il massimo livello di compatibilità dimostrabile.

## 6. Criterio di chiusura

Servono definizioni complete, una mappa esplicita, diagrammi commutativi o difetti calcolati, dimostrazioni o certificati esatti e distinzione fra teoremi, risultati numerici e congetture. Una figura, una corrispondenza di cardinalità o una similitudine terminologica non bastano.

**Domanda comune:** qual è il più forte morfismo geometrico tra B7 e Q6 costruibile senza alterare le definizioni originali? Se non esiste un morfismo di complessi, quale compatibilità più debole è matematicamente naturale e utile?
