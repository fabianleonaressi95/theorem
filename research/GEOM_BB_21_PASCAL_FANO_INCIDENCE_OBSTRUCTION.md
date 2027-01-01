# GEOM-BB-21 — Pascal-to-Fano incidence obstruction and admissible bridge data

## 1. Question

GEOM-BB-20 supplies a fixed complex conic
\[
C:\ XZ-Y^2=0\subset\mathbb P^2_{\mathbb C}
\]
and an exact Pascal configuration from six distinct points on \(C\). The proposed next step is to relate this boundary incidence geometry to the Fano plane
\[
PG(2,2),
\]
whose automorphism group is \(GL(3,2)\cong PSL(2,7)\).

The first obligation is not to construct an attractive correspondence, but to test whether a pointwise incidence-preserving encoding of the six Pascal vertices can exist.

## 2. Pascal-side incidence constraint

A nonsingular projective conic over an algebraically closed field contains no three distinct collinear points: a line not contained in the conic intersects it in at most two points (counting multiplicity). Thus the six distinct vertices \(P_1,\ldots,P_6\) of a nondegenerate Pascal hexagon form a 6-cap: no three are collinear.

The three opposite-side intersections are a second, derived triple \(A,B,C\), collinear by Pascal's theorem. These are not additional points of the original six-point cap, and must not be conflated with its vertices.

## 3. Exact Fano obstruction

The Fano plane has seven points and seven lines, each line containing three points, and each pair of distinct points determines exactly one line.

Suppose six distinct Pascal vertices could be injected into the seven Fano points with collinearity both preserved and reflected strongly enough that no three source vertices became collinear. Every pair among the six images would determine a distinct Fano line: if two different pairs determined the same line, that line would contain at least three of the six images. Hence the six images would require
\[
\binom 62=15
\]
distinct Fano lines. But \(PG(2,2)\) has only seven. Contradiction.

Equivalently, every six-point subset of the Fano plane contains a collinear triple. Therefore its maximum cap has size at most four. The obstruction is purely combinatorial and does not depend on coordinates, a choice of conic equation, or the smoothing parameter \(u\).

**Conclusion (PROVED):** there is no injective map from the six vertices of a nondegenerate Pascal hexagon to Fano points that preserves the defining 6-cap incidence condition. In particular, the six Pascal vertices cannot be identified with six Fano points as a line-incidence-preserving configuration.

## 4. Exact finite audit

The companion audit constructs the seven nonzero vectors of \(\mathbb F_2^3\) as Fano points and the seven lines
\[
\{a,b,a+b\},\qquad a\ne b,\quad a,b\ne0.
\]
It checks:
1. there are exactly seven distinct lines;
2. every pair of distinct points lies on exactly one line;
3. all seven six-point subsets contain a Fano line;
4. no six-point subset is a cap;
5. the pair-count obstruction \(15>7\).

The audit uses only integer bit operations and exhaustive finite enumeration.

## 5. What the obstruction does not rule out

The no-go result is deliberately narrow. It does **not** rule out:
- a many-to-one map that forgets some of the six conic labels;
- a correspondence between derived Pascal objects (for example, the collinear triple \(A,B,C\)) and Fano flags or subconfigurations;
- a map from a larger configuration space, moduli space, or incidence algebra rather than from the six vertices themselves;
- a specialization over a finite field with a separately specified source conic and a separately specified map;
- a relation using oriented matroids, duality, polarity, or a bundle/cocycle, provided the map and its incidence behavior are stated explicitly.

A finite-field reduction is not automatic: the complex conic, its six generic points, and the Fano plane over \(\mathbb F_2\) are different objects. Any specialization must specify the field, the integral model, admissible points, treatment of characteristic two, and the induced map on incidences.

## 6. The next admissible bridge

The viable next question is therefore not “identify the six Pascal vertices with six Fano points”. It is:

**Can the Pascal-derived collinear triple, together with the six-vertex hexagon and its dual Brianchon data, be encoded as a typed Fano flag/cocycle datum without requiring an injective 6-cap in \(PG(2,2)\)?**

A candidate must provide:
1. a domain of geometric objects (vertices, sides, opposite-side intersections, tangent lines, or flags);
2. a codomain of Fano points/lines/flags or a specified representation module;
3. explicit maps on objects and incidences;
4. a proof of equivariance for the claimed subgroup/action (do not assume the full \(GL(3,2)\) acts on a generic complex Pascal hexagon);
5. compatibility with the local \(S_4\) cocycles and determinant/orientation line of GEOM-BB-18/19;
6. only after these steps, a map into the two Q6 Majorana channels and its transport law.

The \(S_4\) stabilizer data in T306 is local and depends on a chosen section/orientation datum. It must not be promoted to a canonical global action on the complex conic without proof.

## 7. Epistemic status

- **PROVED:** a nonsingular conic has no three distinct collinear points; every six-point subset of the Fano plane contains a line; no incidence-preserving injection of a Pascal 6-cap into \(PG(2,2)\) exists.
- **EXACT_CERTIFICATE:** exhaustive enumeration of all seven six-point subsets and all seven Fano lines, with pair-uniqueness checks.
- **OPEN:** any non-injective, derived-object, flag, dual, moduli, or bundle-valued Pascal–Fano correspondence; equivariance under \(GL(3,2)\) or local \(S_4\); transport to Q6/Majorana.
- **CONDITIONAL:** any finite-field specialization, pending an explicit integral model and map.

No new physical interpretation, BBGN torsion identification, Lorentz action, or CSS-code symmetry is claimed.

## 8. Reproducibility

From the repository root:

\`\`\`sh
python scripts/audit_geom_bb_21_pascal_fano_obstruction.py
python -m unittest discover -s tests -p 'test_geom_bb_21_pascal_fano_obstruction.py' -v
\`\`\`
