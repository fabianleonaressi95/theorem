# T363 — Gruppo completo delle simmetrie della coppia Fano–Császár

**Stato:** certificato combinatorio finito esatto, ottenuto enumerando tutte le (7!=5040) permutazioni dei vertici. Si tratta di automorfismi del complesso simpliciale astratto, non necessariamente di isometrie della sua specifica realizzazione geometrica.

## 1. Oggetto

Con indici in (mathbb Z/7mathbb Z), consideriamo i due sistemi già definiti in T360:
[
A_i={i,i+1,i+3},qquad B_i={i,i+2,i+3}.
]
Ciascuno è uno Steiner triple system (S(2,3,7)), cioè una copia del piano di Fano. Le due famiglie sono disgiunte e
[
C=Acup B
]
è l'insieme delle 14 facce triangolari della triangolazione toroidale di Császár.

Definiamo:
[
egin{aligned}
operatorname{Aut}(A)&={sigmain S_7:sigma(A)=A},\
operatorname{Aut}(B)&={sigmain S_7:sigma(B)=B},\
operatorname{Aut}(C)&={sigmain S_7:sigma(C)=C}.
end{aligned}
]
Per la coppia ordinata distinguiamo il sottogruppo che conserva entrambi i sistemi e il coset di trasformazioni che li scambia.

## 2. Certificato esaustivo

L'enumerazione di tutte le 5040 permutazioni dà:
[
|operatorname{Aut}(A)|=|operatorname{Aut}(B)|=168,
]
[
|{sigma:sigma(A)=A, sigma(B)=B}|=21,
]
[
|{sigma:sigma(A)=B, sigma(B)=A}|=21,
]
e
[
oxed{|operatorname{Aut}(C)|=42.}
]
Ogni automorfismo di (C) preserva la coppia ({A,B}) come insieme: o conserva separatamente A e B, oppure li scambia. Il test confronta anche l'intero gruppo enumerato con la famiglia affine descritta qui sotto.

## 3. Identificazione come gruppo affine

Identificando i sette vertici con (mathbb F_7), il gruppo completo è
[
oxed{operatorname{Aut}(C)congoperatorname{AGL}(1,7)
      ={xmapsto ax+b: ainmathbb F_7^	imes, binmathbb F_7}.}
]
Ha ordine (7cdot6=42). Sia
[
r(x)=x+1,qquad h(x)=3x.
]
Allora (r) ha ordine 7, (h) ha ordine 6, h scambia A e B, e
[
hrh^{-1}=r^3.
]
Ne segue la presentazione semidiretta
[
oxed{operatorname{Aut}(C)cong C_7times C_6.}
]

Il sottogruppo che preserva separatamente A e B è
[
{xmapsto ax+b: ain{1,2,4}, binmathbb F_7}
cong C_7times C_3,
]
di ordine 21. I moltiplicatori (3,5,6), che sono i non-quadrati di (mathbb F_7^	imes), forniscono il coset di 21 trasformazioni che scambiano A e B.

La distribuzione degli ordini degli elementi è:
| Ordine | Numero |
|---:|---:|
| 1 | 1 |
| 2 | 7 |
| 3 | 14 |
| 6 | 14 |
| 7 | 6 |
| **Totale** | **42** |

## 4. Confronto con il piano di Fano

Il gruppo di automorfismi di ciascun sistema di Steiner è (GL(3,2)), di ordine 168. La triangolazione completa di Császár impone però la conservazione simultanea dell'unione delle due famiglie: il gruppo scende a un sottogruppo affine di ordine 42.

Quindi non si deve identificare (GL(3,2)) con (operatorname{Aut}(C)). Il rapporto degli ordini è (168/42=4), ma il contenuto strutturale è l'intersezione dei vincoli d'incidenza dei due sistemi, non una semplice riduzione geometrica per fattore quattro.

## 5. Ambito e limiti

- **EXACT_CERTIFICATE:** conteggi dei gruppi ottenuti per enumerazione completa di (S_7); identificazione con le 42 mappe affini; sottogruppo di ordine 21 e coset di scambio; relazioni dei generatori; distribuzione degli ordini.
- Il risultato riguarda l'automorfismo del complesso simpliciale astratto (C). Non prova che tutte le 42 permutazioni siano realizzate da isometrie euclidee della particolare immersione del toro.
- Non è una deformazione continua del toro in una bipiramide eptagonale: le caratteristiche di Eulero restano rispettivamente 0 e 2.
- La compatibilità di questo gruppo con l'azione completa su Q6 è una domanda successiva. T363 non afferma che tutti i 42 automorfismi si sollevino attraverso il quoziente (Q_6\to\mathbb F_2^3).

## Riproduzione

Dalla root del repository:
```bash
python -m unittest discover -s research/fano_heptagonal_bipyramid -p 'test_csaszar_automorphism_group.py' -v
python research/fano_heptagonal_bipyramid/csaszar_automorphism_group.py
```
