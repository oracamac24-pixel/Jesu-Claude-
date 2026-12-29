import cv2,numpy as np,subprocess as sp,json
from PIL import Image,ImageDraw,ImageFont
from plan2 import *
F=30;D='/usr/share/fonts/opentype/inter/InterDisplay-'
def tx(s,px,peso='SemiBold',tr=-1.2):
    f=ImageFont.truetype(D+peso+'.otf',px);W=lambda s:sum(f.getlength(c)+tr for c in s)
    L=[s]
    if W(s)>800:
        w=s.split();k=min(range(1,len(w)),key=lambda k:max(W(' '.join(w[:k])),W(' '.join(w[k:]))));L=[' '.join(w[:k]),' '.join(w[k:])]
    lh=int(px*1.16);im=Image.new('L',(1080,lh*len(L)+px//2),0);d=ImageDraw.Draw(im)
    for i,l in enumerate(L):
        x=(1080-W(l))/2
        for c in l:d.text((x,i*lh),c,255,font=f);x+=f.getlength(c)+tr
    return np.asarray(im,'f4')/255
I=[(t(a),tx(s,66)) for a,s in S if s];FI=t(17.46);A=tx('Feliz 2027',150,'Bold',-6)
N=round(TOTAL*F);y=np.arange(1920)[:,None,None]
# oscurecido muy difuso en la franja del texto, sin borde ni marco
band=1-.26*np.exp(-((y-985)/330.)**2)
o=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','mudo.mp4'],stdin=sp.PIPE)
n=0
for i in range(len(P)):
    v=cv2.VideoCapture(f'seg/{i:02d}.mp4')
    while 1:
        k,x=v.read()
        if not k:break
        s=n/F+.001;x=x*band.astype('f4')
        if s>=FI:
            a=1-(1-min((s-FI)/.3,1))**3;M=A;top=890+int(26*(1-a))
        else:
            q=[j for j in I if j[0]<=s][-1];a=min((s-q[0])/.1+.25,1);M=q[1];top=985-M.shape[0]//2
        m=(M*a)[...,None];z=slice(top,top+M.shape[0]);x[z]=x[z]*(1-m)+np.array([244,250,252],'f4')*m
        o.stdin.write(np.clip(x,0,255).astype('u1').tobytes());n+=1
o.stdin.close();o.wait();print(n,N)
