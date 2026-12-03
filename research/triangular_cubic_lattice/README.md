# Triangular–cubic lattice construction

**Workstream:** discrete arithmetic / quadratic forms / finite differences  
**Repository status:** research note with exact algebraic identities and a reproducible audit. This is not yet a numbered theorem card in the master register.  
**Epistemic boundary:** the algebra below is proved directly; Collatz, calendar, biblical-encoding, physical, and Q6/PRISM interpretations are not established by these identities.

## 1. Starting polynomial and its continuous derivative

The motivating polynomial is

\[
V_1(n)=\frac83n^3+3n^2+n.
\]

Its ordinary derivative is

\[
V_1'(n)=8n^2+6n+1=(2n+1)(4n+1)=T_{4n+1},
\]

where \(T_m=m(m+1)/2\) is the \(m\)-th triangular number. Thus the quadratic factorization is exact.

The continuous antiderivative and the discrete cumulative sum are different constructions. Define

\[
W(n)=\sum_{k=0}^{n-1}T_{4k+1}.
\]

Then

\[
W(n)=\frac83n^3-n^2-\frac23n,
\qquad
W(n+1)-W(n)=T_{4n+1}.
\]

In particular,

\[
V_1(n)-W(n)=4n^2+\frac53n.
\]

Both cubics have leading coefficient \(8/3\), hence both have third forward difference \(16\), but only \(W\) is the discrete accumulation of the triangular increments.

## 2. Affine triangular family

For integers \(a\geq1\), \(b\geq0\), define

\[
q_{a,b}(n)=T_{an+b},
\qquad
W_{a,b}(n)=\sum_{k=0}^{n-1}T_{ak+b},
\qquad n\in\mathbb N_0.
\]

Expanding the summand gives

\[
T_{ak+b}
=\frac{a^2k^2+a(2b+1)k+b(b+1)}2.
\]

Using the finite-sum identities for \(k\) and \(k^2\),

\[
\boxed{
W_{a,b}(n)=
\frac{a^2n(n-1)(2n-1)}{12}
+\frac{a(2b+1)n(n-1)}4
+\frac{b(b+1)n}{2}
}.
\]

Consequently,

\[
\Delta W_{a,b}(n)=T_{an+b},
\quad
\Delta^2 W_{a,b}(n)=a^2n+\frac{a(2b+1)}2,
\quad
\boxed{\Delta^3 W_{a,b}(n)=a^2}.
\]

Here \(\Delta f(n)=f(n+1)-f(n)\). The third-difference invariant is exact.

### Cubic characterization

Let \(P(n)=An^3+Bn^2+Cn+D\). Then

\[
\Delta P(n)=T_{an+b}
\]

if and only if

\[
3A=\frac{a^2}{2},\qquad
3A+2B=\frac{a(2b+1)}2,\qquad
A+B+C=\frac{b(b+1)}2.
\]

The constant \(D\) is arbitrary. This follows by expanding \(\Delta P\) and matching coefficients. It characterizes cubics whose first difference is the specified affine-index triangular sequence.

## 3. The \(a=4,b=1\) case and the number 153

For \(a=4,b=1\),

\[
q(n)=T_{4n+1}
=\frac{(4n+1)(4n+2)}2
=(2n+1)(4n+1)
=8n^2+6n+1.
\]

The first values are

\[
1,\ 15,\ 45,\ 91,\ 153,\ 231,\ldots
\]

and \(q(4)=T_{17}=153\). Thus 153 occurs as the fifth term when indexing begins at \(n=0\). It is also the seventeenth triangular number. This is an exact arithmetic observation; it does not establish an intended encoding in John 21:11.

For this special case,

\[
W_{4,1}(n)=\frac83n^3-n^2-\frac23n,
\qquad \Delta^3W_{4,1}=16.
\]

Since both factors \(2n+1\) and \(4n+1\) are odd, \(q(n)\) is odd for every integer \(n\). This parity fact alone gives no Collatz orbit or dynamical conjugacy.

## 4. Quadratic-lattice formulation

Let

\[
Q(x,y)=\frac{xy}{2}
=\frac12 z^\top H z,
\quad
z=(x,y)^\top,
\quad
H=\begin{pmatrix}0&1/2\\1/2&0\end{pmatrix}.
\]

Take the affine lattice trajectory

\[
z_n=z_0+nd,
\qquad
z_0=(b,b+1)^\top,
\qquad
d=(a,a)^\top.
\]

Then

\[
Q(z_n)=\frac{(an+b)(an+b+1)}2=T_{an+b}.
\]

The values are integers because the two factors are consecutive integers.

