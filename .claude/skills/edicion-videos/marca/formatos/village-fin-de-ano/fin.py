import cv2,numpy as np,subprocess as sp
from PIL import Image,ImageDraw,ImageFont
from plan import P,TOTAL
F=30;T0=round(P[-1][0]*F);ft=open('font.txt').read().strip()
def cap(txt,px,tr):
    f=ImageFont.truetype(ft,px);
    try:f.set_variation_by_name('Bold')
    except Exception:pass
    w=sum(f.getlength(c)+tr for c in txt)-tr;im=Image.new('L',(1080,px*2),0);d=ImageDraw.Draw(im);x=(1080-w)/2
    for c in txt:d.text((x,px*.3),c,255,font=f);x+=f.getlength(c)+tr
    return np.asarray(im,'f4')/255
A=cap('Feliz 2027',176,-7);B=cap('Village Polo Club',58,-1.5)
v=cv2.VideoCapture('seg/18.mp4');n=int(v.get(7))
o=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','-video_track_timescale','30000','seg/fin.mp4'],stdin=sp.PIPE)
e=lambda x:1-(1-min(max(x,0),1))**3
for i in range(n):
    x=v.read()[1].astype('f4');t=i/F
    x*=1-.34*e(t/.6)
    for M,y,d in((A,690,.06),(B,960,.55)):
        a=e((t-d)/.4);dy=int(40*(1-a));m=(M*a)[...,None];s=slice(y+dy,y+dy+M.shape[0]);x[s]=x[s]*(1-m)+np.array([238,246,250],'f4')*m
    x*=min(1,(n-1-i)/9)
    o.stdin.write(np.clip(x,0,255).astype('u1').tobytes())
o.stdin.close();o.wait()
