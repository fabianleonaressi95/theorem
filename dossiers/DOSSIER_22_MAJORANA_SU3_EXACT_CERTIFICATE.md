# Dossier 22 — Certificato matriciale Majorana / SU(3)

**Repository:** `fabianleonaressi95/theorem`  
**Branch:** `dossier-22-q6-ryb-mobiuson`  
**PR:** #2012 (Draft, non unita)  
**Stato:** implementazione del test aggiunta; esecuzione riproducibile su CI ancora da acquisire.

## 1. Convenzioni e rappresentazione Jordan–Wigner

Si usa lo spazio di Fock complesso
\[
\mathcal F=(\mathbb C^2)^{\otimes 3},\qquad \dim_\mathbb C\mathcal F=8.
\]
Con
\[
\sigma_+=\begin{pmatrix}0&1\\0&0\end{pmatrix},\quad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\]
si definiscono gli operatori di annichilazione
\[
c_a=Z^{\otimes(a-1)}\otimes\sigma_+\otimes I^{\otimes(3-a)},
\quad a=1,2,3,
\]
dove gli esponenti indicano il numero di fattori e i fattori identità finali sono quelli necessari a completare tre fattori tensoriali.

I sei Majorana sono
\[
\gamma_{2a-1}=c_a+c_a^\dagger,\qquad
\gamma_{2a}=-i(c_a-c_a^\dagger).
\]
Ne segue
\[
\{\gamma_i,\gamma_j\}=2\delta_{ij}I_8,
\quad
\{c_a,c_b^\dagger\}=\delta_{ab}I_8,
\quad
\{c_a,c_b\}=0.
\]
La convenzione è coerente con
\[
c_a=\frac{\gamma_{2a-1}+i\gamma_{2a}}2,
\qquad
n_a=c_a^\dagger c_a
=\frac{1+i\gamma_{2a-1}\gamma_{2a}}2.
\]

## 2. Gli otto generatori

Siano \(\lambda_A\), \(A=1,\ldots,8\), le matrici di Gell–Mann standard, con
\[
\operatorname{tr}(\lambda_A\lambda_B)=2\delta_{AB},\qquad
[\lambda_A,\lambda_B]=2i f_{ABC}\lambda_C.
\]
Si definiscono
\[
T_A=\frac12\sum_{a,b=1}^3
c_a^\dagger(\lambda_A)_{ab}c_b.
\]
Dalle CAR:
\[
[c_a^\dagger c_b,c_c^\dagger c_d]
=\delta_{bc}c_a^\dagger c_d-\delta_{da}c_c^\dagger c_b,
\]
e quindi
\[
\boxed{[T_A,T_B]=i f_{ABC}T_C.}
\]
I \(T_A\) sono hermitiani e definiscono una rappresentazione unitaria di \(su(3)\) su \(\mathcal F\). L'azione integra alla rappresentazione corrispondente di \(SU(3)\).

## 3. Decomposizione Fock

La decomposizione per numero di particelle è
\[
\mathcal F=\bigoplus_{N=0}^3\Lambda^N\mathbb C^3
=\mathbf1\oplus\mathbf3\oplus\overline{\mathbf3}\oplus\mathbf1.
\]
Le dimensioni sono esattamente \((1,3,3,1)\). Con \(P=(-1)^N\):
\[
\mathcal F_{\rm pari}=\mathbf1\oplus\overline{\mathbf3},
\qquad
\mathcal F_{\rm dispari}=\mathbf3\oplus\mathbf1.
\]
La parità commuta con tutti i generatori ma **non** distingue da sola \(\mathbf3\) da \(\overline{\mathbf3}\); lo fa il numero fermionico fissato, in particolare \(N=1\) contro \(N=2\).

## 4. Certificato computazionale M9–M11

Il test autonomo `tests/majorana_su3_exact.py` costruisce tutte le matrici \(8\times8\) con Jordan–Wigner e aritmetica simbolica esatta (SymPy). Controlla:

1. le 36 relazioni anticommutative ordinate dei sei Majorana;
2. le CAR dei tre modi;
3. hermiticità degli otto \(T_A\);
4. tutti i 28 commutatori indipendenti \(A<B\), ricavando \(f_{ABC}\) per proiezione di traccia esatta sulle matrici di Gell–Mann;
5. commutazione di \(T_A\) con \(N\) e \((-1)^N\);
6. dimensioni dei quattro settori \(N=0,1,2,3\), pari a \((1,3,3,1)\).

Esecuzione:
```bash
python -m pip install sympy
python tests/majorana_su3_exact.py
```

L'esito atteso è una sequenza di righe `PASS`; l'esecuzione su GitHub Actions non è ancora attestata da questo commit. Il test non va etichettato come CI-PASS finché un run non restituisce esito positivo.

## 5. Limiti e prossimi test

- **EXACT (algebrico):** costruzione CAR, otto generatori e identità di Lie, decomposizione Fock.
- **IMPLEMENTED / execution pending:** certificato matriciale M9–M11 nel repository.
- **OPEN:** compatibilità con il gruppo di simmetria scelto per Q6, con il qubit logico già certificato e con il trasporto/olonomia Möbius.
- **OPEN:** identificazione dei gradi di libertà con il colore fisico QCD. La rappresentazione di \(SU(3)\) non costruisce da sola la dinamica di gauge, i gluoni o la fenomenologia dei quark.

Il test M12 (carattere di orientazione del nastro di Möbius) resta separato: \(\pi_1(M)=\mathbb Z\), mentre \(w_1(TM)\neq0\) induce il carattere \(\pi_1(M)\to\mathbb Z_2\). Non si identifica questo \(\mathbb Z_2\) con il gruppo fondamentale del nastro.
