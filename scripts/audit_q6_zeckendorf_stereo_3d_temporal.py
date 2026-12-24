#!/usr/bin/env python3
"""Audit Q6's 1+7+7+49 feature lift beside calibrated binocular 3-D reconstruction.

The combinatorial coding and stereo geometry are audited independently: no
Zeckendorf-to-retinal-coordinate decoder is assumed or claimed.
"""
from __future__ import annotations
import itertools, json, math
from pathlib import Path
import numpy as np
N=7
WEIGHTS=(1,2,3,5,8,13,21)
BASELINE=0.064
FOCAL=800.0
PRINCIPAL=np.array([640.0,360.0])

def zeckendorf_words():
    return [w for w in itertools.product((0,1), repeat=N)
            if all(not (w[i] and w[i+1]) for i in range(N-1))]

def zvalue(w): return sum(x*y for x,y in zip(w,WEIGHTS))

def lift(a,b):
    a=np.asarray(a,dtype=float); b=np.asarray(b,dtype=float)
    return np.r_[1.0,a,b,np.outer(a,b).ravel()]

def sphere_landmarks(center,radius,n=7):
    ga=math.pi*(3-math.sqrt(5)); out=[]
    for k in range(n):
        z=1-2*(k+0.5)/n; q=math.sqrt(1-z*z); th=ga*k
        out.append(center+radius*np.array([q*math.cos(th),q*math.sin(th),z]))
    return np.asarray(out)

def project(P,C,Rcw):
    local=(Rcw.T@(P-C).T).T
    if np.any(local[:,2]<=0): raise ValueError('point behind camera')
    return np.c_[FOCAL*local[:,0]/local[:,2]+PRINCIPAL[0],
                 FOCAL*local[:,1]/local[:,2]+PRINCIPAL[1]]

def ray(pixel,C,Rcw):
    q=np.array([(pixel[0]-PRINCIPAL[0])/FOCAL,(pixel[1]-PRINCIPAL[1])/FOCAL,1.])
    d=Rcw@(q/np.linalg.norm(q)); return C,d/np.linalg.norm(d)

def triangulate(r1,r2):
    o1,d1=r1; o2,d2=r2; w=o1-o2; c=float(d1@d2)
    A=np.array([[1.,-c],[-c,1.]])
    if abs(np.linalg.det(A))<1e-14: raise ValueError('parallel rays')
    s,t=np.linalg.solve(A,np.array([-d1@w,d2@w]))
    p1=o1+s*d1; p2=o2+t*d2
    return (p1+p2)/2,float(np.linalg.norm(p1-p2)),s,t

def reconstruct(P,CL,CR,Rcw):
    il=project(P,CL,Rcw); ir=project(P,CR,Rcw); rec=[]; gaps=[]
    for x,y in zip(il,ir):
        p,g,s,t=triangulate(ray(x,CL,Rcw),ray(y,CR,Rcw))
        if s<=0 or t<=0: raise AssertionError('backward ray')
        rec.append(p); gaps.append(g)
    return np.asarray(rec),np.asarray(gaps),il,ir

def rotations():
    ax,ay,az=.37,-.21,.53
    Rx=np.array([[1,0,0],[0,math.cos(ax),-math.sin(ax)],[0,math.sin(ax),math.cos(ax)]])
    Ry=np.array([[math.cos(ay),0,math.sin(ay)],[0,1,0],[-math.sin(ay),0,math.cos(ay)]])
    Rz=np.array([[math.cos(az),-math.sin(az),0],[math.sin(az),math.cos(az),0],[0,0,1]])
    return Rz@Ry@Rx

