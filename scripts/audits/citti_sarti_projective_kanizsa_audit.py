#!/usr/bin/env python3
"""Reproducible synthetic Kanizsa audit: oriented vs projective coupling.

This is a new numerical proxy, NOT a reproduction of the 128x128 natural-image
samples used by Citti & Sarti (2022). It uses four parametric pacman inducers.
Dependencies: numpy, scipy.
"""
from __future__ import annotations
import argparse, csv, json, math
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.optimize import minimize


def make_kanizsa(n: int, shape: str, misalignment_deg: float,
                 radius: float = 0.17, opening_deg: float = 78.0) -> np.ndarray:
    """Four black disks with inward-facing white sectors; values in [0,1]."""
    yy, xx = np.mgrid[-1:1:complex(n), -1:1:complex(n)]
    if shape == "square":
        centers = [(-0.43,-0.43),(0.43,-0.43),(0.43,0.43),(-0.43,0.43)]
    elif shape == "diamond":
        centers = [(0.0,-0.56),(0.56,0.0),(0.0,0.56),(-0.56,0.0)]
    else:
        raise ValueError(shape)
    image = np.ones((n,n), dtype=float)
    half = math.radians(opening_deg/2)
    mis = math.radians(misalignment_deg)
    for cx,cy in centers:
        dx,dy = xx-cx, yy-cy
        r = np.hypot(dx,dy)
        inward = math.atan2(-cy,-cx) + mis
        ang = np.arctan2(dy,dx)
        diff = np.angle(np.exp(1j*(ang-inward)))
        disk = r <= radius
        opening = np.abs(diff) <= half
        image[disk & ~opening] = 0.0
    return image


def grad_forward(u: np.ndarray) -> tuple[np.ndarray,np.ndarray]:
    gx = np.zeros_like(u); gy = np.zeros_like(u)
    gx[:,:-1] = u[:,1:] - u[:,:-1]
    gy[:-1,:] = u[1:,:] - u[:-1,:]
    return gx,gy


def grad_adjoint(vx: np.ndarray, vy: np.ndarray) -> np.ndarray:
    out = np.zeros_like(vx)
    out[:,:-1] -= vx[:,:-1]
    out[:,1:] += vx[:,:-1]
    out[:-1,:] -= vy[:-1,:]
    out[1:,:] += vy[:-1,:]
    return out


def field_from_image(image: np.ndarray, sigma: float):
    smooth = gaussian_filter(image, sigma=sigma, mode="reflect")
    ax,ay = grad_forward(smooth)
    rho = np.hypot(ax,ay)
    nx = np.divide(ax, rho, out=np.zeros_like(ax), where=rho>1e-12)
    ny = np.divide(ay, rho, out=np.zeros_like(ay), where=rho>1e-12)
    return ax,ay,rho,nx,ny


def directional_regularizers(ax, ay, nx, ny, rho):
    # Discrete proxy for |X_1,A A|^2 and |X_3,A A|^2.
    dax_dy, dax_dx = np.gradient(ax)
    day_dy, day_dx = np.gradient(ay)
    tx,ty = ny,-nx
    x1ax = tx*dax_dx + ty*dax_dy
    x1ay = tx*day_dx + ty*day_dy
    x3ax = nx*dax_dx + ny*dax_dy
    x3ay = nx*day_dx + ny*day_dy
    active = rho > 1e-10
    r1 = float(np.sum((x1ax[active]**2 + x1ay[active]**2)))
    r3 = float(np.sum((x3ax[active]**2 + x3ay[active]**2)))
    return r1,r3


