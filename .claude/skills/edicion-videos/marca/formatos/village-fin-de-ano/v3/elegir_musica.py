import numpy as np,librosa,glob,os,json,subprocess as sp,onnxruntime as ort
from tokenizers import Tokenizer
o=ort.SessionOptions();o.intra_op_num_threads=4
A=ort.InferenceSession('clap/audio.onnx',o);X=ort.InferenceSession('clap/text.onnx',o)
T=Tokenizer.from_file('clap/tokenizer.json')
POS=['Frank Sinatra style big band swing music','New York jazz big band with brass section','swing jazz with trumpets, saxophones, double bass and brushed drums','classy 1950s lounge swing music']
NEG=['electronic music','christmas carol','sad slow ambient music','rock music','dark noir suspense music','solo acoustic guitar','singing voice']
def te(s):
    e=T.encode(s);z={'input_ids':np.array([e.ids]),'attention_mask':np.array([e.attention_mask])};z={k:v for k,v in z.items() if k in[i.name for i in X.get_inputs()]}
    v=X.run(None,z)[0][0];return v/np.linalg.norm(v)
E=np.array([te(s) for s in POS+NEG])
M=librosa.filters.mel(sr=48000,n_fft=1024,n_mels=64,fmin=50,fmax=14000,norm='slaney',htk=False)
name=A.get_inputs()[0].name
def ae(y):
    S=np.abs(librosa.stft(y,n_fft=1024,hop_length=480,window='hann'))**2
    m=10*np.log10(np.maximum(M@S,1e-10)).T[:1001].astype('f4');v=A.run(None,{name:m[None,None]})[0][0];return v/np.linalg.norm(v)
tt={}
for l in open('mus/by.jsonl'):
    r=json.loads(l);tt[r['file_name'][6:-4]]=r['title'][:30]+' - '+r['artist'][:20]
R=[]
for f in glob.glob('mus/c/*.mp3'):
    y=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4');n=os.path.basename(f)[:-4]
    if len(y)<960000:continue
    L=len(y);s=np.mean([E@ae(y[int(k*(L-480000)):][:480000]) for k in(.1,.35,.6,.8)],0)
    S=np.abs(librosa.stft(y[::3][:16000*60]))**2;q=librosa.fft_frequencies(sr=16000)
    R.append((s[:4].mean()-s[4:].mean(),n,s,S[q>300].sum()/S.sum()))
for d,n,s,h in sorted(R,reverse=True):print(f'{d:+.3f}',n,tt.get(n,''),'| pos',s[:4].round(2),'neg',s[4:].round(2),'agudos',round(float(h),2))
