mkdir -p seg3
python3 - > cortes3.txt <<'P'
from rend3 import X
cs=[j for j,x in enumerate(X) if x[3]==0 and (j==0 or j in(4,6,9,14,20))]+[len(X)]
for a,b in zip(cs,cs[1:]):print(a,b)
P
sort -k1,1nr cortes3.txt | xargs -P4 -L1 sh -c 'python3 rend3.py seg3/$0.mp4 $0 $1'
awk '{print "file '"'"'seg3/"$1".mp4'"'"'"}' cortes3.txt > l3.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i l3.txt -c copy mudo3.mp4; echo armado
