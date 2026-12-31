mkdir -p seg8
python3 - > cortes8.txt <<'P'
from rend8 import X,C,TOT
cs=[0]
for j,x in enumerate(X):
    if j and x[3]==0 and C[j]-C[cs[-1]]>=230 and TOT-C[j]>200:cs.append(j)
cs.append(len(X))
for a,b in zip(cs,cs[1:]):print(a,b)
P
sort -k1,1nr cortes8.txt | xargs -P4 -L1 sh -c 'python3 rend8.py seg8/$0.mp4 $0 $1'
awk '{print "file '"'"'seg8/"$1".mp4'"'"'"}' cortes8.txt > l8.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i l8.txt -c copy mudo8.mp4; echo armado
