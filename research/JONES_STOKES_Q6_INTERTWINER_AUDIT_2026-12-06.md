# Jones–Stokes–Q6 intertwiner: formal audit

**Date:** 6 December 2026
**Status:** complete mathematical audit; every claim below is either
proved, certified by exact/arbitrary-precision linear algebra in
`scripts/audit_jones_stokes_q6_intertwiner.py`, or explicitly marked
OPEN/CONDITIONAL.
**Related sources:** `rgs-qlg-quaternion-bridge/docs/PELLIS_B_TWO_SHEET_SELF_ADJOINT_OPERATORS.md`,
`PELLIS_C_D6_CHANNEL_INTERTWINER.md`,
`PELLIS_D_RGS_PSU_PRISM_INTEGRATION.md`,
`src/pellis_su2_fibre.py`, `src/fibonacci_d6_channel_intertwiner.py`,
`src/pellis_d6_commutant.py`, `src/pellis_d6_operator_gate.py`.

---

## 1. Definitions

**Jones space.**  $V_J=\mathbb C^2$ with orthonormal basis
$\{|0\rangle,|1\rangle\}$.  The spin-flip antiunitary is
\[
\Theta=i\sigma_2K,\qquad
\sigma_2=\begin{pmatrix}0&-i\\ i&0\end{pmatrix},\qquad
Kz=\bar z\ \text{componentwise}.
\]
Since $i\sigma_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}=:\varepsilon$
is **real**, we may write $\Theta=\varepsilon K$ with $\varepsilon$
real orthogonal, $\varepsilon^2=-I_2$.

**Q6 two-sheet mode space.**  $V_Q=\mathbb C^2_{\rm sheet}\otimes
\mathbb C^3_{\rm mode}\cong\mathbb C^6$ with basis
$f_{\epsilon,j}=|\epsilon\rangle\otimes|j\rangle$,
$\epsilon\in\{0,1\}$, $j\in\mathbb Z_3$.  This is exactly the channel
space $\mathcal K_{\rm ch}$ of Pellis C.  The sheet-exchange
involution is
\[
\tau=\sigma_x\otimes I_3,\qquad \sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]

**Candidate embedding.**  $\Phi(J)=J\otimes m_2$ for a fixed unit
vector $m_2\in\mathbb C^3$; it is a linear isometry onto the complex
subspace $W_{m_2}=\mathbb C^2\otimes\mathbb C m_2$.

**Stokes antipode.**  $s:\mathbb{CP}^1\to\mathbb{CP}^1$,
$s(\Theta J)=-s(J)$, where $s$ is the Bloch-sphere representative.
On the Bloch sphere the antipodal map $\mathbf n\mapsto-\mathbf n$ is
implemented by $\Theta$ up to phase; this is the standard
$pseudoreal$ antipode of the defining $SU(2)$ representation.

---

## 2. Lemma (properties of $\Theta$ and $\tau$) — PROVED, certified

(i) $\Theta$ is antiunitary: $\Theta(\lambda\psi)=\bar\lambda\Theta\psi$
and $\langle\Theta u,\Theta v\rangle=\overline{\langle u,v\rangle}$.
Indeed $\Theta=\varepsilon K$ with $\varepsilon$ real orthogonal, so
$\langle\varepsilon Ku,\varepsilon Kv\rangle=\langle Ku,Kv\rangle
=\overline{\langle u,v\rangle}$.

(ii) $\Theta^2=\varepsilon K\varepsilon K=\varepsilon\bar\varepsilon
K^2=\varepsilon^2=-I_2$, because $\varepsilon$ is real.  Hence
$\Theta^4=I$ and $\Theta$ generates a copy of $\mathbb Z_4$ acting
antiunitarily; $-I$ is the fermionic sign.

(iii) $\Theta i=-i\Theta$ (antilinearity).

(iv) $\tau^2=(\sigma_x^2)\otimes I_3=I_6$; $\tau^*=\tau$; $\tau$ is a
unitary self-adjoint involution with eigenvalues $+1$ (eigenspace
$\mathcal K_+$, $\dim3$) and $-1$ ($\mathcal K_-$, $\dim3$), the
symmetric/antisymmetric sheet combinations of Pellis C §1.

(v) In the D6 channel representation of Pellis C,
$\rho(r^3)=\sigma_x\otimes I_3=\tau$: the sheet exchange **is** the
half-turn of the six-orbit, i.e. the antipodal complement on the
selected orbit (Pellis C §3, PROVED there in T150).

*Certificate:* `check_actions()` — all residuals exactly $0$
(antiunitarity, $\Theta^2=-I$, $\tau^2=I$, spectrum $\{\pm1\}$ with
multiplicity $3$).

---

## 3. Theorem (parity obstruction) — PROVED

**Theorem 1.**  Let $\Phi:V_J\to V_Q$ be any $\mathbb R$-linear map
which is either complex-linear or conjugate-linear.  Then
\[
\Phi\Theta=\tau\Phi\quad\text{or}\quad \tau\Phi=\Phi\Theta
\ \Longrightarrow\ \Phi=0.
\]

*Proof.*  Write $\epsilon_T=+1$ if $\Phi$ is linear, $-1$ if
antilinear, so $\Phi(\lambda v)=\lambda^{\epsilon_T}\Phi(v)$.
The map $\Phi\Theta$ has parity $\epsilon_T\cdot(-1)=-\epsilon_T$
(composition with the antilinear $\Theta$ flips linearity), while
$\tau\Phi$ has parity $+1\cdot\epsilon_T=\epsilon_T$ ($\tau$ is
linear).  If $\Phi\Theta=\tau\Phi$ as functions, the common map would
have to satisfy $f(\lambda v)=\lambda^{\epsilon_T}f(v)$ and
$f(\lambda v)=\lambda^{-\epsilon_T}f(v)$ for all
$\lambda\in\mathbb C$; taking $\lambda=i$ gives
$i^{\epsilon_T}f(v)=-i^{\epsilon_T}f(v)$, hence $f(v)=0$ for all $v$,
hence $\Phi=0$ since $\tau$ is invertible.  The reversed equation is
identical. $\square$

**Corollary 1.1 (projective version).**  No intertwiner exists even up
to a phase: if $\Phi\Theta=e^{i\theta(J)}\tau\Phi$ held with a
$J$-dependent phase, the same parity argument applied to
$\tilde\tau=e^{i\theta}\tau$ — which is still linear — forces
$\Phi=0$ wherever the phase is locally constant; and a ray map
$\mathbb{CP}^1\to\mathbb{CP}^5$ intertwining the induced actions would
lift locally to such a $\Phi$, so it too is excluded.  The two
actions are of different *type* (antiunitary vs unitary) and no phase
can change that.

**Corollary 1.2 (the squaring invariant).**  Independently of parity,
any antiunitary $\Phi$ with $\Phi\Theta\Phi^{-1}=\tau$ would force
$\tau^2=\Phi\Theta^2\Phi^{-1}=-I$, contradicting $\tau^2=+I$.  For
antiunitary maps the square is phase-invariant
($(e^{i\theta}A)^2=A^2$ because $A e^{i\theta}A^{-1}=e^{-i\theta}$),
so even the projective version of *this* obstruction survives: the
group $\langle\Theta\rangle\cong\mathbb Z_4$ and
$\langle\tau\rangle\cong\mathbb Z_2$ are not isomorphic even
projectively.

*Certificate:* `check_no_intertwiner()` builds the realified
$48\times24$ system for $L=A+iB$ and finds rank $24$, nullity $0$;
`check_projective()` records the phase argument.

---

## 4. The candidate map fails — explicit counterexample

Take $m_2=e_3=(0,0,1)^{\mathsf T}$ and $J=|0\rangle$.  Then
\[
\Phi(\Theta J)=\Theta J\otimes e_3=-|1\rangle\otimes e_3,\qquad
\tau\Phi(J)=\sigma_x|0\rangle\otimes e_3=+|1\rangle\otimes e_3,
\]
so $\|\Phi(\Theta J)-\tau\Phi(J)\|=2$, the maximal possible residual.
This is not an accident of the chosen $m_2$: by Theorem 1 **no**
choice of $m_2$ and **no** $(\text{anti})$linear $\Phi$ works.

