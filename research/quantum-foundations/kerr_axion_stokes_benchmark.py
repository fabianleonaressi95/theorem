#!/usr/bin/env python3
"""Kerr + axion + external-Faraday polarization benchmark.

Dimensionless units: G=c=M=1. Controlled thin-emission-surface benchmark:
null geodesics and two polarization basis vectors are integrated in Kerr.
An endpoint axion rotation and a separately prescribed Faraday screen are
then added. This is NOT a self-consistent GRMHD/force-free plasma solution.
"""
from __future__ import annotations
import argparse
import csv
import numpy as np
from scipy.integrate import solve_ivp


class KerrPolarization:
    def __init__(self, spin=0.7, inclination_deg=60., r_obs=80.,
                 r_disk=(6., 20.), q_axion=1., g_agamma=.1,
                 rm0=.015, lambda2=1.):
        if abs(spin) >= 1:
            raise ValueError("|a| must be < 1")
        self.a = float(spin)
        self.thobs = np.deg2rad(inclination_deg)
        self.robs = float(r_obs)
        self.r_disk = r_disk
        self.q_axion, self.g_agamma = q_axion, g_agamma
        self.rm0, self.lambda2 = rm0, lambda2
        self.rplus = 1 + np.sqrt(1-spin*spin)

    def metric(self, x):
        _, r, th, _ = x
        a=self.a
        S=r*r+a*a*np.cos(th)**2
        D=r*r-2*r+a*a
        A=(r*r+a*a)**2-a*a*D*np.sin(th)**2
        st=np.sin(th)
        g=np.zeros((4,4))
        g[0,0]=-(1-2*r/S)
        g[0,3]=g[3,0]=-2*a*r*st**2/S
        g[1,1]=S/D
        g[2,2]=S
        g[3,3]=A*st**2/S
        return g

    def christoffel(self, x):
        g=self.metric(x)
        gi=np.linalg.inv(g)
        dg=np.zeros((4,4,4))
        steps=(0., max(1e-5,abs(x[1])*1e-5), 1e-6, 0.)
        for q in (1,2):
            xp=np.array(x,float); xm=np.array(x,float)
            xp[q]+=steps[q]; xm[q]-=steps[q]
            dg[q]=(self.metric(xp)-self.metric(xm))/(2*steps[q])
        G=np.zeros((4,4,4))
        for mu in range(4):
            for nu in range(4):
                for rho in range(4):
                    G[mu,nu,rho]=.5*sum(
                        gi[mu,s]*(dg[nu,s,rho]+dg[rho,s,nu]-dg[s,nu,rho])
                        for s in range(4))
        return G

    def zamo_tetrad(self, x):
        _,r,th,_=x
        a=self.a
        S=r*r+a*a*np.cos(th)**2
        D=r*r-2*r+a*a
        A=(r*r+a*a)**2-a*a*D*np.sin(th)**2
        lapse=np.sqrt(S*D/A)
        omega=2*a*r/A
        E=np.zeros((4,4))
        E[:,0]=[1/lapse,0,0,omega/lapse]
        E[:,1]=[0,np.sqrt(D/S),0,0]
        E[:,2]=[0,0,1/np.sqrt(S),0]
        E[:,3]=[0,0,0,np.sqrt(S/A)/np.sin(th)]
        return E

    def initial_ray(self, alpha, beta):
        a=self.a
        th=self.thobs
        r=self.robs
        lam=-alpha*np.sin(th)
        eta=beta**2+(alpha**2-a*a)*np.cos(th)**2
        x=np.array([0.,r,th,0.])
        S=r*r+a*a*np.cos(th)**2
        D=r*r-2*r+a*a
        R=((r*r+a*a)-a*lam)**2-D*(eta+(lam-a)**2)
        T=eta+a*a*np.cos(th)**2-lam**2/np.tan(th)**2
        if R<=0 or T<0:
            return None
        p=np.array([-1.,-np.sqrt(R)/D,
                    np.sign(beta if beta else 1)*np.sqrt(T),lam])
        k=np.linalg.solve(self.metric(x),p)
        E=self.zamo_tetrad(x)
        lp=p@E
        n=lp[1:]/(-lp[0])
        n/=np.linalg.norm(n)
        e1=np.cross(n,[0.,0.,1.])
        if np.linalg.norm(e1)<1e-8:
            e1=np.cross(n,[0.,1.,0.])
        e1/=np.linalg.norm(e1)
        e2=np.cross(n,e1)
        e2/=np.linalg.norm(e2)
        return x,k,E[:,1:]@e1,E[:,1:]@e2

    def rhs(self, affine, y):
        x=y[:4]
        k=y[4:8]
        f1=y[8:12]
        f2=y[12:16]
        G=self.christoffel(x)
        return np.r_[k,
            -np.einsum('mnr,n,r->m',G,k,k),
            -np.einsum('mnr,n,r->m',G,k,f1),
            -np.einsum('mnr,n,r->m',G,k,f2)]

    def ray(self, alpha, beta, rtol=2e-7):
        init=self.initial_ray(alpha,beta)
        if init is None:
            return None
        x,k,f1,f2=init
        y0=np.r_[x,k,f1,f2]

        def equator(affine,y):
            return y[2]-np.pi/2
        equator.terminal=True
        equator.direction=1

        def horizon(affine,y):
            return y[1]-(self.rplus+.02)
        horizon.terminal=True
        horizon.direction=-1

        sol=solve_ivp(self.rhs,(0,300),y0,rtol=rtol,atol=rtol*.01,
                      max_step=.5,events=(equator,horizon))
        if not len(sol.t_events[0]):
            return None
        y=sol.y[:,-1]
        x=y[:4]; k=y[4:8]; f1=y[8:12]; f2=y[12:16]
        if not self.r_disk[0] <= x[1] <= self.r_disk[1]:
            return None

        # Toroidal magnetic field in the local ZAMO frame. Optically thin
        # synchrotron EVPA is perpendicular to the projected magnetic field.
        E=self.zamo_tetrad(x)
        g=self.metric(x)
        p=g@k
        lp=p@E
        n=lp[1:]/(-lp[0])
        n/=np.linalg.norm(n)
        femloc=np.cross(n,[0.,0.,1.])
        if np.linalg.norm(femloc)<1e-10:
            return None
        femloc/=np.linalg.norm(femloc)
        fem=E[:,1:]@femloc
        chi_transport=np.arctan2(fem@g@f2,fem@g@f1)

        # Axion string profile a=q*phi/(2*pi); phi is unwrapped along the ray.
        dphi=-x[3]  # phi_observer - phi_emitter; observer phi=0
        da=self.q_axion*dphi/(2*np.pi)
        chi_axion=.5*self.g_agamma*da

        # Prescribed external Faraday screen, RM(b)=RM0 exp[-(b/8M)^2].
        impact=np.hypot(alpha,beta)
        rm=self.rm0*np.exp(-(impact/8.)**2)
        chi_faraday=rm*self.lambda2

        # Smooth annular emissivity envelope; not a GRMHD emissivity model.
        intensity=float(np.exp(-.5*((x[1]-10.)/5.)**2))
        chis=(chi_transport,chi_transport+chi_axion,
              chi_transport+chi_axion+chi_faraday)
        stokes=[]
        for chi in chis:
            stokes.append((intensity,intensity*np.cos(2*chi),
                           intensity*np.sin(2*chi),0.))

        null=float(k@g@k)
        orth=max(abs(float(k@g@f1)),abs(float(k@g@f2)))
        normerr=max(abs(float(f1@g@f1)-1),abs(float(f2@g@f2)-1),
                    abs(float(f1@g@f2)))
        return dict(alpha=alpha,beta=beta,r_emit=float(x[1]),
            phi_emit=float(x[3]),chi_transport=chi_transport,chi_axion=chi_axion,
            chi_faraday=chi_faraday,I=intensity,
            Q_transport=stokes[0][1],U_transport=stokes[0][2],
            Q_axion=stokes[1][1],U_axion=stokes[1][2],
            Q_total=stokes[2][1],U_total=stokes[2][2],
            null_residual=null,polarization_orthogonality_error=orth,
            screen_orthonormality_error=normerr)


