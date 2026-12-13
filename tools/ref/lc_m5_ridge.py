# Provenance (Dec 14 2026): how lc_m5_curve.json was made from the M5 press photo (run in /tmp/m5 then; not part of the build).
# photo-space ridge points of the outline, left and right, sampled along the current path (via the rough H)
import numpy as np, cv2, json
p=np.load('H.npy'); H=np.array([[p[0],p[1],p[2]],[p[3],p[4],p[5]],[p[6],p[7],1.0]]); Hi=np.linalg.inv(H)
im=cv2.imread('/mnt/user-data/uploads/f60542d8-image.jpg'); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
w=cv2.warpPerspective(g,H,(1920,720),flags=cv2.INTER_CUBIC).astype(np.float32)
ours=np.load('ours.npy'); tan=np.gradient(ours,axis=0); tan/=np.linalg.norm(tan,axis=1)[:,None]; nrm=np.c_[-tan[:,1],tan[:,0]]
def tr(img,mir):
    out=[]
    for k in range(0,len(ours),2):
        P=ours[k]; n=nrm[k]; ss=np.arange(-14,9.01,0.2); pts=P[None,:]+ss[:,None]*n[None,:]
        v=cv2.remap(img,pts[:,0].astype(np.float32).reshape(1,-1),pts[:,1].astype(np.float32).reshape(1,-1),cv2.INTER_LINEAR)[0]
        if v.max()<100: continue
        thr=0.6*v.max(); i=np.argmax(v>thr)
        while i+1<len(v) and v[i+1]>=v[i]: i+=1
        # sub-pixel: parabola
        if 0<i<len(v)-1:
            a,b,c=v[i-1],v[i],v[i+1]; dd=0.5*(a-c)/(a-2*b+c+1e-9)
        else: dd=0
        s=ss[i]+dd*0.2; q=P+s*n
        if mir: q=np.array([1920-q[0],q[1]])
        out.append(q)
    out=np.array(out); Q=np.c_[out,np.ones(len(out))]@Hi.T; return (Q[:,:2]/Q[:,2:3]).tolist()
L=tr(np.ascontiguousarray(w),False); R=tr(np.ascontiguousarray(w[:, ::-1]),True)
json.dump({'L':L,'R':R},open('ridge.json','w')); print(len(L),len(R))
