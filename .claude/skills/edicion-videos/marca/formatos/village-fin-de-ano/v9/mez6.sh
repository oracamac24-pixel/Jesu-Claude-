T=22.0; S=$(python3 -c "from plan6 import MUS;print(MUS)"); N=$1
ffmpeg -nostdin -v error -y -i v.wav -af apad=whole_dur=$T vv.wav
ffmpeg -nostdin -v error -y -ss $S -t $T -i groove.mp3 -af "aformat=channel_layouts=stereo,highpass=f=50,acompressor=threshold=-20dB:ratio=1.5:attack=30:release=300,afade=t=in:d=0.04,afade=t=out:st=21.85:d=0.15,aresample=48000,apad,atrim=0:$T" -ar 48000 a.wav
g(){ ffmpeg -nostdin -hide_banner -nostats -i $1 -af ebur128=framelog=quiet -f null - 2>&1 | grep -oE "I: +-[0-9.]+" | grep -oE "\-[0-9.]+"; }
D=$(python3 -c "print($(g vv.wav)-$N-($(g a.wav)))")
ffmpeg -nostdin -v error -y -i a.wav -af "volume=${D}dB" m.wav
ffmpeg -nostdin -v error -y -i vv.wav -i m.wav -filter_complex "[0:a]pan=stereo|c0=c0|c1=c0[v];[v][1:a]amix=inputs=2:normalize=0,volume=2dB,alimiter=limit=0.84:level=0[a]" -map "[a]" -ar 48000 mix.wav
