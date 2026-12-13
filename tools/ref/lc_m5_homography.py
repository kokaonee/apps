# Provenance (Dec 14 2026): how lc_m5_curve.json was made from the M5 press photo (run in /tmp/m5 then; not part of the build).
import numpy as np, cv2
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
ours=np.load('ours.npy'); lab=np.load('lab.npy')
full=np.vstack([ours, np.c_[1920-ours[:,0], ours[:,1]]])
tree=cKDTree(full)
ys,xs=np.nonzero((lab==38)|(lab==37)); P=np.c_[xs,ys].astype(float)
P=P[::3]
def apply(p,P):
    H=np.array([[p[0],p[1],p[2]],[p[3],p[4],p[5]],[p[6],p[7],1.0]])
    Q=np.c_[P,np.ones(len(P))]@H.T; return Q[:,:2]/Q[:,2:3]
p0=[1/1.256,0,-79/1.256, 0,1/1.313,-305/1.313, 0,0]
f=lambda p: tree.query(apply(p,P))[0]
r=least_squares(f,p0,loss='soft_l1',f_scale=3)
d=f(r.x); print('median',np.median(d),'p90',np.percentile(d,90)); np.save('H.npy',r.x); print(r.x)
