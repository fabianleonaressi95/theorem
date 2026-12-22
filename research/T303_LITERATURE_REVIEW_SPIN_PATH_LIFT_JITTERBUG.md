# T303 literature review — Spin covers, path lifting, half-turn branches, and Jitterbug motion

This note separates established mathematics from the project's own numerical construction. Bibliographic metadata and the relevant claims were checked against publisher, institutional, or author-hosted records on 2026-12-22.

## A. Spin(3) as the double cover of SO(3)

**Jean Gallier**, *Clifford Algebras, Clifford Groups, and a Generalization of the Quaternions: The Pin and Spin Groups*, University of Pennsylvania lecture notes, January 31, 2012.

- Institutional PDF: https://www.cis.upenn.edu/~cis6100/clifford.pdf
- Relevant material: unit quaternions / SU(2) act on \(\mathbb R^3\); the homomorphism \(\operatorname{Spin}(3)\simeq SU(2)\to SO(3)\) is surjective with kernel \(\{+1,-1\}\); the notes state the path-lifting property for covering maps (Proposition 1.19).
- Relevance: this is the exact topological theorem behind T303d. A continuous path in \(SO(3)\), with a selected starting lift, has a unique continuous lift to \(S^3\cong\operatorname{Spin}(3)\).

**Jean Gallier**, *Topology of Lie Groups and Characteristic Classes* / course notes, University of Pennsylvania, section on covering maps (PDF source used in T303 literature audit):
https://www.cis.upenn.edu/~cis6100/cis610-18-sl9.pdf
- The notes state \(\pi_1(SO(3))\cong\mathbb Z/2\mathbb Z\) and identify \(SU(2)\) as the universal cover. Used as a second institutional reference for the topology.

## B. Why pointwise quaternion selection fails at 180 degrees

**Christopher G. Mayhew, Ricardo G. Sanfelice, Andrew R. Teel**, “On Path-Lifting Mechanisms and Unwinding in Quaternion-Based Attitude Control,” *IEEE Transactions on Automatic Control* 58(5), 1179–1191 (2013). DOI: https://doi.org/10.1109/TAC.2012.2235731

- Author/institution publication page: https://hybrid.soe.ucsc.edu/biblio/2013/path-lifting-mechanisms-and-unwinding-quaternion-based-attitude-control
- Open institutional record: https://escholarship.org/uc/item/55t9r8b7
- The paper explicitly distinguishes memoryless quaternion selection (for example, forcing a positive scalar component) from dynamic/path-lifting mechanisms. It explains that a memoryless choice has a limited injective domain and becomes discontinuous globally, and proposes a hybrid-dynamic algorithm to lift attitude paths smoothly.
- Relevance: this is directly aligned with the T303b/T303c issue. It supports the methodological decision to continue a chosen lift along the path rather than reselect the principal quaternion independently at each parameter value.

**Yi Zhou, Connelly Barnes, Jingwan Lu, Jimei Yang, Hao Li**, “On the Continuity of Rotation Representations in Neural Networks,” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition* (CVPR), 2019.
- Open paper: https://openaccess.thecvf.com/content_CVPR_2019/papers/Zhou_On_the_Continuity_of_Rotation_Representations_in_Neural_Networks_CVPR_2019_paper.pdf
- The authors analyze discontinuity of common 3D rotation representations, including quaternion and axis-angle representations, and identify the 180-degree locus as a problematic set for particular global representative choices.
- Relevance: corroborates the branch issue. It does not say that a continuous path cannot be lifted; it concerns a globally continuous single-valued representation/selection on the rotation space.

## C. Jitterbug kinematics and geometric motion

**H. F. Verheyen**, “The complete set of Jitterbug transformers and the analysis of their motion,” *Computers & Mathematics with Applications* 17(1–3), 203–250 (1989). DOI: https://doi.org/10.1016/0898-1221(89)90160-0

- Publisher page: https://www.sciencedirect.com/science/article/pii/0898122189901600
- MaRDI mathematical research data portal: https://portal.mardi4nfdi.de/wiki/The_complete_set_of_Jitterbug_transformers_and_the_analysis_of_their_motion
- The paper defines Jitterbug-like transformers in terms of symmetry groups, classifies families of such structures, and discusses the motion of the Fuller Jitterbug. Its introduction describes the eight congruent triangles and the cuboctahedron–octahedron transformation.
- Relevance: supplies historical and mathematical context for the mechanism. It does not establish the T303 panel-frame quaternion products or the Q6/Fano identification; those remain project-specific claims to prove/audit.

**Robert W. Gray**, “The Jitterbug Motion,” online technical note, 2002:
https://www.rwgrayprojects.com/rbfnotes/polyhed/jitterbug/paper01/jbCurve.html
- The note develops equations for the motion of a triangle and vertex in the Jitterbug and describes the cuboctahedron-to-octahedron motion.
- Relevance: a supplementary kinematic reference, not a peer-reviewed proof of the T303 spin results.

## D. What the literature does and does not validate

| Claim | Literature status | T303 status |
|---|---|---|
| \(S^3\cong\operatorname{Spin}(3)\to SO(3)\) is a double cover | Standard theorem; Gallier | Exact framework |
| A path has a unique lift once its initial lift is fixed | Covering-space path-lifting theorem; Gallier, Proposition 1.19 | Exact theorem applied to each relative-frame path |
| Positive-scalar / principal quaternion selection is globally discontinuous near the half-turn locus | Mayhew–Sanfelice–Teel; Zhou et al. | Matches T303b branch behavior |
| Jitterbug has a mathematically studied symmetry and motion theory | Verheyen; Gray | Context for the numerical panel-frame field |
| T303 four-cycle Spin signs | Not found as an established result in these sources | Must be independently audited; based on an explicit initial gauge |
| Identification of parity tetrahedra with Q6's two seven-point Fano channels | Not established by these sources | OPEN |
| A physical spinor/actuator interpretation or \(\pi/8\) increment | Not established by these sources | OPEN |

## Bibliographic conclusion

The literature strongly supports the **methodological correction** in T303d: use path lifting with a declared initial quaternion, rather than a memoryless principal-quaternion rule at each sample. It does not validate the project's numerical sign outputs, the proposed Fano-channel correspondence, or a physical spin interpretation. Those are distinct claims and must remain separately tested.
