import sys, json, os, numpy as np, soundfile as sf
sys.path.insert(0,'/home/claude/sanatan-auto/engine/painted')
from kokoro_onnx import Kokoro
from scripts_new import STORIES2
k=Kokoro("/root/sd/assets/kokoro-v1.0.onnx","/root/sd/assets/voices-v1.0.bin")
SR=24000
def trim(a,thr=0.012):
    idx=np.where(np.abs(a)>thr)[0]
    return a[max(idx[0]-int(0.03*SR),0):idx[-1]+int(0.08*SR)] if len(idx) else a
for name in sys.argv[1:]:
    s=STORIES2[name]; show=s.get("show",{}); out=[np.zeros(int(0.35*SR),dtype=np.float32)]; tl=[]; t=0.35
    for i,line in enumerate(s["lines"]):
        a,sr=k.create(line,voice=s["voice"],speed=s["speed"],lang="hi")
        a=trim(a.astype(np.float32)); d=len(a)/SR
        gap=0.42 if line.rstrip().endswith(("।","?")) else 0.3
        txt=line
        for kk,v in show.items(): txt=txt.replace(kk,v)
        tl.append({"i":i,"text":txt,"start":round(t,3),"end":round(t+d,3)})
        out+= [a,np.zeros(int(gap*SR),dtype=np.float32)]; t+=d+gap
    out.append(np.zeros(int(0.9*SR),dtype=np.float32))
    y=np.concatenate(out); y=y/np.max(np.abs(y))*0.92
    sf.write(f"/root/sd/tts/{name}.wav",y,SR)
    json.dump({"duration":len(y)/SR,"lines":tl},open(f"/home/claude/sanatan-auto/engine/shadow/data/{name}.json","w"),ensure_ascii=False,indent=1)
    print(name,"total",round(len(y)/SR,2),flush=True)
