#!/usr/bin/env python3
"""T303g: two independently framed Fano copies and their coupling stabilizer.

Each sign-parity tetrahedron supplies its own four cap points and six edges;
the opposite-edge completion supplies that copy's three diagonal points.
The two incidence planes are kept tagged/disjoint. Their intrinsic
automorphism group is GL(3,2)_+ x GL(3,2)_-. The Jitterbug normal map also
supplies a cross-channel point matching; preserving that extra matching
cuts the product back to the diagonal subgroup.
"""
from __future__ import annotations
import itertools, json

V=list(itertools.product((0,1), repeat=3))
ZERO=(0,0,0)
POINTS=[x for x in V if x!=ZERO]
CAP={x for x in POINTS if sum(x)%2==1}
DIAGONAL={x for x in POINTS if sum(x)%2==0}
LABELS=list(itertools.product((1,-1), repeat=3))

def xor(a,b): return tuple(x^y for x,y in zip(a,b))
def mat_vec(m,v): return tuple(sum(m[i][j]*v[j] for j in range(3))%2 for i in range(3))
def det2(m):
    total=0
    for p in itertools.permutations(range(3)):
        term=1
        for i in range(3): term &= m[i][p[i]]
        total ^= term
    return total
def all_gl32():
    out=[]
    for e in itertools.product((0,1),repeat=9):
        m=tuple(tuple(e[3*i+j] for j in range(3)) for i in range(3))
        if det2(m): out.append(m)
    return out
def fano_lines():
    return {tuple(sorted((a,b,xor(a,b))) )
            for a,b in itertools.combinations(POINTS,2)}
def normal_bits(e):
    a,b,c=e
    signs=(-b*c,-a*c,-a*b)
    return tuple(0 if s==1 else 1 for s in signs)
def parity(e): return e[0]*e[1]*e[2]
def image_set(g,s): return {mat_vec(g,x) for x in s}

LINES=fano_lines()

def channel_incidence(p):
    verts=[e for e in LABELS if parity(e)==p]
    assert len(verts)==4
    vertex_to_point={e:normal_bits(e) for e in verts}
    assert set(vertex_to_point.values())==CAP
    edge_completion={}
    for a,b in itertools.combinations(verts,2):
        u,v=vertex_to_point[a],vertex_to_point[b]
        w=xor(u,v)
        assert w in DIAGONAL
        assert tuple(sorted((u,v,w))) in LINES
        edge_completion.setdefault(w,[]).append((a,b))
    assert set(edge_completion)==DIAGONAL
    assert all(len(es)==2 for es in edge_completion.values())
    for es in edge_completion.values():
        e0=set(es[0]); e1=set(es[1])
        assert e0.isdisjoint(e1) and e0|e1==set(verts)
    # The six cap-pair lines plus the diagonal triple are exactly Fano's 7.
    local_lines={tuple(sorted((vertex_to_point[a],vertex_to_point[b],
                               xor(vertex_to_point[a],vertex_to_point[b]))))
                 for a,b in itertools.combinations(verts,2)}
    local_lines.add(tuple(sorted(DIAGONAL)))
    assert local_lines==LINES
    return {"vertices":verts,"vertex_to_point":vertex_to_point,
            "edge_completion":edge_completion,"lines":local_lines}

def quaternion_mul(a,b):
    aw,ax,ay,az=a; bw,bx,by,bz=b
    return (aw*bw-ax*bx-ay*by-az*bz,
            aw*bx+ax*bw+ay*bz-az*by,
            aw*by-ax*bz+ay*bw+az*bx,
            aw*bz+ax*by-ay*bx+az*bw)

