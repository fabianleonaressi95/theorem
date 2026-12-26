# Tree Grid–Kristall: equivariant transport and holonomy

**Repository:** `fabianleonaressi95/theorem`  
**Branch:** `research/krystal-spiral-12-tree-grid-axiomatization`  
**Related PR:** [#1967](https://github.com/fabianleonaressi95/theorem/pull/1967)  
**Epistemic status:** exact abstract theorems under stated hypotheses; application to the canonical 12 Tree Grid remains OPEN.

---

## 1. Purpose

We want a precise criterion for when geometric transformations attached to Tree Grid edges respect the combinatorial symmetries of the graph.

There are two logically distinct requirements:

1. **Equivariance:** graph symmetries transport edge operators consistently.
2. **Path independence:** different paths with the same endpoints induce the same geometric transport.

Equivariance does not imply path independence. The second requirement is controlled by holonomy around cycles.

## 2. Abstract setting

Let (X=(V,E)) be a directed graph. Let a group (G) act on (X), preserving incidence and edge orientation (or, if orientations are reversed, include the corresponding inverse-operator convention explicitly).

Let (W) be a real vector space and let
[
ho:Glongrightarrow operatorname{GL}(W)
]
be a linear representation. For each directed edge (ein E), assign an invertible affine map
[
K_e:W	o W.
]
Write (operatorname{Aff}(W)) for the group of invertible affine maps of (W).

The edge assignment is **equivariant** when
[
oxed{K_{g e}=ho(g),K_e,ho(g)^{-1}}
	ag{E}
]
for every (gin G) and (ein E).

This is the exact compatibility condition: applying the graph symmetry and then the edge transport agrees with conjugating the transport by the geometric symmetry.

## 3. Stabilizer criterion: when an equivariant assignment is well-defined

Suppose we choose one representative (e_0) from each (G)-orbit of edges and attempt to define all other operators by
[
K_{g e_0}:=ho(g)K_{e_0}ho(g)^{-1}.
]

This definition is independent of the choice of (g) if and only if
[
oxed{ho(h)K_{e_0}ho(h)^{-1}=K_{e_0}
quad	ext{for every }hinoperatorname{Stab}_G(e_0).}
	ag{S}
]

### Proof

If (g_1e_0=g_2e_0), then (h=g_2^{-1}g_1) belongs to the stabilizer of (e_0). The two proposed definitions agree exactly when
[
ho(g_1)K_{e_0}ho(g_1)^{-1}
=
ho(g_2)K_{e_0}ho(g_2)^{-1},
]
which, after conjugating by (ho(g_2)^{-1}) and (ho(g_2)), is equivalent to
[
ho(h)K_{e_0}ho(h)^{-1}=K_{e_0}.
]
Conversely, this stabilizer condition makes the definition independent of the representative (g). (square)

**Consequence.** It is not enough to prescribe one operator per edge orbit. The representative operator must commute with the geometric action of its edge stabilizer.

## 4. Path transport theorem

A directed path
[
p=(e_1,e_2,ldots,e_n)
]
has transport
[
K_p:=K_{e_n}circcdotscirc K_{e_2}circ K_{e_1}.
]
For the empty path, (K_arnothing=operatorname{id}_W).

### Theorem 1 — Equivariance of path transport

If the edge assignment satisfies (E), then
[
oxed{K_{g p}=ho(g)K_pho(g)^{-1}}
]
for every path (p) and every (gin G).

Equivalently, for every (xin W),
[
oxed{K_{g p}(ho(g)x)=ho(g)K_p(x).}
]

### Proof

Induction on the path length. For a path of length zero the identity is immediate. Suppose it holds for a path (p), and append an edge (e). With the stated composition convention,
[
K_{p e}=K_ecirc K_p.
]
Then
[
egin{aligned}
K_{g(p e)}
&=K_{g e}circ K_{g p}\
&=(ho(g)K_eho(g)^{-1})
  (ho(g)K_pho(g)^{-1})\
&=ho(g)(K_eK_p)ho(g)^{-1}\
&=ho(g)K_{p e}ho(g)^{-1}.
end{aligned}
]
This completes the induction. (square)

**Interpretation.** The symmetry is preserved not only edge by edge but along every finite branch of the Tree Grid.

## 5. Holonomy and path independence

Let (p,q) be two directed paths with the same initial and terminal vertices. Their transports need not agree.

Define the loop transport (holonomy) of a closed path (c) by (K_c), using inverse operators when traversing an edge against its chosen orientation.

### Theorem 2 — Criterion for path independence

On a connected graph, the transport from a fixed root to each vertex is independent of the chosen path if and only if every closed path has identity transport:
[
oxed{K_c=operatorname{id}_W
quad	ext{for every closed path }c.}
	ag{H}
]

### Proof

If path transport is independent of the chosen path, a path followed by its reverse has identity transport, and any closed path based at a vertex has the same transport as the empty path. Hence (H).

Conversely, let (p,q) have the same endpoints. The concatenation (pcdot q^{-1}) is closed. Its transport is (K_{q}^{-1}K_p). If it is the identity, then (K_p=K_q). (square)

For a tree (connected and acyclic), there is a unique simple path between any two vertices. Thus path independence for root-to-vertex transport is automatic once the edge maps are assigned. For a graph with cycles, it is an additional flatness/zero-holonomy condition.

**Important distinction:** equivariance (E) says that symmetries preserve transport; flatness (H) says that transport does not depend on the route. Neither condition implies the other in general.

## 6. Combined compatibility theorem

### Theorem 3 — Equivariant flat Tree Grid transport

Assume:

1. (G) acts on the directed graph (X);
2. (ho:G	ooperatorname{GL}(W)) is a representation;
3. each edge (e) is assigned an invertible affine map (K_e);
4. edge assignments satisfy equivariance (E);
5. every closed path has identity holonomy (H).

Then:

- path transport is independent of the path between fixed endpoints;
- the induced transport between vertices is (G)-equivariant;
- any root-based geometric realization obtained by transporting a root point is compatible with the (G)-action.

More precisely, if (x_v) is obtained from a root value (x_o) by transport along a path (p:o	o v), then the value is well-defined, and for every (gin G),
[
x_{g v}=ho(g)x_v
]
provided the root data are compatible (in particular, if the root is fixed by (g), require (ho(g)x_o=x_o); otherwise transform the root together with its image).

### Proof

Path independence follows from Theorem 2. Equivariance of the resulting transport follows from Theorem 1. Applying Theorem 1 to a root-to-(v) path gives the stated relation whenever the initial root datum is equivariant. (square)

## 7. Specialization to Kristall similarities

For (W=mathbb R^2), let
[
K_e(x)=lambda_e R_{	heta_e}x+b_e,
qquad lambda_e>0.
]
If the geometric representation is also by similarities
[
ho(g)(x)=a_gR_{phi_g}x+c_g,
]
then the compatibility law remains the conjugation identity (E). It is safer to use the affine-map equation than to compare angles alone, because translations and orientation reversals also affect conjugation.

For a centered model with (b_e=c_g=0), rotations commute with positive scalar dilations, but this does not remove the need to check the group action on edge labels. If a symmetry reverses an edge, the correct convention is
[
K_{g(e^{-1})}=K_{g e}^{-1}.
]

### The two Kristall generators

For
[
K_+=sqrt2R_{pi/4},qquad K_-=sqrt2R_{-pi/4},
]
we have exactly
[
K_+K_-=K_-K_+=2I,
]
[
K_+^2=2R_{pi/2},qquad K_-^2=2R_{-pi/2},
]
[
K_+^8=K_-^8=16I.
]
These identities alone do not prove that the assignment is equivariant on the 12 Tree Grid: the action of each graph symmetry on the oriented edge set and its representation (ho) must first be specified.

## 8. What this says about the 12 Tree Grid and Lotus

The next data required for a canonical application are:

1. the twelve center labels plus the distinguished central point;
2. the exact directed edge list;
3. the action of the proposed symmetry group on vertices and oriented edges;
4. the matrices (or affine maps) (ho(g));
5. the edge-operator assignment (emapsto K_e);
6. the cycle basis and holonomy of its cycles.

Only after these data are fixed can we test (E), (S), and (H). The Lotus configuration can then be tested as a geometric realization of the same incidence structure, rather than identified from visual resemblance.

## 9. Lean formalization boundary

The abstract core can be formalized independently of the still-unknown 12 Tree Grid coordinates:

- a group action on vertices/edges;
- a representation into invertible linear maps;
- an edge assignment into invertible affine maps;
- equivariance of the edge assignment;
- recursively defined path transport;
- induction proving equivariance of path transport.

The flatness theorem requires a path datatype with reversal and composition, together with a proof that reverse-edge transport is the inverse. It should be a separate theorem from equivariance.

No Lean compilation is claimed by this research note. The canonical 12 Tree Grid application remains **OPEN** until its edge list, symmetry action, and geometric representation are supplied and checked.

---

## 10. Status

- **PROVED (abstract):** stabilizer criterion for well-defined equivariant edge assignments.
- **PROVED (abstract):** equivariance of transport along every finite path.
- **PROVED (abstract):** path independence iff all closed-path holonomies are identities.
- **PROVED (conditional):** combined equivariant-flat realization under the listed hypotheses.
- **OPEN:** verification of the hypotheses for the canonical 12 Tree Grid.
- **OPEN:** identification of the Lotus of Life as a realization of that same incidence structure.
- **NOT CLAIMED:** Lean compilation, CI success, or canonical geometric coordinates.
