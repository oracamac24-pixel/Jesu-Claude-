# Fotos naturales: sin filtro, completas y nunca agrandadas. Solo se pasan a sRGB y al tamaño del video.
import io,glob,numpy as np
from PIL import Image,ImageOps,ImageCms
import pillow_heif; pillow_heif.register_heif_opener()
from concurrent.futures import ThreadPoolExecutor
CR=(239,233,221);S=ImageCms.createProfile('sRGB')
def abre(n):
    im=Image.open((glob.glob(f'../fot2/o/{n}.*')+glob.glob(f'../fot/{n}.*'))[0]);icc=im.info.get('icc_profile');im=ImageOps.exif_transpose(im).convert('RGB')
    nom='-'
    if icc:
        p=ImageCms.ImageCmsProfile(io.BytesIO(icc));nom=ImageCms.getProfileDescription(p).strip();im=ImageCms.profileToProfile(im,p,S,renderingIntent=1,outputMode='RGB')
    if n=='1345': im=im.crop((0,0,1080,1836)) # fuera la franja con texto de otra cuenta
    return im,nom
def cabe(im,w,h):
    k=min(w/im.width,h/im.height,1);return im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS) if k<1 else im
L=dict(barrel='1341',cuerpo='1104',torso='1072',calle='1339',barrel2='1344',barrel3='1346',pinza='1342',pinza2='1343',look='9353',zapato='5290',risa='5342',mocasin='4712',zapa='1122',gris1='4797',boot='4816b',hotel='5388',puerta='5473',ancho='1340',botas='1345',ruedo='4833',mio='9356',azul='1347',gris2='4836')
A={}
def f(kv):
    k,n=kv;im,nom=abre(n);A[k]=im;q=cabe(im,960,1700) if n=='1345' else cabe(im,1084,1920) if n=='1341' else cabe(im,1080,1920);C=Image.new('RGB',(1080,1920),CR);x,y=(1080-q.width)//2,(1920-q.height)//2
    if q.width==1080 and q.height>1830: y=(1920-q.height)//2
    C.paste(q,(x,y));C.save(f'pn/{k}.png',compress_level=1)
    a=np.asarray(C)[1390:1465,380:700].mean()/255
    return k,n,nom,im.size,q.size,round(float(a),2),C.resize((225,400))
R=list(ThreadPoolExecutor(3).map(f,L.items()))
for r in R: print(*r[:6])
for k in ('azul','gris2','barrel','barrel3','barrel2','mio','pinza','gris1','botas','ancho','zapa','risa','hotel','puerta','pinza2','torso'):
    cabe(A[k],520,960).save(f'pn/c_{k}.png',compress_level=1)
    cabe(A[k],488,770).save(f'pn/g_{k}.png',compress_level=1)
for k in ('boot','botas','ancho','cuerpo'): cabe(A[k],960,1300).save(f'pn/f_{k}.png',compress_level=1)
# marco parejo: mismo ancho y mismo centro para todas las que no llenan la pantalla
for k in ('barrel2','barrel3','azul','pinza2','pinza','mocasin','boot','ancho','botas'): q=cabe(A[k],736,1308);q.save(f'pn/m_{k}.png',compress_level=1);print('marco',k,q.size)
for k in ('puerta','hotel'): q=cabe(A[k],440,960);q.save(f'pn/c_{k}.png',compress_level=1);print('duo',k,q.size)
H=Image.new('RGB',(9*230,2*405),'red')
for i,r in enumerate(R): H.paste(r[6],(i%9*230,i//9*405))
H.save('pn.jpg')
