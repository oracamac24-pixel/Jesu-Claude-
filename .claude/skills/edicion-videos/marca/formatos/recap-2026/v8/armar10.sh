mkdir -p seg10
python3 -c "
from rend10 import X
n=len(X);cs=[0,6,14,22,30,38,45,n]
for a,b in zip(cs,cs[1:]):print(a,b)" > cortes10.txt
sort -k1,1nr cortes10.txt | xargs -P4 -L1 sh -c 'python3 rend10.py seg10/$0.mp4 $0 $1'
awk '{print "file '"'"'seg10/"$1".mp4'"'"'"}' cortes10.txt > l10.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i l10.txt -c copy mudo10.mp4; echo armado
