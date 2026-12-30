import cv2,numpy as np,subprocess as sp
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
from concurrent.futures import ThreadPoolExecutor
from luz import luz
f=TTFont('../../let/inter-tight/package/files/inter-tight-latin-700-normal.woff2');f.flavor=None;f.save('it.ttf')
def rot(s,z=58,w=1080):
    F=ImageFont.truetype('it.ttf',z);W=int(F.getlength(s))+z*2;im=Image.new('RGBA',(W,int(z*1.9)));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,W-1,im.height-1),im.height//2,fill=(239,233,221,255));d.text((z,im.height/2),s,font=F,fill=(43,38,34),anchor='lm');return np.array(im)
def pon(im,r,y):
    x=(im.shape[1]-r.shape[1])//2;a=r[...,3:]/255.;q=im[y:y+r.shape[0],x:x+r.shape[1]];q[:]=(q*(1-a)+r[...,2::-1]*a).astype('u1');return im
C=(np.interp(np.arange(256)/255,[0,.5,.8,1],[0,.49,.74,.88])*255).astype('u1')
def zoom(im,s,cx=.5,cy=.55):
    h,w=im.shape[:2];x,y=int((w-w/s)*cx),int((h-h/s)*cy);return cv2.resize(im[y:y+int(h/s),x:x+int(w/s)],(w,h),interpolation=cv2.INTER_CUBIC)
R=[cv2.imread(f'raw/a{i:04d}.png') for i in range(1,57)]
def f4(im):
    l=luz(im);return [zoom(cv2.LUT(im[:,::-1],C),1.12),zoom(im,1.12),l[:,::-1].copy(),l]
with ThreadPoolExecutor(4) as e:Q=list(e.map(f4,R))
N=['1  Como está','2  Como en el espejo','3  Luz pareja y más lejos','4  Luz pareja, en espejo'];T=[rot(s) for s in N];t=[rot(s,30) for s in N]
o=sp.Popen('ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p cm.mp4',shell=True,stdin=sp.PIPE)
for k in range(4):
    for q in Q:o.stdin.write(pon(q[k].copy(),T[k],240).tobytes())
for rep in(0,1):
    for q in Q:
        p=[pon(cv2.resize(x,(540,960),interpolation=cv2.INTER_AREA),t[k],60) for k,x in enumerate(q)];o.stdin.write(np.vstack([np.hstack(p[:2]),np.hstack(p[2:])]).tobytes())
o.stdin.close();o.wait();cv2.imwrite('cara.jpg',cv2.resize(np.hstack([pon(q,T[k],240) for k,q in enumerate(Q[20])]),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
