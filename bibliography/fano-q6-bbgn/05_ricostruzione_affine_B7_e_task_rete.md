# Ricostruzione affine indipendente di B7 e incarico di ricerca sull'architettura di rete

**Stato:** nota metodologica e specifica di audit. La geometria e le incidenze qui sotto sono certificate esattamente; non si attribuisce ancora alcun vantaggio predittivo alla rete BBGN–Q6.

## 1. Realizzazione affine razionale

Nel piano affine \(\Pi=\{z=0\}\subset\mathbb R^3\), poniamo
\[
p(t)=\left(\frac{1-t^2}{1+t^2},\frac{2t}{1+t^2},0\right),
\qquad t\in\{-3,-2,-1,0,1,2,3\}.
\]
Definiamo \(v_i=p(t_i)\), nell'ordine crescente dei parametri, e gli apici
\[
A=(0,0,1),\qquad B=(0,0,-1).
\]
Tutte le coordinate sono razionali. I sette punti \(v_i\) sono distinti e appartengono alla circonferenza unitaria; pertanto sono tutti vertici del loro inviluppo convesso e l'ordine ciclico è quello indicato, con chiusura \(v_6v_0\).

La realizzazione tridimensionale è l'inviluppo convesso dei sette punti equatoriali e dei due apici. La verifica esatta dei determinanti orientati certifica che ciascuno dei 14 triangoli
\[
[A,v_i,v_{i+1}],\qquad [B,v_{i+1},v_i]
\]
è una faccia di supporto (indici modulo 7). Non si usa trigonometria floating-point né una matrice storica come input.

## 2. Complesso d'incidenza generato dalla geometria

Si ottengono:
- vertici: \(9\);
- spigoli equatoriali \(e_i=[v_i,v_{i+1}]\): \(7\);
- raggi superiori \(a_i=[A,v_i]\): \(7\);
- raggi inferiori \(b_i=[B,v_i]\): \(7\);
- triangoli: \(14\).

Ogni spigolo appartiene a esattamente due triangoli. La caratteristica di Eulero è
\[
9-21+14=2.
\]
Le incidenze orientate determinano i cobordi simpliciali ordinari. Per il fascio scalare dell'Esempio 5.3, le mappe di restrizione vanno poi applicate come dato distinto: non vanno confuse con la sola matrice di incidenza.

## 3. Vicini paralleli: convenzione da documentare

Per riprodurre la curvatura sheaf dell'Esempio 5.3 si deve citare la definizione di parallelismo della sezione 2.3 del lavoro di Guadagnuolo–Borgi–Thanou–Liò, non introdurre una relazione ad hoc.

La definizione cellulare distingue celle della stessa dimensione che condividono esattamente una tra una faccia e una cofaccia; quelle che condividono entrambe sono trasversali e i contributi corrispondenti si cancellano. Nel caso degli spigoli di una superficie triangolata:
- due spigoli distinti con un estremo comune non appartengono alla stessa faccia triangolare: sono nel caso di cofaccia comune senza faccia comune;
- due spigoli disgiunti non possono appartenere alla stessa faccia triangolare.

Perciò, in questo specifico complesso simpliciale, la regola combinatoria “un estremo comune e nessuna faccia comune” coincide con il caso pertinente della definizione cellulare. Questa equivalenza va esplicitata nel dossier e verificata contro gli elenchi di vicini riportati nell'Esempio 5.3, inclusi i contributi e le molteplicità. La tabella di curvatura va marcata riprodotta solo dopo il confronto voce per voce con quegli elenchi.

**Non confondere**:
1. curvatura combinatoria non pesata;
2. curvatura sheaf/Forman dell'Esempio 5.3;
3. curvatura/olonomia della connessione BGTD;
4. operatori e torsione BBGN su \(Q_6\).

Sono oggetti distinti, con ipotesi e domini diversi.

## 4. Fascio scalare dell'Esempio 5.3