def make_map(nalpha=17, nbeta=12, spin=.7, inclination=60.):
    model=KerrPolarization(spin=spin,inclination_deg=inclination)
    rows=[]
    for beta in np.linspace(.5,12.,nbeta):
        for alpha in np.linspace(-10.,10.,nalpha):
            ray=model.ray(float(alpha),float(beta))
            if ray is not None:
                rows.append(ray)
    return rows


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--nalpha",type=int,default=17)
    parser.add_argument("--nbeta",type=int,default=12)
    parser.add_argument("--output",default="kerr_axion_stokes.csv")
    args=parser.parse_args()
    rows=make_map(args.nalpha,args.nbeta)
    if not rows:
        raise SystemExit("No rays intersected the prescribed emitting annulus.")
    with open(args.output,"w",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("valid rays:",len(rows))
    for key in ("chi_transport","chi_axion","chi_faraday","null_residual",
                "polarization_orthogonality_error","screen_orthonormality_error"):
        values=np.array([row[key] for row in rows])
        print(f"{key}: min={values.min():.8g} max={values.max():.8g} "
              f"maxabs={np.max(np.abs(values)):.3g}")
    print("Stokes convention: Q=I cos(2 chi), U=I sin(2 chi), V=0.")
    print("Limitations: prescribed toroidal field, emissivity and external RM; "
          "no plasma-current closure or metric backreaction.")


if __name__=="__main__":
    main()