def solve_one(image, model, field_sign=1.0, sigma=1.5, delta=1e-3,
              maxiter=500, tol=1e-8):
    ix,iy = grad_forward(image)
    ax,ay,rho,nx,ny = field_from_image(image,sigma)
    # Reverse the oriented representative while leaving rho and [A] unchanged.
    ax = field_sign*ax; ay = field_sign*ay
    nx = field_sign*nx; ny = field_sign*ny
    r1,r3 = directional_regularizers(ax,ay,nx,ny,rho)
    # Fixed A: this directional regularizer is constant in u.
    reg_term = r1
    shape = image.shape
    def fun(flat):
        u=flat.reshape(shape); gx,gy=grad_forward(u)
        fidelity=(gx-ix)**2+(gy-iy)**2
        if model == "oriented":
            coupling=(gx-ax)**2+(gy-ay)**2
            px=2.0*(gx-ix + gx-ax)
            py=2.0*(gy-iy + gy-ay)
        else:
            dot=nx*gx+ny*gy
            root=np.sqrt(dot*dot+delta*delta)
            coupling=gx*gx+gy*gy+rho*rho-2*rho*(root-delta)
            coeff=rho*dot/root
            px=2.0*(gx-ix + gx-coeff*nx)
            py=2.0*(gy-iy + gy-coeff*ny)
        value=float(np.sum(fidelity+coupling)+reg_term)
        grad=grad_adjoint(px,py)
        return value,grad.ravel()
    result=minimize(fun,image.ravel().copy(),method="L-BFGS-B",jac=True,
                    options={"maxiter":maxiter,"ftol":tol,"gtol":tol,"maxls":30})
    u=result.x.reshape(shape)
    gx,gy=grad_forward(u)
    if model == "oriented":
        eplus=float(np.sum((gx-ax)**2+(gy-ay)**2))
        eminus=float(np.sum((gx+ax)**2+(gy+ay)**2))
        sign_gap=abs(eplus-eminus)
    else:
        dot=nx*gx+ny*gy
        root=np.sqrt(dot*dot+delta*delta)
        eplus=float(np.sum(gx*gx+gy*gy+rho*rho-2*rho*(root-delta)))
        eminus=eplus
        sign_gap=abs(eplus-eminus)
    return {"u":u,"success":bool(result.success),"message":str(result.message),
            "iterations":int(result.nit),"objective":float(result.fun),
            "regularizer_constant":float(reg_term),"sign_gap":float(sign_gap),
            "r1":r1,"r3":r3,"rho_max":float(rho.max())}


def completion_score(u: np.ndarray, shape: str, n: int, band: float=0.035) -> float:
    """Operational gradient-energy contrast; not a validated psychophysical measure."""
    gy,gx=np.gradient(u)
    mag=np.hypot(gx,gy)
    if shape == "square":
        Y,X=np.indices(u.shape); X=2*X/(n-1)-1; Y=2*Y/(n-1)-1
        m1=(np.abs(np.abs(X)-0.43)<band) & (np.abs(Y)<0.43)
        m2=(np.abs(np.abs(Y)-0.43)<band) & (np.abs(X)<0.43)
        target=m1|m2
    else:
        Y,X=np.indices(u.shape); X=2*X/(n-1)-1; Y=2*Y/(n-1)-1
        target=(np.abs(np.abs(X+Y)-0.56)<band)|(np.abs(np.abs(X-Y)-0.56)<band)
    Y,X=np.indices(u.shape); X=2*X/(n-1)-1; Y=2*Y/(n-1)-1
    control=(np.hypot(X,Y)>0.68)&(np.hypot(X,Y)<0.88)
    if target.sum()==0 or control.sum()==0: return float("nan")
    return float(mag[target].mean()-mag[control].mean())


def algebraic_regressions(seed=7):
    rng=np.random.default_rng(seed); n=11
    u=rng.normal(size=(n,n)); vx=rng.normal(size=(n,n)); vy=rng.normal(size=(n,n))
    gx,gy=grad_forward(u)
    lhs=float(np.sum(gx*vx+gy*vy)); rhs=float(np.sum(u*grad_adjoint(vx,vy)))
    adjoint_residual=abs(lhs-rhs)
    ax=rng.normal(size=(n,n)); ay=rng.normal(size=(n,n))
    rho=np.hypot(ax,ay); nx=np.divide(ax,rho,out=np.zeros_like(ax),where=rho>0)
    ny=np.divide(ay,rho,out=np.zeros_like(ay),where=rho>0)
    gx,gy=grad_forward(rng.normal(size=(n,n))); delta=1e-3
    def phi(s):
        sx=s*nx; sy=s*ny; dot=sx*gx+sy*gy
        return float(np.sum(gx*gx+gy*gy+rho*rho-2*rho*(np.sqrt(dot*dot+delta*delta)-delta)))
    proj_sign_residual=abs(phi(1)-phi(-1))
    oriented_plus=float(np.sum((gx-ax)**2+(gy-ay)**2))
    oriented_minus=float(np.sum((gx+ax)**2+(gy+ay)**2))
    oriented_identity_residual=abs((oriented_plus-oriented_minus)+4*float(np.sum(gx*ax+gy*ay)))
    vx=rng.normal(size=(n,n)); vy=rng.normal(size=(n,n)); h=1e-6
    def phi_of(x,y):
        dot=nx*x+ny*y
        return float(np.sum(x*x+y*y+rho*rho-2*rho*(np.sqrt(dot*dot+delta*delta)-delta)))
    dot=nx*gx+ny*gy; root=np.sqrt(dot*dot+delta*delta)
    px=2*gx-2*rho*dot/root*nx
    py=2*gy-2*rho*dot/root*ny
    fd=(phi_of(gx+h*vx,gy+h*vy)-phi_of(gx-h*vx,gy-h*vy))/(2*h)
    analytic=float(np.sum(px*vx+py*vy))
    projective_gradient_residual=abs(fd-analytic)/max(1.0,abs(fd),abs(analytic))
    assert adjoint_residual < 1e-10
    assert proj_sign_residual < 1e-10
    assert oriented_identity_residual < 1e-10
    assert projective_gradient_residual < 1e-7
    return {"discrete_adjoint_residual":adjoint_residual,
            "projective_sign_invariance_residual":proj_sign_residual,
            "oriented_sign_identity_residual":oriented_identity_residual,
            "projective_coupling_gradient_relative_residual":projective_gradient_residual}


