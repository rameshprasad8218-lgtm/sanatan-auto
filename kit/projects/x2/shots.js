// LIFT AXLE "pahiya hawa mein kyun?" (curiosity, hybrid) — 7 distinct shots.
import { ctx, W, H, clamp, lerp, seg, eo, eio, eob, rnd, TAU } from './core/lib.js';
import { L } from './core/timing.js';
import { K, sky, glow, stars, moon, fog, motes, hills, trees, roadSide, truck, glowArrow } from './core/kahani.js';
import { ridge, bokeh, rays } from './core/v3.js';
import { flash, shake } from './core/punch.js';
import { topRoad, topTruck } from './core/extra.js';
import { gauge, rameshShot } from './core/nrc.js';

export function buildShots() {
  const S = [], add = (o) => (S.push(o), o);
  const cut = (i) => (i === 0 ? 0 : L(i) - 0.12);
  const grid = (c, a = 0.1) => { ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = c; ctx.lineWidth = 1.5; for (let x = 0; x < W; x += 60) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); } for (let y = 0; y < H; y += 60) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); } ctx.restore(); };
  const sacks = (x, y, s, rows, cols) => { for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const sx = x + c * 0.62 * s + (r % 2) * 0.3 * s, sy = y - r * 0.42 * s; ctx.fillStyle = r % 2 ? '#D8C49A' : '#CBB487'; ctx.strokeStyle = '#6A5A3A'; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(sx, sy, 0.32 * s, 0.22 * s, 0, 0, TAU); ctx.fill(); ctx.stroke(); } };

  add({ id: 'A0', at: 0, zoom: 0.12, cam: [380, 1300], xfade: 0, draw(lt, d, t) {
    sky([[0, '#1A1E3A'], [0.5, '#C0604A'], [0.7, '#F2A65A'], [1, '#2A1A14']]); glow(820, 1000, 300, 'rgba(255,200,120,0.5)');
    hills(1100, 180, '#4A2A3A', 2, t * 20); trees(1180, 130, '#1E1218', 3, t * 90);
    roadSide(1200, 1360, t * 380, 0.2); truck(40, 1360, 100, { roll: t * 8, empty: true, lift: 1, beam: 0.3 });
  } });
  add({ id: 'B1', at: cut(1), zoom: 0.05, xfade: 0, draw(lt, d, t) {
    sky([[0, '#03101E'], [1, '#08203A']]); grid('#6FE3F5', 0.1); truck(70, 1450, 98, { line: '#6FE3F5', empty: true, lift: 1, driver: false });
    glow(70 + 3.3 * 98, 1450 - 1.07 * 98, 160, `rgba(255,200,60,${0.4 + 0.3 * Math.sin(t * 5)})`);
  } });
  add({ id: 'D2', at: cut(2), zoom: 0.06, xfade: 0, draw(lt, d, t) {
    sky([[0, '#0A0806'], [1, '#1E140C']]); ctx.fillStyle = '#2A1C12'; ctx.beginPath(); ctx.moveTo(0, 1050); ctx.quadraticCurveTo(540, 940, W, 1050); ctx.lineTo(W, H); ctx.lineTo(0, H); ctx.fill();
    const on = eo(seg(lt, 0.8, 1.2)); ctx.fillStyle = '#111318'; ctx.beginPath(); ctx.roundRect(330, 1150, 420, 300, 30); ctx.fill(); ctx.strokeStyle = '#3A3F49'; ctx.lineWidth = 8; ctx.stroke();
    glow(540, 1300, 260, `rgba(${on > 0.5 ? '91,227,138' : '255,90,80'},0.5)`);
    ctx.fillStyle = on > 0.5 ? '#5BE38A' : '#FF5A50'; ctx.beginPath(); ctx.roundRect(470, lerp(1330, 1190, on), 140, 120, 20); ctx.fill();
    ctx.save(); ctx.beginPath(); ctx.roundRect(140, 380, 800, 480, 30); ctx.clip(); sky([[0, '#C0604A'], [1, '#2A1A14']]); roadSide(700, 860, 0, 0); truck(-220, 860, 90, { empty: true, lift: eo(seg(lt, 1.4, 3.2)), driver: false }); ctx.restore();
    ctx.strokeStyle = '#F7F2E8'; ctx.lineWidth = 6; ctx.beginPath(); ctx.roundRect(140, 380, 800, 480, 30); ctx.stroke();
  } });
  add({ id: 'T3', at: cut(3), zoom: 0.05, xfade: 0, draw(lt, d, t) {
    topRoad(t, t * 420, 120, 960, 4); topTruck(420, 760, 48, { beam: 0.6 });
    for (const [x, y] of [[372, 1020], [468, 1020], [372, 1100], [468, 1100], [372, 1180], [468, 1180]]) glow(x, y, 50, 'rgba(91,227,138,0.4)');
    gauge(800, 1450, 150, lerp(0.4, 0.8, eo(seg(lt, 0.5, 3))), 'DIESEL', '#5BE38A', ['E', '', '', '', 'F']);
  } });
  add({ id: 'Y4', at: cut(4), zoom: 0.08, cam: [540, 1200], xfade: 0, draw(lt, d, t) {
    sky([[0, '#0C0A12'], [0.6, '#1E1824'], [1, '#0A0806']]); ctx.fillStyle = '#2A2228'; ctx.fillRect(0, 520, W, 740); for (let k = 0; k < 6; k++) glow(90 + k * 180, 580, 90, 'rgba(255,200,120,0.5)');
    ctx.fillStyle = '#1A1512'; ctx.fillRect(0, 1360, W, H); const k = eo(seg(lt, 0.2, d * 0.7)); const s = 92;
    truck(40, 1360, s, { empty: true, lift: 1 - eo(seg(lt, d * 0.6, d)), driver: false }); sacks(40 + 0.4 * s, 1360 - 1.5 * s, s, Math.floor(1 + k * 5), 9);
  } });
  add({ id: 'B5', at: cut(5), zoom: 0.05, xfade: 0, draw(lt, d, t) {
    sky([[0, '#140A02'], [1, '#2A1606']]); grid('#FFC83D', 0.08); const s = 98; truck(70, 1500, s, { line: '#FFC83D', lift: 0, driver: false });
    [1.0, 2.15, 3.3, 7.85].forEach((wx, i) => glowArrow(70 + wx * s, 900, 70 + wx * s, 1380, eo(seg(lt, 0.3 + i * 0.25, 0.9 + i * 0.25)), '#FFC83D'));
  } });
  add({ id: 'R6', at: cut(6), zoom: 0.09, cam: [540, 850], xfade: 0, draw(lt, d, t) { rameshShot(t, lt, { mouth: 0.3 * Math.abs(Math.sin(lt * 6)) * (lt < 3 ? 1 : 0), gaze: [0.4, -0.2], tilt: -0.04 }); } });
  return { shots: S, cues: [] };
}
