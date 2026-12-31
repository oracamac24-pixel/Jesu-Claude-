import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from voz9 import out
FPS=60;W=1080
CR=(255,252,246);CA=(255,222,170);CE=(196,222,242)
ws,ws3,isi,scr,be='ws4','ws3','isi','allura','besley'
B=lambda t,s:(t,s,'ws5',45,CR,'up',0)
# tarjeta: (fin en la grabacion, [(renglon y, [(palabra, segundo de la grabacion, letra, cuerpo, color, efecto, espaciado)])])
Y1,Y2,Y3=1376,1462,1548
T=[
(2.93,[(Y1,[B('Hace',1.39),('años',1.60,isi,92,CA,'foco',0)]),(Y2,[B('que hacemos',1.90),B('ropa',2.36)])]),
(4.72,[(Y1,[B('pero el año',3.06),B('pasado',3.44)]),(Y2+12,[B('por',4.07),('primera vez',4.16,scr,118,CA,'traza',0)])]),
(6.25,[(Y1,[B('abrimos',4.74),B('nuestro',5.16)]),(Y2+4,[('LOCAL A LA CALLE',5.42,be,58,CR,'cartel',5)])]),
(8.25,[(Y1,[B('y',7.06),B('queremos',7.14)]),(Y2+22,[('agradecerte',7.40,scr,132,CA,'traza',0)])]),
(9.45,[(Y1+30,[B('por cada',8.56),('compra',8.84,isi,92,CR,'foco',0)])]),
(11.10,[(Y1,[B('en el',9.64),('LOCAL',9.86,be,46,CR,'up',4)]),(Y2,[B('y en la',10.08),('tienda online',10.54,'ws5',50,CE,'tipeo',0)])]),
(15.75,[(Y1-20,[B('por cada',12.47),('mensaje',12.76,isi,80,CR,'foco',0)]),(Y2-20,[B('cada',13.66),('comentario',13.84,isi,80,CR,'foco',0)]),(Y3-20,[B('y cada',14.48),('consulta',14.92,isi,80,CA,'foco',0)])]),
(17.72,[(Y1,[B('En',15.92),('INVIERNO',16.04,ws,56,CE,'foco',14)]),(Y2+4,[B('viniste por un',16.48),('abrigo',17.16,be,58,CR,'up',0)])]),
(19.55,[(Y1,[B('En',17.83),('verano',18.00,scr,122,CA,'traza',0)]),(Y2+14,[B('volviste por una',18.36),('camisa',19.06,isi,88,CR,'foco',0)])]),
(20.95,[(Y1+36,[B('Cambió la',20.2),('ropa',20.50,'*',92,CA,'cambia',0)])]),
(22.10,[(Y1,[B('lo único que',21.08)]),(Y2+4,[('no va a cambiar',21.60,be,52,CR,'up',0)])]),
(23.60,[(Y1,[B('son las',22.12),('ganas',22.62,isi,92,CA,'foco',0)]),(Y2+4,[B('de',22.84),B('recibirte',22.96)])]),
(25.48,[(Y1,[('escucharte',23.88,isi,92,CR,'foco',0)]),(Y2+8,[B('y ayudarte a',24.46),('elegir',25.06,isi,92,CA,'foco',0)])]),
(27.56,[(Y1+6,[('Gracias',25.98,scr,150,CA,'traza',0)]),(Y2+10,[B('por ser parte',26.24),B('de este año',26.90)])]),
(29.45,[(Y1,[B('Nos vemos',27.75),B('en el',28.12)]),(Y2+46,[('2027',28.50,be,128,CR,'cartel',4)])]),
]
_F={}
def F(f,s):
    if (f,s) not in _F:_F[f,s]=ImageFont.truetype(f+'.ttf',s)
    return _F[f,s]
def ancho(t,f,tr):return f.getlength(t)+tr*(len(t)-1)
PD=60
GR={}
def hace(t,f,col,tr,op=None,des=0,an=None):  # palabra con su sombra suave (la misma del contador); premultiplicada
    a,d=f.getmetrics();w=int(ancho(t,f,tr) if an is None else an)+2*PD;h=a+d+2*PD;im=Image.new('RGBA',(w,h),col+(0,));D=ImageDraw.Draw(im)
    if tr==0 and op is None:D.text((PD,PD+a),t,font=f,fill=col+(255,),anchor='ls',stroke_width=1.3 if 'allura' in f.path else .5 if 'isi' in f.path else 0,stroke_fill=col+(255,))
    else:
        x=PD
        for i,c in enumerate(t):
            q=1 if op is None else op[i]
            if q>0:D.text((x,PD+a),c,font=f,fill=col+(int(255*q),),anchor='ls')
            x=PD+f.getlength(t[:i+1])+tr*(i+1)
    if des>0:im=im.filter(ImageFilter.GaussianBlur(des))
    A=im.getchannel('A');g=A.filter(ImageFilter.GaussianBlur(16)).point(lambda v:min(255,int(v*2.0)));c=A.filter(ImageFilter.GaussianBlur(4)).point(lambda v:int(v*.8))
    q=Image.merge('RGBA',[Image.new('L',im.size,0)]*3+[Image.fromarray(np.maximum(np.asarray(g),np.asarray(c)))]);q.alpha_composite(im)
    z=np.asarray(q).astype('f4');return z[...,:3]*z[...,3:]/255,z[...,3:]/255,a