def run(args):
    out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    rows=[]; fields={}
    for shape in ("square","diamond"):
        for angle in (0.0,6.0,12.0):
            image=make_kanizsa(args.size,shape,angle)
            np.save(out/f"stimulus_{shape}_{int(angle):02d}.npy",image)
            for model in ("oriented","projective"):
                for sign in (1.0,-1.0):
                    r=solve_one(image,model,sign,args.sigma,args.delta,args.maxiter,args.tol)
                    score=completion_score(r["u"],shape,args.size)
                    tag=f"{shape}_{int(angle):02d}_{model}_{'plus' if sign>0 else 'minus'}"
                    np.save(out/f"u_{tag}.npy",r["u"])
                    fields[(shape,int(angle),model,sign)]=r["u"]
                    rows.append({"shape":shape,"misalignment_deg":int(angle),"model":model,
                                 "field_sign":int(sign),"success":r["success"],"iterations":r["iterations"],
                                 "objective":r["objective"],"completion_score":score,
                                 "sign_gap_at_solution":r["sign_gap"],"regularizer_R1":r["r1"],
                                 "regularizer_R3":r["r3"],"rho_max":r["rho_max"],
                                 "message":r["message"]})
                    print(f"{shape:7s} {angle:>2.0f} {model:10s} sign={int(sign):+d} "
                          f"ok={r['success']} it={r['iterations']:3d} C={score:+.6e}")
    invariance=[]
    for shape in ("square","diamond"):
        for angle in (0,6,12):
            for model in ("oriented","projective"):
                up=fields[(shape,angle,model,1.0)]; um=fields[(shape,angle,model,-1.0)]
                gap=float(np.linalg.norm(up-um)/max(np.linalg.norm(up),1e-15))
                invariance.append({"shape":shape,"misalignment_deg":angle,"model":model,
                                   "relative_solution_gap_under_A_to_minus_A":gap})
                print(f"INVARIANCE {shape:7s} {angle:2d} {model:10s} relative_gap={gap:.3e}")
    with (out/"results.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    summary={"classification":"NUMERIC_SYNTHETIC_FIXED_FIELD_SUBPROBLEM",
             "not_reproduction_of_Citti_Sarti_original_images":True,
             "not_full_joint_minimization_in_(u,A)":True,
             "grid_size":args.size,"sigma":args.sigma,"delta":args.delta,
             "maxiter":args.maxiter,"optimizer":"scipy.optimize.L-BFGS-B",
             "n_runs":len(rows),"all_optimizers_success":all(x["success"] for x in rows),
             "algebraic_regressions":algebraic_regressions(),
             "sign_invariance_tests":invariance,"runs":rows}
    (out/"summary.json").write_text(json.dumps(summary,indent=2))
    print("WROTE",out/"results.csv")
    print("WROTE",out/"summary.json")

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--size",type=int,default=96)
    p.add_argument("--sigma",type=float,default=1.5)
    p.add_argument("--delta",type=float,default=1e-3)
    p.add_argument("--maxiter",type=int,default=300)
    p.add_argument("--tol",type=float,default=1e-8)
    p.add_argument("--out",default="projective_kanizsa_results")
    run(p.parse_args())
