#!/usr/bin/env python3
"""Blind binocular matching on a tilted 3-D conic; Python standard library only.

No cyclic order or true correspondence is supplied to any matcher. Model C
estimates unoriented local tangents independently in each image by k-NN PCA.
"""
from __future__ import annotations
import argparse, json, math, random
from statistics import mean

def scene(n=48, tilt=0.35):
    return [(0.72*math.cos(2*math.pi*i/n),
             0.48*math.cos(tilt)*math.sin(2*math.pi*i/n),
             4.0+0.48*math.sin(tilt)*math.sin(2*math.pi*i/n))
            for i in range(n)]

def project(points, cx, sigma, rng):
    return [((x-cx)/z+rng.gauss(0,sigma), y/z+rng.gauss(0,sigma))
            for x,y,z in points]

def local_tangents(points, k=6):
    """Unoriented PCA tangents; input list order is never consulted."""
    result=[]
    for i,p in enumerate(points):
        near=sorted((j for j in range(len(points)) if j!=i),
                    key=lambda j:(points[j][0]-p[0])**2+(points[j][1]-p[1])**2)[:k]
        q=[(points[j][0]-p[0],points[j][1]-p[1]) for j in near]
        mx=sum(x for x,y in q)/len(q); my=sum(y for x,y in q)/len(q)
        xx=sum((x-mx)**2 for x,y in q); yy=sum((y-my)**2 for x,y in q)
        xy=sum((x-mx)*(y-my) for x,y in q)
        result.append(0.5*math.atan2(2*xy,xx-yy))
    return result

def angle_distance(a,b):
    return abs((a-b+math.pi/2) % math.pi - math.pi/2)

def greedy_assignment(left,right,model,baseline=0.12,zmin=1.5,zmax=9.0):
    """Thresholded one-to-one assignment by globally sorted pair costs."""
    tl=local_tangents(left) if model=="C" else None
    tr=local_tangents(right) if model=="C" else None
    candidates=[]
    for i,(xl,yl) in enumerate(left):
        for j,(xr,yr) in enumerate(right):
            disparity=xl-xr
            if model=="A":
                # Disparity-only: plausible-depth prior, no epipolar residual.
                depth=baseline/disparity if disparity>0 else math.inf
                if zmin<depth<zmax:
                    score=abs(math.log(depth/4.0))
                    if score<0.90: candidates.append((score,i,j))
                continue
            if disparity<=0: continue
            depth=baseline/disparity
            if not zmin<depth<zmax: continue
            epi=abs(yl-yr)                 # calibrated parallel-camera epipolar residual
            if epi>0.0030: continue
            score=epi/0.0012 + 0.25*abs(math.log(depth/4.0))
            if model=="C":
                score += angle_distance(tl[i],tr[j])/0.35
                if score>=4.2: continue
            elif score>=3.0:
                continue
            candidates.append((score,i,j))
    candidates.sort()
    used_l=set(); used_r=set(); pairs=[]
    for score,i,j in candidates:
        if i not in used_l and j not in used_r:
            used_l.add(i); used_r.add(j); pairs.append((i,j))
    return pairs

def one_trial(seed,model,sigma=0.0015,outliers=12,occlusion=0.20,n=48):
    rng=random.Random(seed); world=scene(n)
    left=project(world,-0.06,sigma,rng)
    right_all=project(world,0.06,sigma,rng)
    visible=[i for i in range(n) if rng.random()>occlusion]
    right=[right_all[i] for i in visible]
    right += [(rng.uniform(-0.25,0.25),rng.uniform(-0.12,0.12))
              for _ in range(outliers)]
    permutation=list(range(len(right))); rng.shuffle(permutation)
    right=[right[i] for i in permutation]
    # Ground truth is consulted only after matching, for scoring.
    true_pairs={(i,permutation.index(visible.index(i))) for i in visible}
    predicted=greedy_assignment(left,right,model)
    tp=sum(pair in true_pairs for pair in predicted)
    fp=len(predicted)-tp; fn=len(true_pairs)-tp
    precision=tp/(tp+fp) if tp+fp else 0.0
    recall=tp/(tp+fn) if tp+fn else 0.0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0.0
    return {"precision":precision,"recall":recall,"f1":f1,
            "matches":len(predicted),"true_matches":tp,"false_matches":fp}

def run_benchmark(seeds=40,sigma=0.0015,outliers=12,occlusion=0.20,n=48):
    if seeds<1 or n<12 or sigma<0 or outliers<0 or not 0<=occlusion<0.8:
        raise ValueError("Invalid benchmark parameters.")
    rows={m:[one_trial(s,m,sigma,outliers,occlusion,n) for s in range(seeds)]
          for m in "ABC"}
    summary={m:{key:mean(row[key] for row in rows[m])
                for key in ("precision","recall","f1","matches","true_matches","false_matches")}
             for m in "ABC"}
    return {
      "protocol":{"seeds":seeds,"points":n,"baseline_m":0.12,
                  "angular_coordinate_noise_std":sigma,"right_view_occlusion_fraction":occlusion,
                  "right_view_distractors":outliers,
                  "scene":"tilted planar ellipse; calibrated parallel pinhole cameras",
                  "right_view_order":"randomly permuted independently on every seed",
                  "oracle_correspondences_or_cyclic_order_given_to_matchers":False},
      "models":{
        "A_disparity_only":{"score":"b/(xL-xR) plausible-depth prior; no epipolar residual","mean":summary["A"],"per_seed":rows["A"]},
        "B_calibrated_epipolar":{"score":"epipolar vertical residual + positive-depth interval + weak depth prior","mean":summary["B"],"per_seed":rows["B"]},
        "C_epipolar_plus_orientation":{"score":"B plus independently estimated unoriented local tangent PCA agreement","mean":summary["C"],"per_seed":rows["C"]}},
      "epistemic_status":{"matching_results":"NUMERIC_SYNTHETIC",
                          "orientation_gain":"PARAMETER_DEPENDENT; not physiological evidence",
                          "pascal_global_conic_constraint":"NOT USED by matcher; separate future global-consistency test",
                          "original_citti_sarti_kernel":"NOT IMPLEMENTED; C is a local tangent-association surrogate",
                          "real_images_and_human_data":"OPEN"},
      "limitations":["parallel calibrated pinhole cameras only",
                     "single tilted planar conic; no multi-object clutter or photometric descriptors",
                     "greedy one-to-one assignment, not a globally optimal graph-matching solver",
                     "PCA tangents can be unstable near endpoints, occlusions and distractors",
                     "Pascal is not used to select correspondences and cannot alone determine matching"]
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--seeds",type=int,default=40); p.add_argument("--noise",type=float,default=0.0015)
    p.add_argument("--outliers",type=int,default=12); p.add_argument("--occlusion",type=float,default=0.20)
    p.add_argument("--points",type=int,default=48); a=p.parse_args()
    print(json.dumps(run_benchmark(a.seeds,a.noise,a.outliers,a.occlusion,a.points),indent=2))
if __name__=="__main__": main()
