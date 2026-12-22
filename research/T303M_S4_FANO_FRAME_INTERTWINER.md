# T303m — The S4 frame module inside the centered Fano representation

## Question

T303l embeds the full Fano group GL(3,2) faithfully in SO(6). T303e identifies
a 24-element subgroup isomorphic to S4 from the Jitterbug panel-normal sign
action. Does the six-dimensional Fano module contain the three-dimensional
panel representation, and does it contain the proper-rotation determinant
twist?

## Exact character result

For the seven-point permutation action, remove the fixed all-ones line:
chi_Fano6(g)=fix_7(g)-1. Restrict to the S4 subgroup of T303e. With S4 classes
1, (12), (12)(34), (123), (1234), of sizes 1,6,3,8,6, the centered Fano
module decomposes as

V_Fano,6 = 1 ⊕ 2 ⊕ 3.

Here 1 is the trivial representation, 2 is the irreducible two-dimensional
representation, and 3 is the standard three-dimensional representation.

The signed-coordinate action on the panel sign labels is an O(3) representation
D. Its determinant is the sign character of S4. Thus D is the standard 3,
whereas the determinant-twisted proper-rotation representation
D_SO3(g)=det(D(g))D(g) is the other three-dimensional irreducible 3'=sign⊗3.

Character inner products give:
- multiplicity of D in V_Fano,6: 1;
- multiplicity of D_SO3 in V_Fano,6: 0.

Therefore the signed-coordinate O(3) module occurs once in the centered Fano
module, while the determinant-twisted SO(3) module does not occur there.
This distinction prevents confusing a sign-label action with a proper
three-dimensional rotation representation.

## Explicit integer intertwiner

Order the seven nonzero F_2^3 points lexicographically:
001, 010, 011, 100, 101, 110, 111. Let P(g) be the induced 7-by-7
permutation matrix and let D(g) be the 3-by-3 signed-coordinate matrix
defined by (D(g)v)_i=(-1)^{t_i}v_{p(i)}.

The following integer matrix is an intertwiner:
A =
[  2,  2, -2 ]
[  2, -2,  2 ]
[  0,  0,  0 ]
[ -2,  2,  2 ]
[  0,  0,  0 ]
[  0,  0,  0 ]
[ -2, -2, -2 ]

For every one of the 24 group elements,
P(g)A = A D(g).
Moreover, every column sums to zero, so the image lies in 1^perp, and
A^T A = 16 I_3. Hence A/4 is an isometric embedding
R^3 -> 1^perp subset R^7, and its image is the unique standard-3 summand
(up to scalar, since the multiplicity is one).

This is an exact integer-matrix certificate. The script constructs the
group and checks the character multiplicities and all 24 intertwining
identities using integer arithmetic only.

## Geometric interpretation and limits

This supplies a concrete bridge from the T303e signed-coordinate panel-label
module to the centered Fano module. It is not a faithful embedding of the
full GL(3,2) into SO(3), and it does not identify the determinant-twisted
proper SO(3) representation with a Fano summand.

The bridge is conditional on using the signed-coordinate action D on the
panel labels. If a geometric construction requires the determinant-twisted
proper-rotation action, the character calculation gives an exact obstruction
to an equivariant map into this six-dimensional Fano module.

No physical spinor or actuator interpretation is claimed. The relation to
continuous Jitterbug motion remains open.

## Epistemic status

- EXACT_FINITE_CHARACTER_CERTIFICATE: V_Fano,6 = 1 ⊕ 2 ⊕ 3 under this S4.
- EXACT_INTEGER_MATRIX_CERTIFICATE: P(g)A=A D(g), A^T A=16I, and A has zero column sums.
- CONDITIONAL: identification of D with the geometric panel sign-label action.
- EXACT_OBSTRUCTION: the determinant-twisted 3' has multiplicity zero in V_Fano,6.
- OPEN: continuous-motion and physical spin/actuator interpretation.

## Reproduction

~~~bash
python -m unittest tests.test_t303m_s4_fano_frame_intertwiner -v
python scripts/audit_t303m_s4_fano_frame_intertwiner.py
~~~
