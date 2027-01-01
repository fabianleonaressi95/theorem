# GEOM-BB-26 — Eye exchange, the tetrahedral involution, and the Majorana Spin/Pin lift

## 1. Question

GEOM-BB-25 derives the eye exchange on the oriented binocular frame and on a frame-based tetrahedral completion. GEOM-BB-23 defines two Majorana channels and their relative complex structure. The present dossier asks whether these are literally the same exchange action, or whether an orientation correction and a nontrivial lift are required.

The answer is precise: the binocular tetrahedral exchange is an order-two rotation in SO(3); the plain exchange of the two Majorana triples is an orientation-reversing involution in O(6); its orientation-preserving correction is an order-four element of SO(6), whose square is -I_6. On the relative complex-structure family, this corrected exchange induces an involution.

## 2. The tetrahedral eye exchange in the T306 standard module

Use the GEOM-BB-24 isometric embedding O:R^3 -> W, where W is the standard S4 module in R^4 and
O=(1/6)[[5,-1,-1],[-1,5,-1],[-1,-1,5],[-3,-3,-3]].

The eye exchange on the tetrahedral vertices is the double transposition p=(13)(24). It is even, so the sign twist in the T306 representation does not change it. In the O-frame its 3x3 matrix is
M=O^T P_p O
=(1/9)[[-1,-4,8],[-4,-7,-4],[8,-4,-1]].

Exact identities:
M^T M=I_3, det(M)=+1, M^2=I_3, tr(M)=-1.
Thus M is a pi rotation, with eigenvalues (1,-1,-1). It is conjugate in SO(3) to the binocular-frame matrix Q_bino=diag(-1,1,-1). This is the concrete T306-coordinate representative of the geometric double transposition.

On the two Majorana triplets the diagonal action is
D_M=diag(M,M) in SO(6).
It has D_M^2=I_6 and preserves the reference complex structure J_I. This is an honest order-two action on the six-dimensional Majorana vector space.

## 3. Two different exchanges of the Majorana channels

Write the ordered Majorana vector as (gamma_L,gamma_R) in R^3 direct-sum R^3.

### 3.1 Plain channel swap

The unoriented swap is
S_0=[[0,I_3],[I_3,0]].
It satisfies S_0^2=I_6 but det(S_0)=(-1)^3=-1. It is in O(6)\SO(6), so it has no Spin(6) lift; its natural Clifford lift belongs to a Pin group. It reverses the chosen six-dimensional orientation.

### 3.2 Orientation-compensated channel swap

The oriented exchange used in GEOM-BB-18/23 is
S=[[0,I_3],[-I_3,0]].
It satisfies det(S)=+1 and S^2=-I_6. Hence S has order four on the Majorana vector space, although its induced action on unoriented channel labels is an exchange of order two.

The minus sign is not decorative: it compensates the orientation reversal of the plain three-plus-three channel swap. This is why the oriented exchange lies in SO(6), whereas S_0 lies in the other component of O(6).

## 4. Relative complex structure: where the order-two action appears

For Q in O(3), define
J_Q=[[0,-Q^T],[Q,0]], so J_Q^2=-I_6.

Direct block multiplication gives
S J_Q S^{-1}=J_{Q^T}=J_{Q^{-1}}.
Thus the corrected Majorana exchange acts on the relative-frame parameter by
Q -> Q^{-1}, an involution.

For the plain swap one instead obtains
S_0 J_Q S_0^{-1}=-J_{Q^T}.
In particular, at Q=I the plain swap reverses the chosen complex structure, while the orientation-compensated swap preserves it.

For Q=I, J_I=[[0,-I],[I,0]] and S=-J_I. Therefore the oriented exchange is a quarter-turn in each of the three paired Majorana planes and commutes with the reference complex structure. In annihilation-mode coordinates c_j=(gamma_j+i gamma_{j+3})/2 it acts as c -> -i c, whereas S_0 acts as c -> i c^dagger (particle-hole exchange, up to the stated convention).

This separates three notions that must not be conflated:
1. swapping the eye labels;
2. swapping the two real Majorana triples;
3. preserving the chosen complex orientation of the three fermionic modes.

## 5. Spin lift and fermion parity

Since S is in SO(6), it has two lifts to Spin(6). Since S^2=-I_6, the square of either lift is a lift of -I_6, not the identity. In the Euclidean Clifford algebra Cl_6, the volume element
omega=gamma_1 gamma_2 gamma_3 gamma_4 gamma_5 gamma_6
acts by conjugation as gamma_a -> -gamma_a and satisfies omega^2=-1.

With the parity convention already used in the Q6 Majorana dossier,
P_f=i^3 omega=-i omega,
so omega=i P_f. Consequently the square of a Spin lift of S is ±omega=±i P_f, with the sign depending on the chosen lift/convention. The adjoint action of this square is precisely total Majorana sign reversal.

This is the correct central-extension statement. It would be inaccurate to say that the oriented lift is an ordinary order-two operator on the Majorana vector space. A phase convention for a Fock-space implementer can change its displayed scalar phase, but cannot change the underlying Spin covering and its central element.

The Pin/Spin distinction is standard: Spin double-covers SO, while Pin is needed to lift orientation-reversing orthogonal transformations. See the references below.

## 6. Comparison: geometric C2 versus Majorana lift

The binocular tetrahedral exchange p=(13)(24) is an order-two element in A4. Its T306 standard-module matrix M is an order-two rotation. The diagonal Majorana action D_M=diag(M,M) is also order two and preserves J_I.