def main():
    words=zeckendorf_words()
    assert len(words)==34 and len({zvalue(w) for w in words})==34
    lifts=[lift(a,b) for a in words for b in words]
    assert len(lifts)==1156 and all(x.shape==(64,) for x in lifts)
    a,b=np.array(words[17]),np.array(words[29]); M=np.outer(a,b)
    assert np.linalg.matrix_rank(M)<=1

    center=np.array([.12,-.04,2.4]); radius=.11
    points=sphere_landmarks(center,radius)
    CL=np.array([-BASELINE/2,0.,0.]); CR=np.array([BASELINE/2,0.,0.]); I=np.eye(3)
    rec,gaps,il,ir=reconstruct(points,CL,CR,I)
    err=np.linalg.norm(rec-points,axis=1)

    R=rotations(); shift=np.array([1.7,-.8,.45])
    P2=(R@points.T).T+shift; CL2=R@CL+shift; CR2=R@CR+shift
    rec2,gaps2,_,_=reconstruct(P2,CL2,CR2,R)
    rec2back=(R.T@(rec2-shift).T).T
    frameerr=np.linalg.norm(rec2back-rec,axis=1)

    seq=[(np.array(words[i]),np.array(words[j])) for i,j in [(0,33),(7,21),(18,4),(33,0)]]
    residuals=[]
    for (a,b),(an,bn) in zip(seq[:-1],seq[1:]):
        dM=np.outer(an,bn)-np.outer(a,b)
        rhs=np.outer(an-a,b)+np.outer(a,bn-b)+np.outer(an-a,bn-b)
        residuals.append(float(np.max(np.abs(dM-rhs))))

    result={
      'scope':{'status':'NUMERIC_SYNTHETIC_AUDIT','numpy_version':np.__version__,
        'zeckendorf':{'length':N,'ascending_weights':list(WEIGHTS),'constraint':'binary, no adjacent ones',
          'word_count':len(words),'distinct_integer_values':len({zvalue(w) for w in words})},
        'interpretation_boundary':['64 entries are feature slots, not 64 independent degrees of freedom',
          '49 mixed entries are outer-product coordinates and have rank at most one',
          'no Zeckendorf-to-retinal-coordinate decoder is assumed']},
      'q6_lift':{'decomposition':[1,7,7,49],'dimension':64,'ordered_pairs':len(lifts),
        'mixed_block_shape':[7,7],'witness_mixed_block_rank':int(np.linalg.matrix_rank(M)),'rank_upper_bound':1},
      'stereo':{'baseline_m':BASELINE,'focal_pixels':FOCAL,'principal_point':PRINCIPAL.tolist(),
        'ball_center_m':center.tolist(),'ball_radius_m':radius,'landmark_count':len(points),
        'landmarks_m':points.tolist(),'left_pixels':il.tolist(),'right_pixels':ir.tolist(),
        'max_reconstruction_error_m':float(err.max()),'max_ray_gap_m':float(gaps.max()),
        'all_rays_forward':True},
      'rigid_frame_invariance':{'transformation':'same rigid rotation and translation on cameras and landmarks',
        'max_inverse_transformed_difference_m':float(frameerr.max()),'max_transformed_ray_gap_m':float(gaps2.max())},
      'temporal_relational_update':{'definition':'M_t=a_t b_t^T',
        'identity':'ΔM=Δa b^T+a Δb^T+Δa Δb^T','transitions':len(residuals),
        'max_residual':max(residuals),'status':'EXACT_IDENTITY_UP_TO_FLOATING_POINT',
        'interpretation':'discrete algebraic identity, not a physical theory of vertical time'},
      'verdict':{'34_words':'EXACT','34_squared_pairs':'EXACT','64_slot_lift':'EXACT',
        'mixed_block_rank_at_most_one':'EXACT','seven_landmark_stereo':'NUMERIC',
        'rigid_frame_invariance':'NUMERIC','temporal_update_identity':'EXACT_IDENTITY',
        'Zeckendorf_to_stereo_decoder':'OPEN','physiological_Panum_interpretation':'OPEN',
        'physical_horizontal_vertical_time_interpretation':'OPEN'}}
    out=Path(__file__).resolve().parents[1]/'audits'/'Q6_ZECKENDORF_STEREO_3D_TEMPORAL_AUDIT.json'
    out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
