// DIESEL KHATAM (hero/kindness story, hybrid) — 7 distinct shots; editing layer in Python.
import { ctx, W, H, clamp, lerp, seg, eo, eio, eob, rnd, TAU } from './core/lib.js';
import { L } from './core/timing.js';
import { K, sky, glow, stars, moon, fog, motes, hills, trees, roadSide, truck, ramesh, lit, linGrad } from './core/kahani.js';
import { ridge, bokeh, rays, rain } from './core/v3.js';
import { flash, shake, phone } from './core/punch.js';
import { topRoad, topTruck } from './core/extra.js';
import { nightSide, gauge } from './core/nrc.js';

export function buildShots() {
  const S = [], add = (o) => (S.push(o), o);
  const cut = (i) => (i === 0 ? 0 : L(i) - 0.12);
  const grid = (c, a = 0.1) => { ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = c; ctx.lineWidth = 1.5; for (let x = 0; x < W; x += 60) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); } for (let y = 0; y < H; y += 60) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); } ctx.restore(); };
  const hazard = (t, x, y) => { const on = Math.sin(t * 7) > 0; if (on) glow(x, y, 160, 'rgba(255,160,40,0.8)'); ctx.fillStyle = on ? '#FFB040' : '#5A3A10'; ctx.beginPath(); ctx.arc(x, y, 10, 0, TAU); ctx.fill(); };

  add({ id: 'A0', at: 0, zoom: 0.1, cam: [620, 1150], xfade: 0, draw(lt, d, t) {
    nightSide(t, 0, { ry: 1200, ry1: 1330, mx: 200, my: 300 });
    truck(-60, 1330, 76, { driver: false }); hazard(t, -60, 1330 - 0.87 * 76); hazard(t, -60 + 8.95 * 76, 1330 - 1.1 * 76);
    lit('drv', () => ramesh(880, 1120, 0.4, { lid: 0.85, gaze: [0, 0.6], tilt: 0.25, mouth: 0.1, hands: 'down', breathe: 0.5 + 0.5 * Math.sin(t * 3) }),
      [[linGrad(0, 0, 1080, 0, [[0, 'rgba(255,160,40,0.35)'], [1, 'rgba(60,90,200,0.4)']]), 0.8]]);
    motes(t, 14, 9, '255,200,140', [500, 900, 580, 400], 0.4, 4);
  } });
  add({ id: 'P1', at: cut(1), zoom: 0.06, xfade: 0, draw(lt, d, t) {
    sky([[0, '#07070D'], [1, '#14101A']]); bokeh(t, 16, 5, [0, 300, W, 1300], ['255,160,80', '120,150,255'], 0.3); rain(t, 50, 0.15);
    phone(t, 540, 900, 1.55, 'MAALIK', 1);
  } });
  add({ id: 'T2', at: cut(2), zoom: 0.05, xfade: 0, draw(lt, d, t) {
    const v = 1 - eo(seg(lt, 0, 2.2)); topRoad(t, t * 200 * v + 400, 120, 960, 4);
    topTruck(750, 360, 46, { beam: 0 }); const y = lerp(1700, 960, eo(seg(lt, 0, 2.2)));
    topTruck(750, y, 46, { beam: 0.8, brake: lt < 2.4 });
    if (Math.sin(t * 7) > 0) { glow(700, 840, 80, 'rgba(255,160,40,0.8)'); glow(800, 840, 80, 'rgba(255,160,40,0.8)'); }
  } });
  add({ id: 'G3', at: cut(3), zoom: 0.07, xfade: 0, draw(lt, d, t) {
    ctx.save(); shake(lt > 0.6 && lt < 2.4 ? 0.35 : 0, t);
    sky([[0, '#0A0706'], [1, '#1E140C']]); ctx.fillStyle = '#20140C'; ctx.fillRect(0, 1250, W, H);
    gauge(540, 820, 300, lerp(0, 0.28, eo(seg(lt, 0.1, 0.8))), 'DIESEL', '#FFB040', ['E', '', '', '', 'F']);
    const on = lt > 0.6 && lt < 2.4 && Math.sin(t * 30) > 0; glow(540, 1450, 200, on ? 'rgba(255,60,40,0.6)' : 'rgba(255,60,40,0.15)');
    ctx.fillStyle = '#2A2E38'; ctx.beginPath(); ctx.arc(540, 1450, 80, 0, TAU); ctx.fill(); ctx.strokeStyle = '#000'; ctx.lineWidth = 6; ctx.stroke();
    ctx.save(); ctx.translate(540, 1450); ctx.rotate(lerp(-0.6, 0.5, eo(seg(lt, 0.3, 0.7)))); ctx.fillStyle = '#C9CED6'; ctx.fillRect(-14, -120, 28, 140); ctx.beginPath(); ctx.arc(0, -130, 40, 0, TAU); ctx.fill(); ctx.restore();
    ctx.restore();
  } });
  add({ id: 'B4', at: cut(4), zoom: 0.05, xfade: 0, draw(lt, d, t) {
    sky([[0, '#03101E'], [1, '#08203A']]); grid('#6FE3F5', 0.1); truck(70, 1500, 98, { line: '#6FE3F5', empty: true, driver: false });
    const pts = [[330, 1430], [330, 1600], [880, 1600], [880, 1420]];
    ctx.save(); ctx.strokeStyle = '#FFC83D'; ctx.lineWidth = 16; ctx.lineCap = 'round'; ctx.shadowColor = '#FFC83D'; ctx.shadowBlur = 30; ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); ctx.restore();
    ctx.fillStyle = 'rgba(111,227,245,0.25)'; ctx.strokeStyle = '#6FE3F5'; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(250, 1330, 170, 110, 16); ctx.fill(); ctx.stroke();
    for (let i = 0; i < 9; i++) { const u = (t * 0.35 + i / 9) % 1, Ltot = 170 + 550 + 180; let p = u * Ltot, x, y; if (p < 170) { x = 330; y = 1430 + p; } else if (p < 720) { x = 330 + (p - 170); y = 1600; } else { x = 880; y = 1600 - (p - 720); }
      ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.beginPath(); ctx.arc(x, y, 9 + (i % 3) * 3, 0, TAU); ctx.fill(); }
  } });
  add({ id: 'H5', at: cut(5), zoom: 0.06, cam: [540, 950], xfade: 0, draw(lt, d, t) {
    sky([[0, '#0C0B10'], [1, '#1A1612']]); bokeh(t, 10, 8, [0, 200, W, 500], ['255,190,110'], 0.25);
    ctx.fillStyle = '#2B2F38'; ctx.beginPath(); ctx.roundRect(140, 1100, 800, 420, 30); ctx.fill(); ctx.strokeStyle = '#0A0B0E'; ctx.lineWidth = 8; ctx.stroke();
    ctx.fillStyle = '#4A505C'; ctx.beginPath(); ctx.roundRect(440, 860, 200, 280, 22); ctx.fill(); ctx.stroke();
    const p = Math.abs(Math.sin(lt * 5)) * (lt < d - 1.2 ? 1 : 0), ky = 840 - 120 * p;
    ctx.fillStyle = '#9AA3B1'; ctx.fillRect(520, ky, 40, 860 - ky + 20); ctx.fillStyle = '#C8242F'; ctx.beginPath(); ctx.arc(540, ky, 60, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.save(); ctx.translate(540, ky - 20); ctx.fillStyle = K.skin; ctx.strokeStyle = K.ink; ctx.lineWidth = 6; ctx.beginPath(); ctx.ellipse(0, -30, 110, 70, -0.1, 0, TAU); ctx.fill(); ctx.stroke();
    ctx.fillStyle = K.cloth; ctx.beginPath(); ctx.moveTo(60, -70); ctx.lineTo(380, -420); ctx.lineTo(520, -330); ctx.lineTo(110, 10); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
    if (lt > d - 1.2) { glow(540, 1300, 500, 'rgba(255,200,90,0.35)'); flash(lt, d - 1.2, '255,230,170', 0.5, 5); }
  } });
  add({ id: 'S6', at: cut(6), zoom: 0.08, cam: [540, 1100], xfade: 0, draw(lt, d, t) {
    sky([[0, '#2A1A3A'], [0.45, '#E0784A'], [0.62, '#FFC46A'], [1, '#2A1A14']]); glow(540, 1010, 420, 'rgba(255,210,120,0.7)'); rays(540, 1000, 9, 900, 0.12, '255,210,150', t);
    hills(1120, 160, '#5A3040', 2, t * 6); hills(1180, 120, '#3A1E28', 5, t * 14); trees(1210, 120, '#1A0E12', 4, t * 40);
    roadSide(1220, 1360, t * 260, 0.3); const x = lerp(-200, 520, eo(seg(lt, 0, d)));
    truck(x - 720, 1360, 62, { roll: t * 6 }); truck(x, 1360, 62, { roll: t * 6, empty: true });
  } });
  return { shots: S, cues: [] };
}
