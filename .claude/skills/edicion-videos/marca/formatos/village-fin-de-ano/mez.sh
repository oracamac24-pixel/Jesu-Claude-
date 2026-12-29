# uso: mez.sh musica salida ; elige desde donde arranca la musica para que los cortes caigan en los pulsos
M=$1; OUT=$2; T=22.4
S=$(python3 - "$M" <<'P'
import librosa,numpy as np,sys
from plan import P,TOTAL
y,s=librosa.load(sys.argv[1],sr=22050);bt=librosa.frames_to_time(librosa.beat.beat_track(y=y,sr=s)[1],sr=s)
h=np.sort(np.r_[bt,(bt[1:]+bt[:-1])/2]);c=np.array([p[0] for p in P]);r=[]
for b in bt:
    if b>40 or b+TOTAL+1>len(y)/s:continue
    if 20*np.log10(np.sqrt((y[int(b*s):int((b+TOTAL)*s)]**2).mean())+1e-9)<-45:continue
    r.append((np.abs(h[None]-(c+b)[:,None]).min(1).mean(),b))
e,b=min(r);print(round(b,3));print('desvio medio de los cortes al pulso',round(e,3),'s',file=sys.stderr)
P
); echo "musica desde $S"
(for i in $(seq -w 0 17); do echo "file seg/$i.mp4"; done; echo "file seg/fin.mp4") > l.txt
ffmpeg -nostdin -v error -y -ss 0.41 -i voz.m4a -af "pan=mono|c0=.5*c0+.5*c1,highpass=f=80,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-34dB:ratio=3:attack=8:release=120:makeup=2,adelay=350,apad,atrim=0:$T,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000" -ar 48000 v.wav
ffmpeg -nostdin -v error -y -ss $S -t $T -i $M -af "loudnorm=I=-15:TP=-2,aresample=48000,volume='if(lt(t,18.4),0.17,min(0.42,0.17+(t-18.4)*0.3))':eval=frame,afade=t=in:d=0.15,afade=t=out:st=21.2:d=1.2" -ar 48000 -ac 2 m.wav
ffmpeg -nostdin -v error -y -f concat -safe 0 -i l.txt -i v.wav -i m.wav -filter_complex "[1:a]pan=stereo|c0=c0|c1=c0,asplit[v][k];[2:a][k]sidechaincompress=threshold=0.1:ratio=1.6:attack=15:release=350[m];[v][m]amix=inputs=2:normalize=0,alimiter=limit=0.84:level=0[a]" -map 0:v -map "[a]" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -t $T -movflags +faststart $OUT
