# GEOM-NARESSI-06N — profili relativi twist–spread Fano

## Definizione

Per ogni matrice QArena (H_y\), il target è
\[
F_y=\{v\in GF(2^{12}):q_{\rm poly}(H_yv)=1\}.
\]
La spread fissa contiene 585 piani Fano (P_r\), ciascuno con sette punti non nulli. Per ogni twist si registra il profilo
\[
\Pi(H_y)=(n_0,n_2,n_4,n_6),
\qquad
n_j=\#\{r:|P_r\cap F_y|=j\}.
\]

Il profilo è invariato se si ri-etichettano i 585 piani della spread. È quindi un invariante relativo della posizione del target quadratico rispetto alla spread, ma non un invariante completo dell'orbita sotto (GL(12,2)).

## Controlli necessari

Per ogni twist:
\[
n_0+n_2+n_4+n_6=585,
\]
\[
2n_2+4n_4+6n_6=2016.
\]
Equivalentemente (n_2+2n_4+3n_6=1008).

Lo script rigenera in ordine i 4095 twist dalla specifica SplitMix64 QArena e riusa l'audit diretto in coordinate polinomiali 06K:
`scripts/audit_geom_naressi_06n_relative_spread_profiles.py`.

## Risultato esatto

Workflow [#53204762765](https://github.com/fabianleonaressi95/theorem/actions/runs/53204762765) completato con `success`; artefatto `geom-naressi-06klmn-exact-results`, SHA-256:
`adaca1647c77d656dd125f4024b411ae0b401bb7a915185b9c4ce170de68a680`.

Su 4095 twist:
- **142 profili distinti**;
- tutti i 4095 twist sono contabilizzati;
- molteplicità dei profili: 31 profili compaiono una volta; 12 compaiono due volte; gli altri hanno le molteplicità riportate nell'artefatto JSON;
- per coordinate, estremi osservati:
  - (n_0\): minimo 0, massimo 27;
  - (n_2\): minimo 158, massimo 227;
  - (n_4\): minimo 276, massimo 351;
  - (n_6\): minimo 41, massimo 80.

I 10 profili più frequenti:
| ((n_0,n_2,n_4,n_6)) | Twist |
|---|---:|
| (9,200,320,56) | 164 |
| (9,204,312,60) | 159 |
| (10,201,315,59) | 149 |
| (11,198,318,58) | 147 |
| (11,202,310,62) | 134 |
| (8,203,317,57) | 128 |
| (10,205,307,63) | 126 |
| (10,197,323,55) | 122 |
| (7,206,314,58) | 117 |
| (12,199,313,61) | 116 |

Tutti rispettano i due vincoli lineari sopra. L'artefatto contiene l'elenco completo dei 142 profili con molteplicità.

## Interpretazione

1. Il solo istogramma aggregato 06K nasconde una struttura più fine: i singoli twist non hanno tutti lo stesso profilo relativo.
2. I 4095 twist QArena si distribuiscono in **142 classi di profilo**.
3. Il profilo non è una classificazione completa: due coppie (forma, spread) possono condividere (Pi) senza essere (GL(12,2))-equivalenti.
4. Insieme a 06L e 06M, il risultato precisa il quadro:
   - 06L: le differenze delle forme generano tutto lo spazio di dimensione 78 e il radicale comune polare è nullo;
   - 06M: il normalizzatore di Singer non ha intersezione non banale con (O(q_{\rm poly}));
   - 06N: la posizione relativa forma–spread si articola in 142 profili osservati.

## Stato epistemico

- **EXACT_CERTIFICATE:** 4095 twist rigenerati, 142 profili distinti, vincoli cardinali verificati.
- **PROVED:** il profilo è invariante rispetto a una ri-etichettatura dei piani della spread.
- **OPEN:** classificazione delle orbite complete di coppie (forma quadratica, spread); intersezione completa (Gamma L(4,8)\cap O(q_{\rm poly})); sottogruppi comuni non contenuti nel normalizzatore di Singer; intertwiners con Q6 CSS e Majorana.


## Ponte di trasporto 06O

Il dossier [GEOM-NARESSI-06O](GEOM_NARESSI_06O_TRANSPORT_GROUPoid_FORM_SPREAD.md) costruisce il gruppoide esatto degli oggetti ((V,q_y,\mathcal S_y)), con (\mathcal S_y=H_y^{-1}\mathcal S), e frecce (A_{z\leftarrow y}=H_z^{-1}H_y). La legge di composizione è telescopica. I 142 profili 06N descrivono invece il disallineamento rispetto alla spread mantenuta fissa.
