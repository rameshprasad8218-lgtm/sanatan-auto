import sys; sys.path.insert(0, '/root/faceless-shorts/hybrid-kit')
from edit_core import *
def g0(img, lt, d):
    if lt > d * 0.55: paste(img, txt('!', 240, (255, 77, 77), stroke=14), 330, 820, eob(seg(lt, d * 0.55, d * 0.55 + 0.3)))
    paste(img, label('18 PAHIYE', 46, (255, 214, 61)), 820, 1700, eob(seg(lt, 0.4, 0.7)))
def g1(img, lt, d):
    paste(img, bubble('CABIN NIKAL GAYA, JAGAH KHAALI!', 42, (255, 255, 255), 'down', wrap=14), 560, 900, eob(seg(lt, 0.6, 0.9)))
    cross(img, (850, 1100), 60, k=eob(seg(lt, 3.6, 3.9)))
def g2(img, lt, d):
    paste(img, label('CABIN KA RAASTA', 40, (255, 214, 61)), 800, 1500, eob(seg(lt, 0.6, 0.9)))
    paste(img, label('PEECHE KE PAHIYE', 40, (255, 90, 80)), 300, 1300, eob(seg(lt, 1.6, 1.9)))
    paste(img, label('DANGER ZONE', 50, (255, 77, 77)), 540, 1700, eob(seg(lt, 3.0, 3.3)))
def g3(img, lt, d):
    paste(img, label('CHHOTA', 44, (91, 227, 138)), 260, 1600, eob(seg(lt, 0.4, 0.7)))
    paste(img, label('LAMBA', 44, (255, 90, 80)), 760, 1600, eob(seg(lt, 0.8, 1.1)))
    paste(img, txt('KAI FEET!', 96, (255, 214, 61), stroke=8), 540, 1760, eob(seg(lt, 2.4, 2.7)))
def g4(img, lt, d):
    paste(img, label('1) THODA AAGE', 44, (91, 227, 138)), 300, 1180, eob(seg(lt, 0.8, 1.1)))
    paste(img, label('2) CHAUDA MOD', 44, (91, 227, 138)), 300, 1300, eob(seg(lt, 2.6, 2.9)))
    checkmark(img, (610, 1660), 60, k=eob(seg(lt, 3.6, 3.9)))
def g5(img, lt, d):
    for j, tt in enumerate([0.5, 1.6, 2.7]):
        if lt > tt: ring(img, (560, 900), ((lt - tt) * 700) % 500 + 40, (255, 214, 61), 8)
    paste(img, label('BAAR-BAAR DEKHO', 46, (92, 200, 255)), 540, 1520, eob(seg(lt, 1.0, 1.3)))
def g6(img, lt, d):
    cross(img, (420, 1150), 70, k=eob(seg(lt, 1.2, 1.5)))
    paste(img, label('BAAYEIN SE MAT NIKLO', 44, (255, 90, 80)), 540, 1560, eob(seg(lt, 1.6, 1.9)))
    paste(img, bubble('BIKE WALE DOST KO BHEJO!', 42, (255, 255, 255), 'none', wrap=14), 540, 760, eob(seg(lt, 4.2, 4.5)))
G = [g0, g1, g2, g3, g4, g5, g6]
if __name__ == '__main__':
    d = '/tmp/x3/'
    if sys.argv[1] == 'mix': mix_audio(d)
    else: run(d, G, '/root/faceless-shorts/x3/renders/base.mp4', d + 'nrc_trailer_mod.mp4', [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [], sys.argv[1] == 'sheet', kal='KAL: ROAD SAFETY KA NAYA RAAZ')
