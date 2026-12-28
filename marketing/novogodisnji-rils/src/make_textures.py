"""Tileable paper textures: fibre bump, tint, wood, felt."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import os, sys
OUT=sys.argv[1]; N=1024
rng=np.random.default_rng(7)

def octave(n,beta=1.6,lo=2,hi=400):
    """tileable noise shaped in frequency"""
    f=np.fft.fft2(rng.standard_normal((n,n)))
    k=np.hypot(*np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(n)*n))
    s=np.where((k>=lo)&(k<=hi),1/np.maximum(k,1)**(beta/2),0)
    a=np.real(np.fft.ifft2(f*s)); a-=a.mean(); return a/a.std()

def fibres(n,count,lmin,lmax,w,blur,seed):
    """short curved paper fibres, wrapped at the borders"""
    r=np.random.default_rng(seed); S=2
    im=Image.new('L',(n*S,n*S),0); d=ImageDraw.Draw(im)
    for _ in range(count):
        x,y=r.uniform(0,n*S,2); a=r.uniform(0,np.pi*2); L=r.uniform(lmin,lmax)*S; c=r.normal(0,.05)
        pts=[]; st=6
        for i in range(int(L/st)):
            pts.append((x,y)); x+=np.cos(a)*st; y+=np.sin(a)*st; a+=c+r.normal(0,.05)
        if len(pts)<2: continue
        v=int(r.uniform(60,255))
        for ox in (-n*S,0,n*S):
            for oy in (-n*S,0,n*S):
                q=[(p[0]+ox,p[1]+oy) for p in pts]
                if max(p[0] for p in q)<0 or min(p[0] for p in q)>n*S or max(p[1] for p in q)<0 or min(p[1] for p in q)>n*S: continue
                d.line(q,fill=v,width=max(1,int(w*S)))
    im=im.resize((n,n),Image.LANCZOS)
    if blur: im=im.filter(ImageFilter.GaussianBlur(blur))
    a=np.asarray(im,float); a-=a.mean(); return a/(a.std()+1e-6)

def save(a,name,lo,hi):
    a=np.clip((a-lo)/(hi-lo),0,1); Image.fromarray((a*255).astype('uint8')).save(os.path.join(OUT,name))

fib=fibres(N,5200,18,70,1.0,.6,1); fib2=fibres(N,900,40,140,1.6,.8,2)
grain=octave(N,.3,120,512); mid=octave(N,1.4,8,120); low=octave(N,2.2,1,8)
bump=.50*fib+.35*fib2+.55*grain+.55*mid
save(bump/bump.std(),'paper_bump.png',-3.2,3.2)
tint=1-.030*np.clip(fib2,0,3)/3-.018*(mid)-.012*grain-.02*low
# a few darker specks, like recycled card
sp=np.random.default_rng(5); im=Image.new('L',(N,N),0); d=ImageDraw.Draw(im)
for _ in range(260):
    x,y=sp.uniform(4,N-4,2); r=sp.uniform(.5,1.6); d.ellipse((x-r,y-r,x+r,y+r),fill=int(sp.uniform(60,190)))
tint-=np.asarray(im.filter(ImageFilter.GaussianBlur(.5)),float)/255*.10
save(tint,'paper_tint.png',.80,1.06)
# kraft/wood grain (stretched noise)
f=np.fft.fft2(np.random.default_rng(3).standard_normal((N,N)))
ky,kx=np.meshgrid(np.fft.fftfreq(N)*N,np.fft.fftfreq(N)*N,indexing='ij')
k=np.hypot(kx*9,ky); s=np.where(k>2,1/np.maximum(k,1)**1.05,0)
wood=np.real(np.fft.ifft2(f*s)); wood/=wood.std(); save(wood,'wood.png',-3,3)
# felt: dense, long, soft fibres
felt=fibres(N,9000,25,90,1.2,1.0,9)*.8+octave(N,1.0,20,300)*.5; save(felt/felt.std(),'felt.png',-3,3)
print('textures ok')
