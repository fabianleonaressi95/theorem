#!/usr/bin/env python3
"""Controlled ablation of blind binocular matching; standard library only."""
from __future__ import annotations
import argparse, json, math, random
from statistics import mean

VARIANTS=("A_disparity","B_epipolar","C_full","C_no_epipolar",
          "C_no_depth_prior","C_orientation_only")

def scene(n=48,tilt=.35):
    return [(0.72*math.cos(2*math.pi*i/n),
             .48*math.cos(tilt)*math.sin(2*math.pi*i/n),
             4+.48*math.sin(tilt)*math.sin(2*math.pi*i/n)) for i in range(n)]

def project(points,cx,sigma,rng):
    return [((x-cx)/z+rng.gauss(0,sigma),y/z+rng.gauss(0,sigma)) for x,y,z in points]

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

def assignment(left,right,variant,baseline=.12,zmin=1.5,zmax=9.0):
    use_orientation=variant.startswith("C_")
    tl=tangents(left) if use_orientation else None
    tr=tangents(right) if use_orientation else None
    pairs=[]
    for i,(xl,yl) in enumerate(left):
        for j,(xr,yr) in enumerate(right):
            disparity=xl-xr
            if disparity<=0: continue
            depth=baseline/disparity
            if variant=="A_disparity":
                if zmin<depth<zmax:
                    cost=abs(math.log(depth/4.0))
                    if cost<.90: pairs.append((cost,i,j))
                continue
            if variant not in ("C_no_depth_prior","C_orientation_only") and not zmin<depth<zmax:
                continue
            epi=abs(yl-yr)
            if variant not in ("C_no_epipolar","C_orientation_only") and epi>.003:
                continue
            orient=angle_distance(tl[i],tr[j])/.35 if use_orientation else 0.0
            if variant=="C_full":
                cost=epi/.0012+.25*abs(math.log(depth/4.0))+orient
                if cost>=4.2: continue
            elif variant=="C_no_epipolar":
                cost=.25*abs(math.log(depth/4.0))+orient
                if cost>=4.2: continue
            elif variant=="C_no_depth_prior":
                cost=epi/.0012+orient
                if cost>=4.2: continue
            elif variant=="C_orientation_only":
                cost=orient
                if cost>=4.2: continue
            else:
                cost=epi/.0012+.25*abs(math.log(depth/4.0))
                if cost>=3.0: continue
            pairs.append((cost,i,j))
    pairs.sort()
    used_l=set(); used_r=set(); result=[]
    for cost,i,j in pairs:
        if i not in used_l and j not in used_r:
            used_l.add(i); used_r.add(j); result.append((i,j))
    return result

def make_trial(seed,sigma=.0015,outliers=12,occlusion=.20,n=48):
    rng=random.Random(seed); world=scene(n)
    left=project(world,-.06,sigma,rng); right_all=project(world,.06,sigma,rng)
    visible=[i for i in range(n) if rng.random()>occlusion]
    right=[right_all[i] for i in visible]
    right += [(rng.uniform(-.25,.25),rng.uniform(-.12,.12)) for _ in range(outliers)]
    permutation=list(range(len(right))); rng.shuffle(permutation)
    right=[right[i] for i in permutation]
    truth={(i,permutation.index(visible.index(i))) for i in visible}
    return left,right,truth

def score(left,right,truth,variant):
    predicted=assignment(left,right,variant)
    tp=sum(p in truth for p in predicted); fp=len(predicted)-tp; fn=len(truth)-tp
    precision=tp/(tp+fp) if tp+fp else 0.0
    recall=tp/(tp+fn) if tp+fn else 0.0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0.0
    return {"precision":precision,"recall":recall,"f1":f1,
            "true_matches":tp,"false_matches":fp,"matches":len(predicted)}

def run_condition(seeds,sigma,outliers,occlusion,n=48):
    rows={v:[] for v in VARIANTS}
    for seed in range(seeds):
        left,right,truth=make_trial(seed,sigma,outliers,occlusion,n)
        for v in VARIANTS: rows[v].append(score(left,right,truth,v))
    keys=("precision","recall","f1","true_matches","false_matches","matches")
    return {v:{k:mean(r[k] for r in rows[v]) for k in keys} for v in VARIANTS}

def run_ablation(seeds=40,sigma=.0015,outliers=12,occlusion=.20,n=48):
    if seeds<1 or n<12 or sigma<0 or outliers<0 or not 0<=occlusion<.8:
        raise ValueError("Invalid benchmark parameters.")
    base=run_condition(seeds,sigma,outliers,occlusion,n)
    sweeps={}
    for axis,values in (("noise",[.0005,.0015,.003]),
                        ("occlusion",[0,.20,.40]),
                        ("distractors",[0,12,24])):
        sweeps[axis]={}
        for value in values:
            args={"sigma":sigma,"outliers":outliers,"occlusion":occlusion}
            args[{"noise":"sigma","occlusion":"occlusion","distractors":"outliers"}[axis]]=value
            r=run_condition(seeds,**args,n=n)
            sweeps[axis][str(value)]={v:r[v]["f1"] for v in ("B_epipolar","C_full")}
    return {"protocol":{"seeds":seeds,"points":n,"baseline_m":.12,
                        "noise_std_normalized_image_coordinates":sigma,
                        "right_view_occlusion":occlusion,"right_view_distractors":outliers,
                        "right_view_randomly_permuted":True,
                        "oracle_order_or_correspondences_given":False},
            "ablation":base,"sensitivity_sweeps":sweeps,
            "model_definitions":{
              "A_disparity":"positive disparity and plausible depth window; no epipolar residual",
              "B_epipolar":"positive disparity, depth window, epipolar residual and weak 4 m depth prior",
              "C_full":"B plus unoriented local tangent PCA agreement",
              "C_no_epipolar":"C with epipolar residual/filter removed",
              "C_no_depth_prior":"C with weak 4 m depth prior removed; positive disparity and depth window retained",
              "C_orientation_only":"positive disparity plus tangent agreement; no epipolar residual or depth prior"},
            "epistemic_status":{"results":"NUMERIC_SYNTHETIC",
              "C":"local tangent-PCA surrogate, not original Citti-Sarti kernel/PDE",
              "pascal":"not used for matching; see dossier for incidence limitation",
              "physiology":"not established"},
            "limitations":["parallel calibrated pinhole cameras and one tilted planar ellipse",
              "greedy one-to-one assignment, not globally optimal graph matching",
              "the 4 m prior is a hand-set scene prior and can bias other depth distributions",
              "no image texture, lens distortion, convergent cameras or real images"]}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--seeds",type=int,default=40); p.add_argument("--noise",type=float,default=.0015)
    p.add_argument("--outliers",type=int,default=12); p.add_argument("--occlusion",type=float,default=.20)
    p.add_argument("--points",type=int,default=48); a=p.parse_args()
    print(json.dumps(run_ablation(a.seeds,a.noise,a.outliers,a.occlusion,a.points),indent=2))
if __name__=="__main__": main()
