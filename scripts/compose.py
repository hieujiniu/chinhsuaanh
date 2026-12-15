from PIL import Image, ImageFilter
import numpy as np, os, math
U='/root/.claude/uploads/1d6a9074-a92d-5c73-b4eb-77e6ef8714ce/'
bottles=['balmontee','cayard','dollari_gold','dollari1996','rato','pavo']
# box: file, upscale, [(x0,x1,ytop,ybot) left, right] in original px
boxes={
 'hop1_xanh':('a96fdf46',3,[(177,267,273,507),(307,383,273,510)]),
 'hop2_go_kinh':('1e7671e2',3,[(175,226,166,421),(261,324,155,424)]),
 'hop3_da_nau':('1a6d26d0',3,[(194,256,82,385),(310,382,94,397)]),
 'hop4_go_nho':('ae6adf80',6,[(132,154,77,166),(171,192,77,166),(38,57,80,163,'glass'),(71,86,80,163,'glass')]),
 'hop5_do':('1c6997ce',2,[(267,356,404,702),(404,524,404,711)]),
 'hop6_nau_do':('2be7f57c',2,[(284,364,396,689),(409,498,391,698)]),
}
LOGO={'hop1_xanh':(0,0,120,150),'hop2_go_kinh':(0,0,100,128),'hop5_do':(0,0,150,195),'hop6_nau_do':(0,0,150,195)}
def deskew(im):
    a=np.array(im)[:,:,3]>128; H=a.shape[0]; ys=[];cs=[]
    for y in list(range(int(H*.05),int(H*.2)))+list(range(int(H*.55),int(H*.85))):
        xs=np.where(a[y])[0]
        if len(xs): ys.append(y); cs.append((xs[0]+xs[-1])/2)
    k=np.polyfit(ys,cs,1)[0]; ang=math.degrees(math.atan(k))
    r=im.rotate(-ang,resample=Image.BICUBIC,expand=True)
    return r.crop(r.getbbox()),ang
cut={}
for b in bottles:
    cut[b],ang=deskew(Image.open(f'cut_{b}.png')); print(b,round(ang,2))
os.makedirs('out',exist_ok=True)
for bn,(f,s,slots) in boxes.items():
    base=Image.open(U+f+'-image.jpg').convert('RGB')
    if bn in LOGO:
        from PIL import ImageDraw
        ImageDraw.Draw(base).rectangle(LOGO[bn],fill=(255,255,255))
    base=base.resize((base.width*s,base.height*s),Image.LANCZOS).convert('RGBA')
    for b in bottles:
        canvas=base.copy()
        c=cut[b]
        sc=min(min((sl[3]-sl[2])*s*0.93/c.height,(sl[1]-sl[0])*s*(1.0 if bn=='hop3_da_nau' else 1.25)/c.width) for sl in slots)
        for sl in slots:
            glass=len(sl)>4
            x0,x1,yt,yb=[v*s for v in sl[:4]]
            sw,sh=x1-x0,yb-yt
            bw,bh=max(1,int(c.width*sc)),max(1,int(c.height*sc))
            bi=c.resize((bw,bh),Image.LANCZOS)
            px=int((x0+x1)/2-bw/2); py=int(yb-bh-sh*0.01)
            # soft shadow
            sa=bi.split()[3].point(lambda v:int(v*0.45))
            sh_im=Image.new('RGBA',bi.size,(0,0,0,0)); sh_im.putalpha(sa)
            pad=int(bw*0.3); shc=Image.new('RGBA',(bw+2*pad,bh+2*pad),(0,0,0,0)); shc.paste(sh_im,(pad,pad))
            shc=shc.filter(ImageFilter.GaussianBlur(bw*0.08))
            canvas.alpha_composite(shc,(px-pad+int(bw*0.08),py-pad+int(bw*0.04)))
            if glass:
                bi=bi.copy(); bi.putalpha(bi.split()[3].point(lambda v:int(v*0.8)))
            canvas.alpha_composite(bi,(px,py))
        os.makedirs(f'out/{b}',exist_ok=True)
        canvas.convert('RGB').save(f'out/{b}/{b}_{bn}.jpg',quality=93)
