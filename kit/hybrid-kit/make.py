# make.py <name> <step>  steps: tts | data | base
import sys, json, re, subprocess, numpy as np
from pathlib import Path
name, step = sys.argv[1], sys.argv[2]
D = f'/tmp/{name}/'; P = f'/root/faceless-shorts/{name}'
def sh(c): print('$', c[:120]); subprocess.run(c, shell=True, check=True)
if step == 'tts':
    from scipy.io import wavfile
    from kokoro_onnx import Kokoro
    K = Path.home()/'.faceless-shorts'/'kokoro'; k = Kokoro(str(K/'kokoro-v1.0.onnx'), str(K/'voices-v1.0.bin'))
    S = json.load(open(D+'script.json')); SR = 24000
    def trim(x, thr=0.006):
        i = np.where(np.abs(x) > thr)[0]; return x[max(0, i[0]-240):min(len(x), i[-1]+960)]
    out = [np.zeros(int(0.3*SR))]; t = 0.3; times = []
    for ln in S['lines']:
        parts = [p.strip() for p in re.split(r'(?<=[,…?।!])\s+', ln['say']) if p.strip()]; st = t
        for j, p in enumerate(parts):
            a, _ = k.create(p, voice='hm_omega', speed=1.04, lang='hi'); a = trim(np.asarray(a, dtype=np.float64)); out.append(a); t += len(a)/SR
            if j < len(parts)-1: out.append(np.zeros(int(0.14*SR))); t += 0.14
        times.append([st, t]); out.append(np.zeros(int(0.36*SR))); t += 0.36
    out.append(np.zeros(int(0.7*SR))); x = np.concatenate(out); x = x/np.abs(x).max()*0.9
    wavfile.write(D+'raw.wav', SR, (x*32767).astype(np.int16)); json.dump(times, open(D+'times.json', 'w'))
    sh(f"ffmpeg -y -loglevel error -i {D}raw.wav -af 'highpass=f=80,lowpass=f=11000,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=2800:t=q:w=1.2:g=2.5,acompressor=threshold=-18dB:ratio=2:attack=10:release=150:makeup=2' -ar 48000 {D}voice.wav")
    print(round(t, 2), [round(a, 2) for a, b in times])
elif step == 'data':
    TM = json.load(open(D+'times.json')); dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',D+'voice.wav']))
    json.dump({'duration': dur, 'lines': [{'i': i, 'text': f'line {i}', 'start': a, 'end': b} for i, (a, b) in enumerate(TM)]}, open(P+'/data/lines.json', 'w'))
    json.dump([{'w': 'x', 'line': i, 's': a, 'e': b} for i, (a, b) in enumerate(TM)], open(P+'/data/words.json', 'w'))
    S = json.load(open(D+'script.json')); js = {'title': name, 'series': '', 'episode': '', 'voice': 'hm_omega', 'lines': [{'text': f'line {i}', 'say': l['say'], 'caps': 'x'} for i, l in enumerate(S['lines'])]}
    json.dump(js, open(P+'/script.json', 'w'), ensure_ascii=False); print('data ok', dur)
