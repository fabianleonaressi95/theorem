# T232 — Divisibility of the Q6 orientation-cover class

**Status:** EXACT CERTIFICATE — complete integral homology/cohomology divisibility calculation.  
**Depends on:** T224, T225, T230, T231.  
**Audit:** \`audits/q6_t232_orientation_class_divisibility.py\`.  
**Tests:** \`tests/test_q6_t232_orientation_class_divisibility.py\`.

## Theorem A — Homology class has divisibility exactly two

Let \(x\in H_2(K,A;\mathbb Z)\) be the T230 orientation-cover class, expressed in the T225 pivot-normalized integral basis by T231. Then
\[
H_2(K,A;\mathbb Z)\cong\mathbb Z^{91},\qquad
\operatorname{div}(x)=2.
\]
There is a primitive integral class \(y=x/2\) and
\[
\boxed{x=2y,\qquad \operatorname{div}(y)=1.}
\]

**Proof.** T225's determinant-one pivot minor identifies the integral kernel with \(\mathbb Z^{91}\). T231 gives all 91 coordinates of \(x\). Each is even and at least one has absolute value two, so their gcd is exactly two. Dividing by two gives an integral vector with coordinate gcd one. This is primitivity in the free integral homology lattice. The audit imports the T231 chain construction and verifies the gcd using integer arithmetic.

## Theorem B — The T206-W cohomology class is primitive

Let \(\alpha_W\) be the relative 2-cochain equal to one on the 90 crossing squares and zero on the other relative squares. Since the relative carrier is two-dimensional, it is a cocycle. T225 proves \(H_1(K,A;\mathbb Z)=0\) and \(H_2(K,A;\mathbb Z)\cong\mathbb Z^{91}\). The universal coefficient theorem therefore gives
\[
H^2(K,A;\mathbb Z)\cong
\operatorname{Hom}(H_2(K,A;\mathbb Z),\mathbb Z).
\]
In the dual basis to the T225 pivot-normalized integral homology basis, the complete evaluation vector of \([\alpha_W]\) is
\[
\boxed{\begin{aligned}
&(1,1,-1,1,-1,-1,0,1,1,-1,1,-1,-1,0,1,1,-1,1,-1,-1,0,\\
&1,1,-1,1,-1,-1,0,1,1,-1,1,1,-1,1,0,0,-1,1,1,-1,1,\\
&1,-1,1,0,0,-1,1,1,-1,1,1,-1,1,0,0,-1,1,1,1,0,1,\\
&1,0,1,0,0,0,1,1,1,0,1,1,0,1,0,0,0,1,1,1,0,1,\\
&1,0,1,0,0,0).
\end{aligned}}
\]
The gcd of these 91 evaluations is exactly one. Thus
\[
\boxed{\operatorname{div}([\alpha_W])=1,}
\]
so the T206-W cohomology class is primitive. In particular, the audit exhibits a primitive homology basis vector (the first free-coordinate basis vector, free column 59) on which \(\alpha_W\) evaluates to \(+1\). This is a full-lattice certificate, not an inference from the single T231 period.

## Pairing and the saturated orthogonal lattice

T231 gives \(\langle[\alpha_W],x\rangle=-60\). Since \(x=2y\),
\[
\boxed{\langle[\alpha_W],y\rangle=-30.}
\]

Let \(b_0\) be the first T225 pivot-normalized kernel-basis cycle (its free column is 59). The full evaluation vector gives \(\langle[\alpha_W],b_0\rangle=1\). Therefore the primitive functional splits the integral lattice:
\[
H_2(K,A;\mathbb Z)=\mathbb Z b_0\oplus
\ker([\alpha_W]),
\qquad \operatorname{rank}\ker([\alpha_W])=90.
\]
The orthogonal kernel is saturated (primitive) because it is the kernel of a surjective homomorphism to \(\mathbb Z\). Moreover, the projection of \(y\) to the quotient \(H_2/\ker([\alpha_W])\cong\mathbb Z\) is \(-30\). Thus
\[
\boxed{[H_2:\mathbb Z y+\ker([\alpha_W])]=30.}
\]
Both \(y\) and \([\alpha_W]\) are primitive, but they are not a unimodular dual pair: their mutual pairing is \(-30\), not \(\pm1\). The index-30 statement is an exact integral obstruction to treating this particular orientation class as a generator dual to the wall class.

## Exact scope and open question

- **PROVED:** \(\operatorname{div}(x)=2\) and \(y=x/2\) is primitive.
- **PROVED:** \([\alpha_W]\) is primitive in \(H^2(K,A;\mathbb Z)\), by its full 91-coordinate dual evaluation vector.
- **PROVED:** the distinguished pairing is \(\langle[\alpha_W],y\rangle=-30\).
- **PROVED:** \(\ker([\alpha_W])\) is a saturated rank-90 sublattice, and adjoining \(y\) to it has index 30 in \(H_2(K,A;\mathbb Z)\).
- **OPEN:** identification of \(y\), \([\alpha_W]\), or the rank-90 orthogonal kernel with a separately defined continuum PSU throat generator / PSU–Anti-Twin lattice. That requires an explicit comparison map and the complete integral pairing on the named PSU lattice.

The factor two is an exact property of the finite Q6 relative homology class. It is not, by itself, a proof of a physical double-cover multiplicity or a continuum throat identification.