def pon(fr,c,x,y,op=1,mk=None):
    p,al,a=c;x0=int(round(x))-PD;y0=int(round(y))-a-PD;h,w=al.shape[:2];s=max(0,-x0);e=min(w,W-x0)
    if e<=s:return
    k=op if mk is None else op*mk[None,s:e,None];R=fr[y0:y0+h,x0+s:x0+e];R[:]=np.clip(R*(1-al[:,s:e]*k)+p[:,s:e]*k,0,255).astype('u1')
_C={}
def m(k,*a,**q):
    if k not in _C:_C[k]=hace(*a,**q)
    return _C[k]
e3=lambda u:1-(1-min(1,max(0,u)))**3
# la palabra "ropa" se cambia de letra, como quien se prueba otra prenda
ROPA=[(be,80),(ws3,92),('allura',128),('abril',88),(isi,104)]
CARDS=[]
for fin,L in T:
    ts=[p[1] for _,ps in L for p in ps];CARDS.append([round(out(min(ts))*FPS)-2,round((out(fin))*FPS)+9,L])
for a,b in zip(CARDS,CARDS[1:]):a[1]=min(a[1],b[0]) if b[0]-a[1]>10 or b[0]<=a[1] else b[0]   # sin parpadeos entre frases seguidas
CARDS[-1][1]=10**6
def pinta(fr,f):
    for i0,i1,L in CARDS:
        if not i0<=f<i1:continue
        sal=min(1,(i1-f)/5)
        for y,ps in L:
            wd=[]
            for t,s,fo,cu,col,ef,tr in ps:
                wd.append(ancho(t,F(fo,cu),tr) if ef!='cambia' else max(ancho(t,F(*r),0) for r in ROPA))
            gap=17;x=(W-sum(wd)-gap*(len(wd)-1))/2
            for (t,s,fo,cu,col,ef,tr),w in zip(ps,wd):
                n=f-(round(out(s)*FPS)-2)
                if n>=0:
                    if ef=='up':u=e3((n+1)/11);pon(fr,m((t,fo,cu,col),t,F(fo,cu),col,tr),x,y+16*(1-u),u*sal)
                    elif ef=='foco':
                        u=e3((n+1)/16);d=round((1-u)*9);pon(fr,m((t,fo,cu,col,d),t,F(fo,cu),col,tr,des=d),x,y,min(1,(n+1)/9)*sal)
                    elif ef=='traza':
                        c=m((t,fo,cu,col),t,F(fo,cu),col,tr);dur=min(max(20,len(t)*2.9),i1-14-(round(out(s)*FPS)-2));u=(n+1)/dur;h=c[1].shape[1];bd=70
                        mk=None if u>=1 else np.clip(((h-PD+bd)*(u**.85)-np.arange(h)+20)/bd,0,1).astype('f4');pon(fr,c,x,y,sal,mk)
                    elif ef=='cartel':   # se prende letra por letra, como el cartel del local
                        k=1.8 if len(t)>6 else 6;op=tuple(round(max(0,min(1,(n-i*k+2)/5)),1) for i in range(len(t)))
                        pon(fr,m((t,fo,cu,op),t,F(fo,cu),col,tr,op=op),x,y,sal)
                    elif ef=='tipeo':
                        z=min(len(t),1+int(n/2.1));an=ancho(t,F(fo,cu),0)+20;pon(fr,m((t[:z],fo,'t'),t[:z],F(fo,cu),col,0,an=an),x,y,sal)
                        if z<len(t) or (n//16)%2:
                            q=int(x+F(fo,cu).getlength(t[:z])+6);R=fr[y-38:y+6,q:q+4];R[:]=(R*(1-sal)+np.array(col)*sal).astype('u1')
                    elif ef=='cambia':
                        r=ROPA[min(len(ROPA)-1,int(n/8))];g=F(*r);pon(fr,m((t,)+r,t,g,col,0),x+(w-g.getlength(t))/2 if n<8*4 else x+4,y,sal)
                x+=w+gap
