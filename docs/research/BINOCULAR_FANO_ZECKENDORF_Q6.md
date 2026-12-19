# Binocular Fano geometry, Zeckendorf 7, and Q6

**Status:** exact finite incidence/counting audit plus a standard algebraic interpretation. The binocular physiological reading and a preferred qubit are not established.

## 1. The two decompositions of seven

Use the Fibonacci convention
\[
1,2,3,5,8,13,\ldots
\]
Then 3 is Fibonacci and 4 is not. The Zeckendorf expansion is
\[
7=5+2,\qquad 4=3+1,\qquad 3=3.
\]
Thus \(7=3+4\) is a dimension split, not the Zeckendorf expansion. The question is whether both splits can be realized by the same incidence geometry.

## 2. Fano plane and quaternionic triples

Let the seven points be the nonzero vectors of \(\mathbb F_2^3\). A line is
\[
\{x,y,x+y\},\qquad x\ne y,\quad x,y\ne0.
\]
There are exactly seven lines. In the standard octonion multiplication table, these seven oriented triples are the seven Fano lines; each line spans the imaginary part of a quaternionic subalgebra \(\mathbb H\subset\mathbb O\).

For one selected line:
- its three points are \(\operatorname{Im}(\mathbb H)\), dimension 3;
- the orthogonal complement inside \(\operatorname{Im}(\mathbb O)\) has dimension 4;
- hence \(\dim\operatorname{Im}(\mathbb O)=3+4=7\).

This is the structural meaning of the non-Zeckendorf split \(7=3+4\). The 4-dimensional complement is the Cayley–Dickson summand \(\mathbb H\ell\); it is not itself a quaternion subalgebra.

## 3. The binocular pair of Fano lines gives Zeckendorf 5+2

Take any two distinct Fano lines \(L,R\). The Fano-plane incidence axiom gives
\[
|L|=|R|=3,\qquad |L\cap R|=1.
\]
Therefore
\[
|L\cup R|=3+3-1=5,\qquad
|\mathcal P\setminus(L\cup R)|=2.
\]
Equivalently, the seven imaginary directions split as
\[
7=1_{\rm shared}+2_{L\setminus R}+2_{R\setminus L}+2_{\rm outside}
=5+2.
\]
The last equality is exactly the Zeckendorf expansion of 7. The two quaternionic triples share one imaginary axis; each has two private axes; two directions lie outside their union. This is the precise combinatorial binocular pattern.

There are \(\binom72=21\) unordered pairs of distinct Fano lines, and every such pair has the same intersection/union cardinalities. Thus the pattern is symmetry-uniform, but it does not select a preferred pair of eyes or a preferred quaternionic line.

## 4. Two Fano planes inside Q6

Write
\[
Q_6=\mathbb F_2^3{}_L\times\mathbb F_2^3{}_R.
\]
Each factor has one reference point (zero) and seven nonzero points carrying its own Fano-plane incidence structure. The product partition is exactly
\[
64=1+7_L+7_R+49.
\]
The 49 mixed states are pairs of nonzero points, one from each eye-plane.

Each eye-plane has seven Fano lines and hence seven candidate quaternionic triples. There are \(7\times7=49\) ordered pairs of candidate lines across the two eye-planes. This is a count match with the 49 mixed Q6 states, **not yet a canonical identification**: Fano points and Fano lines are different \(GL(3,2)\)-sets. Any proposed map must state its covariance group and prove equivariance; a bare cardinality match is insufficient.

## 5. Relation to the Q6 qubit construction

The existing Q6 factorization work gives, for any nonzero translation \(v\) and dual character \(\chi\) with \(\chi(v)=1\),
\[
Q_6=\ker\chi\oplus\langle v\rangle,
\qquad
\mathbb C^{64}\cong\mathbb C^{32}\otimes\mathbb C^2.
\]
The Fano/Zeckendorf audit does not yet select a unique \((v,\chi)\), nor does it prove that a Fano-line pair induces the logical Pauli operators. It supplies a candidate binocular incidence layer that can be compared with the already classified Q6 dual pairs. A valid next theorem must construct an explicit map from the left/right Fano data to \((v,\chi)\), then test equivariance under \(GL(3,2)_L\times GL(3,2)_R\).

## 6. Epistemic register

| Claim | Status |
|---|---|
| 3 is Fibonacci; 4 is not; Zeckendorf(7)=5+2 | **EXACT_CERTIFICATE** |
| Fano plane has 7 points and 7 lines; distinct lines meet in one point | **PROVED** |
| Two distinct lines give 1 shared + 2 left-private + 2 right-private + 2 outside | **EXACT_CERTIFICATE** |
| Each Fano line gives an imaginary quaternionic triple in the standard octonion model | **PROVED** (standard algebraic construction) |
| The two Q6 factors carry left/right Fano planes and yield 1+7+7+49 | **EXACT_CERTIFICATE** |
| The 49 line-pairs are canonically the 49 mixed Q6 vertices | **OPEN** |
| A preferred Fano pair selects the Q6 logical qubit | **OPEN** |
| The construction models physiological binocular fusion or a physical qubit | **CONDITIONAL / OPEN** |

## 7. Reproducibility

Run:
```bash
python3 scripts/audit_binocular_fano_zeckendorf.py
python3 -m unittest discover -s tests -p 'test_binocular_fano_zeckendorf.py' -v
```
The script writes `audits/BINOCULAR_FANO_ZECKENDORF_Q6.json`. It uses exact integer arithmetic only.
