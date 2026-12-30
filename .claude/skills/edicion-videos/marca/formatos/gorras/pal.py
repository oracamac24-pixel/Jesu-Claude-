import json,numpy as np,librosa
from faster_whisper import WhisperModel
y=np.fromfile('F/voz.raw','f4');y=librosa.resample(y,orig_sr=48000,target_sr=16000)
P=json.load(open('F/plan.json'));m=WhisperModel('small',compute_type='int8',cpu_threads=4);W=[]
C=P['cortes']+[P['T']];T=P['tramos'];g=[];i=0
while i<len(T):
    j=i
    while j+1<len(T) and T[j+1][0]==T[i][0]:j+=1
    g.append((T[i][0],C[i],C[j+1]));i=j+1
for n,a,b in g:
    s,_=m.transcribe(np.pad(y[int(a*16000):int(b*16000)],(3200,3200)),language='es',word_timestamps=True,beam_size=5,initial_prompt='Gorra, outfit, fit, béisbol, visera ovalada, copa, estructurada, prendas holgadas, vestite.')
    R=[(round(a-.2+float(w.start),2),round(a-.2+float(w.end),2),w.word.strip()) for x in s for w in x.words];W+=R;print(n,round(a,2),round(b,2),' '.join(f'{w[2]}@{w[0]}' for w in R),flush=True)
json.dump(W,open('F/pal.json','w'),ensure_ascii=False)
