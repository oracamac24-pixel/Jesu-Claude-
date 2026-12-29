# mez2.sh musica inicio nivel(dB medios bajo voz)
M=$1; S=$2; N=$3; T=22.6
ffmpeg -nostdin -v error -y -ss $S -t $T -i $M -af "aformat=channel_layouts=stereo,highpass=f=100,equalizer=f=1800:t=o:w=2.5:g=7,acompressor=threshold=-30dB:ratio=3:attack=20:release=300:makeup=4,afade=t=in:d=0.1,afade=t=out:st=22.3:d=0.3,aresample=48000,apad,atrim=0:$T" -ar 48000 a.wav
G=$(ffmpeg -nostdin -hide_banner -i a.wav -af volumedetect -f null - 2>&1 | grep -oE "mean_volume: -[0-9.]+" | grep -oE "\-[0-9.]+")
V=$(ffmpeg -nostdin -hide_banner -i v.wav -af volumedetect -f null - 2>&1 | grep -oE "mean_volume: -[0-9.]+" | grep -oE "\-[0-9.]+")
D=$(python3 -c "print($V-$N-($G))")
ffmpeg -nostdin -v error -y -i a.wav -af "volume=${D}dB" m.wav; echo "voz $V musica $(python3 -c "print($V-$N)")"
ffmpeg -nostdin -v error -y -i v.wav -i m.wav -filter_complex "[0:a]pan=stereo|c0=c0|c1=c0[v];[v][1:a]amix=inputs=2:normalize=0,alimiter=limit=0.84:level=0[a]" -map "[a]" -ar 48000 mix.wav
