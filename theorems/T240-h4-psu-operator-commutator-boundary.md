# T240 — H4: PSU operator audit, exact commutator and continuum boundary

**Status:** exact certificate for the existing finite three-mode constitutive model; the requested continuum non-equivariant PSU operator remains **OPEN**.  
**Issue:** #1234.  
**Audit:** `scripts/audits/audit_q6_h4_psu_operator_boundary.py`.  
**Certificate:** `audits/Q6_H4_PSU_OPERATOR_BOUNDARY.json`.

## 1. Repository audit: what exists

The following sources were inspected, not conflated:

1. `audits/audit_m3_harmonic_psu_antitwin_effective_action.py` (main-source blob `35a26455ff9b2409650cce7fb127c0ac6771d0b7`): exact rational three-dimensional harmonic 1-cochain model. It defines
   [
   H=ker B_1capker B_2^T,quad M=H^TH,
   ]
   a D4/Anti-Twin representation, an invariant edge-orbit quadratic form (Q), and the constitutive ansatz
   [
   K_{\rm eff}=M+\epsilon Q+\eta M P_-,
   qquad P_-=(I-\rho(T))/2.
   ]
   Its source explicitly says this is not derived from microscopic PSU dynamics.

2. `theorems/T208-psu-hodge-duality.md` (blob `df1cf54d8ef6c2d8aa9953b6b0ffea5172f5a45d`): FEM codifferential/Hodge Laplacian checks exist, but the cubical Whitney subspace is not star-closed; no valid combinatorial Hodge star is certified. The PSU pullback metric is rank at most three on the six-dimensional cubical carrier.

3. `theorems/T206-w-throat-triad-relative-cohomology.md` (blob `1c51880a78040160ee8c9157c535fd08ade12afa`): the Q6 wall class is nontrivial in relative cohomology, but the natural vertex-incidence map from (V_6) to (H^2(K,K_-\cup K_0)) has rank zero. Equatorial vertex restriction has rank five, which is not a cohomology coupling.

4. `theorems/T233-integral-orthogonal-splitting.md` (blob `f7cfee9103afc3fd7ab56ded24d681cf51317b7e`) and T234: the Q6 lattice and index 30 are exact, but the finite-free PSU target, integral comparison map and target wall functional are absent.

5. `archive/recovered_188d/RGS_PSU_construct_geometric_intertwiner.py` (blob `d6bc83fa5a44236c027d667feec3b0eab7244cdb`): a geometry-driven (64\to188) intertwiner construction is specified as a pipeline, but it requires original external arrays (X_{Oh}\), (K_0\), and (P_G\). Its own warning says a direct ([K_0,R_{geo}]) is meaningful only after confirming that both use the same 188-dimensional tangent basis. Proxy geometry is explicitly not original-data evidence.

## 2. Exact finite operator and commutator

On the three-dimensional harmonic carrier, let
[
D=M^{-1}K_{\rm eff}
=I+\epsilon M^{-1}Q+\eta P_-.
]
The inner product is (langle u,vangle_M=u^TMv). The existing source certifies exactly:
[
\rho(T)^2=I,quad \rho(T)^TM\rho(T)=M,
quad \rho(T)^TQ\rho(T)=Q.
]
The selected (Q) is invariant under both D4 generators as well. Hence (D) is (M)-self-adjoint and
[
[D,\rho(R)]=[D,\rho(S)]=[D,\rho(T)]=0.
]
The new audit recomputes these identities over exact rational/polynomial algebra, not floating point.

The generalized characteristic polynomial is
[
\det(K_{\rm eff}-\lambda M)/\det M
=(1+\eta-\lambda)(1+\epsilon/8-\lambda)
(1+\epsilon/4+\eta-\lambda).
]
The three squared-frequency factors are therefore (1+\eta), (1+\epsilon/8), and (1+\epsilon/4+\eta). The parameters remain formal: they are not fitted physical constants.

## 3. Coupling matrix element

Take the Anti-Twin parity subspaces
[
H_+=\operatorname{im}P_+,quad H_-=\operatorname{im}P_-,
qquad P_+=(I+\rho(T))/2.
]
With the declared (M)-inner product, the parity-changing block is
[
P_+^T M D P_- = 0
]
exactly. This is the matrix element between the two parity sectors for this invariant finite model. It is zero because the operator commutes with Anti-Twin; it is not a nonzero PSU coupling, and it is not a (V_6\to H^2(K,K_-\cup K_0)) map.

The exact result is thus a **negative compatibility result**: the existing finite constitutive model cannot serve as the requested non-equivariant coupling operator.

## 4. Why the continuum H4 operator remains OPEN

No single source currently declares all of the following together:
- a chosen PSU spacetime/manifold and a nondegenerate metric or tetrad;
- the vector bundle/cochain/spinor bundle on which the operator acts;
- the differential expression and its grading;
- a dense domain, boundary conditions and regularity/self-adjoint extension;
- the action (ho(g)) on that same domain and codomain;
- normalized states/subspaces and a specified inner product for a claimed matrix element.

The existing sources are complementary but not composable without additional definitions:
- T208's discrete Hodge operator is obstructed at the star-compatibility step;
- T206's natural incidence map has rank zero on the relative throat cohomology;
- T233/T234 do not yet have a PSU integral target or comparison chain map;
- the archived 64-to-188 geometric pipeline lacks its original arrays and basis-alignment evidence.

No generic Laplacian or Dirac operator is substituted for the missing PSU operator. No physical coefficient is inferred.

## 5. Relation to Adiprasito Theorem 9.2

H4 is **not a hypothesis of Theorem 9.2**. The theorem's Q6 application still depends on the PL métro/regular-neighbourhood and link conditions, ambient homology injections, and the Artinian/socle face-ring Lefschetz maps. The PSU operator programme is separate; T240 contributes no proof of those hypotheses.

## 6. Status table

| Object | Status |
|---|---|
| M3 harmonic three-mode constitutive model | EXACT_CERTIFICATE |
| D4 and Anti-Twin commutators for this model | EXACT_CERTIFICATE: zero |
| parity-changing matrix element for this model | EXACT_CERTIFICATE: zero |
| original-data 64-to-188 geometric intertwiner | OPEN |
| continuum non-equivariant PSU metric operator | OPEN |
| (V_6\to H^2(K,K_-\cup K_0)) coupling | OPEN |
| physical validation | NOT CLAIMED |
| contribution to Adiprasito 9.2 hypotheses | NONE |

**Conclusion:** H4 now has a reproducible exact audit and a precise obstruction boundary. The result is not a completed PSU dynamics theorem; it prevents the existing equivariant ansatz from being misrepresented as the missing non-equivariant operator.
