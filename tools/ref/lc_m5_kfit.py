# Provenance (Dec 14 2026): how lc_m5_curve.json was made from the M5 press photo (run in /tmp/m5 then; not part of the build).
import numpy as np, json
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
D=np.array(json.load(open('pts2.json'))); D=D[(D[:,0]<745)]; D=D[~((D[:,1]>600)&(D[:,0]>700))]
tr=cKDTree(D)
K=24
def curve(p,n=1500):
    yb,l0,L=p[0],p[1],p[2]; kn=np.abs(p[3:3+K])
    s=np.linspace(0,L,n); ks=np.interp(s,np.linspace(0,L,K),kn)
    th=np.pi+np.r_[0,np.cumsum((ks[1:]+ks[:-1])/2*np.diff(s))]
    x=np.r_[0,np.cumsum((np.cos(th[1:])+np.cos(th[:-1]))/2*np.diff(s))]; y=np.r_[0,np.cumsum((np.sin(th[1:])+np.sin(th[:-1]))/2*np.diff(s))]
    x0=745.6-l0
    flat=np.c_[np.linspace(745.6,x0,200),np.full(200,yb)]
    return np.vstack([flat,np.c_[x0+x,yb+y]]), ks
def f(p):
    S,ks=curve(p); d1=cKDTree(S).query(D)[0]; d2=tr.query(S[::5])[0]
    sm=np.diff(np.abs(p[3:3+K]))*300   # smoothness of the curvature
    return np.concatenate([d1,0.3*d2,sm])
c6=json.load(open('chain6.json'))
p0=[636,428,1250]+[0.004]*K
# rough init curvature from chain6: arcs radii and lengths
ks=[];
for k,l in zip(c6[2:8],c6[8:14]): ks+= [k]*max(1,int(round(l/1250*K)))
ks=(ks+[ks[-1]]*K)[:K]; p0=[636,428,sum(c6[8:14])]+ks
r=least_squares(f,p0,loss='soft_l1',f_scale=1.5,x_scale=[1,10,10]+[0.001]*K,max_nfev=3000)
p=r.x; S,ks=curve(p); d=cKDTree(S).query(D)[0]
print('rms',np.sqrt((d**2).mean()),'median',np.median(d),'p95',np.percentile(d,95)); print('end',S[-1].round(1),'yb',p[0].round(2),'l0',p[1].round(1),'L',p[2].round(1))
print('radii',[round(1/max(abs(v),1e-5)) for v in p[3:3+K]])
json.dump(p.tolist(),open('kfit.json','w'))
