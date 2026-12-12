# generic bed + sfx for a hybrid short: sfx_gen.py <dir> [extra events "name@sec,name@sec"]
import numpy as np, json, sys, subprocess
from scipy.io import wavfile
from scipy.signal import butter, lfilter
d=sys.argv[1]; extra=sys.argv[2] if len(sys.argv)>2 else ''
SR=48000; TM=json.load(open(d+'times.json'))
DUR=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',d+'voice.wav']))
n=int(DUR*SR); t=np.arange(n)/SR; rng=np.random.default_rng(5)
pad=sum(a*np.sin(2*np.pi*f*t)*(0.6+0.4*np.sin(2*np.pi*0.08*t+i)) for i,(f,a) in enumerate([(110,0.25),(138.6,0.12),(164.8,0.12),(220,0.07)]))
puls=np.zeros(n)
for k in np.arange(0,DUR,0.6):
    i=int(k*SR);L=int(0.18*SR);tt=np.arange(L)/SR;x=0.5*np.sin(2*np.pi*55*tt)*np.exp(-tt*18);puls[i:i+L]+=x[:len(puls[i:i+L])]
music=(pad+0.6*puls)*np.clip(t/1.0,0,1)*np.clip((DUR-t)/1.5,0,1)
sfx=np.zeros(n)
def add(at,x,g=1.0):
    i=int(at*SR)
    if i>=n: return
    x=x[:max(0,n-i)];sfx[i:i+len(x)]+=g*x
def whoosh(L=0.4):
    m=int(L*SR);x=rng.standard_normal(m);out=np.zeros(m);sg=m//8
    for j in range(8):
        f=400+j*500;b,a=butter(2,[f/(SR/2),min(0.99,f*1.8/(SR/2))],'band');out[j*sg:(j+1)*sg]=lfilter(b,a,x)[j*sg:(j+1)*sg]
    return out*np.sin(np.linspace(0,np.pi,m))**2/np.abs(out).max()
def boom(): m=int(1.2*SR);tt=np.arange(m)/SR;return np.sin(2*np.pi*45*tt*(1-tt*0.2))*np.exp(-tt*3.5)
def pop(): m=int(0.12*SR);tt=np.arange(m)/SR;return np.sin(2*np.pi*(600+3000*tt)*tt)*np.exp(-tt*30)
def ding(): m=int(1.5*SR);tt=np.arange(m)/SR;return sum(a*np.sin(2*np.pi*f*tt)*np.exp(-tt*dd) for f,a,dd in [(880,0.5,3),(1760,0.25,5),(1320,0.2,4)])
def zap(): m=int(0.35*SR);tt=np.arange(m)/SR;return np.sign(np.sin(2*np.pi*(1200-2400*tt)*tt))*np.exp(-tt*9)*0.5
def cash(): m=int(0.6*SR);tt=np.arange(m)/SR;return (np.sin(2*np.pi*2600*tt)+np.sin(2*np.pi*3300*tt))*np.exp(-tt*8)*0.4
FX={'pop':pop,'ding':ding,'zap':zap,'cash':cash,'boom':boom,'whoosh':whoosh}
starts=[0]+[a-0.12 for a,b in TM[1:]]
add(0.0,boom(),1.0); add(0.0,whoosh(0.6),0.6)
for s in starts[1:]: add(s-0.08,whoosh(),0.45)
for e in [x for x in extra.split(',') if x]:
    nm,at=e.split('@'); add(float(at),FX[nm](),0.8)
def norm(x,p): m=np.abs(x).max(); return x/m*p if m>0 else x
wavfile.write(d+'music.wav',SR,(norm(music,0.5)*32767).astype(np.int16)); wavfile.write(d+'sfx.wav',SR,(norm(sfx,0.7)*32767).astype(np.int16)); print('sfx ok')
