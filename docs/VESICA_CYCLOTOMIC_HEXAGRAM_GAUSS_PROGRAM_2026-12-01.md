# Vesica, cyclotomic polygons, hexagrams, and Gauss phases

**Date:** 2026-12-01  
**Status:** exact component results plus one explicit obstruction; unified theorem remains open.

This note preserves the intended chain
\[
\text{Vesica}\to\text{Eisenstein lattice}\to
\text{cyclotomic polygon fields}\to
\text{64 hexagrams}\to\text{Gauss-phase fields}.
\]
It distinguishes field-theoretic relations from representations on the 64 states. Equal field degrees or recurring radicals do not by themselves define a geometric intertwiner.

## 1. Vesica–Eisenstein: exact identity

Take two circles of radius \(R\), with each centre on the other circle. Their centres and either intersection point form an equilateral triangle of side \(R\). The common chord is therefore
\[
|PQ|=2R\sin(60^\circ)=\sqrt3 R.
\]

For
\[
\omega=e^{2\pi i/3}=\frac{-1+i\sqrt3}{2},
\qquad \omega^2+\omega+1=0,
\]
we have
\[
1+2\omega=i\sqrt3,
\qquad N(1+2\omega)=|1+2\omega|^2=3.
\]

Thus, after scaling by \(R\), the Vesica chord is represented by the Eisenstein integer \(R(1+2\omega)\) in the complexified lattice. The equality is exact. It identifies a length and a norm; it does not yet identify the whole Vesica construction with an Eisenstein module or prove an integral embedding of the six-state operator.

**Status: PROVED (geometric identity and Eisenstein norm).**

## 2. Hexagon–octagon: the common cyclotomic field

Let \(\zeta_n=e^{2\pi i/n}\). Then
\[
\mathbb Q(\zeta_6)=\mathbb Q(\sqrt{-3}),\qquad
\mathbb Q(\zeta_8)=\mathbb Q(i,\sqrt2),
\]
and
\[
\mathbb Q(\zeta_6,\zeta_8)=\mathbb Q(\zeta_{24}).
\]
Since \(\varphi(24)=8\), this field has degree eight. Its maximal real subfield is
\[
\mathbb Q(\zeta_{24})^+=\mathbb Q(\sqrt2,\sqrt3),
\]
of degree four. One primitive real generator is
\[
2\cos(\pi/12)=\sqrt{2+\sqrt3},
\]
whose minimal polynomial is \(X^4-4X^2+1\).

This is a statement about composita of cyclotomic fields and exact rotation angles. It does **not** assert that a planar periodic lattice has 24-fold rotational symmetry. The crystallographic restriction remains in force.

**Status: PROVED (field compositum and maximal real subfield).**

## 3. The 64 states and two explicit symmetry lifts

Represent an hexagram as an ordered pair \((l,u)\) of lower and upper trigrams, so
\[
\mathcal H=\mathcal T\times\mathcal T,\qquad |\mathcal H|=8^2=64.
\]
This is equivalent as a set to \(\{0,1\}^6\), once a fixed line-bit convention is chosen.

Two actions must not be conflated:

1. \(\mathrm{ROT}\): cyclic shift of the six line positions. This has order six and \(\mathrm{ROT}^3=S\), where \(S(l,u)=(u,l)\).
2. \(C_8\): advance the lower trigram in the Mawangdui lower/row order
   \[
   (Qian,Kun,Gen,Dui,Kan,Li,Zhen,Xun)
   \]
   and the upper trigram in the Mawangdui upper/column order
   \[
   (Qian,Gen,Kan,Zhen,Kun,Dui,Li,Xun).
   \]
   This gives an order-eight permutation of the 64 ordered pairs.

For these explicit lifts, the commutator
\[
[\mathrm{ROT},C_8]
=\mathrm{ROT}\,C_8\,\mathrm{ROT}^{-1}\,C_8^{-1}
\]
moves all 64 states (has no fixed point). Hence these two particular permutations do not commute. They cannot be the images of the commuting cyclic generators in a representation of \(C_6\times C_8\), nor can they both be powers of one common \(C_{24}\) generator.

This is an **obstruction to the naive lift**, not a no-go theorem for every possible representation. Other actions, quotient representations, induced modules, or a higher-dimensional cut-and-project construction remain possible. The exact action convention is encoded in:

- audits/vesica_octagon_hexagram_gauss_unified_audit.py

The permutation calculation was directly evaluated during this work; the complete new audit script has been committed but its full end-to-end run and CI have not been verified in this session.

**Status: PROVED for the stated pair of permutation lifts; general hexagram–cyclotomic representation OPEN.**

## 4. The phase fields: exact comparison, not identification

### 4.1 Modulus five

