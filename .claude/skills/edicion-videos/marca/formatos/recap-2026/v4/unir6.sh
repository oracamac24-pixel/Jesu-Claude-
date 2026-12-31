D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 mudo6.mp4);S=$(python3 -c "from rend6 import T0;print(T0)")
ffmpeg -nostdin -v error -y -i mudo6.mp4 -ss $S -i groove.mp3 -t $D -map 0:v -map 1:a -af "afade=t=in:d=0.04,afade=t=out:st=$(python3 -c "print($D-1.6)"):d=1.6,loudnorm=I=-15:TP=-1.5:LRA=11" -ar 48000 -c:v libx264 -preset fast -crf 18 -threads 4 -c:a aac -b:a 256k -movflags +faststart recap-v6.mp4
echo fin $D
