# saca los silencios sin tocar las palabras y devuelve los tiempos nuevos
import numpy as np,soundfile as sf,json,subprocess as sp
K=0.95
y,s=sf.read('../raw2.wav');y=y.astype('f4')
h=s//100;e=np.array([20*np.log10(np.sqrt((y[i:i+h]**2).mean())+1e-7) for i in range(0,len(y)-h,h)])
q=e<-57
G=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        G.append((i/100,j/100));i=j
    i+=1
ini=1.60;fin=24.02
keep=[];a=ini
for g0,g1 in G:
    if g0<=ini+.05 or g1>=fin-.05:continue
    if g1-g0>.13:keep.append((a,g0+.05));a=g1-.05
keep.append((a,fin))
out=[];M=[];p=0;f=int(.006*s)
for a,b in keep:
    x=y[int(a*s):int(b*s)].copy();r=np.linspace(0,1,f);x[:f]*=r;x[-f:]*=r[::-1];M.append((a,b,p/s));out.append(x);p+=len(x)
sf.write('junta.wav',np.concatenate(out),s)
sp.run(['ffmpeg','-nostdin','-v','error','-y','-i','junta.wav','-af',f'highpass=f=75,rubberband=tempo={K}:formant=preserved:pitchq=quality,acompressor=threshold=-34dB:ratio=2:attack=12:release=200','-ar','48000','v0.wav'],check=True)
def nt(t):
    for a,b,q in M:
        if t<a:return q/K
        if t<=b:return (q+t-a)/K
    return p/s/K
W=[('Se',1.62),('termina',1.74),('el',2.0),('año',2.14),('y',2.34),('en',2.56),('Village',2.68),('lo',2.96),('despedimos',3.16),('con',3.62),('una',3.80),('promo',4.02),('para',4.26),('vos',4.50),
('Armás',5.09),('tu',5.40),('pack',5.56),('y',6.02),('cuantas',6.12),('más',6.38),('prendas',6.62),('sumás',7.0),('menos',7.55),('te',7.76),('sale',7.94),('cada',8.14),('una',8.34),
('Además',9.08),('tenés',9.50),('3',9.80),('cuotas',10.0),('sin',10.32),('interés',10.48),('y',10.98),('envío',11.14),('gratis',11.44),('desde',12.04),('$100.000',12.22),
('Si',13.90),('dudás',14.10),('con',14.38),('el',14.54),('talle',14.66),('escribinos',15.38),('por',15.84),('WhatsApp',16.04),('y',16.56),('te',16.68),('asesoramos',16.78),
('Te',17.76),('esperamos',17.92),('en',18.24),('la',18.40),('tienda',18.50),('online',18.68),('o',19.04),('en',19.32),('Avenida',19.46),('Cabildo',19.72),('1709',20.14),
('Gracias',21.52),('por',21.74),('acompañarnos',21.98),('y',22.60),('Feliz 2027',22.78)]
json.dump({'w':[(w,round(nt(t),3)) for w,t in W],'fin':round(nt(fin),3)},open('t.json','w'),ensure_ascii=False)
print('duracion',round(nt(fin),2),'tramos',len(keep),[(round(b,2),round(c,2)) for (_,b,_),(c,_,_) in zip(keep,keep[1:])])
