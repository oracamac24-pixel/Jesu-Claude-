import io
from PIL import Image,ImageOps,ImageCms
S=ImageCms.createProfile('sRGB');M={}
R=dict(fit='1418',grab='1423',soul='1426',peney='1425',mapa='1424',fans='1412',outfits='1414',sutil='1417',calle='1419',cuerpo='1415',camisa='1416',ilus='1413',hol1='1421',hol2='1420',viejo='1428',pelota='1427')
for k,n in R.items():
    im=Image.open(f'fot/{n}.jpg');icc=im.info.get('icc_profile');im=ImageOps.exif_transpose(im).convert('RGB')
    if icc: im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(icc)),S,renderingIntent=1,outputMode='RGB')
    if k=='peney': im=im.crop((14,24,1104,1700))
    if k=='viejo':
        for q,b in(('viejo1',(0,0,540,420)),('viejo2',(0,424,540,856))): c=im.crop(b);c.save(f'pn/{q}.png');M[q]=c.size
        continue
    z=min(736/im.width,1308/im.height,1);im=im.resize((round(im.width*z),round(im.height*z)),Image.LANCZOS) if z<1 else im;im.save(f'pn/{k}.png',compress_level=1);M[k]=im.size
print(M);import json;json.dump(M,open('pn/m.json','w'))
