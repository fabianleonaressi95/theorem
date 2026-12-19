# Canone — logica e teoria degli insiemi

Voci importate: teoremi stabiliti della logica matematica e della teoria
degli insiemi. Tutte le voci `E`/`AX` sono classiche; `depends` indica le
ipotesi logiche o insiemistiche effettivamente usate.

### CANON-LOG-001 — Completezza di Gödel per la logica del primo ordine
- status: E
- requires: first-order-logic, set-theory
- depends:
- statement: Ogni insieme coerente di enunciati del primo ordine ha un modello; equivalentemente, ogni enunciato valido in tutti i modelli è dimostrabile.
- source: Gödel 1929/1930; Henkin 1949.
- notes: Vale per linguaggi numerabili; il caso non numerabile richiede ipotesi aggiuntive (LEM o cardinale forte).

### CANON-LOG-002 — Teorema di compattezza
- status: E
- requires: first-order-logic, choice-axiom
- depends: CANON-LOG-001
- statement: Un insieme di enunciati è soddisfacibile se e ogni suo sottoinsieme finito lo è.
- source: Mal'cev 1936; Gödel.
- notes: Equivalente (in ZFC) all'ultrafiltrato/lemma di König per prodotti.

### CANON-LOG-003 — Teoremi di Löwenheim–Skolem
- status: E
- requires: first-order-logic, set-theory
- depends: CANON-LOG-002
- statement: Se una teoria numerabile ha un modello infinito, ha un modello di cardinalità $\aleph_0$; più in generale, modelli in ogni cardinale $\geq$ linguaggio $+ \aleph_0$.
- source: Löwenheim 1915; Skolem 1920/1922.
- notes: Mostra che le teorie elementari non fissano la cardinalità.

### CANON-LOG-004 — Indecidibilità di Church–Turing
- status: E
- requires: first-order-logic, peano-arithmetic
- depends: CANON-LOG-005
- statement: Non esiste algoritmo che decide la verità di ogni enunciato aritmetico; l'insieme degli enunciati veri di $(\mathbb N,+,\cdot)$ non è ricorsivo.
- source: Church 1936; Turing 1936; matrice di Davis.
- notes: Indipendente dal modello: vale per ogni formalizzazione effettiva.

### CANON-LOG-005 — Incompletezze di Gödel
- status: E
- requires: first-order-logic, peano-arithmetic
- depends:
- statement: Ogni teoria ricorsivamente assiomatizzabile, coerente e abbastanza forte da rappresentare l'aritmetica ha un enunciato vero ma indecidibile; se coerente, non può dimostrare la propria coerenza.
- source: Gödel 1931.
- notes: Prima parte: $\mathrm{Con}(T)\to\neg\mathrm{Prov}_T(\ulcorner\mathrm{Con}(T)\urcorner)$ e, se $T$ $\omega$-coerente, $\neg\mathrm{Prov}_T(\mathrm{Con})$; seconda parte: $\mathrm{Con}(T)\to\mathrm{Con}(T+\mathrm{Con}(T))$.

### CANON-LOG-006 — Indefinibilità di Tarski
- status: E
- requires: first-order-logic, set-theory
- depends:
- statement: Nessuna formula del linguaggio di una teoria aritmetica definisce l'insieme degli enunciati veri di quella teoria (verità non è aritmeticamente definibile).
- source: Tarski 1936.
- notes: Fondamento della gerarchia aritmetica della verità.

### CANON-SET-001 — Assiomi ZFC (schema)
- status: AX
- requires: set-theory, first-order-logic, choice-axiom
- depends: CANON-SET-002
- statement: Estensione, fondazione, coppia/uffione/parti, infinita, schema di separazione, schema di sostituzione, estensionalità, assioma della scelta.
- source: Zermelo 1908; Fraenkel, Skolem; ZFC standard.
- notes: Trattato come schema, non come singolo enunciato; varianti (ZF senza scelta, NBG) cambiano le voci che dipendono da `choice-axiom`.

### CANON-SET-002 — Teorema di Cantor
- status: E
- requires: set-theory, first-order-logic
- depends: CANON-SET-001
- statement: Per ogni insieme $X$ esiste un insieme che non si inietta in $X$; in particolare $|X|<|\mathcal P(X)|$ e non esiste una "insieme di tutti gli insiemi".
- source: Cantor 1891.
- notes: Prova diagonale; fondamento della gerarchia dei cardinali.

### CANON-SET-003 — Teorema del benordinamento
- status: E
- requires: set-theory, choice-axiom
- depends: CANON-SET-001
- statement: Ogni insieme può essere benordinato; ogni cardinal è un ordinale iniziale.
- source: Zermelo 1904; equivalente all'AC in ZF.
- notes: Senza AC esistono modelli con insiemi non benordinabili.

### CANON-SET-004 — Aritmetica dei cardinali
- status: E
- requires: set-theory, choice-axiom
- depends: CANON-SET-003, CANON-SET-002
- statement: $\kappa+\lambda=\kappa\cdot\lambda=\max(\kappa,\lambda)$ per cardinali infiniti; $2^\kappa\geq\kappa^+$ (ipotesi di Cantor) e $\kappa<2^\kappa$.
- source: Cantor; Hausdorff.
- notes: Il valore esatto di $2^{\aleph_0}$ è indipendente (vedi CANON-SET-006).

### CANON-SET-005 — Indipendenza dell'ipotesi del continuo
- status: E
- requires: set-theory, choice-axiom
- depends: CANON-SET-001, CANON-SET-002
- statement: CH ("$2^{\aleph_0}=\aleph_1$") è indecidibile in ZFC: esistono modelli di ZFC+CH e di ZFC+¬CH.
- source: Gödel 1938 (costruzione L); Cohen 1963 (forcing).
- notes: Non è un teorema di verità/falsità, ma di indipendenza.

### CANON-SET-006 — Assioma della scelta: equivalenze classiche
- status: E
- requires: set-theory, choice-axiom
- depends: CANON-SET-003
- statement: In ZF sono equivalenti: AC, lemma di Zorn, teorema di Hausdorff (ogni spazio si immerge in uno compatto di Hausdorff), teorema di Tychonoff per prodotti arbitrari.
- source: Zorn 1935; Tychonoff 1935.
- notes: Esistono modelli di ZF+¬AC (Fraenkel–Mostowski, Cohen).

### CANON-SET-007 — Teorema di Löwenheim–Skolem generalizzato per cardinali forti
- status: E
- requires: set-theory, choice-axiom
- depends: CANON-SET-003
- statement: Per ogni cardinale fortemente incompatto $\kappa$, ogni teoria con modello di cardinalità $<\kappa$ ha un modello elementarmente equivalente di cardinalità $\kappa$.
- source: Morley 1965; Shelah.
- notes: Richiede la nozione di cardinale fortemente incompatto; uso avanzato.

### CANON-LOG-007 — Teorema di completezza di Gödel (versione algebrica)
- status: E
- requires: first-order-logic, set-theory
- depends: CANON-LOG-001
- statement: Per linguaggi numerabili, la nozione semantica di conseguenza logica coincide con quella sintattica; in particolare ogni teorema di un sistema formale coerente ha un modello.
- source: Gödel 1929; Henkin.
- notes: Senza numerabilità serve AC pesante o restrizioni sul linguaggio.
