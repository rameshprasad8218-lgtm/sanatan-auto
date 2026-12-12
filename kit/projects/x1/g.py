import sys; sys.path.insert(0, '/root/faceless-shorts/hybrid-kit')
from edit_core import *
def g0(img, lt, d):
    paste(img, bubble('DIESEL KHATAM... AB KYA KARU?', 44, (255, 255, 255), 'down', wrap=14), 700, 820, eob(seg(lt, 0.8, 1.1)))
    paste(img, label('TANKI: KHAALI', 44, (255, 90, 80)), 300, 1560, eob(seg(lt, 2.6, 2.9)))
def g1(img, lt, d):
    n = 1 + int(clamp(lt / 1.3) * 3) if lt < 4 else 3
    paste(img, label(f'CALL {n}... NO ANSWER', 44, (255, 120, 90)), 540, 1520, eob(seg(lt, 0.4, 0.7)))
    cross(img, (540, 1300), 70, k=eob(seg(lt, 3.2, 3.5)))
def g2(img, lt, d):
    arrow(img, (850, 1150), (850, 880), (91, 227, 138), 14, eo(seg(lt, 2.6, 3.2)))
    paste(img, label('20 LITRE DIESEL', 50, (91, 227, 138)), 420, 1020, eob(seg(lt, 3.0, 3.3)))
    paste(img, bubble('LO BHAI, CHINTA MAT KARO', 42, (255, 255, 255), 'none', wrap=14), 400, 1500, eob(seg(lt, 3.8, 4.1)))
def g3(img, lt, d):
    paste(img, txt('?!', 220, (255, 77, 77), stroke=14), 830, 560, eob(seg(lt, 1.2, 1.5)), rot=-8)
    paste(img, label('START NAHI HUA', 46, (255, 90, 80)), 540, 1700, eob(seg(lt, 1.6, 1.9)))
def g4(img, lt, d):
    callout(img, lt - 1.0, (600, 1600), (650, 1080), 'HAWA = RUKAWAT', (92, 200, 255), 44)
    paste(img, label('AIR LOCK', 50, (255, 214, 61)), 330, 1250, eob(seg(lt, 2.4, 2.7)))
def g5(img, lt, d):
    if lt < d - 1.2:
        n = int(lt * 5 / math.pi) + 1; paste(img, txt(f'PUMP x{n}', 90, (255, 214, 61), stroke=8), 760, 640, 1.0)
    else:
        checkmark(img, (540, 640), 90, k=eob(seg(lt, d - 1.2, d - 0.9))); paste(img, label('TRUCK CHALU!', 54, (91, 227, 138)), 540, 820, eob(seg(lt, d - 1.0, d - 0.7)))
def g6(img, lt, d):
    paste(img, label('A) HAAN, ZAROOR MADAD', 42, (91, 227, 138)), 540, 1520, eob(seg(lt, 2.2, 2.5)))
    paste(img, label('B) PEHLE KHUD SOCHTA', 42, (255, 160, 90)), 540, 1640, eob(seg(lt, 2.6, 2.9)))
    paste(img, bubble('COMMENT KARO! A YA B', 44, (255, 255, 255), 'none'), 540, 760, eob(seg(lt, 3.2, 3.5)))
G = [g0, g1, g2, g3, g4, g5, g6]
if __name__ == '__main__':
    d = '/tmp/x1/'
    if sys.argv[1] == 'mix': mix_audio(d)
    else: run(d, G, '/root/faceless-shorts/x1/renders/base.mp4', d + 'nrc_diesel.mp4', [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [], sys.argv[1] == 'sheet', kal='KAL SHAAM 6 BAJE: NAYI KAHANI')
