# Exact intertwiner dimensions for the T276-S H2 and Q6 modules.
# GAP's MeatAxe convention is row vectors acted on from the right.
Read("scripts/audits/t276s_h2_generated.g");
if not IsBound(T276S_H2_MATRICES_Z) then Error("H2 matrices not found"); fi;

F := GF(2);
h2ColumnMats := List(T276S_H2_MATRICES_Z,
  m -> List(m, row -> List(row, x -> F*x)));
if Length(h2ColumnMats) <> 4 or Length(h2ColumnMats[1]) <> 91 then
  Error("Expected four 91x91 H2 generator matrices");
fi;
# Convert column-coordinate actions to GAP's row-action convention.
h2Mats := List(h2ColumnMats, TransposedMat);

# Q = F_2^64 / (four orbit-constant vectors), represented by omitting
# one coordinate in each orbit. The omitted-coordinate relation is the
# sum of the remaining coordinates in that orbit (characteristic two).
points := [0..63]; omitted := [0,1,8,9];
basisPoints := Filtered(points, x -> not x in omitted);
orbit := function(x)
  local l,r;
  l := x mod 8; r := QuoInt(x,8);
  if l=0 and r=0 then return 0; fi;
  if l<>0 and r=0 then return 1; fi;
  if l=0 and r<>0 then return 8; fi;
  return 9;
end;
permute3 := function(x,p)
  local y,i;
  y := 0;
  for i in [0..2] do
    if QuoInt(x,2^i) mod 2=1 then y := y+2^(p[i+1]-1); fi;
  od;
  return y;
end;
permute6 := function(x,p)
  return permute3(x mod 8,p{[1..3]}) +
         8*permute3(QuoInt(x,8),p{[4..6]});
end;
perms := [
  [2,1,3,4,5,6], [1,3,2,4,5,6],
  [1,2,3,5,4,6], [1,2,3,4,6,5]
];
qColumnMats := [];
for p in perms do
  m := NullMat(60,60,F);
  for j in [1..60] do
    y := permute6(basisPoints[j],p);
    if y in basisPoints then
      m[Position(basisPoints,y)][j] := One(F);
    else
      o := orbit(y);
      for z in basisPoints do
        if orbit(z)=o then m[Position(basisPoints,z)][j] := One(F); fi;
      od;
    fi;
  od;
  Add(qColumnMats,m);
od;
qMats := List(qColumnMats, TransposedMat);

if Length(qMats[1]) <> 60 then Error("Expected 60-dimensional Q module"); fi;

# Return dim Hom_G(source,target) by solving A_g X = X B_g
# simultaneously for all four generators. Unknowns are the entries of
# the source-dimension by target-dimension matrix X, row-major.
HomDimensionByIntertwiners := function(sourceMats,targetMats)
  local m,n,eqs,g,A,B,i,j,k,l,row,idx,ns;
  m := Length(sourceMats[1]); n := Length(targetMats[1]);
  if Length(sourceMats) <> Length(targetMats) then
    Error("Generator list lengths differ");
  fi;
  eqs := [];
  for g in [1..Length(sourceMats)] do
    A := sourceMats[g]; B := targetMats[g];
    for i in [1..m] do
      for j in [1..n] do
        row := List([1..m*n], x -> Zero(F));
        for k in [1..m] do
          idx := (k-1)*n+j;
          row[idx] := row[idx] + A[i][k];
        od;
        for l in [1..n] do
          idx := (i-1)*n+l;
          row[idx] := row[idx] + B[l][j];
        od;
        Add(eqs,row);
      od;
    od;
  od;
  ns := NullspaceMat(eqs);
  return Length(ns);
end;

homH2Q := HomDimensionByIntertwiners(h2Mats,qMats);
homQH2 := HomDimensionByIntertwiners(qMats,h2Mats);
Print("H2_dimension=91\n");
Print("Q_GAP_dimension=60\n");
Print("Hom_H2_to_Q_dimension=",homH2Q,"\n");
Print("Hom_Q_to_H2_dimension=",homQH2,"\n");
Print("status=EXACT_INTERTWINER_NULLSPACE\n");