More generally, for a symmetric rational matrix \(H\), define \(Q(z)=\tfrac12z^\top Hz\), let \(z_n=z_0+nd\), and assume \(Q(z_n)\in\mathbb Z\) for all \(n\geq0\). Set

\[
q(n)=Q(z_n),\qquad W(n)=\sum_{k=0}^{n-1}q(k).
\]

Expanding the quadratic form,

\[
Q(z_n)=\frac12z_0^\top Hz_0+nz_0^\top Hd
+\frac{n^2}{2}d^\top Hd.
\]

Therefore

\[
\Delta^2q(n)=d^\top Hd,
\qquad
\boxed{\Delta^3W(n)=d^\top Hd}.
\]

For the triangular lattice above, \(d^\top Hd=a^2\), recovering the affine triangular theorem.

### Indefinite-coordinate form

With \(u=x+y\) and \(v=y-x\),

\[
Q(x,y)=\frac{u^2-v^2}{8}.
\]

On the triangular trajectory \(y=x+1\), \(v=1\) and \(u=2(an+b)+1\). Hence

\[
T_{an+b}=\frac{[2(an+b)+1]^2-1}{8}.
\]

This is an algebraic representation by an indefinite quadratic form (signature \((1,1)\)); it is not, by itself, a physical spacetime model.

## 5. Relation to the original three-layer expression

The proposed decomposition

\[
V_1(n)=\underbrace{\frac83n^3}_{\text{cubic layer}}
+\underbrace{3n^2}_{\text{quadratic layer}}
+\underbrace{n}_{\text{linear index}}
\]

is an exact additive decomposition. It is not intrinsically a vector until a vector space and component interpretation are specified. One may package it as
\(\mathbf L(n)=(8n^3/3,3n^2,n)^\top\), with \(V_1=(1,1,1)\mathbf L\), as bookkeeping.

The quadratic term is not a Collatz operator. Collatz uses the piecewise map \(m\mapsto m/2\) for even \(m\) and \(m\mapsto3m+1\) for odd \(m\). A connection would require an explicitly defined map and a proved intertwining or orbit property; none is supplied here.

## 6. Cultural and calendar observations: kept separate

The following are correct arithmetic identities, but are not evidence of a common historical code without an independently specified selection rule:

- \(70\cdot7=490\).
- \(153=T_{17}\).
- \(541-100=441=21^2\).
- \(1301-212=1089=33^2\).
- \(66/21=22/7\).
- \(4\cdot365.25=1461\) days, the length of four mean Julian years.

The last quantity is in days, not seconds. The mean Gregorian year is not exactly 365.25 days. No mathematical relation between these numerical observations and the cubic-lattice invariant has been proved.

The proposed “triangle/root feeding a missing square” image is retained as a visual research prompt only. A formal geometric claim would require coordinates, incidence data, and a specified map.

## 7. Research status and open problems

### Exact results in this note

1. \(V_1'(n)=T_{4n+1}=(2n+1)(4n+1)\).
2. The closed form for \(W_{a,b}\).
3. \(\Delta^3W_{a,b}=a^2\).
4. The coefficient characterization of cubics with \(\Delta P=T_{an+b}\).
5. The quadratic-lattice identity \(\Delta^3W=d^\top Hd\), under the stated integrality assumption.
6. The indefinite-coordinate representation of triangular numbers.

### Open / not claimed

- A dynamical relation with Collatz.
- An intentional numerical encoding in biblical or literary texts.
- A relation to the 365-day calendar cycle beyond the independent arithmetic identity.
- A canonical embedding of this two-dimensional lattice construction into Q6 or the PRISM construction.
- A physical interpretation of the indefinite quadratic form.
- A geometric realization of the three bookkeeping layers as nested onion shells.

### Proposed next steps

1. Classify integral or rational quadratic forms and affine directions under specified lattice symmetries.
2. Test whether any such form is invariant or equivariant under a concrete subgroup acting on Q6.
3. Define an explicit map before claiming a Q6/PRISM lift.
4. If a geometric onion decomposition is proposed, specify cells, incidence maps, and a chain-level invariant.
5. Promote this note to a numbered theorem card only after the author reviews the statement and the generated theorem register is rebuilt with the repository's theorem-register builder.

## 8. Reproducibility

- Audit: audits/triangular_cubic_lattice_audit.py
- Tests: tests/test_triangular_cubic_lattice.py
- Run: python3 audits/triangular_cubic_lattice_audit.py
- Test: python3 -m pytest tests/test_triangular_cubic_lattice.py

The audit uses exact integer arithmetic only; no floating-point tolerance is needed.
