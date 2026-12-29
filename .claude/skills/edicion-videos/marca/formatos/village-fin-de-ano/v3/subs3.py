# una palabra por vez, chica, sin marco
import cv2,numpy as np,subprocess as sp
from PIL import Image,ImageDraw,ImageFont
from plan3 import *
F=30;D='/usr/share/fonts/opentype/inter/InterDisplay-'
def tx(s,px,peso,tr):
    f=ImageFont.truetype(D+peso+'.otf',px);w=sum(f.getlength(c)+tr for c in s)-tr;im=Image.new('L',(1080,px*2),0);d=ImageDraw.Draw(im);x=(1080-w)/2
    for c in s:d.text((x,px*.35),c,255,font=f);x+=f.getlength(c)+tr
    return np.asarray(im,'f4')/255
I=[(t,tx(w,84 if w=='Feliz 2027' else 50,'SemiBold',-2.5 if w=='Feliz 2027' else -.8)) for w,t in W]
N=round(TOTAL*F);y=np.arange(1920)[:,None,None];band=(1-.22*np.exp(-((y-990)/300.)**2)).astype('f4')
o=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','mudo.mp4'],stdin=sp.PIPE)
n=0
for i in range(len(P)):
    v=cv2.VideoCapture(f'seg/{i:02d}.mp4')
    while 1:
        k,x=v.read()
        if not k:break
        s=n/F+.02;x=x*band;q=[j for j in I if j[0]<=s] or I[:1];M=q[-1][1];top=990-M.shape[0]//2
        m=M[...,None];z=slice(top,top+M.shape[0]);x[z]=x[z]*(1-m)+np.array([244,250,252],'f4')*m
        o.stdin.write(np.clip(x,0,255).astype('u1').tobytes());n+=1
o.stdin.close();o.wait();print(n,N)
