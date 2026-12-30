import json,numpy as np,librosa
from multiprocessing import Pool
def ini():
    global m
    from faster_whisper import WhisperModel
    m=WhisperModel('small',compute_type='int8',cpu_threads=2)
def go(z):
    n,a,b,x=z;s,_=m.transcribe(x,language='es',word_timestamps=True,beam_size=5,initial_prompt='Top 3 telas para usar en verano: viscosa, algodón, lino, celulosa, ambos de sastrería, pima peruano, punto abierto.')
    return n,a,b,[(round(a-.2+float(w.start),2),round(a-.2+float(w.end),2),w.word.strip()) for q in s for w in q.words]
if __name__=='__main__':
    y=librosa.resample(np.fromfile('F/voz.raw','f4'),orig_sr=48000,target_sr=16000);P=json.load(open('F/plan.json'));C=P['cortes']+[P['T']];T=P['tramos'];g=[];i=0
    while i<len(T):
        j=i
        while j+1<len(T) and T[j+1][0]==T[i][0]:j+=1
        a,b=C[i],C[j+1];g.append((T[i][0],a,b,np.pad(y[int(a*16000):int(b*16000)],(3200,3200))));i=j+1
    W=[]
    with Pool(2,ini) as p:
        for n,a,b,R in p.map(go,g,1):W+=R;print(n,round(a,2),round(b,2),' '.join(f'{w[2]}@{w[0]}' for w in R))
    json.dump(W,open('F/pal.json','w'),ensure_ascii=False)
