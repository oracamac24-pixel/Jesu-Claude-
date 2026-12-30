import subprocess as sp,sys,numpy as np,cv2,json,os
def f(c):
    r=sp.run(['ffmpeg','-nostdin','-hide_banner','-threads','1','-skip_frame','nokey','-i',f'o/{c}.v','-map','0:v:0','-fps_mode','passthrough','-vf','showinfo,scale=-2:1920:flags=area','-q:v','2',f'v4/k/{c}_%03d.jpg'],capture_output=True,text=True)
    return [float(l.split('pts_time:')[1].split()[0]) for l in r.stderr.splitlines() if 'pts_time:' in l]
c=sys.argv[1];json.dump(f(c),open(f'v4/k/{c}.json','w'))
