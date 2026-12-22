import os
from PIL import Image,ImageFilter,ImageDraw,ImageOps
import numpy as np
S=os.path.dirname(os.path.abspath(__file__));F=open(S+'/ht.txt').read().split('\n')
INK=np.array([22,41,107])
def ink(n,name,box=(0,0,1,1),w=900,erase=()):
    im=Image.open(S+'/'+F[n]).convert('L');W,H=im.size;d=ImageDraw.Draw(im)
    for e in erase: d.polygon([(x*W,y*H) for x,y in e],fill=255)
    im=im.crop((int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)))
    a=np.asarray(im).astype(float);al=np.clip((238-a)/190,0,1)
    A=Image.fromarray((al*255).astype('uint8'));bb=A.point(lambda v:255 if v>60 else 0).getbbox();A=A.crop(bb)
    if A.width>w:A=A.resize((w,round(A.height*w/A.width)),Image.LANCZOS)
    o=Image.merge('RGBA',[Image.new('L',A.size,int(c)) for c in INK]+[A]);o.save('img/'+name+'.webp',quality=82,alpha_quality=88,method=6)
    return name,o
R=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
O=[ink(37,'baile',(0,0,1,.93)),
 ink(3,'autora',(0,0,1,.925),620,[R(0,.90,.16,1)]),
 ink(56,'carruaje',(0,0,1,.95),760,[R(.84,.9,1,1)]),
 ink(81,'diligencia',w=640), ink(29,'calesa',w=700), ink(31,'cena',w=700),
 ink(19,'vals',(0,0,.885,1),760),
 ink(82,'llegada',(0,0,1,.905),480,[R(.85,.86,1,1)]),
 ink(35,'caballeros',(0,0,1,.895),520,[R(.72,.86,1,1)]),
 ink(11,'damas',(0,0,1,.9),560,[R(.7,.9,1,1)]),
 ink(99,'tocador',(0,0,1,.89),560,[R(.72,.84,1,.95)]),
 ink(24,'biombo',(0,0,1,.93),600,[R(.86,.87,1,1)]),
 ink(25,'paseo',(0,0,1,.83),600,[R(.93,.8,1,1)]),
 ink(14,'salon',(0,0,1,.9),560,[R(0,.88,.25,1)]),
 ink(7,'pavorreal',w=640,erase=[[(0,0),(.735,0),(.735,.115),(.70,.15),(.55,.20),(.40,.235),(.22,.26),(0,.26)],R(.44,.27,1,.5)])]
c=Image.new('RGB',(8*190,2*200),(253,251,246))
for k,(n,o) in enumerate(O):
    t=o.copy();t.thumbnail((184,190));c.paste(t,(k%8*190,k//8*200),t)
c.save(S+'/inked.jpg',quality=85)
# papel
rng=np.random.default_rng(3);n=512
b=np.zeros((n,n))
for s,k in ((64,.9),(8,.9),(1,2.6)):
    q=rng.normal(size=(n//s,n//s));q=np.asarray(Image.fromarray(np.tile(q,(3,3)).astype('float32')).resize((3*n,3*n),Image.BICUBIC))[n:2*n,n:2*n];b+=q*k
p=np.stack([253+b,250.5+b,243+b*1.15],-1).clip(0,255).astype('uint8');Image.fromarray(p).save('img/papel.webp',quality=72)
# sobre: lacre vino -> azul
def shift(rgb):
    x=rgb.astype(float)/255;mx=x.max(-1);mn=x.min(-1);r,g,bl=x[...,0],x[...,1],x[...,2]
    red=(r-g)/(mx+1e-6);bg=(g-bl)/(mx+1e-6)
    m=np.clip((red-.28)/.16,0,1)*np.clip((.34-bg)/.12,0,1)*np.clip((.62-g)/.15,0,1)
    L=(.55*r+.3*g+.15*bl)
    t=np.stack([L*.42,L*.72,L*1.75],-1).clip(0,1)
    return ((x*(1-m[...,None])+t*m[...,None])*255).round().astype('uint8')
im=shift(np.asarray(Image.open('sobre.jpg').convert('RGB')));Image.fromarray(im).save(S+'/sobre_azul.jpg',quality=90)
N=33;g=np.linspace(0,255,N);bb,gg,rr=np.meshgrid(g,g,g,indexing='ij');t=shift(np.stack([rr,gg,bb],-1))/255
open(S+'/l.cube','w').write(f'LUT_3D_SIZE {N}\n'+'\n'.join('%.5f %.5f %.5f'%tuple(v) for v in t.reshape(-1,3)))

import shutil
for a,b in (('baile','portada'),('diligencia','iglesia'),('vals','salon-recepcion')):shutil.copyfile(f'img/{a}.webp',f'img/{b}.webp')