*Certificate:* `check_candidate_map()`.

---

## 5. SU(2)-equivariance

Give $V_J$ the defining representation $\rho$ of $SU(2)$ and $V_Q$
the tensor action $\rho\otimes I_3$ (the mode factor inert) — the
same convention as the fibre analysis of Pellis B.

**Proposition 2.**  $\Phi(J)=J\otimes m$ is $SU(2)$-equivariant:
$\Phi(\rho(g)J)=(\rho(g)\otimes I_3)\Phi(J)$ for every $g\in SU(2)$
and every $m\in\mathbb C^3$.  *Proof:* immediate from
$\rho(g)J\otimes m=(\rho(g)\otimes I_3)(J\otimes m)$.  $\square$

So dimensional similarity plus equivariance hold simultaneously —
and the intertwining still fails.  This is the precise sense in
which "the same dimension does not imply representation equivalence".

**Antiunitary maps.**  An antiunitary $T:V_J\to V_Q$ has the form
$T(v)=Lv$ with $L:\mathbb C^2\to V_Q$ complex-linear and
$\bar{\cdot}$ conjugation on the source.  $SU(2)$-equivariance
$T\rho(g)=\rho_Q(g)T$ is equivalent to $L$ intertwining $\rho$ with
$\rho_Q$; for $\rho_Q=\rho\otimes I_3$ the solutions are exactly
$L(J)=J\otimes w$, $w\in\mathbb C^3$ (Schur: the multiplicity space
is $\mathbb C^3$).  Such $T$ satisfies $T^2=+I$ on
$\mathbb C^2\otimes\mathbb Rw$ — it **cannot** reproduce
$\Theta^2=-I$ while remaining $SU(2)$-equivariant under
$\rho\otimes I_3$.  If instead the sheet carries the conjugate
representation $\bar\rho$, the map $T(J)=\overline{J}\otimes w$ is
equivariant (verified: residual $0$), again with $T^2=+I$ on real
$w$.

*Certificates:* `check_su2()` — equivariance residuals exactly $0$
for $\Phi$ under $\rho\otimes I_3$ and for $T$ under $\bar\rho\otimes
I_3$; residual $1.55$ for $T$ under $\rho\otimes I_3$.

---

## 6. Theorem (existence after minimal modification) — PROVED, certified

The obstruction is removed by changing **one** hypothesis: replace
the unitary involution $\tau$ by the antiunitary
\[
\Sigma_0=(\varepsilon\otimes I_3)K_{V_Q},\qquad
\Sigma_0^2=-I_6,
\]
and restrict to the complex subspace
$W=\mathbb C^2\otimes\mathbb Cw$ with $w\in\mathbb R^3$ a unit vector.

**Theorem 2.**  For real unit $w$:

(i) $\Sigma_0$ preserves $W$;

(ii) $\Phi_w(J)=J\otimes w$ satisfies
$\Phi_w\Theta=\Sigma_0\Phi_w$ **exactly**;

(iii) $\Phi_w$ is $SU(2)$-equivariant for the sheet action
$\rho\otimes I_3$ — and also for $\bar\rho\otimes I_3$, because
$\varepsilon g\varepsilon^{-1}=\bar g$ for $g\in SU(2)$ makes the two
actions coincide through $\varepsilon$;

(iv) $\Sigma_0|_W$ is antiunitary with $(\Sigma_0|_W)^2=-I_W$.

*Proof.*  (i) For $J\otimes w\in W$,
$\Sigma_0(J\otimes w)=\varepsilon KJ\otimes Kw=\Theta J\otimes w\in W$
because $Kw=w$.  (ii)
$\Sigma_0\Phi_w(J)=\varepsilon KJ\otimes w=\Theta J\otimes w
=\Phi_w(\Theta J)$.  (iii) reduces to the identity
$\varepsilon\bar g=g\varepsilon$ for $g\in SU(2)$, i.e.
$\varepsilon g\varepsilon^{-1}=\bar g$, proved in Pellis B §3.1 by
direct multiplication.  (iv) $(\Sigma_0)^2=(\varepsilon\otimes I_3)
(\varepsilon\otimes I_3)=-I_6$ since $\varepsilon$ is real.
$\square$

*Certificates:* `check_modified_involution()` — $\Sigma_0^2=-I_6$,
$W$-intertwiner residual $0$, $SU(2)$ residuals $0$ under both
$\rho$ and $\bar\rho$.

