# video en partes simultaneas sobre los mismos cuadros
V="scale=in_range=pc:in_color_matrix=bt601:out_range=tv:out_color_matrix=bt709:flags=lanczos+accurate_rnd,format=yuv420p"
C="-c:v libx264 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
ffmpeg -v error -y -framerate 30 -start_number 0 -i out10/%04d.jpg -frames:v 1023 -vf "$V" $C -threads 2 -crf 15 p1.mp4 &
ffmpeg -v error -y -framerate 30 -start_number 1023 -i out10/%04d.jpg -vf "$V" $C -threads 2 -crf 15 p2.mp4 &
ffmpeg -v error -y -i ../F/corte.mp4 -i fx10A.wav -filter_complex "[1:a]pan=stereo|c0=c0|c1=c0[f];[0:a][f]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.84[a]" -map "[a]" -t 68.167 -c:a aac -b:a 192k s.m4a &
wait
printf "file p1.mp4\nfile p2.mp4\n" > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i s.m4a -map 0:v -map 1:a -c copy -movflags +faststart top3-pantalones-FINAL-2.mp4
