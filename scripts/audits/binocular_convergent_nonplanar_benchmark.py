#!/usr/bin/env python3
"""Blind matching for convergent cameras and a non-planar 3-D curve."""
from __future__ import annotations
import argparse, json, math, random
from statistics import mean

VARIANTS=("A_disparity","B_epipolar","C_epipolar_orientation")

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def mul(s,a): return tuple(s*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def norm(a): return math.sqrt(dot(a,a))
def unit(a): return mul(1/norm(a),a)
def scene(n=56):
    return [(0.72*math.cos(2*math.pi*i/n),
             0.48*math.sin(2*math.pi*i/n),
             4.0+0.34*math.sin(2*math.pi*i/n)+0.16*math.sin(4*math.pi*i/n))
            for i in range(n)]

def camera(center,target=(0.0,0.0,4.0)):
    f=unit(sub(target,center)); r=unit(cross(f,(0.0,1.0,0.0))); u=unit(cross(r,f))
    return {"C":center,"r":r,"u":u,"f":f}

def project(points,cam,sigma,rng):
    out=[]
    for p in points:
        q=sub(p,cam["C"]); z=dot(q,cam["f"])
        out.append((dot(q,cam["r"])/z+rng.gauss(0,sigma),
                    dot(q,cam["u"])/z+rng.gauss(0,sigma)))
    return out

def rel_pose(left,right):
    # X_R = R_rel X_L + t_rel, with camera coordinates ordered (right,up,forward).
    axes=("r","u","f")
    R=tuple(tuple(dot(right[a],left[b]) for b in axes) for a in axes)
    delta=sub(left["C"],right["C"])
    t=tuple(dot(right[a],delta) for a in axes)
    return R,t

def matvec(M,x): return tuple(dot(row,x) for row in M)
def transpose(M): return tuple(tuple(M[i][j] for i in range(3)) for j in range(3))
def skew(t): return ((0,-t[2],t[1]),(t[2],0,-t[0]),(-t[1],t[0],0))
def matmul(A,B):
    BT=transpose(B)
    return tuple(tuple(dot(row,col) for col in BT) for row in A)
def fundamental(left,right):
    R,t=rel_pose(left,right)
    return matmul(skew(t),R)

def sampson(F,p,q):
    x=(p[0],p[1],1.0); y=(q[0],q[1],1.0)
    Fx=matvec(F,x); Fty=matvec(transpose(F),y)
    e=dot(y,Fx)
    den=Fx[0]**2+Fx[1]**2+Fty[0]**2+Fty[1]**2
    return abs(e)/math.sqrt(max(den,1e-18))

def ray(cam,p):
    d=unit(add(add(mul(p[0],cam["r"]),mul(p[1],cam["u"])),cam["f"]))
    return cam["C"],d

def ray_geometry(camL,pL,camR,pR):
    c1,d1=ray(camL,pL); c2,d2=ray(camR,pR); w=sub(c1,c2)
    b=dot(d1,d2); d=dot(d1,w); e=dot(d2,w); den=1-b*b
    if den<1e-10: return None
    s=(b*e-d)/den; t=(e-b*d)/den
    if s<=0 or t<=0: return None
    p1=add(c1,mul(s,d1)); p2=add(c2,mul(t,d2))
    midpoint=mul(.5,add(p1,p2))
    return norm(sub(p1,p2)), .5*(s+t), midpoint

def tangents(points,k=6):
    out=[]
    for i,p in enumerate(points):
        near=sorted((j for j in range(len(points)) if j!=i),
                    key=lambda j:(points[j][0]-p[0])**2+(points[j][1]-p[1])**2)[:k]
        q=[(points[j][0]-p[0],points[j][1]-p[1]) for j in near]
        mx=mean(x for x,y in q); my=mean(y for x,y in q)
        xx=sum((x-mx)**2 for x,y in q); yy=sum((y-my)**2 for x,y in q)
        xy=sum((x-mx)*(y-my) for x,y in q)
        out.append(.5*math.atan2(2*xy,xx-yy))
    return out

def angle_distance(a,b):
    return abs((a-b+math.pi/2)%math.pi-math.pi/2)

def assignment(left,right,camL,camR,variant,sigma):
    F=fundamental(camL,camR); use_orientation=(variant=="C_epipolar_orientation")
    tl=tangents(left) if use_orientation else None
    tr=tangents(right) if use_orientation else None
    candidates=[]
    for i,p in enumerate(left):
        for j,q in enumerate(right):
            disparity=p[0]-q[0]
            if variant=="A_disparity":
                # Naive parallel-camera disparity prior: deliberately no epipolar geometry.
                z=.12/disparity if disparity>0 else math.inf
                if 1.5<z<9:
                    cost=abs(math.log(z/4.0))
                    if cost<1.0: candidates.append((cost,i,j))
                continue
            epi=sampson(F,p,q)
            if epi>max(0.0015,4.0*sigma): continue
            rg=ray_geometry(camL,p,camR,q)
            if rg is None: continue
            gap,depth,_=rg
            if not 1.5<depth<9.0: continue
            # Normalize ray miss by angular measurement uncertainty times range.
            geometric=gap/max(depth*sigma,1e-5)
            cost=epi/max(sigma,1e-5)+0.20*geometric+0.10*abs(math.log(depth/4.0))
            if use_orientation:
                cost += angle_distance(tl[i],tr[j])/.40
                if cost>=8.0: continue
            elif cost>=6.0: continue
            candidates.append((cost,i,j))
    candidates.sort()
    usedL=set(); usedR=set(); result=[]
    for cost,i,j in candidates:
        if i not in usedL and j not in usedR:
            usedL.add(i); usedR.add(j); result.append((i,j))
    return result

def make_trial(seed,sigma=.001,outliers=12,occlusion=.20,n=56):
    rng=random.Random(seed); world=scene(n)
    camL=camera((-.06,0.0,0.0)); camR=camera((.06,0.0,0.0))
    left=project(world,camL,sigma,rng); rightAll=project(world,camR,sigma,rng)
    visible=[i for i in range(n) if rng.random()>occlusion]
    right=[rightAll[i] for i in visible]
    right += [(rng.uniform(-.24,.24),rng.uniform(-.15,.15)) for _ in range(outliers)]
    perm=list(range(len(right))); rng.shuffle(perm); right=[right[k] for k in perm]
    truth={(i,perm.index(visible.index(i))) for i in visible}
    return left,right,truth,camL,camR

def score(left,right,truth,camL,camR,variant,sigma):
    pred=assignment(left,right,camL,camR,variant,sigma)
    tp=sum(pair in truth for pair in pred); fp=len(pred)-tp; fn=len(truth)-tp
    precision=tp/(tp+fp) if tp+fp else 0.0
    recall=tp/(tp+fn) if tp+fn else 0.0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0.0
    return {"precision":precision,"recall":recall,"f1":f1,"true_matches":tp,
            "false_matches":fp,"matches":len(pred)}

def run_condition(seeds,sigma,outliers,occlusion,n=56):
    rows={v:[] for v in VARIANTS}
    for seed in range(seeds):
        L,R,T,cL,cR=make_trial(seed,sigma,outliers,occlusion,n)
        for v in VARIANTS: rows[v].append(score(L,R,T,cL,cR,v,sigma))
    keys=("precision","recall","f1","true_matches","false_matches","matches")
    return {v:{k:mean(row[k] for row in rows[v]) for k in keys} for v in VARIANTS}

def run_benchmark(seeds=40,sigma=.001,outliers=12,occlusion=.20,n=56):
    if seeds<1 or n<16 or sigma<=0 or outliers<0 or not 0<=occlusion<.8:
        raise ValueError("Invalid benchmark parameters.")
    base=run_condition(seeds,sigma,outliers,occlusion,n)
    sweeps={}
    for axis,values in (("noise",[.0005,.001,.0025]),("occlusion",[0,.20,.40]),("distractors",[0,12,24])):
        sweeps[axis]={}
        for val in values:
            args={"sigma":sigma,"outliers":outliers,"occlusion":occlusion}
            args[{"noise":"sigma","occlusion":"occlusion","distractors":"outliers"}[axis]]=val
            r=run_condition(seeds,**args,n=n)
            sweeps[axis][str(val)]={v:r[v]["f1"] for v in VARIANTS}
    return {"protocol":{"seeds":seeds,"points":n,"baseline_m":.12,
       "cameras":"convergent pinhole cameras, centers +/-6 cm, axes aimed at (0,0,4)",
       "scene":"non-planar 3-D warped ellipse; depth varies along curve",
       "noise_std_normalized_image_coordinates":sigma,"right_view_occlusion":occlusion,
       "right_view_distractors":outliers,"right_view_randomly_permuted":True,
       "oracle_order_or_correspondences_given":False},
       "results":base,"sensitivity_sweeps":sweeps,
       "models":{"A":"naive parallel-camera horizontal disparity depth prior",
         "B":"calibrated fundamental matrix Sampson residual + positive ray intersection + ray-gap consistency + weak depth prior",
         "C":"B plus unoriented local tangent PCA agreement"},
       "epistemic_status":{"results":"NUMERIC_SYNTHETIC",
         "C":"orientation surrogate, not original Citti-Sarti kernel/PDE",
         "physiology":"not established"},
       "limitations":["single non-planar 3-D curve, calibrated cameras and known poses",
         "greedy one-to-one assignment, not globally optimal graph matching",
         "no texture descriptors, lens distortion, calibration error or real images",
         "scene prior centered at 4 m; robustness to different depth distributions remains open"]}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--seeds",type=int,default=40); p.add_argument("--noise",type=float,default=.001)
    p.add_argument("--outliers",type=int,default=12); p.add_argument("--occlusion",type=float,default=.20)
    p.add_argument("--points",type=int,default=56); a=p.parse_args()
    print(json.dumps(run_benchmark(a.seeds,a.noise,a.outliers,a.occlusion,a.points),indent=2))
if __name__=="__main__": main()
