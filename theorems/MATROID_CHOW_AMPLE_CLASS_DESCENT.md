# Ample-class descent and hard Lefschetz for matroid Chow quotients

**Status:** theorem proved under the stated hypotheses, using the standard AHK hard-Lefschetz theorem as an imported result.

## 1. Setup

Let \(E=[r]\), let \(X_{\mathrm{perm}}\) be the permutohedral toric variety
whose fan is the braid fan, and let \(\mathsf M\) be a loopless matroid
on \(E\). Write
\[
q_{\mathsf M}:A^\bullet(X_{\mathrm{perm}})
\twoheadrightarrow A^\bullet(\mathsf M)
\]
for the quotient map which kills variables indexed by non-flats.

For a finite lattice \(L\), a function \(h:L\to\mathbb R\) is strictly
submodular if
\[
h(F)+h(G)>h(F\wedge G)+h(F\vee G)
\]
for every incomparable pair \(F,G\in L\). On the Boolean lattice
\(2^E\), meet and join are intersection and union. On the lattice of
matroid flats, they are intersection and matroid closure of union.

We use the standard convention in which strictly submodular support
functions on the braid fan determine ample toric divisor classes, and
strictly submodular functions on the lattice of flats determine ample
degree-one classes in the AHK matroid Chow ring. Reversing the sign
convention for support functions reverses the corresponding divisor
representative, not the positivity assertion.

## 2. A restriction criterion

### Lemma 2.1

Let \(h:2^E\to\mathbb R\) be strictly submodular. Suppose that for
every pair of incomparable flats \(F,G\), one has
\[
h(F\cup G)\geq h(\operatorname{cl}_{\mathsf M}(F\cup G)).
\]
Then the restriction \(h|_{\mathcal F(\mathsf M)}\) is strictly
submodular on the lattice of flats.

**Proof.** For incomparable flats \(F,G\), strict submodularity on
the Boolean lattice gives
\[
h(F)+h(G)>h(F\cap G)+h(F\cup G).
\]
The assumed inequality gives
\[
h(F\cup G)\geq h(\operatorname{cl}_{\mathsf M}(F\cup G)).
\]
Combining the two inequalities yields
\[
h(F)+h(G)>
h(F\cap G)+h(\operatorname{cl}_{\mathsf M}(F\cup G)),
\]
which is precisely strict submodularity on the flat lattice. \(\square\)

### Theorem 2.2 (explicit ample class descends)

Define
\[
h_0(S)=-|S|^2,\qquad S\subseteq E.
\]
Then:

1. \(h_0\) is strictly submodular on the Boolean lattice \(2^E\).
2. Its restriction to the lattice of flats of every loopless matroid
   \(\mathsf M\) on \(E\) is strictly submodular.
3. The ample toric divisor class \(\ell_0\in A^1(X_{\mathrm{perm}})\)
   represented by \(h_0\) maps to an ample class
   \[
   \bar\ell_0=q_{\mathsf M}(\ell_0)\in A^1(\mathsf M).
   \]

**Proof.** Let \(S,T\subseteq E\) be incomparable. Put
\(a=|S\cap T|\), \(p=|S\setminus T|\), and \(q=|T\setminus S|\).
Then \(p,q>0\), and
\[
h_0(S)+h_0(T)-h_0(S\cap T)-h_0(S\cup T)=2pq>0.
\]
Thus \(h_0\) is strictly submodular.

Now let \(F,G\) be incomparable flats and put
\(c=|\operatorname{cl}_{\mathsf M}(F\cup G)|-|F\cup G|\geq0\).
With the same \(a,p,q\), direct expansion gives
\[
\begin{aligned}
&h_0(F)+h_0(G)-h_0(F\cap G)
-h_0(\operatorname{cl}_{\mathsf M}(F\cup G))\\
&\qquad=2pq+2c(a+p+q)+c^2>0.
\end{aligned}
\]
Hence the restriction is strictly submodular. By the toric
submodular-support-function criterion, \(h_0\) represents an ample
class on the permutohedral variety. By the AHK ample-cone criterion,
its restriction represents an ample class in \(A^1(\mathsf M)\).
The quotient map \(q_{\mathsf M}\) sends the toric divisor variables
to the corresponding flat variables, so it sends \(\ell_0\) to this
restricted class. \(\square\)

## 3. Hard Lefschetz transferred through the quotient

### Corollary 3.1

Let \(d=\operatorname{rank}(\mathsf M)-1\), and let
\(\bar\ell_0=q_{\mathsf M}(\ell_0)\) be the ample class of Theorem 2.2.
Then multiplication by \(\bar\ell_0\) satisfies hard Lefschetz:
for every \(0\leq k\leq d/2\),
\[
\bar\ell_0^{\,d-2k}:
A^k(\mathsf M)_\mathbb R
\xrightarrow{\sim}
A^{d-k}(\mathsf M)_\mathbb R.
\]
The associated Hodge--Riemann bilinear relations also hold.

**Proof.** Theorem 2.2 establishes that \(\bar\ell_0\) is ample in the
matroid Chow ring. The conclusion is exactly the AHK hard-Lefschetz
and Hodge--Riemann theorem for loopless matroids. \(\square\)

This is a genuine transfer of a Lefschetz class through the quotient:
the class is first constructed on the permutohedral toric variety,
then its image is proved ample on the matroid Chow ring, and only then
is AHK applied.

## 4. What this does and does not imply

- The result gives one explicit ample class on every loopless matroid
  on the fixed labelled ground set, obtained by descending
  \(h_0(S)=-|S|^2\).
- More generally, Lemma 2.1 gives a sufficient restriction criterion
  for other strictly submodular functions.
- It does not say that every ample class on the permutohedral variety
  descends to an ample class for every matroid.
- It does not say that an arbitrary graded quotient preserves hard
  Lefschetz. The positivity of the image class is essential.
- It does not identify a root reflection in \(W(A_n)\) with a
  Lefschetz operator. Weyl equivariance still requires preservation
  of the matroid flat lattice.
- The AHK theorem is invoked as an established theorem; this note
  proves the descent criterion and the explicit strict-submodularity
  calculation, not AHK itself.

## 5. Relation to the \(A_n\) root lattice

The character lattice \(Q(A_n)\) supplies the linear relations in the
permutohedral Chow presentation. Under \(q_{\mathsf M}\), those
relations become the linear relations in the matroid Chow ring.
The class \(\ell_0\) is a separate ample class, not a root and not a
root reflection.

Thus the rigorously established chain is
\[
Q(A_n)\ \text{(linear relations)}
\longrightarrow A^\bullet(X_{\mathrm{perm}})
\xrightarrow{q_{\mathsf M}}
A^\bullet(\mathsf M),
\qquad
\ell_0\longmapsto\bar\ell_0\ \text{(ample)}.
\]
This is the precise point at which the toric comparison supplies a
Lefschetz class to the matroid Chow ring.