The channel exchange S is a different operation: it interchanges the two three-dimensional Majorana summands and compensates orientation. It has order four on R^6 and induces Q -> Q^{-1} on the relative-frame space. Therefore the data presently establish:
- a geometric C2 acting on the tetrahedral frame;
- a diagonal C2 action D_M on the two Majorana channels;
- an orientation-compensated channel exchange S whose square is -I_6 and whose induced action on Q is C2.

A natural candidate, once the same T306 frame identification O is used on both channels, is the product
E_0=D_M S_0=[[0,M],[M,0]].
It satisfies E_0^2=I_6 and det(E_0)=-1: it is an involutive Pin-type lift of the eye exchange on the two channels. Its orientation-compensated version
E=D_M S=[[0,M],[-M,0]]
satisfies E^2=-I_6 and det(E)=+1. Moreover,
E_0 J_Q E_0^{-1}=-J_{M Q^T M^{-1}},
E J_Q E^{-1}=J_{M Q^T M^{-1}}.
For Q=I, E_0 reverses J_I while E preserves it. Since M=M^{-1}=M^T, the induced map Q -> M Q^T M is an involution. Thus the geometry supplies a concrete candidate C2 action on the channel-pair data; choosing the Pin-type or Spin-type lift amounts to deciding whether the binocular exchange preserves or reverses the chosen complex orientation.

The remaining identification is physiological/geometric rather than matrix-theoretic: we still need to justify that the same T306 frame transport M acts on each Majorana channel when the eyes are exchanged, and whether the physical observer selects the Pin-type or orientation-compensated Spin-type lift.

## 7. Exact finite audit

The companion audit uses rational/integer arithmetic and verifies:
1. M is orthogonal, has determinant +1, squares to identity and trace -1;
2. the eye-frame matrix diag(-1,1,-1) has the same rotation type;
3. D_M is an order-two element of SO(6);
4. S_0 is an orientation-reversing involution;
5. S is an orientation-preserving order-four element with S^2=-I_6;
6. for every signed permutation Q in O(3), S J_Q S^{-1}=J_{Q^T} and S_0 J_Q S_0^{-1}=-J_{Q^T};
7. both induced maps Q -> Q^T and Q -> Q^T (with the additional complex-structure sign for S_0) are involutive on the parameter family.

The updated companion audit also checks the combined candidates E_0=D_M S_0 and E=D_M S, including their squares, orientation signs and action on the reference complex structure J_I. This is an exact matrix certificate. The Spin-lift statement follows from the standard Clifford volume-element calculation; the script does not claim a new physical implementation or a protected CSS logical gate.

## 8. Epistemic status

- **PROVED:** the geometric double transposition has the exact T306 matrix M above, an SO(3) pi-rotation.
- **PROVED:** D_M=diag(M,M) is an order-two SO(6) action preserving J_I.
- **PROVED:** S_0^2=I and det(S_0)=-1; S^2=-I_6 and det(S)=+1.
- **PROVED:** S sends J_Q to J_{Q^{-1}}; S_0 sends J_Q to -J_{Q^{-1}}.
- **PROVED:** the Spin lift of S squares to a lift of -I_6, represented by ±omega=±iP_f in the stated convention.
- **EXACT_CERTIFICATE:** rational/integer audit over all 48 signed permutation matrices Q.
- **OPEN:** which Majorana operation is the physical image of binocular eye exchange; canonical ocular-to-Majorana channel identification; bundle cocycle; CSS zero-syndrome preservation; BBGN torsion coupling.

## 9. References

1. M. Hansard and R. Horaud, “Cyclopean geometry of binocular vision,” *JOSA A* 25(9) (2008), 2357–2369, DOI: 10.1364/JOSAA.25.002357. Binocular coordination, epipolar geometry and cyclopean representation. [PubMed record](https://pubmed.ncbi.nlm.nih.gov/18758564/).
2. J. M. Figueroa-O'Farrill, *Majorana Spinors*, lecture notes, sections on Clifford algebra parity and Spin/Pin groups. [Lecture notes](https://webhomes.maths.ed.ac.uk/~jmf/Teaching/Lectures/Majorana.pdf).
3. “Real Clifford Algebras and Their Spinors for Relativistic Fermions,” discussion of Pin and Spin as double covers of O and SO and the adjoint Clifford action. [arXiv/inspire-hosted text](https://inspirehep.net/files/07bf4506d7165859d0a80015b2341f98).
4. Standard Spin/Pin covering theory: Spin is the double cover of SO; Pin is required to lift all of O, including orientation-reversing transformations.

The vision literature motivates the geometric two-view setting; it does not assert the proposed Majorana correspondence. The latter is the mathematical problem isolated here.


## 10. Combined geometric/channel exchange (explicit refinement)

Using the same T306 matrix M in both channels, define
E_0=D_M S_0 and E=D_M S. These are not arbitrary new generators: they are the direct composition of the geometrically derived frame rotation and the corresponding channel exchange. Exact identities are
E_0^2=I_6, det(E_0)=-1; E^2=-I_6, det(E)=+1,
E_0 J_Q E_0^{-1}=-J_{M Q^T M^{-1}},
E J_Q E^{-1}=J_{M Q^T M^{-1}}.
For Q=I, the first reverses the complex structure and the second preserves it. The two lifts therefore encode the two possible orientation conventions for the channel exchange. The choice is not fixed by the SO(3) tetrahedral rotation alone.
