# Q6: complete fundamental-group presentation and reproducibility dossier
## Technical review package for Derek Holt

**Date:** 8 December 2026  
**Repository:** \`fabianleonaressi95/theorem\`  
**Review branch:** \`research/q6-derek-holt-presentation-review-2026-12-08\`  
**Purpose:** provide Derek with the mathematical definition, complete finite presentation, full GAP construction, an independent Python incidence/presentation audit, expected outputs, and precise questions for computational group theory.

> **Scope warning.** This dossier concerns the canonical cubical 2-skeleton of the standard six-dimensional cube. It does not assert that the three numbers 64, 192 and 240 alone determine the fundamental group of any 2-complex with those cell counts. The identification of the Q6 incidence data with the standard cubical 6-cube must be checked against the repository's canonical edge and face ordering before this theorem is transferred to a differently defined Q6 complex.

---

## 1. Executive summary

Let \(X=[0,1]^6\) be the standard cubical 6-cube, with its full cubical cell structure, and let \(X^{(2)}\) denote its 2-skeleton. Its \(f\)-vector is

\[
(f_0,f_1,f_2,f_3,f_4,f_5,f_6)
=(64,192,240,160,60,12,1).
\]

The object under consideration has:

- 64 vertices;
- 192 unoriented 1-cells (each has two orientations);
- 240 square 2-cells.

The 1-skeleton is the six-dimensional hypercube graph. It is connected, and its fundamental group is free of rank

\[
192-64+1=129.
\]

A spanning tree therefore gives a presentation with 129 generators. Each of the 240 square faces contributes one boundary relator.

The exact topological result is

\[
\boxed{\pi_1(X^{(2)})=1.}
\]

The proof is short and does not require a computer: the full cube \(X\) is contractible, and attaching cells of dimension at least three does not change the fundamental group. Since \(X\) is obtained from \(X^{(2)}\) by attaching cells of dimensions 3 through 6, the inclusion induces an isomorphism

\[
\pi_1(X^{(2)})\cong\pi_1(X)=1.
\]

The computational package has a different purpose: it makes the cellular presentation explicit and auditable. The GAP script constructs the 129-generator / 240-relator presentation and checks the cell and incidence counts. The Python script independently reconstructs the cubical graph, spanning tree, square boundaries and signed generator words. Neither script is represented as a machine-generated proof of triviality. No GAP Tietze trace or KBMAG certificate is claimed at this stage.

## 2. Three objects that must not be conflated

There are three distinct algebraic objects.

### 2.1 The vertex-translation group

The group

\[
(\mathbb Z/2\mathbb Z)^6
\]

acts simply transitively on the 64 vertices by coordinatewise bit flips. It is a symmetry/action group of the vertex set and graph. It is not the fundamental group of the graph or of the square-filled 2-skeleton.

### 2.2 The fundamental group of the graph

For a connected graph with \(V\) vertices and \(E\) unoriented edges, the fundamental group is free of rank \(E-V+1\). Hence

\[
\pi_1(X^{(1)})\cong F_{129}.
\]

The 129 generators are represented by non-tree edges after choosing a spanning tree and collapsing that tree.

### 2.3 The fundamental group after filling the squares

Attaching each square face kills the corresponding face-boundary loop. The resulting group is the fundamental group of the 2-complex:

\[
\pi_1(X^{(2)})
=
\langle x_1,\ldots,x_{129}\mid r_1,\ldots,r_{240}\rangle.
\]

For the standard cubical 2-skeleton this group is trivial, by the topological argument in Section 1.

**No relations \(x_i^2=1\) are imposed.** Such relations would define a different quotient and would incorrectly conflate edge-loop generators with coordinate translations.

## 3. Canonical combinatorial model

Label vertices by integers \(v\in\{0,\ldots,63\}\), using the six binary digits as coordinates. Coordinate \(i\) is the bit of weight \(2^i\), with \(i=0,\ldots,5\).

An unoriented edge in direction \(i\) is the pair

\[
\{v,v+2^i\},
\]

where bit \(i\) of \(v\) is zero. There are \(6\cdot 2^5=192\) such edges.

A square face in directions \(i<j\) is specified by a vertex \(v\) whose bits \(i\) and \(j\) are both zero. Its oriented boundary is

\[
v\longrightarrow v+2^i
\longrightarrow v+2^i+2^j
\longrightarrow v+2^j
\longrightarrow v.
\]

There are \(\binom 62 2^4=15\cdot16=240\) square faces.

The complete higher-dimensional cube has 160 three-cells, 60 four-cells, 12 five-cells and one six-cell. These higher cells are used in the topological proof of simple connectivity; they are not generators or relators in the 2-skeleton presentation.

## 4. Spanning tree and generator convention

Choose vertex \(0\) as root. For every nonzero vertex \(v\), define its parent by removing its highest nonzero bit:

\[
p(v)=v-2^{\lfloor\log_2 v\rfloor}.
\]

The 63 edges \(\{p(v),v\}\) form a spanning tree \(T\). The remaining

\[
192-63=129
\]

edges are assigned generators \(x_1,\ldots,x_{129}\), in lexicographic order by coordinate direction and then by lower endpoint, as implemented in the scripts.

For an oriented edge traversal \(u\to v\):

- if \(\{u,v\}\in T\), its contribution is the identity;
- if it is a non-tree edge oriented in the chosen positive direction, its contribution is \(x_k\);
- if it is traversed in the reverse direction, its contribution is \(x_k^{-1}\).

Collapsing the spanning tree identifies the graph with a wedge of 129 circles. The 240 square boundaries then give the relators \(r_F\).

The order of generators is a reproducibility convention, not a topological invariant. Two correct implementations may produce different-looking presentations if they choose different spanning trees or generator orderings. They should nevertheless describe isomorphic groups.

## 5. Full GAP script

Canonical source file:

\`computations/q6_fundamental_group_presentation.g\`

Run from the repository root:

\`\`\`bash
gap -q < computations/q6_fundamental_group_presentation.g
\`\`\`

Complete script:

\`\`\`gap
# Q6: construct the cellular pi_1 presentation of the square-filled 6-cube.
#
# Vertices are integers 0..63; bit i is coordinate i.
# Root: 0.
# Tree: remove the highest nonzero bit of each nonzero vertex.
# Non-tree edges give 129 free generators.
# The 240 coordinate squares give the face-boundary relators.
#
# IMPORTANT:
#   - No relations x_i^2 = 1 are imposed.
#   - This script constructs the presentation and checks its counts.
#   - It does not claim a Tietze simplification certificate.
#   - pi_1(X^(2)) = 1 is proved topologically because the full cube
#     is contractible and cells of dimension >= 3 do not change pi_1.

F := FreeGroup(129);
x := GeneratorsOfGroup(F);

# Enumerate non-tree edges in deterministic order:
# coordinate i first, then lower endpoint v.
# An edge {v,v+2^i} is a tree edge precisely when v < 2^i.
nonTreeEdges := [];
for i in [0..5] do
  for v in [0..63] do
    if QuoInt(v, 2^i) mod 2 = 0 and v >= 2^i then
      Add(nonTreeEdges, [v, v + 2^i]);
    fi;
  od;
od;

if Length(nonTreeEdges) <> 129 then
  Error("Expected 129 non-tree edges");
fi;

# Convert an oriented edge traversal u -> v to a word in F.
EdgeWord := function(u, v)
  local lo, hi, d, i, k;

  if AbsInt(u - v) = 0 then
    Error("A cubical edge must have distinct endpoints");
  fi;

  if u < v then
    lo := u;
    hi := v;
  else
    lo := v;
    hi := u;
  fi;

  d := hi - lo;
  i := LogInt(d, 2);

  if 2^i <> d then
    Error("Endpoints do not differ in exactly one coordinate");
  fi;

  # Tree edge: its generator is killed by collapsing the tree.
  if lo < 2^i then
    return One(F);
  fi;

  k := Position(nonTreeEdges, [lo, hi]);
  if k = fail then
    Error("Non-tree edge not found");
  fi;

  if u < v then
    return x[k];
  else
    return x[k]^-1;
  fi;
end;

# Enumerate every square exactly once:
# choose i<j and a base vertex whose i- and j-bits are zero.
rels := [];
squareKeys := [];

for i in [0..5] do
  for j in [i+1..5] do
    for v in [0..63] do
      if QuoInt(v, 2^i) mod 2 = 0
         and QuoInt(v, 2^j) mod 2 = 0 then

        Add(squareKeys, [i, j, v]);

        Add(rels,
          EdgeWord(v, v + 2^i) *
          EdgeWord(v + 2^i, v + 2^i + 2^j) *
          EdgeWord(v + 2^i + 2^j, v + 2^j) *
          EdgeWord(v + 2^j, v)
        );
      fi;
    od;
  od;
od;

if Length(rels) <> 240 then
  Error("Expected 240 square-face relators");
fi;

if Length(Set(squareKeys)) <> 240 then
  Error("Duplicate square-face key detected");
fi;

G := F / rels;

Print("Q6 square-filled 2-skeleton presentation\n");
Print("Vertices: 64\n");
Print("Unoriented edges: 192\n");
Print("Tree edges: 63\n");
Print("Non-tree generators: ", Length(x), "\n");
Print("Square faces / relators: ", Length(rels), "\n");
Print("Presentation object constructed: ", IsFpGroup(G), "\n");
Print("No involution relations x_i^2=1 were imposed.\n");
Print("Topological theorem: pi_1(X^(2)) = 1 for the standard cubical 6-cube.\n");
Print("No Tietze or KBMAG certificate is claimed by this script.\n");

QUIT;
\`\`\`

### Expected GAP output

The exact formatting of the Boolean value may depend on the GAP version, but the numerical lines should report:

\`\`\`text
Q6 square-filled 2-skeleton presentation
Vertices: 64
Unoriented edges: 192
Tree edges: 63
Non-tree generators: 129
Square faces / relators: 240
...
No involution relations x_i^2=1 were imposed.
Topological theorem: pi_1(X^(2)) = 1 for the standard cubical 6-cube.
No Tietze or KBMAG certificate is claimed by this script.
\`\`\`

The expected output above is a specification, not a claim that the script has been executed in a recorded GAP environment in this review task. A reproducibility record should add the GAP version, operating system, command, exit code and unedited stdout.

## 6. Independent Python audit script

Canonical source file:

\`computations/q6_fundamental_group_audit.py\`

This script uses only the Python standard library. It independently enumerates the 192 edges, constructs the spanning tree, enumerates all 240 square faces, builds each signed relator word, and checks the local incidence counts. It does not call GAP and does not attempt to decide whether an arbitrary finitely presented group is trivial.

Run:

\`\`\`bash
python3 computations/q6_fundamental_group_audit.py
\`\`\`

Complete script:

\`\`\`python
#!/usr/bin/env python3
"""Independent combinatorial audit of the cubical Q6 pi_1 presentation.

Model: the standard cubical 6-cube, vertices 0..63.
No third-party packages are required.

The script:
  * enumerates all 192 unoriented edges;
  * constructs the 63-edge spanning tree;
  * labels the 129 non-tree edges;
  * enumerates all 240 square faces;
  * writes each face boundary as a signed generator word;
  * checks edge/square incidence counts and uniqueness.

It does NOT prove group triviality by computation.
The exact proof for the standard cubical 2-skeleton is topological.
"""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path

DIM = 6
NVERT = 1 << DIM


def bit(v: int, i: int) -> int:
    return (v >> i) & 1


def all_edges():
    """Return canonical unoriented edges (lower endpoint, direction)."""
    edges = []
    for i in range(DIM):
        step = 1 << i
        for v in range(NVERT):
            if bit(v, i) == 0:
                edges.append((v, i))
    return edges


def parent(v: int) -> int:
    """Remove the highest nonzero bit; defined for v != 0."""
    if v == 0:
        raise ValueError("root has no parent")
    highest = v.bit_length() - 1
    return v ^ (1 << highest)


def tree_edges():
    """Return tree edges as (lower endpoint, direction)."""
    result = set()
    for v in range(1, NVERT):
        p = parent(v)
        lo = min(v, p)
        hi = max(v, p)
        direction = (hi - lo).bit_length() - 1
        result.add((lo, direction))
    return result


def square_faces():
    """Return (i, j, base) for every coordinate square, i < j."""
    faces = []
    for i, j in combinations(range(DIM), 2):
        for v in range(NVERT):
            if bit(v, i) == 0 and bit(v, j) == 0:
                faces.append((i, j, v))
    return faces


def edge_key(u: int, v: int):
    """Canonical edge key (lower endpoint, coordinate direction)."""
    if u == v:
        raise ValueError("edge endpoints must differ")
    lo, hi = sorted((u, v))
    d = hi - lo
    if d & (d - 1):
        raise ValueError(f"{u}, {v} do not differ in one bit")
    i = d.bit_length() - 1
    if bit(lo, i) != 0:
        raise AssertionError("canonical lower endpoint has direction bit set")
    return lo, i


def build_presentation_data():
    edges = all_edges()
    tree = tree_edges()
    non_tree = [e for e in edges if e not in tree]
    generator_index = {e: k + 1 for k, e in enumerate(non_tree)}

    def edge_word(u: int, v: int):
        key = edge_key(u, v)
        if key in tree:
            return 0
        if key not in generator_index:
            raise AssertionError(f"edge missing from tree/non-tree partition: {key}")
        g = generator_index[key]
        return g if u < v else -g

    faces = square_faces()
    relators = []
    edge_square_incidence = Counter()
    vertex_square_incidence = Counter()

    for i, j, v in faces:
        a = v
        b = v + (1 << i)
        c = v + (1 << i) + (1 << j)
        d = v + (1 << j)

        boundary = ((a, b), (b, c), (c, d), (d, a))
        word = []
        for u, w in boundary:
            edge_square_incidence[edge_key(u, w)] += 1
            vertex_square_incidence[u] += 1
            signed_generator = edge_word(u, w)
            if signed_generator != 0:
                word.append(signed_generator)

        relators.append({
            "face": [i, j, v],
            "word": word,
        })

    # The parent rule gives one parent edge for every non-root vertex.
    assert len(tree) == NVERT - 1
    assert len(edges) == DIM * (1 << (DIM - 1))
    assert len(non_tree) == len(edges) - len(tree)
    assert len(faces) == (DIM * (DIM - 1) // 2) * (1 << (DIM - 2))

    # Each edge of a d-cube belongs to d-1 square faces.
    assert set(edge_square_incidence) == set(edges)
    assert set(edge_square_incidence.values()) == {DIM - 1}

    # Each vertex belongs to C(d,2) square faces.
    assert set(vertex_square_incidence.values()) == {
        DIM * (DIM - 1) // 2
    }

    # Every square key must occur exactly once.
    assert len({tuple(r["face"]) for r in relators}) == len(relators)

    return {
        "dimension": DIM,
        "vertices": NVERT,
        "edges": len(edges),
        "tree_edges": len(tree),
        "non_tree_generators": len(non_tree),
        "square_faces": len(faces),
        "edge_square_incidence_per_edge": DIM - 1,
        "square_vertex_incidence_per_vertex": DIM * (DIM - 1) // 2,
        "generator_order": [
            {"generator": generator_index[e], "lower_endpoint": e[0],
             "direction": e[1]}
            for e in non_tree
        ],
        "relators": relators,
    }


def main():
    data = build_presentation_data()

    summary = {
        key: value for key, value in data.items()
        if key not in {"generator_order", "relators"}
    }

    print("Q6 cubical 2-skeleton: independent Python audit")
    for key, value in summary.items():
        print(f"{key}: {value}")

    print(f"generator_order_entries: {len(data['generator_order'])}")
    print(f"relator_entries: {len(data['relators'])}")
    print("All combinatorial assertions passed.")

    # Optional deterministic JSON export:
    output = Path("q6_fundamental_group_presentation.json")
    output.write_text(
        json.dumps(data, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(f"wrote: {output.resolve()}")


if __name__ == "__main__":
    main()
\`\`\`

### Expected Python audit summary

\`\`\`text
Q6 cubical 2-skeleton: independent Python audit
dimension: 6
vertices: 64
edges: 192
tree_edges: 63
non_tree_generators: 129
square_faces: 240
edge_square_incidence_per_edge: 5
square_vertex_incidence_per_vertex: 15
generator_order_entries: 129
relator_entries: 240
All combinatorial assertions passed.
wrote: .../q6_fundamental_group_presentation.json
\`\`\`

The JSON file is a deterministic encoding of the chosen generator order and all 240 signed face words. It can be used as an interchange artifact for a separate implementation. The expected summary is not a substitute for actually running the script and archiving its output.

## 7. Mathematical proof versus computational evidence

The logical roles must remain separate.

| Item | What it establishes | Current status |
|---|---|---|
| Contractibility of the full cube | \(\pi_1(X^{(2)})=1\) | Exact proof |
| Spanning-tree argument | \(\pi_1(X^{(1)})\cong F_{129}\) | Exact proof |
| GAP script | Constructs a finite presentation and checks its counts | Source present; execution log not attached here |
| Python script | Independently audits incidence and signed relator encoding | Source supplied; execution log not attached here |
| GAP simplification / Tietze moves | A computational route to a trivial presentation | Not yet run/documented |
| KBMAG rewriting/automatic structure | Potential computational analysis of a specified finite presentation | Not yet run; need Derek's advice on value |
| Exact holonomy subgroup | Algebraic group generated by specified exact transports | Separate open problem |

A computer algebra output saying that a simplifier returned a presentation with zero generators would need to be accompanied by the exact input, software version, commands and transformation data. A bare terminal line is not the same thing as a replayable certificate.

Conversely, no Tietze certificate is needed for the mathematical theorem \(\pi_1(X^{(2)})=1\), once the cubical incidence structure and attaching maps have been identified correctly. The computation is valuable as an audit of the encoding and as a reusable method for more difficult complexes where no immediate contractibility argument exists.

## 8. Connection holonomy: the genuinely separate problem

Let \(G\) be a transport group, for example \(SU(2)\), and assign to each oriented edge a transport \(U_{uv}\in G\), with

\[
U_{vu}=U_{uv}^{-1}.
\]

After choosing the spanning tree, the 129 non-tree edges define based cycle transports and hence a homomorphism

\[
\rho_U:F_{129}\longrightarrow G.
\]

For a square with oriented boundary \(v_0\to v_1\to v_2\to v_3\to v_0\), its plaquette holonomy is

\[
H_f=U_{v_0v_1}U_{v_1v_2}U_{v_2v_3}U_{v_3v_0},
\]

with the product convention fixed consistently with the transport convention.

For a curved discrete connection, \(H_f\) is generally not the identity. It is a curvature observable; it is not a relation that must be imposed on the abstract free group before evaluating the connection.

If all square holonomies are the identity, the representation kills all face relators and factors through

\[
\pi_1(X^{(2)})=1.
\]

Thus a flat connection on this simply connected carrier has trivial holonomy around every based loop and is gauge-trivial (for a connected carrier and the usual notion of a discrete principal-bundle connection).

This gives the correct distinction:

- topology: all loops are contractible after the square faces are filled;
- curvature: a particular connection can still have non-identity holonomy around individual square faces.

A more substantial computational-group-theory problem is to determine the exact subgroup generated by the 129 based cycle transports for a specified exact connection. Floating-point \(SU(2)\) matrices do not, by themselves, give an exact abstract presentation. One first needs exact algebraic entries or a certified exact matrix group, then exact relations and a finite presentation. Only then can GAP/KBMAG be asked meaningful group-theoretic questions about that image.

## 9. Questions for Derek Holt

We would be grateful for a review addressing the following.

### A. Cellular presentation

1. Is the spanning-tree construction and the chosen orientation convention correct?
2. Are all 240 square attaching maps represented exactly once?
3. Is the signed word produced for each face the correct word after tree collapse?
4. Do you see any issue in the GAP quotient construction or in the independent Python encoding?
5. What is the cleanest way to compare two presentations that differ only by generator ordering or spanning-tree choice?

### B. Computational group theory

1. Would you run a Tietze simplification on this presentation as a secondary audit, despite the direct topological proof?
2. If yes, which GAP routines and options would you recommend?
3. Is there a way to export or replay the elementary transformations rather than retaining only a simplified presentation?
4. Would KBMAG be useful here, or is it computationally unnecessary for a group already known to be trivial by topology?
5. What minimum software/version/input/output information should accompany a publishable computational certificate?

### C. Better target for a second phase

1. Would the exact image group of a specified edge-connection representation be a more meaningful target for computational group theory?
2. What exactness conditions would you require on the matrix entries and defining relations before using GAP or KBMAG?
3. Which invariants or algorithms would be appropriate for identifying that image group?

## 10. Requested collaboration and deliverables

The immediate request is intentionally narrow:

- independently inspect the cellular presentation and both scripts;
- identify any mathematical or implementation error;
- recommend whether a Tietze/KBMAG computation adds useful evidence;
- if useful, help design a replayable certificate format.

If this audit is successful, a second phase could study exact holonomy image groups arising from specified Q6 connections. That second problem is distinct from the already settled topological fundamental-group statement.

We are not asking for a general endorsement of Q6 or of its physical interpretation. The aim is to make one finite mathematical construction transparent, reproducible and independently checkable, and then identify a genuinely nontrivial group-theoretic problem connected with discrete gauge transport.

## 11. Repository artifacts and reproducibility checklist

| Artifact | Role |
|---|---|
| \`computations/q6_fundamental_group_presentation.g\` | GAP construction of the 129-generator / 240-relator presentation |
| \`computations/q6_fundamental_group_audit.py\` | Independent standard-library audit and deterministic JSON export |
| \`research/Q6_FUNDAMENTAL_GROUP_HOLONOMY_KBMAG_2026-12-08.md\` | Earlier mathematical supplement on topology, graph holonomy and connection curvature |
| This note | Full review brief and complete script listings |

Before claiming a computational certificate, archive:

- [ ] GAP version and platform;
- [ ] exact GAP command and unedited stdout/stderr;
- [ ] Python version and unedited stdout/stderr;
- [ ] SHA-256 hashes of both scripts and the exported JSON;
- [ ] a comparison report confirming that the GAP and Python generator/face conventions agree;
- [ ] if simplification is attempted, the exact simplifier commands, options, output and replayable transformations;
- [ ] if KBMAG is attempted, its version, presentation input, ordering/weight choices, completion status and verification data.

**Current status:** the mathematical theorem is exact for the standard cubical 2-skeleton. The GAP and Python source are supplied for reproducible construction/audit. This note does not claim that either script has been executed in the present PR, that a GAP simplification has succeeded, or that a Tietze/KBMAG certificate exists.

---

## 12. Suggested message to Derek

Dear Derek,

I have prepared a self-contained review package for the fundamental-group presentation associated with the square-filled 2-skeleton of the standard cubical 6-cube.

The note includes the precise topological statement, the 129-generator / 240-relator presentation, the complete GAP construction, and an independent Python script that reconstructs the spanning tree, all square boundaries and the signed relator words. It also distinguishes the vertex-translation group \((\mathbb Z/2\mathbb Z)^6\) from the graph fundamental group \(F_{129}\), and from the trivial fundamental group of the square-filled 2-skeleton.

The triviality statement itself follows exactly from the contractibility of the full cube; we are not presenting a GAP simplification or KBMAG certificate as already obtained. What I would value from you is an independent audit of the presentation and scripts, and your advice on whether a replayable Tietze computation would add anything meaningful.

I would also be interested in your view on a possible second problem: determining exact image groups of specified Q6 edge-connection holonomies, where computational group theory may become substantially more informative.

Would you be willing to take a look and discuss this with us?
# Q6 fundamental-group presentation: review package for Derek Holt

**Date:** 8 December 2026  
**Repository baseline:** `main`, with the exact presentation construction recorded in merged PR [#1123](https://github.com/fabianleonaressi95/theorem/pull/1123).  
**Purpose:** request an independent review of the cellular presentation, the GAP implementation, and the appropriate standard for a reproducible computational certificate.  
**Status:** the topological triviality statement is exact under the canonical cubical-incidence identification stated below. The GAP script constructs the presentation and checks counts; an execution log and an independent Tietze/rewriting certificate are not currently claimed.

## 1. Scope: which complex is under discussion?

Let (X=[0,1]^6) with its standard cubical cell structure, and let (X^{(2)}) be its 2-skeleton. Its f-vector is
[
(f_0,ldots,f_6)=(64,192,240,160,60,12,1).
]
Thus (X^{(2)}) has 64 vertices, 192 edges and 240 square faces. The Q6 vertex labels may be read as six binary line coordinates, equivalently as a pair of three-bit trigrams. The latter labelling does not change the canonical cubical incidence structure.

The conclusion below depends on the **actual incidence and attaching maps** being those of the standard cubical 6-cube. The three counts (64,192,240), by themselves, do not determine the fundamental group of an arbitrary 2-complex.

## 2. Exact topological conclusion

The full cube (X) is contractible, so (pi_1(X)=1). Attaching cells of dimension at least three does not change the fundamental group. Since (X) is obtained from (X^{(2)}) by attaching 3-, 4-, 5- and 6-cells, the inclusion induces an isomorphism
[
pi_1(X^{(2)})\congpi_1(X)=1.
]
Therefore
[
\boxed{\pi_1(X^{(2)})=1.}
]

This is an exact topological proof. It does not depend on GAP, KBMAG, a rewriting-system termination result, or a numerical computation.

The 1-skeleton is the connected 6-cube graph. Its fundamental group is free of rank
[
|E|-|V|+1=192-64+1=129,
]
so (pi_1(X^{(1)})\cong F_{129}). Filling the 240 square faces imposes the face-boundary relations and yields the trivial group.

The vertex-translation group ((\mathbb Z/2\mathbb Z)^6) is a symmetry group acting simply transitively on the vertices. It is **not** the fundamental group of either the graph or its square-filled 2-skeleton.

## 3. Explicit spanning-tree presentation

Vertices are represented by integers (0,ldots,63), with bit (i) representing coordinate (i). Choose root (0) and the tree parent
[
p(v)=v-2^{\lfloor\log_2 v\rfloor},\qquad v\ne0.
]
These 63 parent edges form a spanning tree. The remaining 129 edges give generators (x_e).

For every pair of coordinate directions (i<j), and every choice of the other four bits, the corresponding square has oriented boundary
[
v\to v+2^i\to v+2^i+2^j\to v+2^j\to v.
]
Replacing tree edges by the identity, non-tree edges by their generators, and reversed edges by inverse generators gives one relator per square. Hence
[
\pi_1(X^{(2)})=
\langle x_1,\ldots,x_{129}\mid r_1,\ldots,r_{240}\rangle.
]

No relations (x_i^2=1) are imposed. These generators are based loop generators arising from non-tree edges after collapsing the chosen spanning tree; they are not the six coordinate translations.

The canonical GAP construction is already in:
- `computations/q6_fundamental_group_presentation.g`
- `research/Q6_FUNDAMENTAL_GROUP_HOLONOMY_KBMAG_2026-12-08.md`

The script checks the counts 64, 192, 63, 129 and 240 and constructs the finitely presented group. It explicitly does **not** claim to run a simplifier or produce a Tietze certificate.

## 4. What is being requested from Derek?

We would value a focused review in four parts.

### A. Presentation correctness

1. Is the spanning-tree choice and edge orientation implemented consistently?
2. Does each of the 240 coordinate squares appear exactly once?
3. Are the boundary words correctly reduced after collapsing the tree?
4. Are there any GAP-specific pitfalls in the construction of the free group and quotient?

### B. Computational certification

The topological argument already proves triviality. The computational question is therefore one of independent reproducibility and auditability:

1. Is it useful to run a GAP simplification of the 129-generator, 240-relator presentation as a secondary check?
2. If a simplifier returns a trivial presentation, what exact output and transformation trace should be retained?
3. Can the transformations be replayed independently, or should a certificate be expressed as a sequence of elementary Tietze moves?
4. Would KBMAG add meaningful independent evidence here, or would it be redundant given the direct topological proof?

We do not claim that `SimplifiedFpGroup` has already reduced this presentation to the trivial presentation. Nor do we claim that a KBMAG certificate has been generated. These are possible verification tasks, not completed results.

### C. Independent implementation

Would you recommend a second implementation, independent of the current GAP script, that reconstructs the spanning tree, enumerates all square boundaries, and compares the resulting presentation data? If so, which invariants or canonical encodings would make the comparison most useful?

### D. The more interesting adjacent problem: connection holonomy

For arbitrary edge transports (U_e\in G), the 129 non-tree edges determine a representation of the graph fundamental group
[
\rho_U:F_{129}\longrightarrow G.
]
A square boundary word evaluates to a plaquette holonomy (H_f\in G).

For a general curved discrete connection, (H_f) is not required to be the identity: it is curvature data, not a relator imposed on the connection. If every square holonomy is the identity, the representation factors through (pi_1(X^{(2)})=1), and the flat connection is gauge-trivial on this simply connected carrier.

This distinction suggests a separate and potentially richer problem: identify and certify the exact subgroup generated by the 129 fundamental-cycle transports for a specified exact edge connection. Approximate floating-point SU(2) matrices alone do not define an exact abstract presentation. An exact algebraic matrix group and its relations would have to be established first.

## 5. Requested deliverables

A useful outcome of the review would be:

1. a short mathematical review of the presentation construction;
2. any corrections to the GAP script;
3. a recommended reproducibility standard for a computational cross-check;
4. if worthwhile, an independently replayable simplification record;
5. advice on whether the connection-holonomy subgroup is a better target for KBMAG than the already topologically trivial fundamental group.

## 6. Epistemic status

| Claim | Status |
|---|---|
| Standard cubical 6-cube f-vector and cell counts | Exact |
| (pi_1(X^{(1)})\cong F_{129}) | Exact |
| (pi_1(X^{(2)})=1), for the canonical cubical 2-skeleton | Exact, by contractibility and cellular attachment |
| 129-generator / 240-face-relator presentation algorithm | Implemented in GAP source; count checks are in the script |
| GAP script executed in a recorded environment | Not yet evidenced in this review package |
| GAP Tietze reduction trace to the trivial presentation | Not yet produced |
| Independent KBMAG certificate | Not yet produced; may be unnecessary for the topological claim |
| Exact group generated by a specified PSU–Anti-Twin relative connection | Open until exact link/frame data and relations are supplied |

## 7. Collaboration proposal

The request is intentionally narrow. We are not asking for a general endorsement of Q6 or of its physical interpretation. We would appreciate your independent assessment of one finite cellular presentation and the best computational standards for auditing it. If that review is positive, a second phase could investigate exact connection-holonomy groups, where computational group theory may contribute a genuinely new classification.

I would be glad to share the GAP source and discuss the construction in a short technical meeting.

Best regards,  
Fabian
