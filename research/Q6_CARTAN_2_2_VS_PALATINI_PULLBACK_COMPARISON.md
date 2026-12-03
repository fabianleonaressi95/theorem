# Q6: confronto del pairing 2+2 con il pullback Palatini

**Data:** 3 dicembre 2026  
**Base matematica:** PR #718, pullback a due settori dell'azione discreta Palatini.  
**Stato:** confronto implementato; test dedicato e suite CI superati sul commit `fe6fec6`. Il report numerico completo viene ora emesso esplicitamente dal workflow CI aggiornato; non è ancora riportato qui un valore numerico verificato.
**Stato:** confronto implementato; esecuzione CI del nuovo audit ancora da verificare.

## 1. Le due quantità messe a confronto

Il pairing cubico 2+2 già presente in `audits/rgs_q6_cubical_cartan_2_2_pairing.py` è

[
P_{2+2}(B,delta F)
=sum_{C=(i,j,k,l)}sum_{I=(i,j)}
epsilon(I,J),
epsilon_{abcd} B_I^{ab}
igl(operatorname{Ad}_{P_I}delta F_Jigr)^{cd},
qquad J=C\setminus I.
]

Per ogni cella sceglie una faccia inferiore (I) e la faccia superiore complementare (J), trasportando (delta F_J) al vertice inferiore. Il nuovo audit costruisce:

- (B_I): la cochain di faccia Whitney già definita da `all_face_wedge_coframes()`;
- (delta F_J): la derivata locale di (log_{80}(H_J)), ottenuta con la regola di prodotto dell'olonomia e la derivata di Fréchet del polinomio troncato;
- il pairing (P_{2+2}(B,delta F)), con gli stessi link di fondo usati dal pairing esistente.

La quantità di confronto è il settore di curvatura del gradiente dell'azione Palatini implementata:

[
K_e^{(F)}[X]
=sum_Csum_{p<r}Psi_{kl,cd}^{(pr)}(C)
,delta_XF_{kl}^{cd}(C).
]

La differenza diagnostica restituita dal codice è

[
Delta_{2+2}^{(F)}(e,X)
=K_e^{(F)}[X]-P_{2+2}(B,delta F).
]

Il settore di trasporto dei coframe è restituito separatamente:
[
K_e^{(e)}[X]=sum_Csum_pPi_{p,a}(C),delta_Xe_p^a(C),
qquad K_e=K_e^{(e)}+K_e^{(F)}.
]

## 2. Perché l'identità non è automatica

I due lati non sono ancora la stessa discretizzazione scritta in notazioni diverse.

1. **Media di cella contro dato di faccia.** Il funzionale Palatini usa coframe mediati sulle otto posizioni trasversali e curvature mediate sulle quattro facce parallele. Il pairing 2+2 usa un bivettore Whitney su una singola faccia inferiore e una sola faccia superiore complementare.
2. **Derivata del trasporto.** Nel pullback Palatini, (delta_XF_{kl}(C)) differenzia sia la log-curvatura della faccia sia il trasporto faccia-base (	o) base della 4-cella. Nel pairing 2+2 qui auditato, il trasporto è valutato sui link di fondo; il dato (delta F) inserito è la derivata locale dell'olonomia facciale.
3. **Settore coframe.** La derivata totale dell'azione contiene (K_e^{(e)}), dovuto ai trasporti dei coframe verso la base della cella. Il pairing (B,delta F) non contiene per definizione un termine indipendente equivalente a questo contributo.

Queste sono differenze strutturali da misurare, non una prova preventiva che nessuna variante 2+2 possa essere completa. In particolare, una versione corretta potrebbe richiedere un operatore di trasporto covariante differenziato e una mappa di media/cochain compatibile con il funzionale di cella.

## 3. Implementazione

Nuovo modulo:

- `audits/rgs_q6_cubical_cartan_2_2_pullback_comparison.py`
  - `face_log_variation_cochain()`: costruisce (deltalog_{80}(H_f)) sulle 240 facce orientate;
  - `compare_2_2_to_curvature_sector()`: restituisce il pairing 2+2, il settore di curvatura Palatini, il gap, il settore di trasporto coframe e la derivata totale.

Nuovi test:

- `tests/test_rgs_q6_cubical_cartan_2_2_pullback_comparison.py`
  - controlla la costruzione delle 240 variazioni facciali;
  - controlla la finitezza delle quantità e l'identità di somma dei due settori Palatini;
  - non assume né impone che il gap 2+2 sia nullo.

## 4. Criterio di interpretazione

- Se (Delta_{2+2}^{(F)}
e0), il pairing 2+2 corrente non riproduce il settore di curvatura del funzionale implementato per quella configurazione e variazione.
- Anche se (Delta_{2+2}^{(F)}=0) in un test, ciò non dimostra l'identità generale: servono tutte le celle, una base di sei generatori, link piatti e non piatti, e variazioni localizzate in più posizioni.
- L'identità completa richiederebbe inoltre di spiegare (K_e^{(e)}), non soltanto il settore (F).

Non si dichiara qui un'identità di Stokes discreta, una trasposizione esatta tra 2+2 e 3+1, o un'equivalenza con le equazioni continue di Palatini. Il nuovo test è un confronto eseguibile e falsificabile del pairing esistente con il gradiente effettivo dell'azione troncata.
