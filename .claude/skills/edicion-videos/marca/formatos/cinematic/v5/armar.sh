D=$(python3 -c "import json;print((json.load(open('cortes.json'))[-1]+24)*1001/30000)")
for f in seg/*.mp4; do echo "file '$f'"; done > lista.txt
F=$(python3 -c "print($D-.3)"); A=$(python3 -c "print($D-1.6)")
ffmpeg -v error -y -f concat -safe 0 -i lista.txt -ss 0 -t $D -i ../mus/60days.m4a -filter_complex "[0:v]fade=t=out:st=$F:d=0.3,scale=in_color_matrix=bt709:out_color_matrix=bt709,format=yuv420p[v];[1:a]afade=t=out:st=$A:d=1.6,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" -map "[v]" -map "[a]" -c:v libx264 -preset fast -crf 16 -maxrate 28M -bufsize 40M -r 30000/1001 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart cinematic-v5.mp4
