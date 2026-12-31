# contador de dias con costura que avanza + cierre combo 2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,functools
F=lambda f,s:ImageFont.truetype(f+'.ttf',s)
N=F('syne8',150);M=F('syne6',62);T=F('syne8',56);CR=(255,250,240,255);RO=(200,16,46,255)
AN=1080;AL=420
def sombra(im,r=16,a=.62):
    al=im.getchannel('A').filter(ImageFilter.GaussianBlur(r)).point(lambda v:min(255,int(v*1.5*a)))
    s=Image.merge('RGBA',[Image.new('L',im.size,0)]*3+[al]);s.alpha_composite(im);return s
def arr(im):
    a=np.asarray(im).astype('f4');return a[...,:3]*a[...,3:]/255,a[...,3:]/255
AD=max(N.getlength(d) for d in '0123456789')
@functools.lru_cache(700)
def cont(n,titulo=False):
    im=Image.new('RGBA',(AN,AL),(0,0,0,0));d=ImageDraw.Draw(im);s=str(n);t='/365'
    y=235;w=N.getlength(s);W=N.getlength('288')+14+M.getlength(t);x=(AN-(w+14+M.getlength(t)))/2 if len(s)==1 and titulo else (AN+W)/2-14-M.getlength(t)-w
    d.text((x,y),s,font=N,fill=CR,anchor='ls');x+=w
    d.text((x+14,y),t,font=M,fill=CR,anchor='ls')
    if titulo:d.text((AN/2,72),'Un año en Village',font=T,fill=CR,anchor='ms')
    # costura: 13 puntadas; las hechas en rojo, las que faltan tenues
    k=13;g=14;L=(560-g*(k-1))/k;x0=(AN-560)/2;h=n/365*k
    for i in range(k):
        a=x0+i*(L+g);d.rounded_rectangle((a,285,a+L,291),3,fill=(255,250,240,105))
        if h>i:d.rounded_rectangle((a,283,a+L*min(1,h-i),293),4,fill=RO)
    return arr(sombra(im))
def cierre(parte):
    im=Image.new('RGBA',(1080,700),(0,0,0,0));d=ImageDraw.Draw(im)
    if parte==0:
        f=F('syne8',300)
        while f.getlength('2026')>930:f=F('syne8',f.size-4)
        d.text((540,520),'2026',font=f,fill=RO,anchor='ms')
        return arr(sombra(im,14,.45))
    t=Image.new('RGBA',(1080,700),(0,0,0,0));ImageDraw.Draw(t).text((400,345),'Gracias',font=F('saint',280),fill=(255,255,255,255),anchor='ms',stroke_width=1,stroke_fill=(255,255,255,255))
    return arr(sombra(t.rotate(5,Image.BICUBIC,center=(400,330)),10,.6))
def pega(fr,ar,y,op=1,x1=None,dy=0):
    c,a=ar;y=int(y+dy);h=c.shape[0];x1=1080 if x1 is None else x1
    if x1<=0:return
    r=fr[y:y+h,:x1].astype('f4');fr[y:y+h,:x1]=np.clip(r*(1-a[:,:x1]*op)+c[:,:x1]*op,0,255).astype('u1')