def panel_frame_complement_certificate():
    """Exact ordered-triangle identity for epsilon and -epsilon panels.

    The rigid_triangles convention uses p1=(a,b,0), p2=(a,0,c),
    p3=(0,b,c), all scaled by 1/sqrt(2). The opposite panel has
    (-p1,-p2,-p3). Hence x-axis and y-axis reverse while the
    oriented normal is fixed: R_{-epsilon}=R_epsilon diag(-1,-1,1).
    """
    def sub(a,b): return tuple(x-y for x,y in zip(a,b))
    def neg(a): return tuple(-x for x in a)
    def cross(a,b):
        return (a[1]*b[2]-a[2]*b[1],
                a[2]*b[0]-a[0]*b[2],
                a[0]*b[1]-a[1]*b[0])
    checked=[]
    for a,b,c in LABELS:
        p1=(a,b,0); p2=(a,0,c); p3=(0,b,c)
        q1,q2,q3=map(neg,(p1,p2,p3))
        e=sub(p2,p1); v=sub(p3,p1); n=cross(e,v)
        em=sub(q2,q1); vm=sub(q3,q1); nm=cross(em,vm)
        assert (q1,q2,q3)==tuple(map(neg,(p1,p2,p3)))
        assert em==neg(e) and vm==neg(v)
        assert nm==n
        # y_raw = n x e1; this reverses together with e1.
        y=cross(n,e); ym=cross(nm,em)
        assert ym==neg(y)
        checked.append((a,b,c))
    # H=diag(-1,-1,1) is a pi rotation about the local z axis.
    # q=(0,0,0,1) is one of its Spin(3) preimages.
    q=(0,0,0,1)
    q2=quaternion_mul(q,q)
    q4=quaternion_mul(q2,q2)
    assert q2==(-1,0,0,0) and q4==(1,0,0,0)
    return {"labels_checked":len(checked),
            "spin_lift_quaternion":q,
            "spin_lift_squared":q2,
            "spin_lift_fourth_power":q4,
            "half_turn_preimage_order":4,
            "two_half_turns_give_spin_minus_one":True,
            "four_half_turns_give_spin_plus_one":True,
            "preimage_of_frame_complement_C2_is_C4":True,
            "opposite_panel_vertices_are_negated":True,
            "ordered_normal_is_complement_even":True,
            "first_and_second_frame_axes_reverse":True,
            "third_frame_axis_is_fixed":True,
            "relative_frame_half_turn":"diag(-1,-1,1)",
            "half_turn_angle_degrees":180,
            "status":"EXACT_SIGN_AND_CROSS_PRODUCT_CERTIFICATE"}