For the primitive odd quartic character modulo five with \(\chi(2)=i\), using
\[
\tau(\chi)=\sum_{a\bmod5}\chi(a)e^{2\pi ia/5},
\qquad W_5=\frac{\tau(\chi)}{i\sqrt5},
\]
the exact Gauss sum is
\[
\tau(\chi)=
-\frac{\sqrt{10-2\sqrt5}}2
+i\frac{\sqrt{10+2\sqrt5}}2.
\]
The Cayley coordinate
\[
\kappa_5=\frac{\Im W_5}{1+\Re W_5}
=\frac{\sqrt{10-2\sqrt5}-2}{\sqrt5-1}
\]
is the positive Davenport–Heilbronn parameter. Its minimal polynomial is
\[
p_5(X)=X^4+2X^3-6X^2-2X+1.
\]
The polynomial discriminant is \(32000\), whereas the number-field discriminant is \(2000\). The Galois group is cyclic of order four; its unique quadratic subfield is \(\mathbb Q(\sqrt5)\).

The exact Gauss-sum and Cayley calculation is recorded separately in audits/gauss_root_number_cayley_q5.py and PR #661.

### 4.2 Modulus seven

Put
\[
t=2\cos(2\pi/7),\qquad t^3+t^2-2t-1=0,
\]
and \(s=\sqrt3\). The degree-six field
\[
K_7=\mathbb Q(t,s)
=\mathbb Q(\kappa_7)
\]
is cyclic of degree six. With the established normalization,
\[
\kappa_7=s(1+2t-2t^2),
\]
and its minimal polynomial is
\[
p_7(X)=X^6-249X^4+171X^2-27.
\]
Since \(\mathbb Q(t)\) has discriminant \(49\), and \(\mathbb Q(\sqrt3)\) has discriminant \(12\), the compositum discriminant is
\[
\operatorname{disc}(K_7)=49^2\,12^3=4,148,928.
\]
Its unique quadratic subfield is \(\mathbb Q(\sqrt3)\).

The exact multiplication/embedding operator and its six-state hexagram transport are documented in PR #660 and the existing audit audits/vesica_eisenstein_c6_kappa7_bridge.py.

## 5. The decisive field comparison

Let
\[
K_5=\mathbb Q(\kappa_5),\quad
K_7=\mathbb Q(\kappa_7),\quad
F_{24}=\mathbb Q(\zeta_{24}).
\]

The degrees and unique quadratic subfields give exact intersections:

- \([K_5:\mathbb Q]=4\), with unique quadratic subfield \(\mathbb Q(\sqrt5)\).
- \([K_7:\mathbb Q]=6\), with unique quadratic subfield \(\mathbb Q(\sqrt3)\).
- \([F_{24}:\mathbb Q]=8\), and \(F_{24}\) contains \(\mathbb Q(\sqrt2,\sqrt3)\), but not \(\mathbb Q(\sqrt5)\).

Consequently,
\[
K_5\cap K_7=\mathbb Q,
\qquad [K_5K_7:\mathbb Q]=24,
\]
\[
K_5\cap F_{24}=\mathbb Q,
\qquad K_7\cap F_{24}=\mathbb Q(\sqrt3).
\]

The last equality follows because the intersection degree divides
\(\gcd(6,8)=2\), while \(\mathbb Q(\sqrt3)\) is already common.

A particularly important warning follows: although \(K_5K_7\) and a degree-24 cyclotomic object may have the same degree, they are **not** the same field. In fact
\[
\operatorname{Gal}(K_5K_7/\mathbb Q)\simeq C_4\times C_6
\]
has exponent 12, whereas
\[
\operatorname{Gal}(F_{24}/\mathbb Q)\simeq
(\mathbb Z/24\mathbb Z)^\times\simeq C_2^3
\]
has exponent 2. Thus the arithmetic phase compositum and the polygonal cyclotomic field are structurally different. Their relationship is through the precise intersections above, not field equality.

**Status: PROVED from the stated Galois degrees and quadratic subfields.**

## 6. What this establishes—and what it does not

The unified picture now has more information than a list of recurring radicals:

1. The Vesica chord is an Eisenstein norm-three element.
2. Hexagon and octagon rotation fields sit in \(\mathbb Q(\zeta_{24})\), with real field \(\mathbb Q(\sqrt2,\sqrt3)\).
3. The q=7 phase field shares exactly \(\mathbb Q(\sqrt3)\) with that geometric cyclotomic field.
4. The q=5 Davenport–Heilbronn phase field is disjoint from \(\mathbb Q(\zeta_{24})\).
5. The natural Mawangdui C8 trigram-cycle lift and six-line ROT do not commute, so the naive direct-product/cyclic-24 action fails.

What remains open:

- construct a different explicit representation of the polygonal/cyclotomic symmetry data on the 64 states, or prove a broader obstruction;
- connect the integral Eisenstein lattice to the six-state embedding intertwiner (not just to the scalar chord);
- determine whether a compatible all-64-state Hodge/incidence operator exists;
- establish any general classification of \(\kappa(q,\chi)\) fields beyond the certified q=5 and q=7 cases.

No general “Vesica law” for all Gauss phases is claimed. The next theorem must be a compatibility theorem for explicitly defined maps, with integral and representation-theoretic hypotheses stated in advance.
