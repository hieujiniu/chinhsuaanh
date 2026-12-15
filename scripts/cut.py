from PIL import Image, ImageFilter
import numpy as np, cv2
names=['balmontee','cayard','dollari_gold','dollari1996','rato','pavo']
def runs(row):
    xs=np.where(row)[0]
    if not len(xs): return []
    br=np.where(np.diff(xs)>1)[0]; st=[xs[0]]+[xs[b+1] for b in br]; en=[xs[b] for b in br]+[xs[-1]]
    return list(zip(st,en))
for k in names:
    im=np.array(Image.open(f'src_{k}.png')); ma=np.array(Image.open(f'mask_{k}.png')).astype(np.float32)
    b=ma>128
    if k in ('cayard','dollari_gold'):
        H=b.shape[0]; cs=[];ys=[]
        for y in range(H):
            r=runs(b[y])
            if len(r)>=2 and r[0][1]-r[0][0]>40: cs.append((r[0][0]+r[0][1])/2); ys.append(y)
        p=np.polyfit(ys,cs,1)
        keep=np.zeros_like(b)
        for y in range(H):
            r=runs(b[y])
            if not r: continue
            if len(r)>=2 and r[0][1]-r[0][0]>40: L,R=r[0]
            else:
                L=r[0][0]; R=int(2*np.polyval(p,y)-L)
            keep[y,L:R+1]=True
        b=b&keep
    n,lab,st,_=cv2.connectedComponentsWithStats(b.astype(np.uint8))
    big=1+np.argmax(st[1:,4]); b=lab==big
    a=np.where(b,ma,0).astype(np.uint8)
    a=cv2.erode(a,np.ones((3,3),np.uint8))
    ys,xs=np.where(a>20); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
    out=np.dstack([im,a])[y0:y1+1,x0:x1+1]
    Image.fromarray(out).save(f'cut_{k}.png'); print(k,out.shape)
