if not IsBound(GModuleByMats) then
  LoadPackage("reps");
fi;
if not IsBound(GModuleByMats) then
  repsFile := Concatenation(GetEnv("HOME"), "/gap-local/reps.g");
  if IsExistingFile(repsFile) then Read(repsFile); fi;
fi;
# Run from repository root after generating scripts/audits/t276s_h2_generated.g.
Read("scripts/audits/t276s_h2_generated.g");
if not IsBound(T276S_H2_MATRICES_Z) then Error("H2 matrices not found"); fi;
F:=GF(2);
h2mats:=List(T276S_H2_MATRICES_Z,m->List(m,row->List(row,x->F*x)));
Print("T276-S H2 module input loaded; dimension=",Length(h2mats[1]),"\n");
if not IsBound(GModuleByMats) then
  Print("status=OPEN_GMODULEBYMATS_UNAVAILABLE\n"); QUIT;
fi;
H2Module:=GModuleByMats(h2mats,F);
Print("H2_module_constructed=true\n");

# Q6 quotient basis: all 64 labels except one representative in each orbit.
# Representatives 0,1,8,9 correspond to 1+7+7+49 orbit decomposition.
points:=[0..63]; reps:=[0,1,8,9];
basisPoints:=Filtered(points,x->not x in reps);
orbit:=function(x)
  local l,r; l:=x mod 8; r:=QuoInt(x,8);
  if l=0 and r=0 then return 0; fi;
  if l<>0 and r=0 then return 1; fi;
  if l=0 and r<>0 then return 8; fi;
  return 9;
end;
permute3:=function(x,p)
  local y,i; y:=0;
  for i in [0..2] do
    if QuoInt(x,2^i) mod 2=1 then y:=y+2^(p[i+1]-1); fi;
  od; return y;
end;
permute6:=function(x,p)
  return permute3(x mod 8,p{[1..3]})+8*permute3(QuoInt(x,8),p{[4..6]});
end;
perms:=[[2,1,3,4,5,6],[1,3,2,4,5,6],[1,2,3,5,4,6],[1,2,3,4,6,5]];
qMats:=[];
for p in perms do
  m:=NullMat(60,60,F);
  for j in [1..60] do
    y:=permute6(basisPoints[j],p);
    if y in basisPoints then
      m[Position(basisPoints,y)][j]:=One(F);
    else
      o:=orbit(y);
      for z in basisPoints do
        if orbit(z)=o then m[Position(basisPoints,z)][j]:=One(F); fi;
      od;
    fi;
  od;
  Add(qMats,m);
od;
QModule:=GModuleByMats(qMats,F);
Print("Q_GAP_restricted_module_constructed=true\n");
if IsBound(Hom) then
  hf:=Hom(H2Module,QModule); hr:=Hom(QModule,H2Module);
  Print("Hom_H2_to_Q_dimension=",Length(hf),"\n");
  Print("Hom_Q_to_H2_dimension=",Length(hr),"\n");
  Print("status=HOM_COMPUTED\n");
else
  Print("status=OPEN_HOM_API_UNAVAILABLE\n");
fi;
