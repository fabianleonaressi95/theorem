#!/usr/bin/env python3
"""Finite-difference BGTD response on the susceptibility-deformed regular B7."""
import math, numpy as np
N=7; T=2*math.pi
def build(g,tau):
 V={0:np.array([0.,0.,1.]),1:np.array([0.,0.,-1.])}; g=np.asarray(g,float)
 b=math.sin(2*math.pi/7)**2/9; c=1/9; a=2*math.cos(math.pi/7)**2/9
 for i in range(7):
  q=T*i/7; e=np.array([math.cos(q),math.sin(q),0.]); t=np.array([-math.sin(q),math.cos(q),0.])
  V[2+i]=e+tau*(b*np.dot(g,t)*t+c*g[2]*np.array([0.,0.,1.]))
 for v in (0,1): V[v]+=tau*a*np.array([g[0],g[1],0.])
 F=[(0,2+i,2+(i+1)%7) for i in range(7)]+[(1,2+(i+1)%7,2+i) for i in range(7)]
 norm=lambda x:float(np.linalg.norm(x))
 def ang(x,y): return math.acos(float(np.clip(np.dot(x,y)/(norm(x)*norm(y)),-1,1)))
 Phi={v:0. for v in V}
 for f in F:
  for s in range(3):
   v,x,y=f[s],f[(s+1)%3],f[(s+2)%3]; Phi[v]+=ang(V[x]-V[v],V[y]-V[v])
 K={v:T-Phi[v] for v in V}; frames={}
 for f in F:
  p0,p1,p2=(V[k] for k in f); ex=(p1-p0)/norm(p1-p0); n=np.cross(p1-p0,p2-p0); n/=norm(n); frames[f]=(ex,np.cross(n,ex))
 edges=([(2+i,2+(i+1)%7,"e",i) for i in range(7)]+[(0,2+i,"a",i) for i in range(7)]+[(1,2+i,"b",i) for i in range(7)])
 bd=lambda f:[(f[s],f[(s+1)%3]) for s in range(3)]
 dual={v:0. for v in V}; rec=[]
 for u,v,typ,i in edges:
  Lf=Rf=None
  for f in F:
   if (u,v) in bd(f): Lf=f
   if (v,u) in bd(f): Rf=f
  k=next(x for x in Lf if x not in (u,v)); ell=next(x for x in Rf if x not in (u,v)); L=norm(V[v]-V[u])
  def unfold(w,sgn):
   x=(norm(V[w]-V[u])**2+L**2-norm(V[w]-V[v])**2)/(2*L); y2=norm(V[w]-V[u])**2-x*x
   if y2<=0: raise ValueError("degenerate triangle")
   return np.array([x,sgn*math.sqrt(y2)])
  pu=np.zeros(2); pv=np.array([L,0.]); pk=unfold(k,1); pl=unfold(ell,-1)
  cl=(pu+pv+pk)/3; cr=(pu+pv+pl)/3
  il,ir=cl-pu,cr-pu; jl,jr=cl-pv,cr-pv
  ci=ir[0]*il[1]-ir[1]*il[0]; cj=jl[0]*jr[1]-jl[1]*jr[0]
  Au=.5*abs(ci); Av=.5*abs(cj); dual[u]+=Au; dual[v]+=Av
  phiu=math.atan2(abs(ci),float(np.dot(il,ir))); phiv=math.atan2(abs(cj),float(np.dot(jl,jr)))
  ex,ey=frames[Lf]; fx,fy=frames[Rf]
  zL=complex(np.dot(V[v]-V[u],ex),np.dot(V[v]-V[u],ey)); zR=complex(np.dot(V[u]-V[v],fx),np.dot(V[u]-V[v],fy))
  eta=math.atan2((-zL/zR).imag,(-zL/zR).real)
  rec.append((u,v,Au,Av,phiu,phiv,eta))
 alpha=[]
 for u,v,Au,Av,pu,pv,eta in rec:
  lam=(Au/dual[u]*K[u]-Av/dual[v]*K[v]-pu*K[u]/Phi[u]+pv*K[v]/Phi[v])/(Au+Av)
  alpha.append(eta+lam)
 return np.array(alpha),sum(K.values())
def diff(x,y): return math.atan2(math.sin(x-y),math.cos(x-y))
def cycles(d):
 return np.array([sum(d[7:14])]+[d[14+i]+d[i-1]+d[7+i]-d[i] for i in range(1,7)]+[d[14]+d[6]-sum(d[8:14])-d[0]])
def response(g,e):
 p,gp=build(g,e); m,gm=build(g,-e); return np.array([diff(x,y)/(2*e) for x,y in zip(p,m)]),gp,gm
def main():
 e=1e-5; out={}
 for name,g in {"x":[1,0,0],"y":[0,1,0],"z":[0,0,1],"xyz":[1,1,1]}.items():
  d,gp,gm=response(g,e); c=cycles(d)
  out[name]={"alpha_dot":d.tolist(),"cycle_sums":c.tolist(),"max_cycle":float(np.max(np.abs(c))),"gauss_bonnet":[gp,gm]}
 z,_,_=response([0,0,0],e)
 assert np.max(np.abs(z))<1e-8
 assert out["x"]["max_cycle"]>1e-3 and out["y"]["max_cycle"]>1e-3
 for r in out.values():
  assert len(r["alpha_dot"])==21 and len(r["cycle_sums"])==8
  assert max(abs(x-4*math.pi) for x in r["gauss_bonnet"])<1e-8
 print({"status":"NUMERIC_FINITE_DIFFERENCE","epsilon":e,"zero_gradient_max":float(np.max(np.abs(z))),"dual_graph":{"vertices":14,"edges":21,"cycle_rank":8},"gauge_test":"NONZERO_CYCLE_RESPONSE","responses":out})
if __name__=="__main__": main()
