V=${1:-1}
[ "$2" = une ] || printf '%s\n' "24 32" "12 17" "0 3" "8 12" "17 21" "5 8" "21 24" "3 5" | xargs -P4 -L1 sh -c 'python3 rend1.py seg/$0.mp4 $0 $1'
for i in 0 3 5 8 12 17 21 24; do echo "file 'seg/$i.mp4'"; done > l.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i l.txt -c:v libx264 -preset fast -crf 19 -threads 4 mudo.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 mudo.mp4)
S=$(python3 -c "import json;print(json.load(open('beats.json'))[0])")
ffmpeg -nostdin -v error -y -i mudo.mp4 -ss $S -i groove.mp3 -t $D -map 0:v -map 1:a -af "afade=t=out:st=$(python3 -c "print($D-1.4)"):d=1.4,loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -c:v copy -c:a aac -b:a 256k -movflags +faststart recap-v$V.mp4
ls -la recap-v$V.mp4; echo $D
