#!/usr/bin/env python3
"""Blind stereo matching on a curved, non-planar surface ribbon."""
from __future__ import annotations
import argparse, json, math, random
from statistics import mean
import numpy as np

MODELS=("A_rectified_disparity","B_epipolar_surface","C_surface_orientation")

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(s,a): return tuple(s*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(a):
    n=math.sqrt(dot(a,a))
    if n<1e-14: raise ValueError("zero vector")
    return mul(1/n,a)

def surface(nu=24,nv=2):
    pts=[]
    for i in range(nu):
        u=2*math.pi*i/nu
        center=(.68*math.cos(u),.46*math.sin(u),4+.27*math.sin(2*u)+.11*math.cos(3*u))
        tangent=unit((-.68*math.sin(u),.46*math.cos(u),.54*math.cos(2*u)-.33*math.sin(3*u)))
        normal=unit(cross(tangent,(0.,1.,0.)))
        for j in range(nv):
            v=(j-(nv-1)/2)*.035
            pts.append(add(center,mul(v,normal)))
    return pts

def camera(center,target=(0.,0.,4.)):
    f=unit(sub(target,center)); r=unit(cross(f,(0.,1.,0.))); u=unit(cross(r,f))
    return {"C":center,"r":r,"u":u,"f":f}

def project(points,cam,sigma,rng):
    out=[]
    for p in points:
        q=sub(p,cam["C"]); z=dot(q,cam["f"])
        out.append((dot(q,cam["r"])/z+rng.gauss(0,sigma),dot(q,cam["u"])/z+rng.gauss(0,sigma)))
    return out

def relative_pose(L,R):
    axes=("r","u","f")
    Rot=tuple(tuple(dot(R[a],L[b]) for b in axes) for a in axes)
    delta=sub(L["C"],R["C"])
    t=tuple(dot(R[a],delta) for a in axes)
    return Rot,t

def transpose(M): return tuple(tuple(M[i][j] for i in range(3)) for j in range(3))
def matvec(M,x): return tuple(dot(row,x) for row in M)
def matmul(A,B):
    BT=transpose(B)
    return tuple(tuple(dot(row,col) for col in BT) for row in A)
def fundamental(L,R):
    Rot,t=relative_pose(L,R)
    tx=((0.,-t[2],t[1]),(t[2],0.,-t[0]),(-t[1],t[0],0.))
    return matmul(tx,Rot)

def sampson(F,p,q):
    x=(p[0],p[1],1.); y=(q[0],q[1],1.)
    Fx=matvec(F,x); Fty=matvec(transpose(F),y); e=dot(y,Fx)
    den=Fx[0]**2+Fx[1]**2+Fty[0]**2+Fty[1]**2
    return abs(e)/math.sqrt(max(den,1e-18))

def ray(cam,p):
    return cam["C"],unit(add(add(mul(p[0],cam["r"]),mul(p[1],cam["u"])),cam["f"]))

def triangulate(L,p,R,q):
    c1,d1=ray(L,p); c2,d2=ray(R,q); w=sub(c1,c2)
    b=dot(d1,d2); d=dot(d1,w); e=dot(d2,w); den=1-b*b
    if den<1e-10: return None
    s=(b*e-d)/den; t=(e-b*d)/den
    if s<=0 or t<=0: return None
    p1=add(c1,mul(s,d1)); p2=add(c2,mul(t,d2))
    return mul(.5,add(p1,p2)),math.sqrt(dot(sub(p1,p2),sub(p1,p2))),.5*(s+t)

def tangents(points,k=8):
    result=[]
    for i,p in enumerate(points):
        near=sorted((j for j in range(len(points)) if j!=i),
          key=lambda j:(points[j][0]-p[0])**2+(points[j][1]-p[1])**2)[:k]
        q=np.array([[points[j][0]-p[0],points[j][1]-p[1]] for j in near])
        q=q-q.mean(axis=0); vals,vecs=np.linalg.eigh(q.T@q); v=vecs[:,int(np.argmax(vals))]
        result.append(v/np.linalg.norm(v))
    return result

def projection_jacobian(P,cam):
    q=sub(P,cam["C"]); z=dot(q,cam["f"])
    return np.array([[cam["r"][i]/z-dot(q,cam["r"])*cam["f"][i]/z**2 for i in range(3)],
                     [cam["u"][i]/z-dot(q,cam["u"])*cam["f"][i]/z**2 for i in range(3)]])

def unoriented_angle(a,b):
    return math.acos(min(1.,max(-1.,abs(float(np.dot(a,b))))))

def rectified_coordinates(points,cam,xaxis,yaxis,zaxis):
    out=[]
    for p in points:
        d=unit(add(add(mul(p[0],cam["r"]),mul(p[1],cam["u"])),cam["f"]))
        z=dot(d,zaxis)
        out.append((dot(d,xaxis)/z,dot(d,yaxis)/z))
    return out

def assignment(left,right,L,R,model,sigma):
    F=fundamental(L,R); use_orientation=model=="C_surface_orientation"
    tl=tangents(left) if use_orientation else None
    tr=tangents(right) if use_orientation else None
    xaxis=unit(sub(R["C"],L["C"]))
    zraw=unit(add(L["f"],R["f"]))
    zaxis=unit(sub(zraw,mul(dot(zraw,xaxis),xaxis)))
    yaxis=unit(cross(zaxis,xaxis))
    lrect=rectified_coordinates(left,L,xaxis,yaxis,zaxis)
    rrect=rectified_coordinates(right,R,xaxis,yaxis,zaxis)
    candidates=[]
    for i,p in enumerate(left):
        for j,q in enumerate(right):
            if model=="A_rectified_disparity":
                disparity=lrect[i][0]-rrect[j][0]
                depth=.12/disparity if disparity>0 else math.inf
                if 1.5<depth<9:
                    cost=abs(math.log(depth/4.))
                    if cost<.90: candidates.append((cost,i,j))
                continue
            epi=sampson(F,p,q)
            if epi>max(.0015,4*sigma): continue
            tri=triangulate(L,p,R,q)
            if tri is None: continue
            P,gap,depth=tri
            if not 1.5<depth<9: continue
            cost=epi/max(sigma,1e-5)+.20*gap/max(depth*sigma,1e-5)+.10*abs(math.log(depth/4.))
            if use_orientation:
                JL=projection_jacobian(P,L); JR=projection_jacobian(P,R)
                pred=JR@(np.linalg.pinv(JL)@tl[i])
                if np.linalg.norm(pred)<1e-10: continue
                pred/=np.linalg.norm(pred)
                cost+=unoriented_angle(pred,tr[j])/.35
                if cost>=8.: continue
            elif cost>=6.: continue
            candidates.append((cost,i,j))
    candidates.sort(); usedL=set(); usedR=set(); result=[]
    for cost,i,j in candidates:
        if i not in usedL and j not in usedR:
            usedL.add(i); usedR.add(j); result.append((i,j))
    return result

def make_trial(seed,sigma=.001,outliers=12,occlusion=.20,nu=24,nv=2):
    rng=random.Random(seed); world=surface(nu,nv)
    L=camera((-.06,0.,0.)); R=camera((.06,0.,0.))
    left=project(world,L,sigma,rng); right_all=project(world,R,sigma,rng)
    visible=[i for i in range(len(world)) if rng.random()>occlusion]
    right=[right_all[i] for i in visible]
    right += [(rng.uniform(-.24,.24),rng.uniform(-.15,.15)) for _ in range(outliers)]
    permutation=list(range(len(right))); rng.shuffle(permutation)
    right=[right[k] for k in permutation]
    truth={(i,permutation.index(visible.index(i))) for i in visible}
    return left,right,truth,L,R

def score(left,right,truth,L,R,model,sigma):
    pred=assignment(left,right,L,R,model,sigma)
    tp=sum(pair in truth for pair in pred); fp=len(pred)-tp; fn=len(truth)-tp
    precision=tp/(tp+fp) if tp+fp else 0.
    recall=tp/(tp+fn) if tp+fn else 0.
    return {"precision":precision,"recall":recall,"f1":2*precision*recall/(precision+recall) if precision+recall else 0.,
            "true_matches":tp,"false_matches":fp,"matches":len(pred)}

def run_condition(seeds,sigma,outliers,occlusion,nu=24,nv=2):
    rows={m:[] for m in MODELS}
    for seed in range(seeds):
        Lp,Rp,T,L,R=make_trial(seed,sigma,outliers,occlusion,nu,nv)
        for m in MODELS: rows[m].append(score(Lp,Rp,T,L,R,m,sigma))
    keys=("precision","recall","f1","true_matches","false_matches","matches")
    return {m:{k:mean(x[k] for x in rows[m]) for k in keys} for m in MODELS}

def run_benchmark(seeds=12,sigma=.001,outliers=12,occlusion=.20,nu=24,nv=2):
    if seeds<1 or nu<16 or nv<2 or sigma<=0 or outliers<0 or not 0<=occlusion<.8:
        raise ValueError("Invalid benchmark parameters.")
    base=run_condition(seeds,sigma,outliers,occlusion,nu,nv); sweeps={}
    for axis,values in (("noise",[.0005,.001,.0025]),("occlusion",[0,.20,.40]),("distractors",[0,12,24])):
        sweeps[axis]={}
        for val in values:
            args={"sigma":sigma,"outliers":outliers,"occlusion":occlusion}
            args[{"noise":"sigma","occlusion":"occlusion","distractors":"outliers"}[axis]]=val
            r=run_condition(seeds,**args,nu=nu,nv=nv)
            sweeps[axis][str(val)]={m:r[m]["f1"] for m in MODELS}
    return {"protocol":{"seeds":seeds,"surface_points":nu*nv,"surface":"curved non-planar ribbon with varying depth and narrow transverse width",
      "cameras":"convergent calibrated pinhole cameras, centers +/-6 cm, axes aimed at (0,0,4)",
      "noise_std_normalized_image_coordinates":sigma,"right_view_occlusion":occlusion,
      "right_view_distractors":outliers,"right_view_randomly_permuted":True,"oracle_correspondences":False},
      "results":base,"sensitivity_sweeps":sweeps,
      "models":{"A":"calibrated stereo rectification followed by horizontal disparity/depth only; no epipolar residual",
        "B":"pose-derived fundamental matrix + Sampson residual + positive-depth ray triangulation + ray-gap consistency",
        "C":"B plus local unoriented tangent PCA transported between image planes using candidate-point projection Jacobians"},
      "epistemic_status":{"results":"NUMERIC_SYNTHETIC","orientation":"local tangent-transport surrogate, not original Citti-Sarti kernel/PDE",
        "physiology":"not established"},
      "limitations":["single narrow ribbon surface, not a general textured 2-D surface",
        "perfect camera calibration and known poses","greedy one-to-one assignment",
        "local PCA depends on sampling density and clutter","depth prior centered at 4 m",
        "no real images, lens distortion, calibration error or photometric descriptors"]}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--seeds",type=int,default=12); p.add_argument("--noise",type=float,default=.001)
    p.add_argument("--outliers",type=int,default=12); p.add_argument("--occlusion",type=float,default=.20)
    p.add_argument("--nu",type=int,default=24); p.add_argument("--nv",type=int,default=2)
    a=p.parse_args()
    print(json.dumps(run_benchmark(a.seeds,a.noise,a.outliers,a.occlusion,a.nu,a.nv),indent=2))
if __name__=="__main__": main()