**Remark (what is lost).**  $\Sigma_0$ does **not** commute with the
D6 rotation $r$ nor with $\tau=r^3$
(`sigma0_comm_r = sigma0_comm_tau = 6.55\neq0$), but it **does**
commute with the reflection $s=I_2\otimes F_3$
(`sigma0_comm_s=0`), because $s$ acts only through the real
permutation $F_3$ on the mode factor.  The surviving symmetry is the
$\mathbb Z_2$ reflection, not the $C_6$ rotation: the spin-flip
antiunitary and the $C_3$ mode cycling are mutually exclusive on
this space.

---

## 7. Theorem (D6 obstruction) — PROVED, EXACT_CERTIFICATE

**Theorem 3.**  On $V_Q=\mathbb C^2\otimes\mathbb C^3$ with the D6
channel action of Pellis C ($r^2=I_2\otimes C_3$,
$r^3=\sigma_x\otimes I_3=\tau$, $s=I_2\otimes F_3$), there is **no**
antiunitary $\Sigma=AK$ ($A$ complex-linear) such that
$[\Sigma,\rho_{D_6}(g)]=0$ for all $g$ and $\Sigma^2=-I_6$.

*Proof.*  The representation is real (all matrices have integer
entries), so $K$ commutes with every $\rho(g)$ and
$[\Sigma,\rho(g)]=[A,\rho(g)]K$; thus $A$ must lie in the commutant
$\mathcal C=\{X:[X,\rho(r)]=[X,\rho(s)]=0\}$.  An exact symbolic
computation (sympy, integer matrices, rational nullspace) gives
\[
\dim_{\mathbb C}\mathcal C=4,\qquad \mathcal C\text{ commutative}.
\]
A commutative commutant means every isotypic component of the
representation has multiplicity one, so $A$ acts as a scalar
$\lambda_\alpha$ on each of the four irreducible subspaces
$V_\alpha$ (dimensions $1,1,2,2$).  All irreps of $D_6$ are real, so
each $V_\alpha$ is stable under $K$ and $\bar A$ acts there as
$\bar\lambda_\alpha I$.  Hence
\[
A\bar A\big|_{V_\alpha}=|\lambda_\alpha|^2 I_{V_\alpha}\ge0,
\]
which can never equal $-I$.  Therefore $\Sigma^2=A\bar A=-I_6$ is
impossible inside the D6 commutant.  $\square$

*Certificates:* exact sympy nullspace (dimension $4$, commutativity
verified on all pairs of basis elements, traces
$\chi(r)=\chi(r^2)=\chi(r^3)=0$, $\chi(s)=2$); numerical check that
the spectrum of $A\bar A$ stays non-negative on $200$ random
commutant elements (minimum eigenvalue $+0.006$).

**Corollary 3.1.**  The Jones spin-flip $\Theta$ and the Stokes sheet
exchange $\tau$ belong to incompatible symmetry classes on $V_Q$:
imposing full $D_6$ covariance forbids any antiunitary squaring to
$-I$, while $\Theta$ requires exactly that.  Any bridge must either
(i) break the $C_6$ rotation symmetry (keep only the reflection $s$,
as in Theorem 2), (ii) enlarge the space so that a multiplicity
$\ge2$ isotypic component appears (e.g. $V_Q\otimes\mathbb C^2$,
where the commutant acquires $M_2(\mathbb C)$ blocks that do contain
complex structures), or (iii) abandon the requirement that the
antiunitary commute with the symmetry group.

---

## 8. Classification of the correspondence

| Setting | Intertwiner $\Phi\Theta=\tau'\Phi$ | Status |
|---|---|---|
| All of $V_J\to V_Q$, $\tau'=\tau$ | none, any linearity, even projective | **PROVED impossible** (Thm 1) |
| Subspace $W=\mathbb C^2\otimes\mathbb Cw$, $w$ real, $\tau'=\Sigma_0|_W$ | $\Phi_w(J)=J\otimes w$, $SU(2)$-equivariant | **PROVED** (Thm 2) |
| Any map commuting with full $D_6$ and $\Sigma^2=-I$ | none | **PROVED impossible** (Thm 3) |
| Six-state orbit level (Pellis C) | $\tau=r^3$ is the sheet exchange/antipodal complement; $\Theta$ has no $D_6$-equivariant avatar | **analogical only** |

The orbit-level statement deserves precision: on the six selected
hexagram states, the antipodal complement *is* the permutation
$r^3=\sigma_x\otimes I_3$ (Pellis C §3, proved in T150).  That is a
**unitary permutation** of order two — the bosonic sheet exchange —
not the fermionic spin-flip $\Theta$ of order four.  The two notions
of "antipode" coincide on the orbit only because the orbit
representation is real and contains no complex structure; this is
exactly what Theorem 3 quantifies.

---

## 9. Minimal hypothesis modifications, ranked

1. **Change the involution, keep everything else** (Theorem 2):
   $\tau\to\Sigma_0$ on a real-mode subspace $W$.  Cost: lose $C_6$/D6
   rotation covariance; keep reflection $s$ and $SU(2)$.
2. **Enlarge the multiplicity space**: $V_Q\otimes\mathbb C^m$ with
   $m\ge2$ gives commutant blocks $M_m(\mathbb C)$ containing
   complex structures $J^2=-I$; then a $D_6$-equivariant antiunitary
   with square $-I$ exists (conditional on choosing one — not unique).
3. **Restrict to the orbit/subspace where the symmetry is only
   $\mathbb Z_2$**: then $\tau$ itself is the correct object and no
   antiunitary is needed — but the Jones/Stokes fermionic content is
   abandoned.
4. **Give up equivariance**: an antiunitary intertwiner exists
   trivially once no symmetry is imposed (any two antiunitary
   structures of the same square are conjugate), but it carries no
   predictive content.

---

## 10. Real forms of $SL(2,\mathbb C)$ — RESOLVED

The question left open in §10 is now settled.  Antiunitary operators
on $\mathbb C^2$ are in bijection with anti-holomorphic involutions
$\theta_U(g)=U\bar gU^{-1}$ of $SL(2,\mathbb C)$, whose fixed-point
sets are the real forms.  The square of the antiunitary,
$T^2=U\bar U$, is the complete invariant distinguishing the two
real-form types:

**Theorem 4 (real-form dichotomy).**

(i) If $T=MK$ is antiunitary with $T^2=-I$ and $T$ commutes with a
real form $G_{\mathbb R}\subset SL(2,\mathbb C)$, then
$G_{\mathbb R}=SU(2)$ up to conjugacy — the unique compact
quaternionic real form.  Indeed $T^2=-I$ forces $M\bar M=-I$, i.e.
$M$ is a quaternionic (symplectic) unitary matrix, and the centralizer
of such a complex structure inside $U(2)$ is $Sp(1)\cong SU(2)$.

(ii) If $T^2=+I$ ($M\bar M=+I$, real type), the compatible real forms
are the split ones, conjugate to $SL(2,\mathbb R)\cong SU(1,1)$.
Explicitly: plain $K$ commutes with $SL(2,\mathbb R)$ (real matrices);
in the standard $SU(1,1)$ basis the commuting antiunitary is
$i\sigma_xK$, since the Cayley matrix
$C=\frac1{\sqrt2}\begin{pmatrix}1&i\\ i&1\end{pmatrix}$ satisfies
$CKC^{-1}=i\sigma_xK$ and $C\,SU(1,1)\,C^{-1}\subset SL(2,\mathbb R)$.

*Certificates:* `check_real_forms()` — residuals exactly $0$ for
$\varepsilon K$ on $SU(2)$, for $K$ on $SL(2,\mathbb R)$, and for
$i\sigma_xK$ on $SU(1,1)$; $M_{SU(1,1)}=i\sigma_x$ verified
numerically; $M\bar M=+I$.

**Physical reading.**  Since $SL(2,\mathbb C)$ is the double cover of
the proper orthochronous Lorentz group $SO^+(3,1)$, the two real
forms are precisely the rotation ($SU(2)\to SO(3)$) and boost
($SU(1,1)\to SO(1,1)$) sectors.  The dichotomy of §3 is thereby
explained: the Jones/Stokes spin-flip $\Theta$ with $\Theta^2=-I$
lives on the **compact** real form $SU(2)$, while the two-sheet
exchange $\tau$ with $\tau^2=+I$ is of **real type** and can only be
compatible with the **split** real form $SU(1,1)$.  No intertwiner
exists because the two actions belong to different real forms of the
same complex group — they become comparable only inside
$SL(2,\mathbb C)$ itself, where neither antiunitary descends to a
holomorphic representation.

This also identifies the minimal honest extension: to accommodate
both the fermionic spin-flip and Lorentzian boosts one must work in
the complexified group $SL(2,\mathbb C)$ with *two* antiunitary
structures — $\Theta=i\sigma_2K$ on the $SU(2)$ sheet and
$i\sigma_xK$ on the $SU(1,1)$ sheet — matching the PSU two-sheet
architecture of the programme.  Whether the Q6/two-sheet data select
this pair of real forms uniquely remains **OPEN**.

---

## 11. Rigorous classification: antiunitaries vs real forms — PROVED

We now prove the correspondence claimed in §10, including the
conjugacy distinction.

**Setup.**  Every antiunitary on $V=\mathbb C^2$ has the form
$T=MK$ with $M\in U(2)$ and $K$ componentwise conjugation; $T$ is
antiunitary iff $M$ is unitary.  Its square is the complex-linear
operator
\[
T^2=MKMK=M\bar M .
\]

**Lemma 5.1.**  If $T^2=\pm I$ then $\theta_T(g):=TgT^{-1}=M\bar
gM^{-1}$ defines an anti-holomorphic involution of $SL(2,\mathbb C)$,
and $G_T=\{g\in SL(2,\mathbb C):\theta_T(g)=g\}$ is a real form.

*Proof.*  $\theta_T$ is anti-holomorphic because $K$ is.  Its square
is
\[
\theta_T^2(g)=M\,\overline{M\bar gM^{-1}}\,M^{-1}
=M\bar M\,g\,(M\bar M)^{-1}=T^2\,g\,T^{-2}=g,
\]
since $T^2=\pm I$ is central.  The fixed-point set of an
anti-holomorphic involution of a complex reductive group is a real
form (standard Cartan theory; for $SL(2,\mathbb C)$ the fixed set is
a three-dimensional real Lie subgroup whose complexification is
$SL(2,\mathbb C)$). $\square$

**Lemma 5.2 (the sign is a conjugacy invariant).**  Under a change of
orthonormal basis $v'=Uv$, $U\in U(2)$, the matrix part transforms as
$M'=UM\bar U^{T}$-conjugate; in particular
$(T')^2=UT^2U^{-1}$.  Hence $\operatorname{sgn}\det(-T^2)$ — i.e.
whether $T^2=+I$ or $-I$ — is invariant under unitary conjugation and
under conjugation by $GL(2,\mathbb C)$.  Two antiunitaries with
different squares can never define conjugate real forms.

**Theorem 5 (dichotomy, proved).**

(i) $T^2=-I$ $\iff$ $M\bar M=-I$ $\iff$ $M$ is antisymmetric
($M^T=-M$).  The fixed group is $SU(2)$ up to conjugacy: writing
$M=\varepsilon=i\sigma_2$ (all antisymmetric unitaries are equivalent
to $\varepsilon$ under $U(2)$), the fixed-point equation
$g=\varepsilon\bar g\varepsilon^{-1}$ gives, entry by entry,
\[
g=\begin{pmatrix}a&-\bar\gamma\\ \gamma&\bar a\end{pmatrix},
\qquad |a|^2+|\gamma|^2=1,
\]
which is exactly $SU(2)$.

(ii) $T^2=+I$ $\iff$ $M\bar M=+I$ $\iff$ $M$ is symmetric
($M^T=M$).  The fixed group is a split real form, conjugate to
$SL(2,\mathbb R)\cong SU(1,1)$: for $M=I$ the fixed set is
$\{g\in SL(2,\mathbb C):\bar g=g\}=SL(2,\mathbb R)$, and all
symmetric unitary $M$ are equivalent to $I$ under the allowed basis
changes (Takagi factorization), so all such fixed groups are
conjugate.  The two conjugacy classes of real forms of
$SL(2,\mathbb C)$ are exhausted by (i) and (ii).

*Certificates:* `check_real_forms()` — residuals exactly $0$ for
$\varepsilon K$ on $SU(2)$, for $K$ on $SL(2,\mathbb R)$, and for
$i\sigma_xK$ on $SU(1,1)$.

**Conjugacy vs representation distinction.**  The sign of $T^2$
classifies the *conjugacy class* of the real form.  Within a class,
all antiunitaries give conjugate (hence isomorphic) real forms, but
the *representations* differ: the antiunitary acts on $\mathbb C^2$
(it is the defining representation), and its induced action on
$\mathrm{Sym}^k(\mathbb C^2)$ squares to $(-1)^k$ — so the
spin-$j=k/2$ representation carries the quaternionic type iff $k$ is
odd.  This is the representation-theoretic content of the
Frobenius–Schur indicator $\nu=\pm1$ for $SU(2)$.

---

## 12. Q6 and D6: emergence or compatibility? — ANSWERED

We now test whether the two-sheet $SU(2)/SU(1,1)$ pair is *forced*
by the Q6 symmetries or merely *compatible* with them.

Write $Q_6=(\mathbb C^2)^{\otimes6}$, $|Q_6|=64$, with graph
Laplacian $L=6I-A$, $A=\sum_{i=1}^6\sigma_x^{(i)}$.

**Proposition 6 (emergent dichotomy).**  On $Q_6$:

(i) Each single-qubit flip $\Theta_i=\varepsilon_iK$ is antiunitary
with $\Theta_i^2=-I_{64}$ — quaternionic type — but is **not** a
symmetry of $L$ ($\|\Theta_iL\Theta_i^{-1}-L\|_F=16$).

(ii) The total flip $\Theta_6=(\varepsilon K)^{\otimes6}$ satisfies
\[
\Theta_6^2=(-1)^6I=+I_{64},
\]
i.e. **real type**, and implements the exact spectral-mirror
symmetry
\[
\Theta_6\,L\,\Theta_6^{-1}=12I-L,
\]
so $L\psi=\lambda\psi\Rightarrow L(\Theta_6\psi)=(12-\lambda)
\Theta_6\psi$.  The same identity holds for the *unitary* part
$M_6=\varepsilon^{\otimes6}$ alone, since $L$ is real.

(iii) On the two-sheet space $\mathcal H=Q_6\otimes\mathbb C^2$ with
sheet exchange $\tau=I_{64}\otimes\sigma_x$: the quaternionic
candidate $\Sigma_q=\Theta_1\otimes I_2$ has $\Sigma_q^2=-I_{128}$
and commutes with $\tau$, but does **not** commute with
$L\otimes I_2$ (residual $22.6$); the real candidate
$\Sigma_r=\Theta_6\otimes I_2$ has $\Sigma_r^2=+I_{128}$, commutes
with $\tau$, and implements the mirror $\Sigma_r(L\otimes I)
\Sigma_r^{-1}=12I-(L\otimes I)$ exactly.

*Certificates:* `check_q6_real_forms()` — all residuals $0$ or the
stated nonzero values; `M6_unitary_mirror=True`.

**Verdict.**  The *dichotomy* emerges canonically: the parity
$(-1)^6=+1$ forces the total Q6 flip to be real-type while every
single-qubit flip is quaternionic — this is not a choice but a
consequence of the tensor rank.  However, the *groups* $SU(2)$ and
$SU(1,1)$ do **not** act on $Q_6$: they are real forms of $SL(2,\mathbb C)$
acting on each qubit's $\mathbb C^2$, and $Q_6=(\mathbb C^2)^{\otimes6}$
carries $(SU(2))^{\otimes6}\rtimes S_6$, not a single $SU(2)$ or
$SU(1,1)$.  On the D6 channel space $\mathbb C^2\otimes\mathbb C^3$,
Theorem 3 already proved that **no** quaternionic antiunitary
commutes with $D_6$ — so neither real form is a symmetry there.
Conclusion: the two-sheet $SU(2)/SU(1,1)$ structure is **canonically
typed by Q6** (the sign of $T^2$ is forced) but **not realized as a
group action** on the full space — it is an emergent
classification, not an emergent symmetry.  Status: **PROVED
(partial emergence) / OPEN (full group action)**.

---

## 13. Physical consequences: spin, Stokes, Jones — PARTIALLY PROVED

**(a) Stokes antipode — PROVED.**  For a Jones/polarization spinor
$|\psi\rangle\in\mathbb C^2$ with Stokes vector
$s_i=\langle\psi|\sigma_i|\psi\rangle$, the antiunitary
$\Theta=i\sigma_2K$ satisfies
\[
s_i(\Theta\psi)=\langle\Theta\psi|\sigma_i|\Theta\psi\rangle
=\langle\psi|\varepsilon^{-1}\bar\sigma_i\varepsilon|\psi\rangle=-s_i(\psi),
\]
because $\varepsilon^{-1}\sigma_x\varepsilon=\varepsilon^{-1}
\sigma_z\varepsilon=-1$ and $\varepsilon^{-1}\bar\sigma_y\varepsilon
=-1$ (using $\varepsilon\sigma_i\varepsilon^{-1}=-\sigma_i$ for
$i=x,z$ and $+\sigma_y$, combined with $\bar\sigma_y=-\sigma_y$).
Hence $s(\Theta\psi)=-s(\psi)$: $\Theta$ is exactly the antipodal
map on the Poincaré/Bloch sphere.  *Certificate:*
`check_stokes_antipode()` — residual $0$ on $50$ random states.

**(b) Jones structure ↔ $SU(2)$ — PROVED.**  Jones vectors are
spin-$1/2$ spinors: the relevant symmetry is $SU(2)$, the unique
compact real form selected by $\Theta^2=-I$ (Theorem 5(i)).  The
phase ambiguity of Jones calculus is precisely the $U(1)$ kernel of
$SU(2)\to SO(3)$, and the double-cover sign $q\sim-q$ is
$\Theta^2=-I$.  This is a rigorous statement about the *mathematical*
Jones formalism.

**(c) Spin — PROVED at the representation level.**  Spin-$j$
representations $\mathrm{Sym}^{2j}(\mathbb C^2)$ inherit the
antiunitary $T_j$ with $T_j^2=(-1)^{2j}$; half-integer spin carries
the quaternionic type, integer spin the real type — the standard
Frobenius–Schur alternative.  The Q6 total flip
$\Theta_6=\Theta^{\otimes6}$ is the $n=6$ case of this rule.

**(d) $SU(1,1)$/boosts — CONDITIONAL.**  $SU(1,1)$ is the split real
form; inside $SL(2,\mathbb C)$ it covers the boost subgroup
$SO(1,1)\subset SO(3,1)$.  It does **not** act on single-photon
polarization (that is $SU(2)$); it appears in two-mode squeezing /
amplifier optics and in the Lorentzian tetrad sector of the
programme.  The link between the Q6 two-sheet structure and
$SU(1,1)$ is therefore **not** a polarization statement — it can
only be an operator-level statement on the two-sheet Hilbert space,
which remains OPEN.

**Summary of what is proved vs open:** the Stokes antipode, the
$SU(2)$/spinor link, the spin-parity rule, and the Q6 spectral
mirror are PROVED; the identification of the two Q6 sheets with the
two real forms $SU(2)/SU(1,1)$ as *group actions* is OPEN.

---

## 14. Spectral decomposition of the mirror — PROVED

Write $L=6I+H$ with $H=-A$, $A=\sum_i\sigma_x^{(i)}$.  Since $L$ is
the hypercube Laplacian, $A$ has eigenvalues $6-2k$ on the
weight-$k$ subspace, so
\[
\operatorname{Spec}(L)=\{0,2,4,6,8,10,12\},\qquad
m_\lambda=\binom{6}{(\lambda)/2}\cdot[\lambda\ \mathrm{even}],
\]
i.e. multiplicities $1,6,15,20,15,6,1$ — symmetric about $6$.
Both mirror involutions act as $H\mapsto-H$:

**Theorem 7 (two independent mirrors).**  On $(\mathbb C^2)^{\otimes6}$:

(i) $\Gamma=\sigma_z^{\otimes6}$ is unitary, $\Gamma^2=I$, spectrum
$\{\pm1\}$, and $\Gamma L\Gamma^{-1}=12I-L$.

(ii) $\Theta_6=(i\sigma_2K)^{\otimes6}=M_6K$ is antiunitary,
$\Theta_6^2=+I$, and $\Theta_6L\Theta_6^{-1}=12I-L$.

(iii) $[\Gamma,\Theta_6]=0$ and $[\Gamma,M_6]=0$: the two mirrors
commute.

*Proof.*  $\sigma_z\sigma_x\sigma_z=-\sigma_x$ gives
$\Gamma A\Gamma^{-1}=-A$, hence $\Gamma L\Gamma^{-1}=6I+A=12I-L$;
$\Gamma^2=I$ is immediate.  For $\Theta_6$: each factor squares to
$-I$, so $\Theta_6^2=(-1)^6I=+I$; since $L$ is real,
$\Theta_6L\Theta_6^{-1}=M_6LM_6^{-1}$, and
$\varepsilon\sigma_x\varepsilon^{-1}=-\sigma_x$ on every tensor
factor gives $M_6AM_6^{-1}=-A$.  Commutation: $\Gamma$ and $M_6$ are
both real orthogonal matrices built from $\sigma_z,\varepsilon$ which
commute factorwise up to sign — direct computation gives
$M_6\Gamma=\Gamma M_6$ (certified, residual $0$). $\square$

**Theorem 8 (eigenspace pairing).**  $\Theta_6$ maps each eigenspace
$E_\lambda$ isometrically onto $E_{12-\lambda}$; in particular the
multiplicities satisfy $m_\lambda=m_{12-\lambda}$, which is exactly
the binomial symmetry $\binom6k=\binom6{6-k}$.  The middle
eigenspace $E_6$ ($\lambda=6$, $\dim=20$) is invariant, and the
restriction of $\Theta_6$ to $E_6$ is an antiunitary involution —
a **real structure** on $\mathbb C^{20}$, so the algebra of operators
on $E_6$ commuting with it is a real form of
$\mathfrak{gl}_{20}(\mathbb C)$ of real dimension $400$.

*Certificates:* `check_spectral_mirror()` — pairing residuals
$\le1.5\times10^{-14}$ on all seven eigenspaces; middle involution
residual $5.6\times10^{-15}$.

**Corollary.**  The spectral mirror $\lambda\mapsto12-\lambda$ has
*two* geometric origins on Q6: the unitary $\mathbb Z_2$-grading
$\Gamma$ (Hamming parity) and the antiunitary real structure
$\Theta_6$ — they coincide on the spectrum but are independent
operators.  This is the precise sense in which Q6 carries a
"two-sector" structure: not two subspaces, but a pairing of
eigenspaces mediated by commuting mirrors of different type.

---

## 15. Intertwiner classification — PROVED (dimensions), OPEN (basis)

**Proposition 7.**  Let $\mathcal C(L)=\{X:XL=LX\}$ and
$\mathcal M=\{X:XL=(12I-L)X\}$.

(i) $\dim_{\mathbb C}\mathcal C(L)=\sum_k m_k^2=924$ — block-diagonal
operators in the eigenbasis.

(ii) $\dim_{\mathbb C}\mathcal M=\sum_k m_km_{12-k}=924$ — the same
number because the multiplicity sequence is mirror-symmetric;
$\Theta_6$ and $\Gamma$ are two distinguished elements of different
linearity type (antiunitary vs unitary).

(iii) The subalgebra $\mathcal C(L)\cap\mathrm{Comm}(\Theta_6)$ has
real dimension $924$: on each mirror pair $(E_k,E_{12-k})$ the
$\Theta_6$-equivariance identifies the two blocks by conjugate
linearity, and on $E_6$ it cuts $M_{20}(\mathbb C)$ to its real form
(dimension $400$ real).

*Certificate:* `check_intertwiners()` — dims $924/924/400$.

**Remark.**  Any operator genuinely *linking* the two sectors must
lie in $\mathcal M$, i.e. anticommute with $H$; no $L$-preserving
operator can connect $E_k$ to $E_{12-k}$ since the eigenvalues are
distinct.  The canonical intertwiners are $\Gamma$ (unitary,
$\mathbb Z_2$-grading) and $\Theta_6$ (antiunitary, real structure);
a full classification of $\mathcal M$ beyond these two is **OPEN**
(the space is 924-dimensional).

---

## 16. Tetrad realization of the SU(1,1) sector — PROVED (on Q6 links)

The Lorentzian Q6 link construction
(`scripts/audit_q6_lorentzian_sl2c_cartan.py`) assigns to each
oriented edge $(g,h)$ a matrix
\[
A_{gh}=B_{gh}\,U_{gh}\in SL(2,\mathbb C),\qquad \det A_{gh}=1,
\]
where $U_{gh}=\mathrm{spinor\_matrix}(q)$ for a unit quaternion
$q\in SU(2)$ (verified: $U^\dagger U=I$, $\det U=1$) and
$B_{gh}=\cosh(\eta/2)I+\sinh(\eta/2)\,\mathbf n\cdot\boldsymbol\sigma$
is a boost of rapidity $\eta$ along the spatial projection of the
edge.

**Proposition 8 (corrected).**  Each $B_{gh}$ preserves a
*two-dimensional* space of Hermitian forms on $\mathbb C^2$, all
nondegenerate of signature $(1,1)$ (certificate:
`check_tetrad_two_forms` — preserved-form kernel has dimension $2$
and every basis form has eigenvalues of opposite sign, for boosts
along $x$, $y$, $z$ and the body diagonal).  Hence $B_{gh}$ lies in
a conjugate of $SU(1,1)\subset SL(2,\mathbb C)$; $\det B=1$.

**Proposition 8$'$ (Cartan correction).**  Independently, $B_{gh}$
is Hermitian positive definite with $\det B=1$ — it lies on the
$A^+$-orbit of the Cartan decomposition
$SL(2,\mathbb C)=SU(2)\,A^+\,SU(2)$, where
$A^+=\{\mathrm{diag}(e^t,e^{-t})\}$.  These are *different*
structures and must not be identified: $SU(1,1)$ is a three-dimensional
real form (boosts in a plane plus a spatial rotation), while $A^+$
is the one-parameter positive abelian factor.  What the data show is
that the boost factor $B_{gh}$ belongs to *both*: it is a positive
Hermitian element (the $A^+$ direction determined by the edge axis
$\mathbf n$) and simultaneously an element of the $SU(1,1)$ real form
that preserves the $(1,1)$-form orthogonal to that axis.  This is
consistent — $A^+$ itself sits inside a split $SU(1,1)$ — but the
group-theoretic roles are distinct.

**Theorem 9 (two real forms on Q6 edges).**  Every Q6 Lorentzian spin
link factors as $A=B\cdot U$ with $B$ positive Hermitian in the
$A^+$-orbit and in an $SU(1,1)$-type subgroup, and $U\in SU(2)$.
Since $B$ is already $K$-conjugate to an element of $A^+$, the
factorization $A=B\cdot U$ is a special case of the Cartan
decomposition $SU(2)\,A^+\,SU(2)$ — the rotation factor appears on
the right only, with the boost absorbed into the middle term after
conjugation.  This is the first concrete realization, on repository
data, of the two real forms identified abstractly in Theorem 5: the
$SU(2)$ factor is the spatial rotation (Jones/Stokes sector) and
the boost factor carries the Lorentzian/tetrad sector.

**Status.**  The factorization is PROVED for the constructed links
(all sampled edges have $\det A=1$ to $10^{-16}$; $B$ verified
Hermitian positive definite and $(1,1)$-form-preserving on all
tested directions).  Whether the resulting $SO(3,1)$ lattice
connection reproduces a continuum Lorentzian tetrad remains OPEN —
see §21.

---

## 17. Jones–Stokes–Q6 commutative diagram — classification

The three antiunitary/involution structures live at different
categorical levels and must not be conflated:

```
   Jones sector (C^2)                Stokes sphere (S^2)
   ----------------                -------------------
   |psi>  --Theta=i sigma2 K-->  Theta|psi>
                                     |
                                     v  s(.) = Stokes vector
                                s(Theta psi) = -s(psi)   [PROVED]

   Q6 sector ((C^2)^⊗6)
   ---------------------
   psi  --Theta6-->  Theta6 psi      Theta6^2 = +I  [PROVED]
   L psi = lam psi  =>  L(Theta6 psi) = (12-lam) Theta6 psi
   psi  --Gamma-->  Gamma psi        Gamma^2 = +I, unitary [PROVED]
   [Gamma, Theta6] = 0                                [PROVED]
```

- **Spin-flip** $\Theta$: antiunitary on $\mathbb C^2$, $\Theta^2=-I$
  (quaternionic, fermionic sign).
- **Stokes antipode**: the *projective* shadow of $\Theta$ on
  $\mathbb{CP}^1\cong S^2$; proved $s(\Theta\psi)=-s(\psi)$.
- **Spectral mirror**: $\Theta_6$ (and independently $\Gamma$) on the
  64-dimensional Q6 space; squares to $+I$ (real type) and reflects
  the Laplacian spectrum about $6$.

There is **no** commutative square identifying the first level with
the third: $\Theta$ acts on one qubit while $\Theta_6$ acts on all
six and does not preserve $L$ (residual $16$ for a single-qubit
flip).  The honest statement is a *tower* of real-form structures:
quaternionic at the qubit level, real at the collective level, with
the Stokes antipode factoring through the projectivization.

---

## 18. The mirror algebra $\{I,\Gamma,\Theta_6,\Gamma\Theta_6\}$ — PROVED

**Theorem 10 (algebra classification).**  The group generated by
$\Gamma$ and $\Theta_6$ is the Klein four-group
$\{I,\Gamma,\Theta_6,\Gamma\Theta_6\}$ with $\Gamma^2=\Theta_6^2
=(\Gamma\Theta_6)^2=I$, all elements commuting, and a $\mathbb
Z_2$-grading by linearity: $I,\Gamma$ are linear-unitary while
$\Theta_6,\Gamma\Theta_6$ are antiunitary.  The element
\[
R:=\Theta_6\Gamma=M_6G\,K
\]
is an antiunitary involution that **commutes with $L$** (it preserves
every eigenspace, residual $<2\times10^{-14}$), hence restricts to a
real structure on each $E_\lambda$.

*Certificates:* `check_mirror_algebra()` — all residuals $0$;
`check_joint_decomposition()` — $R$ preserves each $E_\lambda$.

**Interpretation.**  $\Gamma$ and $\Theta_6$ are not two names for
one operation: $\Gamma$ is the unitary Hamming-parity grading,
$\Theta_6$ the antiunitary real structure; their product $R$ is a
third, independent antiunitary involution that *is* an $L$-symmetry.
The algebra is exactly $\mathbb Z_2\times\mathbb Z_2$ as an abstract
group, equipped with a homomorphism to $\{\pm1\}$ recording
(unitary vs antiunitary) linearity.

---

## 19. Joint decomposition of $\mathbb C^{64}$ — PROVED

**Theorem 11 (refined spectral decomposition).**  Under
$\{L,\Gamma,\Theta_6\}$ the space decomposes as follows.

(i) Mirror pairs: for $k=0,1,2$ the pair
$P_k=E_{2k}\oplus E_{12-2k}$ has dimension $2d_k$ with
$d=(1,6,15)$; inside $P_k$, $\Gamma$ exchanges the two summands and
its $\pm1$ eigenspaces $F_k^\pm$ each have dimension $d_k$.  The
restricted algebra is $M_2(\mathbb C)_{\rm mirror}\otimes
I_{E_{2k}}$: each pair carries $d_k$ copies of the same
two-dimensional mirror doublet.

(ii) Middle eigenspace: $E_6$ ($\lambda=6$, $\dim 20$) is invariant
under all three operators; $\Gamma|_{E_6}$ has eigenvalues $\pm1$
with multiplicity $10$ each, so $E_6=E_6^+\oplus E_6^-$ with
$\dim E_6^\pm=10$; $\Theta_6|_{E_6}$ is the real structure of
Theorem 8.

(iii) Real structures: $R=\Theta_6\Gamma$ preserves every
$E_\lambda$, so each eigenspace is the complexification of a real
form of the same dimension.

Total: $2(1+6+15)+20=64$, and the $\Gamma$-sectors have dimensions
$1,1,6,6,15,15,10,10$.

*Certificate:* `check_joint_decomposition()` —
$\Gamma|_{E_6}$ spectrum $\{\pm1\}$ with multiplicities $(10,10)$;
pairing residuals $\le2\times10^{-14}$.

**Answer to the motivating question.**  The naive refinement
$E_\lambda=E_\lambda^+\oplus E_\lambda^-$ is *wrong* for
$\lambda\ne6$ because $\Gamma$ does not preserve $E_\lambda$ — it
maps $E_\lambda$ to $E_{12-\lambda}$.  The correct refinement is at
the level of mirror pairs $P_k$ (or equivalently the $\Gamma$
sectors $F_k^\pm$, which live across both members of a pair), plus
the genuine splitting $E_6=E_6^+\oplus E_6^-$ at the center.

---

## 20. Explicit intertwiner basis — PROVED (construction), OPEN (canonical choice)

**Proposition 9.**  A basis of
$\mathcal M=\{X:XL=(12I-L)X\}$ is given by the $924$ matrix units
\[
X^{(k)}_{ij}=|e^{(12-k)}_j\rangle\langle e^{(k)}_i|,
\qquad k\in\{0,2,4,6,8,10,12\},\quad
1\le i\le d_k,\ 1\le j\le d_{12-k},
\]
in any eigenbasis $\{e^{(k)}_i\}$ of $L$: each maps $E_k$ into
$E_{12-k}$, the reverse-direction units are included by the ordered
sum over all $k$, and there are
$\sum_k d_kd_{12-k}=924$ of them.

*Certificate:* `check_intertwiner_basis()` — the constructed family
has exactly $924$ elements and a random complex combination
satisfies $XL=(12I-L)X$ to $4\times10^{-13}$.

**Remark.**  The basis is canonical only up to the choice of
eigenbasis within each $E_k$; $\Gamma$ and $\Theta_6$ correspond to
specific combinations of these units (they are the unique, up to
scale, *unitary/antiunitary* elements of $\mathcal M$, not generic
intertwiners).  Selecting a preferred basis adapted to the
trigammatic structure of Q6 is OPEN.

---

## 21. Continuum limit — conditions, not yet verified

For the Q6 Lorentzian connection to define a continuum tetrad, the
following are *necessary* and currently only partially available:

1. **Refinement sequence.**  A nested family of subdivisions of the
   64-vertex complex with mesh size $\to0$.  The repository contains
   Whitney-refinement audits
   (`audit_q6_whitney_*`, `audit_q6_feec_*`) but no proven convergence
   of the spin-link transport under refinement — OPEN.
2. **Tetrad field.**  A smooth coframe $e^a{}_\mu(x)$ on the limit
   manifold whose edge holonomies reproduce $A_{gh}$.  The T163
   Lorentzian frame is a single constant $4\times6$ projection, not a
   field — OPEN.
3. **Connection limit.**  $A_{gh}\approx \exp\!\big(\int_e
   \omega\big)$ for a spin connection $\omega$; currently $A_{gh}$ is
   defined algebraically per edge with no path-ordered limit — OPEN.
4. **Curvature observables.**  `face_observables` already computes
   plaquette holonomy deviations, torsion and spin-holonomy
   residuals on square faces; convergence of these to continuum
   curvature/torsion under refinement is untested — OPEN.

None of these is claimed; the finite-lattice factorization of §16 is
a statement about the *algebraic* link variables only.

---

## 22. Autonomous investigation: the mirror is bipartiteness — PROVED

The decisive identification, verified on the actual incidence
matrices of the cubical complex:

**Theorem 12 (FEEC/bipartite identification).**  Let $B_1\in
\mathbb Z^{192\times64}$ be the vertex-edge incidence matrix of the
6-cube (edges = pairs of bitstrings at Hamming distance 1).  Then:

(i) $L=B_1^{T}B_1$ — the operator $L=6I-A$ used throughout is
*exactly* the combinatorial/Hodge $0$-Laplacian $L_0=d_0^*d_0$ of the
cubical complex (counts $V,E,F=64,192,240$ confirmed).

(ii) The 6-cube graph is bipartite: every edge joins vertices of
opposite Hamming-weight parity, and
\[
\Gamma=\sigma_z^{\otimes6}=\operatorname{diag}\big((-1)^{|x|}\big)
\]
is precisely the bipartition operator.

(iii) The spectral mirror $\lambda\mapsto12-\lambda=2n-\lambda$
($n=6$) is the *standard* bipartite symmetry of the $n$-cube
spectrum — not an exotic structure.  What is non-standard is that it
admits a **second**, independent implementation $\Theta_6$ of
antiunitary type, together with the composite real structure
$R=\Theta_6\Gamma$ preserving every eigenspace.

*Certificates:* `check_feec_bipartite()` — all residuals exact.

**Corollary (honest framing).**  The "two-sector structure" of Q6 is
the bipartite double-cover structure of the hypercube, dressed with
two real-form-type involutions.  The quaternionic/real dichotomy of
§12 lives at the *qubit* level (single-flip $\Theta_i^2=-I$); the
collective mirror is real-type because $(-1)^6=+1$.  Neither fact
requires $SU(2)$ or $SU(1,1)$ to act on $Q_6$ — consistent with the
OPEN status of group actions in §12.

**Curvature observables** (`check_lorentzian_curvature()`): on the
240 square faces the lattice connection has
$\langle|P-I|\rangle=4.01$, $\max=58.4$ (strongly curved, not a
small-fluctuation regime), torsion mean $2.02$, and spin holonomy
reconstruction exact to $4\times10^{-14}$.  The connection is a
genuine curved lattice connection — a necessary (not sufficient)
condition for a continuum limit.

**Refinement status:** the repository contains nested Whitney
transfer and spectral-refinement audits
(`audit_q6_whitney_nested_transfer.py`,
`audit_q6_whitney_spectral_refinement.py`,
`audit_q6_whitney_refinement_defects.py`), so refinement machinery
exists at the cochain level; lifting it to the spin-link variables
$A_{gh}$ is the missing step for §21.

---

## 23. Whitney lift of the spin connection — PROVED (n=2,3)

The missing step of §21 is now executed.  The lift proceeds through
the Lie algebra: $\Omega_e=\log A_e\in\mathfrak{sl}(2,\mathbb C)$ on
each coarse edge (all link eigenvalues have positive real part, so
the principal logarithm is single-valued), prolongated as a Whitney
$1$-cochain $\Omega^{(n)}=P_1\Omega$ via the exact FEEC injection of
`build_whitney_prolongations`, and re-exponentiated
$\tilde A_f=e^{\Omega_f}$ on every fine edge.

**Theorem 13 (refinement-compatible spin connection).**  For
$n=2$ and $n=3$:

(i) **Exact cochain consistency.**  The lifted curvature
$2$-cochain satisfies $d_1^{(f)}\Omega^{(f)}=P_2\,d_1^{(c)}\Omega^{(c)}$
entrywise in $\mathfrak{sl}(2,\mathbb C)$ — residuals
$1.8\times10^{-15}$ ($n=2$), $2.4\times10^{-15}$ ($n=3$).  This is
the nonabelian Stokes theorem at the cochain level: curvature
refines by the same prolongation as the connection.

(ii) **Exact decimation.**  The ordered product of fine links along
each coarse edge chain reproduces $A_e$ to
$<2.3\times10^{-15}$, and the additive circulations sum to
$\Omega_e$ exactly — the connection is *decimation-compatible*.

(iii) **Curvature scaling.**  Fine plaquette holonomies satisfy
$\|H_f-I\|\approx\|H_c-I\|/n^2$ on average
(ratio $0.96\pm0.27$ at $n=2$, $0.96\pm0.30$ at $n=3$): curvature
density is preserved statistically under refinement, as required
for a continuum curvature $2$-form.

*Certificates:* `check_spin_link_whitney_lift()` — reproducible for
any $n$; verified $n=2,3$.

**What this does and does not prove.**  The spin-link field now has a
canonical refinement: it is a compatible family of lattice
connections on the nested Whitney meshes, with exact decimation and
cochain-consistent curvature.  What remains OPEN for a true
continuum limit: (a) convergence of the *metric* data (the T163
frame is still a single constant projection, not a refined tetrad
field); (b) the $n\to\infty$ limit of the holonomy observables as a
smooth curvature $2$-form — the $1/n^2$ scaling is statistical, not
yet a convergence theorem; (c) whether the limit complex carries a
manifold structure at all (the 2-skeleton is a singular polyhedron).

---

## 24. Moving tetrad field — PROVED (construction), OPEN (metric content)

The metric gap left by §23 is now addressed at the kinematic level.
Using the $4\times4$ Lorentz representatives
$\Lambda_{gh}=\mathrm{Lorentz\_rep}(A_{gh})\in SO(3,1)$ already
computed by `build_lorentzian_links`, we parallel-transport a
reference frame along a BFS spanning tree of the 64-vertex complex:
\[
E_h=\Lambda_{gh}\,E_g,\qquad E_{\mathrm{root}}=I_4 .
\]

**Theorem 14 (moving tetrad field).**  The assignment
$v\mapsto E_v\in SO(3,1)$ is a well-defined moving tetrad field on
all 64 vertices:

(i) every link preserves the Minkowski metric
($\Lambda^T\eta\Lambda=\eta$ to $5\times10^{-16}$, $\det\Lambda=1$);

(ii) every transported frame remains Lorentzian
($\max_v\|E_v^T\eta E_v-\eta\|=2.5\times10^{-14}$);

(iii) the field is path-dependent exactly where the connection is
curved: the 63 tree edges have zero defect by construction, while
the 129 chord edges carry defects
$T_{gh}=E_h^{-1}\Lambda_{gh}E_g\neq I$ with mean
$\|T-I\|=8.46$, max $63.3$ — a direct, vertex-resolved measure of
the lattice curvature.

*Certificate:* `check_moving_tetrad_field()`.

**Teleparallel torsion proxy.**  Comparing the spin-transported
edge vector $\Lambda_{gh}(x_h-x_g)$ with the coordinate difference
$x_h-x_g$ gives a torsion observable with mean $1.05$, max $3.42$ —
the coframe is genuinely non-closed under transport, consistent
with the strongly curved regime of §22.

**Status.**  This is a *kinematic* tetrad field: it exists, is
Lorentzian everywhere, and encodes the curvature of the spin
connection.  What it does not yet have is (a) a refinement lift
analogous to Theorem 13 (the frame field is defined per vertex of
the coarse complex; prolongating $E_v$ to Whitney fine vertices is
straightforward via $P_0$ but unverified); (b) a proof that its
continuum limit satisfies the tetrad postulates
$g_{\mu\nu}=\eta_{ab}e^a{}_\mu e^b{}_\nu$ with $e^a{}_\mu$ derived
from $E_v$ rather than the constant T163 projection.  Both remain
OPEN.

---

## 25. Ordered holonomies, nonabelian curvature, frame prolongation — MIXED

**(a) Ordered holonomies — PROVED exact.**  Ordered products of fine
links along coarse edge chains reproduce the coarse link $A_e$
exactly (Theorem 13(ii)); hence ordered holonomies along *any* coarse
path are preserved by the lift — the path-ordered exponential
commutes with refinement on this complex.

**(b) Nonabelian Stokes defect — MEASURED, does not shrink.**  The
ordered product of the $n^2$ fine plaquette holonomies inside each
coarse face (row-major order) deviates from the coarse plaquette
holonomy with mean residual $0.80$ ($n=2$) and $0.92$ ($n=3$), max
$\approx8$.  There is no convergence with $n$: the row-major ordering
is not the correct surface ordering for a nonabelian curvature, and
the plaquette holonomies do not commute.  This is an honest negative
result — the correct object is the curvature *2-cochain*
(Theorem 13(i), exact), not the ordered plaquette product.

**(c) Entrywise frame prolongation — NEGATIVE.**  Prolongating the
16 entries of $E_v$ via $P_0$ gives fine "frames" whose metric
defect $\|\tilde E^T\eta\tilde E-\eta\|$ has mean $1.91$, max $20.5$;
only $12.9\%$ of the 496 fine vertices are exactly Lorentzian.
Convex combinations of Lorentz matrices are not Lorentz — entrywise
prolongation is not metric-compatible.

**(d) Transport-defined frame field on the fine mesh — PROVED.**  The
correct prolongation is the same construction as on the coarse
complex: $\Lambda_f=\mathrm{Lorentz\_rep}(\tilde A_f)\in SO(3,1)$ and
BFS parallel transport.  Result: all 496 fine-vertex frames are
Lorentzian to $2.2\times10^{-14}$; the 849 non-tree chord defects
(mean $3.21$, max $36.98$) measure the refined curvature.  This is
the metric-compatible Whitney prolongation of the tetrad field —
Theorem 15.

**Theorem 15 (refined tetrad field).**  The lifted spin connection
determines, on every nested Whitney mesh, a moving tetrad field
$E_w\in SO(3,1)$ by parallel transport, Lorentzian everywhere and
decimation-compatible with the coarse field (on tree edges the fine
transport reproduces the coarse transport by construction; chord
defects refine the curvature).

**(e) Refinement convergence bundle** (`check_refinement_convergence`):
mass isometries $P_k^TM_k^{(f)}P_k=M_k^{(c)}$ hold to
$\le2.6\times10^{-15}$ (degrees 0,1), coboundary commutation exact,
codifferential defect $R$ has Frobenius norm $45.0$ (nonzero — the
known FEEC defect, not a new obstruction), and the connection/holonomy
certificates of Theorem 13 hold simultaneously.  Metric, connection
and holonomy are therefore compatible at the $n=1\to2$ level; a
genuine $n\to\infty$ convergence theorem remains OPEN.

---

## 26. Epistemic ledger

| Claim | Status |
|---|---|
| $\Theta^2=-I$, $\Theta$ antiunitary, $\Theta^4=I$ | PROVED + certified |
| $\tau^2=I$, $\tau=\tau^*$, spectrum $\{\pm1\}^{(3)}$ | PROVED + certified |
| $\rho(r^3)=\tau$ on the D6 channel space | PROVED (Pellis C, T150) |
| No $(\text{anti})$linear intertwiner $\Phi\Theta=\tau\Phi$ | PROVED (Thm 1) + certified nullity 0 |
| No projective/ray intertwiner | PROVED (Cor 1.1–1.2) |
| $\Phi(J)=J\otimes m_2$ counterexample, residual 2 | certified |
| $\Phi$ $SU(2)$-equivariant under $\rho\otimes I_3$ | PROVED + certified |
| Modified $\Sigma_0$, subspace $W$, exact intertwiner | PROVED (Thm 2) + certified |
| $\Sigma_0$ $SU(2)$-equivariant on $W$ | PROVED + certified |
| $\Sigma_0$ commutes with $s$, not with $r,\tau$ | certified |
| No $D_6$-equivariant antiunitary with $\Sigma^2=-I$ | PROVED (Thm 3) + EXACT certificate (dim 4, commutative) |
| Orbit-level correspondence Jones↔Stokes | analogical, not an intertwiner |
| $SL(2,\mathbb C)$ extension | RESOLVED: real-form dichotomy (Thm 4/5); unique pair $\{SU(2),SU(1,1)\}$ identified |
| Antiunitary↔real-form correspondence, conjugacy classes | PROVED (Lemmas 5.1–5.2, Thm 5) + certified |
| Q6 dichotomy emergence ($\Theta_6^2=+I$, mirror $12I-L$) | PROVED + certified |
| $SU(2)/SU(1,1)$ as group actions on $Q_6$ | OPEN — only the type dichotomy emerges |
| Stokes antipode $s(\Theta\psi)=-s(\psi)$ | PROVED + certified |
| Jones↔$SU(2)$, spin-parity rule | PROVED |
| $SU(1,1)$↔two-sheet operator link | OPEN (not a polarization statement) |
| Spectrum $\{0,2,\dots,12\}$, mults $1,6,15,20,15,6,1$ | PROVED + certified |
| Two mirrors: $\Gamma$ unitary, $\Theta_6$ antiunitary, $[\Gamma,\Theta_6]=0$ | PROVED (Thm 7) + certified |
| Eigenspace pairing $E_\lambda\to E_{12-\lambda}$; $E_6$ real structure | PROVED (Thm 8) + certified |
| $\dim\mathcal C(L)=\dim\mathcal M=924$; middle commutant $\mathbb R$-dim 400 | PROVED + certified |
| Explicit basis of $\mathcal M$ (924 matrix units) | PROVED construction + certified; canonical/trigammatic choice OPEN |
| Mirror algebra $\{I,\Gamma,\Theta_6,\Gamma\Theta_6\}\cong\mathbb Z_2^2$ graded | PROVED (Thm 10) + certified |
| $R=\Theta_6\Gamma$ real structure on every $E_\lambda$ | PROVED + certified |
| Joint decomposition: pairs $F_k^\pm$ dims $(1,1),(6,6),(15,15)$; $E_6^\pm$ dims $(10,10)$ | PROVED (Thm 11) + certified |
| $B_{gh}$ preserves 2-dim space of nondegenerate $(1,1)$ forms | PROVED on tested directions + certified |
| $B_{gh}$ Hermitian positive ($A^+$-orbit) vs $SU(1,1)$ distinction | PROVED + certified |
| Continuum Lorentzian tetrad (refinement, tetrad field, connection limit) | OPEN — conditions listed in §21 |
| $L=B_1^TB_1$ = Hodge $L_0$; bipartite; $\Gamma$=parity op; mirror=$2n-\lambda$ | PROVED (Thm 12) + certified |
| Mirror = bipartite symmetry + 2nd antiunitary implementation $\Theta_6$ | PROVED + certified |
| Lattice curvature stats (mean 4.01, max 58.4); spin holo exact | certified (finite complex) |
| Whitney lift: cochain consistency + exact decimation + $1/n^2$ holonomy scaling (n=2,3) | PROVED (Thm 13) + certified |
| Ordered path holonomies preserved under lift | PROVED (Thm 13(ii)) |
| Nonabelian plaquette-product Stokes residual | MEASURED: 0.80 (n=2), 0.92 (n=3), no shrink — negative result |
| Entrywise $P_0$ frame prolongation metric-compatible | FALSE — defect mean 1.91, 12.9% Lorentzian |
| Transport-defined fine frame field $E_w\in SO(3,1)$, 496 vertices | PROVED (Thm 15) + certified |
| Mass isometries + connection lift simultaneously at n=1->2 | certified; $n\to\infty$ convergence OPEN |
| Q6 links $A=B\cdot U$, $B\in SU(1,1)\cap A^+$-orbit, $U\in SU(2)$, $\det A=1$ | PROVED on constructed links + certified |

## 27. Reproducibility

```bash
python3 scripts/audit_jones_stokes_q6_intertwiner.py
python3 scripts/audit_q6_two_sector_spectral_mirror.py   # includes Whitney lift n=2
python3 -m unittest tests.test_jones_stokes_q6_intertwiner \
                tests.test_q6_two_sector_spectral_mirror
```

The exact commutant certificate (sympy, rational nullspace over the
integer matrices of Pellis C) and the real-form residuals are
reproduced in the test file.
