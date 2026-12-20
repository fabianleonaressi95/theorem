"""T283: exact character/Fourier traces of the T280 operator on H3 blocks.

Computes tr(rho(A)) and the scalar of the central projection on each
irreducible complex block. It deliberately does not pretend to construct
full representation matrices: noncentral matrix entries remain OPEN.
All arithmetic is exact in Q(sqrt(5)).
"""
from fractions import Fraction as F
from audits.t279_h3_q6_plaquette_intertwiner import (
    exact_h3_group, multiply, inverse_group, order_of_group_element,
    square_faces, build_orbit_intertwiner, edge_cells,
    boundary_times_intertwiner,
)
from audits.t280_h3_q6_induced_operator_algebra import transpose, matmul

Z=(F(0),F(0))
def q(a=0,b=0): return (F(a),F(b))
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def mul(x,y): return (x[0]*y[0]+5*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(k,x): return (k*x[0],k*x[1])
def fmt(x): return {"rational":str(x[0]),"sqrt5":str(x[1])}

def audit():
    elements,index,_=exact_h3_group()
    faces=square_faces()
    lookup={f:i for i,f in enumerate(faces)}
    _,T,_=build_orbit_intertwiner(elements,faces,lookup)
    C=boundary_times_intertwiner(faces,lookup,edge_cells(),T)
    A=matmul(transpose(C),C)
    coeff=[A[0][j] for j in range(120)]

    unseen=set(elements)
    classes=[]
    while unseen:
        g0=min(unseen,key=index.__getitem__)
        cls={multiply(multiply(g,g0),inverse_group(g)) for g in elements}
        classes.append(sorted(cls,key=index.__getitem__))
        unseen.difference_update(cls)

    # Determine the A5 conjugacy type of each class. The two order-5
    # classes are labelled canonically by first occurrence; exchanging
    # 5a and 5b only Galois-conjugates the two 3D character values.
    typed={}
    five_labels={}
    for cls in classes:
        rep=cls[0]
        p,b=rep
        o=order_of_group_element((p,0))
        if o==1: typ="1"
        elif o==2: typ="2"
        elif o==3: typ="3"
        elif o==5:
            key=tuple(p)
            if key not in five_labels:
                five_labels[key]="5a" if not five_labels else "5b"
            typ=five_labels[key]
        else:
            raise AssertionError(f"unexpected A5 element order {o}")
        typed[rep]=(typ,b)

    # Character values in Q(sqrt(5)); columns 1,2,3,5a,5b.
    phi=q(F(1,2),F(1,2))
    phibar=q(F(1,2),F(-1,2))
    chars={
      "1":[q(1),q(1),q(1),q(1),q(1)],
      "3":[q(3),q(-1),q(0),phi,phibar],
      "3'":[q(3),q(-1),q(0),phibar,phi],
      "4":[q(4),q(0),q(1),q(-1),q(-1)],
      "5":[q(5),q(1),q(-1),q(0),q(0)],
    }
    class_sizes=[1,15,20,12,12]
    class_type_order=["1","2","3","5a","5b"]
    by_signature={}
    for cls in classes:
        rep=cls[0]
        typ,b=typed[rep]
        by_signature[(typ,b)]=cls
    if len(by_signature)!=10:
        raise AssertionError(f"expected ten A5xC2 classes, got {len(by_signature)}")
    if sorted(len(v) for v in classes)!=sorted([s for s in class_sizes for _ in (0,1)]):
        raise AssertionError("unexpected conjugacy class sizes")

    blocks=[]
    for name,row in chars.items():
      for parity in (0,1):
        trace=Z
        for typ in class_type_order:
          for b in (0,1):
            cls=by_signature[(typ,b)]
            chi=row[class_type_order.index(typ)]
            if parity and b: chi=scale(F(-1),chi)
            coeff_sum=sum(coeff[index[g]] for g in cls)
            trace=add(trace,scale(F(coeff_sum),chi))
        degree=int(row[0][0])
        scalar=scale(F(1,degree),trace)
        blocks.append({
          "irrep":name,"C2_sign":"+" if parity==0 else "-",
          "degree":degree,"trace_rho_A":fmt(trace),
          "central_projection_scalar":fmt(scalar),
          "trace_identity":"tr(rho(A)) = degree * central scalar"
        })

    # Pair of degree-three characters is one rational simple component;
    # scalar entries are the two embeddings of Q(sqrt(5)).
    return {
      "group":"A5 x C2","operator":"A=T^T D2^T D2 T",
      "method":"exact character transform; no floating-point arithmetic",
      "classes": [{"A5_type":t,"C2_bit":b,"size":len(by_signature[(t,b)])}
                  for t in class_type_order for b in (0,1)],
      "irreducible_fourier_trace_blocks":blocks,
      "rational_block_interpretation":{
        "1D":"two Q blocks, C2 signs +/-",
        "3D":"two embeddings of each of two sign copies of M3(Q(sqrt(5))); 3 and 3' are Galois conjugates",
        "4D":"two M4(Q) blocks, C2 signs +/-",
        "5D":"two M5(Q) blocks, C2 signs +/-"
      },
      "limitations":{
        "full_noncentral_representation_matrices":"OPEN",
        "eigenvalues_of_each_noncentral_block":"OPEN",
        "PSU_Anti_Twin_filter":"OPEN"
      },
      "status":"EXACT_CHARACTER_TRACE_CERTIFICATE"
    }

if __name__=="__main__":
    import json
    print(json.dumps(audit(),indent=2,sort_keys=True))
