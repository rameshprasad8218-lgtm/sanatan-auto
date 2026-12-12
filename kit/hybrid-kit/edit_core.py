# Shared hybrid editing layer: whip-pan cuts, pop captions (small cream + big coloured Anton), notebook dots,
# purple progress bar, small bottom "NARAYAN ROAD CARRIERS" watermark (no centre emblem). Per-video motion graphics = G list.
import sys, json, math, subprocess, numpy as np, cv2
sys.path.insert(0, '/root/faceless-shorts/hybrid-kit')
from kit import *

def big_line(text, col):
    for size in range(104, 50, -4):
        s = txt(text, size, col, stroke=9)
        if s.shape[1] <= 900: return s
    return s
def overlay(img, t, ln, lt, dur):
    for y in range(300, 1700, 70): circ(img, (34, y), 7, (245, 235, 210), (80, 70, 60), 2)
    paste(img, txt(ln['small'], 44, (250, 240, 215), 'Mont.ttf', stroke=5), 70, 150, eob(seg(lt, 0.0, 0.28)), anchor='tl')
    paste(img, big_line(ln['big'], hexc(ln['col'])), 64, 208, eob(seg(lt, 0.06, 0.36)), anchor='tl')
    cv2.rectangle(img, (0, 1896), (W, 1920), (40, 20, 60), -1); cv2.rectangle(img, (0, 1896), (int(W * t / dur), 1920), (150, 80, 255), -1)
    paste(img, txt('NARAYAN ROAD CARRIERS', 30, (255, 255, 255), 'Mont.ttf', stroke=4), 860, 1858, 1.0, 0.75)

def run(d, G, base, out, sheet_ts=(), only_sheet=False, kal=None):
    S = json.load(open(d + 'script.json'))['lines']; TM = json.load(open(d + 'times.json'))
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', d + 'voice.wav']))
    STARTS = [0.0] + [TM[i][0] - 0.12 for i in range(1, len(TM))]
    dec = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', base, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = None if only_sheet else subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-i', d + 'mix.wav',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    sheet = []; f = 0; prev_last = None; cur = 0; last = None; WH = 0.22
    while True:
        buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: break
        t = f / 30
        if only_sheet and not any(abs(t - s) < 0.017 for s in sheet_ts) and not any(0 <= s - t < WH + 0.1 for s in sheet_ts):
            # still need prev_last bookkeeping; cheap path: just track shot index
            i = max(k for k in range(len(STARTS)) if STARTS[k] <= t)
            if i != cur: cur = i; prev_last = None
            f += 1; continue
        img = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
        i = max(k for k in range(len(STARTS)) if STARTS[k] <= t); lt = t - STARTS[i]; end = STARTS[i + 1] if i + 1 < len(STARTS) else dur
        if i != cur: prev_last = last; cur = i
        G[i](img, lt, end - STARTS[i]); last = img.copy()
        if i > 0 and lt < WH and prev_last is not None:
            p = eio(lt / WH); off = int(p * W); comp = np.empty_like(img); comp[:, :W - off] = prev_last[:, off:]
            if off > 0: comp[:, W - off:] = img[:, :off]
            k = int(1 + 80 * math.sin(math.pi * p)); img = cv2.blur(comp, (k, 1)) if k > 2 else comp
        overlay(img, t, S[i], lt, dur)
        if kal and i == len(STARTS) - 1 and end - 3.2 < t < end - 1.6:
            paste(img, label(kal, 40, (255, 214, 61)), 540, 1770, eob(seg(t - (end - 3.2), 0, 0.3)))
        if any(abs(t - s) < 0.017 for s in sheet_ts): sheet.append(cv2.resize(img, (216, 384)))
        if enc: enc.stdin.write(img.tobytes())
        f += 1
    if enc: enc.stdin.close(); enc.wait()
    if sheet:
        rows = [np.hstack(sheet[r * 5:(r + 1) * 5] + [np.zeros((384, 216, 3), np.uint8)] * (5 - len(sheet[r * 5:(r + 1) * 5]))) for r in range((len(sheet) + 4) // 5)]
        cv2.imwrite(d + 'sheet.jpg', cv2.cvtColor(np.vstack(rows), cv2.COLOR_RGB2BGR))
    print('done', f)

def mix_audio(d, music_gain=0.16):
    pre = d + 'pre.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', d + 'voice.wav', '-i', d + 'music.wav', '-i', d + 'sfx.wav', '-filter_complex',
        f'[1:a]volume={music_gain}[m];[0:a]asplit=2[v][sc];[m][sc]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=350[md];[2:a]volume=0.45[s];[v][md][s]amix=inputs=3:normalize=0:duration=first',
        '-c:a', 'pcm_s16le', pre], check=True)
    o = subprocess.run(['ffmpeg', '-hide_banner', '-i', pre, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(o[o.rfind('{'):o.rfind('}') + 1])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', pre, '-af', f"loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}",
        '-ar', '48000', '-c:a', 'pcm_s16le', d + 'mix.wav'], check=True)
