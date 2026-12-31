mkdir -p seg6
python3 - > cortes6.txt <<'P'
from rend6 import X,C,TOT
cs=[0]
for j,x in enumerate(X):
    if j and x[3]==0 and C[j]-C[cs[-1]]>=230 and TOT-C[j]>200:cs.append(j)
cs.append(len(X))
for a,b in zip(cs,cs[1:]):print(a,b)
P
sort -k1,1nr cortes6.txt | xargs -P4 -L1 sh -c 'python3 rend6.py seg6/$0.mp4 $0 $1'
awk '{print "file '"'"'seg6/"$1".mp4'"'"'"}' cortes6.txt > l6.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i l6.txt -c copy mudo6.mp4; echo armado
