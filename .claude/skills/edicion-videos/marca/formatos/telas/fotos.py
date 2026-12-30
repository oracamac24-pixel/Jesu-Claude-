import io,json
from PIL import Image,ImageOps,ImageCms
S=ImageCms.createProfile('sRGB');M={}
R=dict(verde='1470',marron='1471',muestras='1472',camisa='1473',playa='1474',batido='1475',helado='1476',rosa='1477',naranja='1478',sillas='1479',planta='1480',bolas='1481',bolsa='1482',friday='1484',beach='1485',pano='1486',lino='1487',camino='1488',columna='1489',auto='1490',cafe='1491',lancha='1492')
for k,n in R.items():
    im=Image.open(f'fot/{n}.jpg');icc=im.info.get('icc_profile');im=ImageOps.exif_transpose(im).convert('RGB')
    if icc: im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(icc)),S,renderingIntent=1,outputMode='RGB')
    if k=='cafe': im=im.crop((0,232,1080,1350))
    z=min(736/im.width,1308/im.height,1);im=im.resize((round(im.width*z),round(im.height*z)),Image.LANCZOS) if z<1 else im;im.save(f'pn/{k}.png',compress_level=1);M[k]=im.size
print(M);open('mm.js','w').write('const MM='+json.dumps(M))
