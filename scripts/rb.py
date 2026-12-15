from rembg import remove, new_session
from PIL import Image
U='/root/.claude/uploads/1d6a9074-a92d-5c73-b4eb-77e6ef8714ce/'
names={'balmontee':'6c95b393','cayard':'30929c61','dollari_gold':'6954b1c0','dollari1996':'cc0a5e59','rato':'ea3f14ca','pavo':'6ae07258'}
s=new_session('isnet-general-use')
for k,v in names.items():
    im=Image.open(U+v+'-image.jpg').convert('RGB')
    m=remove(im,session=s,only_mask=True)
    m.save(f'mask_{k}.png')
    im.save(f'src_{k}.png')
    # preview
    p=Image.composite(im,Image.new('RGB',im.size,(0,255,0)),m).resize((480,640))
    p.save(f'prev_{k}.jpg')
