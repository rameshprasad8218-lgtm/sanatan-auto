import sys; sys.path.insert(0, '/root/faceless-shorts/hybrid-kit')
from edit_core import *
def g0(img, lt, d):
    for j in range(3): ring(img, (370, 1200), (lt * 260 + j * 90) % 260 + 40, (255, 214, 61), 8)
    paste(img, txt('?', 220, (255, 77, 77), stroke=14), 600, 760, eob(seg(lt, 0.6, 0.9)), rot=8)
def g1(img, lt, d):
    cross(img, (380, 820), 60, (255, 90, 80), 18, eob(seg(lt, 0.3, 0.6)))
    paste(img, label('TOOTA NAHI', 44, (255, 90, 80)), 380, 960, eob(seg(lt, 0.5, 0.8)))
    callout(img, lt - 1.6, (393, 1345), (640, 1000), 'LIFT AXLE', (92, 200, 255), 50)
def g2(img, lt, d):
    paste(img, label('BUTTON DABAO', 46, (91, 227, 138)), 540, 1560, eob(seg(lt, 0.8, 1.1)))
    arrow(img, (880, 900), (880, 700), (91, 227, 138), 14, eo(seg(lt, 1.6, 2.4)))
def g3(img, lt, d):
    paste(img, label('TYRE GHISAI KAM', 44, (91, 227, 138)), 760, 1150, eob(seg(lt, 0.6, 0.9)))
    paste(img, label('DIESEL BACHAT', 44, (255, 214, 61)), 760, 1250, eob(seg(lt, 2.0, 2.3)))
def g4(img, lt, d):
    w = lerp(0, 28, eo(seg(lt, 0.3, d * 0.7))); paste(img, txt(f'{w:.0f} TON', 90, (255, 214, 61), stroke=7), 780, 520, eob(seg(lt, 0.2, 0.5)))
    if lt > d * 0.6: arrow(img, (390, 1050), (390, 1260), (255, 120, 90), 14, eo(seg(lt, d * 0.6, d * 0.85)))
def g5(img, lt, d):
    for i, x in enumerate([168, 281, 393, 839]): paste(img, txt('7T', 52, (255, 214, 61), stroke=5), x, 860, eob(seg(lt, 1.0 + i * 0.25, 1.3 + i * 0.25)))
    paste(img, label('WAZAN BANTA = SAFE', 46, (91, 227, 138)), 540, 1660, eob(seg(lt, 2.4, 2.7)))
def g6(img, lt, d):
    paste(img, label('A) HAAN, PATA THA', 42, (91, 227, 138)), 300, 1520, eob(seg(lt, 3.2, 3.5)))
    paste(img, label('B) AAJ PATA CHALA', 42, (255, 160, 90)), 300, 1640, eob(seg(lt, 3.6, 3.9)))
    paste(img, bubble('COMMENT KARO!', 44, (255, 255, 255), 'none'), 820, 1580, eob(seg(lt, 4.1, 4.4)))
G = [g0, g1, g2, g3, g4, g5, g6]
if __name__ == '__main__':
    d = '/tmp/x2/'
    if sys.argv[1] == 'mix': mix_audio(d)
    else: run(d, G, '/root/faceless-shorts/x2/renders/base.mp4', d + 'nrc_lift_axle.mp4', [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [], sys.argv[1] == 'sheet', kal='KAL: TRUCK KA EK AUR RAAZ')
