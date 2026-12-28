"""Turn the project's logo PNG into cut-out shapes and one-line thread paths."""
import cv2, numpy as np, json, sys
from skimage.morphology import skeletonize
im=cv2.imread(sys.argv[1],cv2.IMREAD_UNCHANGED); print(im.shape)
a=im[...,3] if im.shape[2]==4 else np.full(im.shape[:2],255,np.uint8)
rgb=im[...,:3][...,::-1].astype(int)
print('alpha',a.min(),a.max(),'corner',rgb[0,0],a[0,0])
def near(c,t=40): return (np.abs(rgb-np.array(c)).sum(2)<t)&(a>128)
cols,cn=np.unique(rgb[a>250].reshape(-1,3),axis=0,return_counts=True)
o=np.argsort(-cn)[:6]; print([(tuple(cols[i]),int(cn[i])) for i in o])
pin=near(cols[[i for i in o if not (cols[i]>250).all() and cols[i].sum()>100][0]],60).astype(np.uint8)
cs,_=cv2.findContours(pin,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea)[:,0,:]
print('pin bbox',c.min(0),c.max(0))
black=((rgb.sum(2)<200)&(a>128)).astype(np.uint8)
ys,xs=np.where(black); print('paw bbox',xs.min(),ys.min(),xs.max(),ys.max())
# filled ink outlines (for small sizes)
big=cv2.resize(black*255,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); big=(cv2.GaussianBlur(big,(0,0),2)>127).astype(np.uint8)
cs,h=cv2.findContours(big,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
ink=[(x[:,0,:]/4).tolist() for x in cs if cv2.contourArea(x)>30]
# centre lines (for the thread)
sk=skeletonize(big>0); 
n,lab=cv2.connectedComponents(sk.astype(np.uint8),connectivity=8); print('strokes',n-1,[int((lab==i).sum()) for i in range(1,n)])
json.dump(dict(pin=c[::6].tolist(),ink=ink,skel=[(np.argwhere(lab==i)[:,::-1]/4).tolist() for i in range(1,n) if (lab==i).sum()>60]),open('src/logo.json','w'))
