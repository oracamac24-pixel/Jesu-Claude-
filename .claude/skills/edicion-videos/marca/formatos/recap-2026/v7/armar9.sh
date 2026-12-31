mkdir -p seg9
python3 -c "
from rend9 import X
n=len(X);cs=[0,6,14,22,30,38,46,54,n]
for a,b in zip(cs,cs[1:]):print(a,b)" > cortes9.txt
sort -k1,1nr cortes9.txt | xargs -P4 -L1 sh -c 'python3 rend9.py seg9/$0.mp4 $0 $1'
awk '{print "file '"'"'seg9/"$1".mp4'"'"'"}' cortes9.txt > l9.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i l9.txt -c copy mudo9.mp4; echo armado
