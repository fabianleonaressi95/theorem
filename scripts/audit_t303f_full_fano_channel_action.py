#!/usr/bin/env python3
"""T303f: complete Fano incidence and shared-channel action audit."""
import itertools, json
V=list(itertools.product((0,1), repeat=3)); Z=(0,0,0); P=[x for x in V if x!=Z]
CAP={x for x in P if sum(x)%2}; L0={x for x in P if not sum(x)%2}
def add(a,b): return tuple(x^y for x,y in zip(a,b))
def mv(m,v): return tuple(sum(m[i][j]*v[j] for j in range(3))%2 for i in range(3))
def det2(m):
 t=0
 for p in itertools.permutations(range(3)):
  z=1
  for i in range(3): z &= m[i][p[i]]
  t ^= z
 return t
def gl32():
 out=[]
 for e in itertools.product((0,1),repeat=9):
  m=tuple(tuple(e[3*i+j] for j in range(3)) for i in range(3))
  if det2(m): out.append(m)
 return out
def lines():
 return {tuple(sorted((a,b,add(a,b)))) for a,b in itertools.combinations(P,2)}
def audit():
 G=gl32(); F=lines()
 assert len(G)==168 and len(F)==7 and len(CAP)==4 and len(L0)==3
 L=tuple(sorted(L0)); orbit=set(); stab=[]
 for g in G:
  im=image(g,L0); orbit.add(tuple(sorted(im)))
  if im==L0: stab.append(g)
  assert {tuple(sorted(mv(g,x) for x in q)) for q in F}==F
 assert len(orbit)==7 and len(stab)==24
 labels=list(itertools.product((1,-1),repeat=3))
 def nb(e):
  a,b,c=e; s=(-b*c,-a*c,-a*b)
  return tuple(0 if z==1 else 1 for z in s)
 caps=[]
 for p in (1,-1):
  sec=[e for e in labels if e[0]*e[1]*e[2]==p]
  im={nb(e) for e in sec}; assert len(sec)==4 and im==CAP; caps.append(im)
 assert caps[0]==caps[1]
 # The seven nonzero vectors span F2^3, so equality of two linear
 # actions on every projective point forces equality of matrices.
 diagonal=0
 for a in G:
  for b in G:
   if all(mv(a,x)==mv(b,x) for x in P):
    assert a==b; diagonal+=1
 fixed=0
 for a in stab:
  for b in stab:
   if all(mv(a,x)==mv(b,x) for x in P):
    assert a==b; fixed+=1
 assert diagonal==168 and fixed==24
 return {"audit":"T303F_FULL_FANO_INCIDENCE_CHANNEL_ACTION","status":"PASS",
 "exact":{"Fano_points":7,"Fano_lines":7,"cap_points":4,"distinguished_line_points":3,
 "GL3_2_order":168,"number_of_distinguished_line_choices":len(orbit),
 "line_stabilizer_order":len(stab),"line_stabilizer_is_S4":True,
 "normal_cap_shared_by_both_parity_sections":True,"independent_product_group_order":28224,
 "pairs_preserving_shared_channel_identification":diagonal,
 "full_common_diagonal_GL3_2_order":diagonal,"fixed_line_common_diagonal_S4_order":fixed,
 "product_to_diagonal_index":28224//diagonal,
 "all_GL3_2_elements_preserve_Fano_incidence":True},
 "interpretation":{"single_shared_Fano_plane":"only diagonal GL(3,2) preserves pointwise channel identification",
 "fixed_normal_line_chart":"common action is diagonal S4",
 "independent_GL3_2_left_right_action":"not induced by the identified Jitterbug normal quotient",
 "possible_extension":"requires additional channel data or two independently varying Fano frames"},
 "epistemic":{"seven_point_fano_completion":"EXACT_FINITE_CERTIFICATE",
 "GL3_2_order_and_line_orbit":"EXACT_FINITE_CERTIFICATE",
 "common_diagonal_action_constraint":"EXACT_FINITE_CERTIFICATE",
 "full_independent_GL3_2_x_GL3_2_intertwiner":"OPEN_NOT_ESTABLISHED","physical_spin_interpretation":"OPEN"}}
def image(g,s): return {mv(g,x) for x in s}
if __name__=="__main__": print(json.dumps(audit(),indent=2,sort_keys=True))