I pesi originali sono
\[
(q_{v_0},\ldots,q_{v_6})=(1,6,11,8,11,6,1),\qquad q_A=q_B=3.
\]
Le mappe di restrizione sono definite dal peso del vertice opposto, come nell'articolo. I pesi non sono dedotti dalle coordinate affini qui scelte: sono dati della costruzione sheaf pubblicata. Un'eventuale derivazione geometrica intrinseca dei pesi è un problema separato, non un risultato di questa nota.

## 5. Incarico per Raccoon — trovare vantaggi verificabili nella rete BBGN–Q6

Eseguire una ricerca tecnico-scientifica e un audit del repository per stabilire se l'architettura di rete basata su \(Q_6\), sulla partizione \(1+7+7+49\), sui due sottopiani di Fano, sull'equivarianza \(GL(3,2)\)/Singer \(C_7\), sulla dualità punto-retta e sulla riduzione antipodale possa offrire vantaggi reali rispetto alle reti di riferimento.

### Domande obbligatorie
1. **Efficienza parametrica:** quanti parametri e quante operazioni si risparmiano imponendo equivarianza e condivisione dei pesi? Fornire conteggi esatti per almeno un layer lineare e un layer message-passing.
2. **Bias induttivo:** quali classi di task (eterofilia, segnali binoculari accoppiati, simmetrie di settore, dati con struttura d'incidenza) sono compatibili con il bias Fano/Q6? Distinguere argomento matematico, ipotesi e risultato sperimentale.
3. **Stabilità e oversmoothing:** confrontare gli spettri e i sottospazi invarianti dei layer sheaf con GCN, Hodge-GNN e Neural Sheaf Diffusion. Verificare se il vincolo riduce oversmoothing senza compromettere l'espressività.
4. **Generalizzazione:** testare trasferimento tra istanze, permutazioni di coordinate, trasformazioni \(GL(3,2)\), ciclo di Singer e involuzione complementare. Non assumere che \(C\) agisca su \(PG(5,2)\): la sua azione affine su \(Q_6\) va trattata separatamente.
5. **Ablation e falsificazione:** confrontare (a) rete senza vincoli; (b) rete con sola partizione \(1+7+7+49\); (c) rete con equivarianza Fano; (d) rete con dualità; (e) rete con riduzione antipodale; (f) combinazione completa. Aggiungere controlli casuali e shuffled-label.
6. **Benchmark:** riprendere scripts/benchmark_q6_sheaf_synthetic.py e GazeBaseVR solo dopo aver verificato provenienza, split per soggetto/sessione, leakage e licenze. Aggiungere almeno un benchmark pubblico eterofilo/higher-order indipendente. Separare train/validation/test per soggetto, non per finestre adiacenti.
7. **Metriche:** accuracy/F1, NLL calibrata, Brier score, ECE, robustezza a rumore/missingness, costo memoria, latenza e numero di parametri. Riportare intervalli di confidenza e più seed.
8. **Esito negativo:** se il modello non supera le baseline, indicare in quali regimi fallisce e quale componente è responsabile. Non selezionare solo task favorevoli.

### Baseline minime
GCN/GraphSAGE, Hodge-GNN o equivalente higher-order, Neural Sheaf Diffusion, gated Markov M3 già presente nel benchmark, e una variante MLP/Markov con budget parametrico comparabile.

### Deliverable richiesti
- matrice comparativa delle architetture e dei budget;
- tabella dei vantaggi teorici dimostrabili vs vantaggi empirici;
- script riproducibili, configurazioni e seed;
- report con risultati positivi e negativi, limiti e criteri di falsificazione;
- raccomandazione motivata su quali vincoli mantenere e quali rimuovere.

**Regola:** non dichiarare “migliore”, “più efficiente” o “più accurata” senza confronto controllato. Il primo obiettivo è individuare vantaggi strutturali misurabili, non confermare una conclusione già desiderata.
