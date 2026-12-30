# Montserrat, una palabra por vez, y un toque de zoom en cada golpe
import cv2,numpy as np,subprocess as sp
from PIL import Image,ImageDraw,ImageFont
from plan12 import *
import numpy as np
F=30
def tx(s,px,peso):
    f=ImageFont.truetype('Montserrat.ttf',px);f.set_variation_by_axes([peso]);im=Image.new('L',(1080,px*2),0)
    ImageDraw.Draw(im).text((540,px),s,255,font=f,anchor='mm' if 0 else 'ms' );return np.asarray(im,'f4')/255
I=[(t,tx(w,84 if w=='Feliz 2027' else 52,700)) for w,t in W]
y=np.arange(1920)[:,None,None];band=(1-.2*np.exp(-((y-990)/280.)**2)).astype('f4')
o=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','mudo.mp4'],stdin=sp.PIPE)
CF=next(t for w,t in W if w=='Feliz 2027')   # cierre: combo serif gruesa + linea fina
L=[(CF,cv2.imread('feliz.png',-1)[...,3].astype('f4')/255),(CF+.27,cv2.imread('ano.png',-1)[...,3].astype('f4')/255)]
SB=[np.clip(cv2.GaussianBlur(a,(0,0),16)*.5,0,.3)[...,None] for _,a in L]
n=0
for i in range(len(P)):
    v=cv2.VideoCapture(f'seg/{i:02d}.mp4');k0=n
    while 1:
        k,x=v.read()
        if not k:break
        e=(n-k0) if i else 99
        if n/F>=FIN-.02:e=n-round(FIN*F)
        z=1+0*np.exp(-e/2.6)
        if z>1.001:x=cv2.warpAffine(x,np.float32([[z,0,540*(1-z)],[0,z,960*(1-z)]]),(1080,1920),flags=cv2.INTER_LINEAR)
        s=n/F+.02;x=x*band
        if s>=CF:
            for (t0,a),b in zip(L,SB):
                u=min(1,max(0,(s-t0+1/30)/.2));u=1-(1-u)**3
                if u<=0:continue
                D=np.float32([[1,0,0],[0,1,26*(1-u)]]);m=cv2.warpAffine(a,D,(1080,1920))[...,None]*u
                x=x*(1-b*u);x=x*(1-m)+np.array([246,251,253],'f4')*m
            o.stdin.write(np.clip(x,0,255).astype('u1').tobytes());n+=1;continue
        M=([j for j in I if j[0]<=s] or I[:1])[-1][1];h=M.shape[0];top=1005-h//2
        m=M[...,None];q=slice(top,top+h);sh=np.clip(cv2.GaussianBlur(M,(0,0),11)*1.5,0,.5)[...,None];x[q]=x[q]*(1-sh);x[q]=x[q]*(1-m)+np.array([246,251,253],'f4')*m
        o.stdin.write(np.clip(x,0,255).astype('u1').tobytes());n+=1
o.stdin.close();o.wait();print(n,round(TOTAL*F))