def audit():
    G=all_gl32()
    assert len(G)==168 and len(LINES)==7 and len(CAP)==4 and len(DIAGONAL)==3
    plus=channel_incidence(1)
    minus=channel_incidence(-1)
    frame_relation=panel_frame_complement_certificate()
    # The two planes are separately tagged copies, not one quotient plane.
    tagged_points={(c,x) for c in ("plus","minus") for x in POINTS}
    tagged_lines={(c,line) for c,inc in (("plus",plus),("minus",minus))
                  for line in inc["lines"]}
    assert len(tagged_points)==14 and len(tagged_lines)==14

    # Every ordered pair of GL(3,2) elements acts on its own Fano copy.
    # This is the intrinsic automorphism group of the disjoint incidence sum.
    product_count=0
    for gl in G:
        gl_lines={tuple(sorted(mat_vec(gl,x) for x in line)) for line in LINES}
        assert gl_lines==LINES
        for gr in G:
            gr_lines={tuple(sorted(mat_vec(gr,x) for x in line)) for line in LINES}
            assert gr_lines==LINES
            product_count+=1
    assert product_count==168**2==28224

    # Cross-channel normal correspondence x(plus) <-> x(minus).
    # Its pointwise stabilizer inside the product is exactly the diagonal.
    matching_stabilizer=[]
    for gl in G:
        for gr in G:
            if all(mat_vec(gl,x)==mat_vec(gr,x) for x in POINTS):
                matching_stabilizer.append((gl,gr))
                assert gl==gr
    assert len(matching_stabilizer)==168

    # Fixing the normal-selected diagonal line independently in each copy
    # gives S4 x S4; imposing the matching then leaves diagonal S4.
    line_stab=[g for g in G if image_set(g,DIAGONAL)==DIAGONAL]
    assert len(line_stab)==24
    chart_product=len(line_stab)**2
    chart_matching=sum(1 for a in line_stab for b in line_stab
                       if all(mat_vec(a,x)==mat_vec(b,x) for x in POINTS))
    assert chart_product==576 and chart_matching==24

    # Channel exchange swaps the two factors and preserves the normal match.
    # Algebraically tau (g+,g-) tau = (g-,g+).
    def act_pair(pair, tagged_point):
        gl,gr=pair
        channel,x=tagged_point
        return (channel,mat_vec(gl if channel=="plus" else gr,x))
    def swap(tagged_point):
        channel,x=tagged_point
        return ("minus" if channel=="plus" else "plus",x)
    exchange_checks=0
    for a in G:
        for b in G:
            pair=(a,b)
            swapped_pair=(b,a)
            for point in tagged_points:
                # tau o rho(a,b) o tau = rho(b,a), checked on all 14 points.
                lhs=swap(act_pair(pair,swap(point)))
                rhs=act_pair(swapped_pair,point)
                assert lhs==rhs
            exchange_checks+=1
    assert exchange_checks==28224

    return {
      "audit":"T303G_TWO_INDEPENDENT_FANO_COPIES_AND_COUPLING",
      "status":"PASS",
      "exact":{
        "Fano_points_per_channel":7,"Fano_lines_per_channel":7,
        "tagged_points_total":len(tagged_points),"tagged_lines_total":len(tagged_lines),
        "panel_vertices_per_channel":4,"tetrahedron_edges_per_channel":6,
        "diagonal_edge_pair_points_per_channel":3,
        "GL3_2_order_per_channel":168,
        "intrinsic_independent_product_order":product_count,
        "cross_channel_normal_matching_stabilizer":len(matching_stabilizer),
        "matching_stabilizer_is_diagonal_GL3_2":True,
        "line_stabilizer_per_channel":len(line_stab),
        "fixed_chart_independent_product_order":chart_product,
        "fixed_chart_matching_stabilizer":chart_matching,
        "channel_exchange_is_involution":True,
        "exchange_conjugates_factors":True,
        "frame_complement_relation_exact":True,
        "frame_complement_half_turn":frame_relation["relative_frame_half_turn"],
        "frame_complement_spin_preimage_order":frame_relation["half_turn_preimage_order"],
        "two_complements_lift_to_spin_minus_one":frame_relation["two_half_turns_give_spin_minus_one"],
        "four_complements_lift_to_spin_plus_one":frame_relation["four_half_turns_give_spin_plus_one"]
      },
      "interpretation":{
        "intrinsic_incidence_model":"two tagged Fano planes; automorphism group GL(3,2)_plus x GL(3,2)_minus",
        "geometric_coupling":"the normal map identifies corresponding points across the two copies",
        "coupling_stabilizer":"diagonal GL(3,2); diagonal S4 when the selected diagonal line is fixed",
        "independent_actions":"valid on the disjoint two-copy incidence structure, but they do not preserve the pointwise normal matching unless the two transformations agree",
        "channel_exchange":"the complement involution swaps the two copies and conjugates (g_plus,g_minus) to (g_minus,g_plus)",
        "full_panel_frame_information":"complementary ordered panel frames differ by an exact pi half-turn about their common normal; the normal quotient forgets this in-plane orientation",
        "spin_cover_information":"a lift of this pi half-turn has order four: its square is the central -1 (360 degrees), and its fourth power is +1 (720 degrees)"
      },
      "epistemic":{
        "two_copy_Fano_incidence_from_parity_tetrahedra":"EXACT_FINITE_CERTIFICATE",
        "complementary_full_panel_frame_half_turn":"EXACT_SIGN_AND_CROSS_PRODUCT_CERTIFICATE",
        "spin_lift_of_complement_half_turn":"EXACT_QUATERNION_CERTIFICATE",
        "independent_product_automorphism_action":"EXACT_FINITE_CERTIFICATE",
        "normal_matching_stabilizer":"EXACT_FINITE_CERTIFICATE",
        "geometric_realization_of_arbitrary_independent_actions_by_continuous_panel_frames":"OPEN",
        "physical_spin_interpretation":"OPEN"
      }
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
