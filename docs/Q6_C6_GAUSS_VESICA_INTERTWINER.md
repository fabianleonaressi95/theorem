# C6 Gauss phases, heptagon chords, vesica factor, and Q6

## Scope

This audit records a precise but deliberately limited bridge between:

- the order-six Dirichlet character modulo 7;
- the heptagon chord expression for its normalized Gauss phase;
- the factor \(\sqrt3\), equal to the full height of the unit-radius vesica
  piscis with unit centre separation;
- the cyclic permutation of the six coordinate-direction classes of \(Q_6\).

It does **not** claim that the vesica or the hypercube is derived from the
Davenport--Heilbronn function.

## 1. Direct chord formula

Take the primitive root \(g=3\pmod 7\) and the character
\[
\chi(3)=e^{i\pi/3},\qquad \chi(-1)=-1.
\]
With
\[
W_7=\frac{2}{\sqrt7}\sum_{a=1}^{3}
\chi(a)\sin\frac{2\pi a}{7},
\qquad
\kappa_7=\frac{\Im W_7}{1+\Re W_7},
\]
define the unit-circumradius heptagon side and diagonals
\[
s_1=2\sin\frac{\pi}{7},\quad
d_2=2\sin\frac{2\pi}{7},\quad
d_3=2\sin\frac{3\pi}{7}.
\]
Using \(\sin(4\pi/7)=\sin(3\pi/7)\) and
\(\sin(6\pi/7)=\sin(\pi/7)\), the real and imaginary parts become
\[
\Re W_7=\frac{d_2-d_3/2+s_1/2}{\sqrt7},\qquad
\Im W_7=\frac{\sqrt3(d_3+s_1)}{2\sqrt7}.
\]
Therefore, after eliminating \(W_7\),
\[
\boxed{\displaystyle
\kappa_7=
\frac{\sqrt3(d_3+s_1)}
{2\sqrt7+2d_2-d_3+s_1}.}
\]
At 100 decimal digits the independent Gauss-sum and chord evaluations agree.
The audit also checks \(|W_7|=1\) and the residual of the previously
reported degree-six polynomial
\[
x^6-249x^4+171x^2-27.
\]
The residual check is not, on its own, a proof that this polynomial is
irreducible or minimal; those are separate algebraic claims.


## 1a. Chord-only derivation (no complex phase variable)

Set
\\[
A=d_2-\\frac{d_3}{2}+\\frac{s_1}{2},\\qquad
B=\\frac{\\sqrt3}{2}(d_3+s_1).
\\]
The real/imaginary Gauss-sum components are proportional to (A) and (B)
with common factor (1/\\sqrt7). Substituting directly into the
positive-convention ratio gives
\\[
\\boxed{\\displaystyle
\\kappa_7=\\frac{B}{\\sqrt7+A}
=\\frac{\\sqrt3(d_3+s_1)}
{2\\sqrt7+2d_2-d_3+s_1}.}
\\]
No complex number (W_7) is needed in this last algebraic step. The
additional chord identity
\\[
d_3+s_1=2d_2\\cos\\frac{\\pi}{7}
\\]
is checked independently in the audit. The factor (\\sqrt3) is the
full intersection-point separation of two unit circles whose centres
are one unit apart, i.e. the unit-vesica height. It is also the
imaginary coefficient supplied by the order-six character. The identity
makes the shared factor explicit without claiming that the arithmetic
construction generates the geometric figure.

## 2. Field of definition: ambient field versus generated field

The character values lie in \\(\\mathbb Q(\\zeta_6)\\), the heptagon
sines lie in \\(\\mathbb Q(\\zeta_7)\\), and the normalization
\\(\\sqrt7\\) is contained in \\(\\mathbb Q(\\zeta_{28})\\):
the quadratic field \\(\\mathbb Q(\\sqrt7)\\) has conductor 28.
Because 6, 7, and 28 all divide 84, all these quantities lie in the
common cyclotomic field \\(\\mathbb Q(\\zeta_{84})\\). Since
\\(\\kappa_7\\) is real, it belongs to its maximal real subfield:
\\[
\\boxed{\\mathbb Q(\\kappa_7)\\subseteq
\\mathbb Q(\\zeta_{84})^+.}
\\]


## 3. Vesica factor

For two unit circles whose centres are one unit apart, the intersection points
are \((1/2,\pm\sqrt3/2)\). Their vertical separation is
\[
h_{\rm vesica}=\sqrt3.
\]
Thus the numerator in the chord formula is exactly
\[
h_{\rm vesica}(d_3+s_1).
\]
This is an exact geometric factorization. It does not mean the Gauss sum
constructs the vesica: the same \(\sqrt3\) enters arithmetically through
the imaginary part of the order-six character.

## 4. The C6 action and the six Q6 directions

Let \(C_6=\langle r\rangle\) act on the six phase labels by
\[
r:j\longmapsto j+1\pmod 6,
\]
equivalently by multiplication of the phase \(\zeta_6^j\) by
\(\zeta_6\). The six coordinate-direction classes of the hypercube
\(Q_6=\{0,1\}^6\) are also cyclically permuted by
\[
(x_0,x_1,\ldots,x_5)\longmapsto
(x_5,x_0,\ldots,x_4).
\]
On the six-dimensional direction-label spaces both actions are represented
by the same regular permutation matrix \(P\), with
\[
P^6=I,\qquad \operatorname{tr}(P^k)=
\begin{cases}6,&k=0\pmod6,\\0,&\text{otherwise.}\end{cases}
\]
Consequently the basis identification \(U=I\), after matching phase label
\(j\) with coordinate direction \(j\), satisfies
\[
UP_{\rm phase}=P_{Q_6,\rm directions}U.
\]
This is a genuine intertwining of the two six-dimensional permutation
representations. The cyclic coordinate permutation is also an automorphism
of the full cube: it permutes its 64 vertices and preserves all 192 edges;
each of the six direction classes contains 32 edges.

## 5. What is and is not established

**Established by the audit**

- the direct chord formula for \(\kappa_7\), independently evaluated from
  the Gauss sum;
- the exact appearance of the vesica height \(\sqrt3\) in its numerator;
- an explicit \(C_6\)-equivariant identification between the phase-label
  regular representation and the six Q6 coordinate-direction labels;
- preservation of the Q6 vertex set and edge adjacency under the cyclic
  coordinate permutation;
- the ambient-field inclusion in \(\mathbb Q(\zeta_{84})^+\).

**Not established**

- a canonical map from the arithmetic character data to the six Q6 axes;
- an intertwiner that also preserves the numerical Gauss-sum weights as
  geometric data, rather than merely the underlying C6 action;
- that \(\mathbb Q(\kappa_7)=\mathbb Q(\zeta_{84})^+\);
- a derivation of the vesica from Q6 or of Q6 from the Gauss sum;
- a physical or dynamical mechanism selecting \(\kappa_7\).

The next nontrivial test is therefore not to rediscover the regular
representation equivalence, but to ask whether the *weighted* Gauss-sum
functional is compatible with additional Q6 data (incidence, orientation,
metric, or a specified six-direction coframe) under a predeclared,
non-fitted identification.
