V=${1:-2}; mkdir -p seg2
python3 - > cortes.txt <<'P'
from rend2 import X,C
cs=[0]
for i,x in enumerate(X):
    if i and x[3]=='' and C[i]-C[cs[-1]]>=175:cs.append(i)
cs.append(len(X))
for a,b in zip(cs,cs[1:]):print(a,b)
P
sort -k1,1nr cortes.txt | xargs -P4 -L1 sh -c 'python3 rend2.py seg2/$0.mp4 $0 $1'
awk '{print "file '"'"'seg2/"$1".mp4'"'"'"}' cortes.txt > l2.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i l2.txt -c copy mudo2.mp4
