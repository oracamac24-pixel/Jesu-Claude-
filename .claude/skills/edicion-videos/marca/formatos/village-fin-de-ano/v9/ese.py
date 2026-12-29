import soundfile as sf,numpy as np,json,librosa,sys
v,s=sf.read('v_ant.wav');W=json.load(open('t.json'))['w'];T=lambda w:[t for x,t in W if x==w][0]
oa=T('acompañarnos')-21.98;oe=T('esperamos')-17.92
i=lambda t:int(round(t*s))
S=v[i(18.255+oe):i(18.345+oe)].copy()
import scipy.signal as g
S=g.sosfiltfilt(g.butter(4,2200,'high',fs=s,output='sos'),S)   # solo el soplo de la s, sin vocal
f=i(.014);S[:f]*=np.linspace(0,1,f)**.7;S[-f:]*=np.linspace(1,0,f)**.7;S*=float(sys.argv[1])
p=i(float(sys.argv[2])+oa);L=v[:p].copy();R=v[p:].copy();h=i(.018);L[-h:]*=np.cos(np.linspace(0,np.pi/2,h));R[:h]*=np.sin(np.linspace(0,np.pi/2,h))
ov=i(.012);d=len(S)-2*ov
o=np.zeros(len(L)+d+len(R));o[:len(L)]+=L;o[len(L)-ov:len(L)-ov+len(S)]+=S;o[len(L)+d:]+=R
# recupero ese tiempo de la pausa antes de "Gracias"
q=i(T('Gracias')-.02);e=np.convolve(o[q-i(.25):q]**2,np.ones(i(.01)),'same')
c=q-i(.02)-d;c0=min(range(q-i(.3),c+1,48),key=lambda k:(o[k:k+d]**2).sum())
x=i(.005);A=o[:c0+x].copy();B=o[c0+d:].copy();A[-x:]*=np.linspace(1,0,x);B[:x]*=np.linspace(0,1,x);z=np.zeros(len(A)-x+len(B));z[:len(A)]+=A;z[len(A)-x:]+=B
print('insertado',d/s,'recorte en',c0/s,'max quitado',np.abs(o[c0:c0+d]).max().round(4),len(v),len(z));z=z[:len(v)] if len(z)>len(v) else np.pad(z,(0,len(v)-len(z)))
sf.write('v.wav',z,s)
J=json.load(open('t.json'));J['w']=[[w,round(t-(d/s if w in('Gracias',) or (w in('por','acompañarnos') and t>18) else 0),3)] for w,t in J['w']];json.dump(J,open('t2.json','w'),ensure_ascii=False)
