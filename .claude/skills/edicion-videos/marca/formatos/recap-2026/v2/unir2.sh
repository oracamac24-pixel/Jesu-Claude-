V=${1:-2};D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 mudo2.mp4);S=$(python3 -c "import json;print([b for b in json.load(open('beats.json')) if b>38.1][0])")
ffmpeg -nostdin -v error -y -i mudo2.mp4 -ss $S -i groove.mp3 -t $D -map 0:v -map 1:a -af "afade=t=in:d=0.05,afade=t=out:st=$(python3 -c "print($D-1.6)"):d=1.6,loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -c:v libx264 -preset fast -crf 19 -threads 4 -c:a aac -b:a 256k -movflags +faststart recap-v$V.mp4
echo fin $D; S=
