#!/usr/bin/env python3
"""T307 analytic Jitterbug panel path and continuous Spin(3) lift."""
import json
import math

SQRT2 = math.sqrt(2.0)
SQRT3 = math.sqrt(3.0)
PI = math.pi
AXES = ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])

def scale(a,s):
    return tuple(s*x for x in a)

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def norm(a):
    return math.sqrt(dot(a,a))

def unit(a):
    return scale(a,1.0/norm(a))

def basis(axis):
    n=unit(axis)
    ref=(0.0,0.0,1.0) if abs(n[2])<0.9 else (0.0,1.0,0.0)
    e1=unit(cross(ref,n))
    e2=unit(cross(n,e1))
    return e1,e2,n

def panel(gamma,axis):
    e1,e2,n=basis(axis)
    r=1.0/SQRT3
    h=math.sqrt(2.0/3.0)*math.cos(gamma)
    out=[]
    for j in range(3):
        phi=gamma+2.0*PI*j/3.0
        radial=add(scale(e1,r*math.cos(phi)),scale(e2,r*math.sin(phi)))
        out.append(add(radial,scale(n,h)))
    return tuple(out)

def qaxis(axis,angle):
    n=unit(axis)
    return (math.cos(angle/2.0), *(math.sin(angle/2.0)*x for x in n))

def qconj(q):
    return (q[0],-q[1],-q[2],-q[3])

def qmul(a,b):
    aw,ax,ay,az=a
    bw,bx,by,bz=b
    return (aw*bw-ax*bx-ay*by-az*bz,
            aw*bx+ax*bw+ay*bz-az*by,
            aw*by-ax*bz+ay*bw+az*bx,
            aw*bz+ax*by-ay*bx+az*bw)

def audit(samples=1201):
    g0,g1=-PI/3.0,PI/3.0
    residuals={"cylinder":0.0,"ellipse":0.0,"edge":0.0,"quaternion":0.0,"angle_relation":0.0}
    panel_states=edge_checks=0
    for k in range(samples):
        g=g0+(g1-g0)*k/(samples-1)
        y=math.sin(g)/SQRT3
        z=math.cos(g)
        w=math.cos(g)/SQRT3
        residuals["ellipse"]=max(residuals["ellipse"],abs(3*y*y+z*z-1.0))
        residuals["cylinder"]=max(residuals["cylinder"],abs(w*w+y*y-1.0/3.0))
        theta=math.atan(math.tan(g)/SQRT3)
        residuals["angle_relation"]=max(residuals["angle_relation"],abs(math.tan(g)-SQRT3*math.tan(theta)))
        for axis in AXES:
            for a in (axis,scale(axis,-1.0)):
                vs=panel(g,a)
                panel_states+=1
                for j in range(3):
                    d=add(vs[j],scale(vs[(j+1)%3],-1.0))
                    residuals["edge"]=max(residuals["edge"],abs(norm(d)-1.0))
                    edge_checks+=1
                e1,e2,n=basis(a)
                for p in vs:
                    axial=dot(p,n)
                    radial=add(p,scale(n,-axial))
                    residuals["cylinder"]=max(residuals["cylinder"],abs(dot(radial,radial)-1.0/3.0))
        q=qaxis((0,0,1),g)
        residuals["quaternion"]=max(residuals["quaternion"],abs(math.sqrt(sum(x*x for x in q))-1.0))
    qs=qaxis((0,0,1),g0)
    qe=qaxis((0,0,1),g1)
    qr=qmul(qconj(qs),qe)
    expected=qaxis((0,0,1),2.0*PI/3.0)
    spin_res=max(abs(a-b) for a,b in zip(qr,expected))
    full=qaxis((0,0,1),2.0*PI)
    theta_test=math.atan(math.tan(PI/8.0)/SQRT3)
    ratio_gap=abs(theta_test-PI/12.0)
    assert max(residuals.values())<1e-10 and spin_res<1e-12
    assert abs(qr[0]-0.5)<1e-12 and abs(full[0]+1.0)<1e-12
    assert ratio_gap>1e-3
    return {
      "audit":"T307_ANALYTIC_JITTERBUG_PANEL_PATH_AND_SPIN_LIFT","status":"PASS",
      "model":{"four_unoriented_axes":4,"triangular_panels":8,"samples":samples,
               "panel_states_checked":panel_states,"triangle_edge_checks":edge_checks,
               "gamma_interval_radians":[g0,g1]},
      "analytic_relations":{"cylinder_radius":"1/sqrt(3)","ellipse":"3*Y^2+Z^2=1",
        "coordinates":{"W":"cos(gamma)/sqrt(3)","Y":"sin(gamma)/sqrt(3)",
          "Z":"cos(gamma)","V":"sqrt(2/3)*cos(gamma)"},
        "panel_angle_vs_ellipse_sweep":"tan(gamma)=sqrt(3)*tan(theta)"},
      "max_residuals":residuals,
      "spin_lift":{"path":"q(gamma)=cos(gamma/2)+n*sin(gamma/2)",
        "ordinary_interval_relative_angle_radians":2.0*PI/3.0,
        "ordinary_interval_relative_quaternion_scalar":qr[0],
        "ordinary_interval_endpoint_is_minus_one":False,
        "full_2pi_loop_endpoint_scalar":full[0],
        "full_2pi_loop_lifts_to_minus_one":True,"composition_residual":spin_res},
      "angle_ratio_check":{"gamma_pi_over_8_theta_from_relation":theta_test,
        "pi_over_12":PI/12.0,"not_equal":True,"absolute_difference":ratio_gap},
      "epistemic_boundary":{"single_panel_parametrization":"PROVED_FROM_STATED_EQUATIONS",
        "dense_grid_checks":"NUMERIC","continuous_single_panel_spin_lift":"EXACT_STANDARD_SU2_LIFT",
        "complete_linkage_closure":"OPEN","identification_with_T306_Fano_frames":"OPEN",
        "physical_720_degree_cycle_from_this_interval":"NOT_DERIVED"}}

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
