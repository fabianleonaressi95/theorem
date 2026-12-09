# Q6: construct the cellular pi_1 presentation of the square-filled 6-cube.
# Vertices are integers 0..63, with bit i representing coordinate i.
# The proof that the resulting group is trivial is topological (see the research note).

F := FreeGroup(129);
x := GeneratorsOfGroup(F);

# Non-tree edges: [v, v+2^i], with bit i of v equal to 0.
# Tree edges are exactly those with v < 2^i.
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

# Word assigned to an oriented edge u -> v.
EdgeWord := function(u, v)
  local lo, hi, d, i, k;
  if u < v then
    lo := u; hi := v;
  else
    lo := v; hi := u;
  fi;
  d := hi - lo;
  i := LogInt(d, 2);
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

# One square for each pair i<j and each choice of the other four bits.
rels := [];
for i in [0..5] do
  for j in [i+1..5] do
    for v in [0..63] do
      if QuoInt(v, 2^i) mod 2 = 0 and QuoInt(v, 2^j) mod 2 = 0 then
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

G := F / rels;

Print("Q6 square-filled 2-skeleton presentation\n");
Print("Vertices: 64\n");
Print("Edges: 192\n");
Print("Tree edges: 63\n");
Print("Non-tree generators: ", Length(GeneratorsOfGroup(F)), "\n");
Print("Square relators: ", Length(rels), "\n");
Print("Presentation object constructed.\n");
Print("Topological result: pi_1(X^(2)) = 1, since X is contractible and cells of dimension >=3 do not change pi_1.\n");
Print("Do not identify the separate vertex-translation group (Z2)^6 with this fundamental group.\n");
QUIT;
