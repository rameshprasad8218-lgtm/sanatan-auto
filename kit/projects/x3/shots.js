// TRAILER OFF-TRACKING "bike peeche phansi" (danger hook, hybrid) — 7 distinct shots.
import { ctx, W, H, clamp, lerp, seg, eo, eio, eob, rnd, TAU } from './core/lib.js';
import { L } from './core/timing.js';
import { K, sky, glow, stars, moon, fog, motes, hills, trees, roadSide, truck } from './core/kahani.js';
import { ridge, bokeh, rays, rain } from './core/v3.js';
import { flash, shake } from './core/punch.js';
import { sideMirror } from './core/extra.js';
import { nightSide, bike, rameshShot } from './core/nrc.js';

export function buildShots() {
  const S = [], add = (o) => (S.push(o), o);
  const cut = (i) => (i === 0 ? 0 : L(i) - 0.12);
  const grid = (c, a = 0.1) => { ctx.save(); ctx.globalAlpha = a; ctx.strokeStyle = c; ctx.lineWidth = 1.5; for (let x = 0; x < W; x += 60) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); } for (let y = 0; y < H; y += 60) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); } ctx.restore(); };

  // articulated truck seen from above, turning left. Returns state + traces.
  function sim(u, o) {
    const sc = o.sc, Xc = o.xc, Yc = o.yc, R = o.R, D = o.D, Lt = o.Lt * sc, kp0 = 2.6 * sc, arc = R * Math.PI / 2, total = D + arc + o.after;
    const at = (s) => { if (s < D) return [Xc + R, Yc + D - s, 0]; if (s < D + arc) { const ph = (s - D) / R; return [Xc + R * Math.cos(ph), Yc - R * Math.sin(ph), -ph]; } const r = s - D - arc; return [Xc - r, Yc - R, -Math.PI / 2]; };
    const dir = (a) => [Math.sin(a), -Math.cos(a)];
    let [fx, fy, a] = at(0), d0 = dir(a), kp = [fx - d0[0] * kp0, fy - d0[1] * kp0], rear = [kp[0], kp[1] + Lt];
    const fT = [], rT = [], N = 160, send = u * total;
    for (let i = 0; i <= N; i++) { const s = send * i / N; [fx, fy, a] = at(s); const dd = dir(a); kp = [fx - dd[0] * kp0, fy - dd[1] * kp0];
      const vx = rear[0] - kp[0], vy = rear[1] - kp[1], m = Math.hypot(vx, vy) || 1; rear = [kp[0] + vx / m * Lt, kp[1] + vy / m * Lt]; fT.push([fx - dd[1] * 1.25 * sc * -1, fy + dd[0] * 1.25 * sc * -1]);
      const td = [(kp[0] - rear[0]) / Lt, (kp[1] - rear[1]) / Lt]; rT.push([rear[0] + td[0] * 1.2 * sc - td[1] * 1.25 * sc, rear[1] + td[1] * 1.2 * sc + td[0] * 1.25 * sc]); }
    return { f: [fx, fy], a, kp, rear, fT, rT, sc };
  }
  function drawArtic(st, line) {
    const { f, a, kp, rear, sc } = st, w = 2.5 * sc; ctx.save();
    // trailer
    const ta = Math.atan2(kp[0] - rear[0], -(kp[1] - rear[1])), tl = Math.hypot(kp[0] - rear[0], kp[1] - rear[1]);
    ctx.save(); ctx.translate(rear[0], rear[1]); ctx.rotate(ta); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = line ? 0 : 24;
    ctx.fillStyle = line ? 'rgba(0,0,0,0)' : '#3A3F49'; ctx.strokeStyle = line || '#0A0B0E'; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(-w / 2, -tl - 0.4 * sc, w, tl + 0.4 * sc, 6); ctx.fill(); ctx.stroke();
    if (!line) { ctx.fillStyle = '#B9551C'; for (let k = 0; k < 6; k++) ctx.fillRect(-w / 2 + 4, -tl + k * tl / 6 + 4, w - 8, tl / 6 - 8); }
    ctx.fillStyle = '#111'; for (const yy of [-1.0 * sc, -2.2 * sc]) for (const sx of [-1, 1]) ctx.fillRect(sx * w / 2 - (sx > 0 ? 0 : 0.35 * sc), yy, 0.35 * sc, 0.9 * sc);
    ctx.restore();
    // cab
    ctx.save(); ctx.translate(f[0], f[1]); ctx.rotate(a); ctx.fillStyle = line ? 'rgba(0,0,0,0)' : '#F08B3A'; ctx.strokeStyle = line || '#0A0B0E'; ctx.lineWidth = 5; ctx.beginPath(); ctx.roundRect(-w / 2, 0, w, 3.0 * sc, 10); ctx.fill(); ctx.stroke();
    if (!line) { ctx.fillStyle = 'rgba(20,30,50,0.85)'; ctx.fillRect(-w / 2 + 6, 0.4 * sc, w - 12, 0.6 * sc); glow(-w / 3, -10, 70, 'rgba(255,220,150,0.6)'); glow(w / 3, -10, 70, 'rgba(255,220,150,0.6)'); }
    ctx.restore(); ctx.restore();
  }
  const trace = (pts, c, wdt = 8, dash) => { if (pts.length < 2) return; ctx.save(); ctx.strokeStyle = c; ctx.lineWidth = wdt; ctx.lineCap = 'round'; ctx.shadowColor = c; ctx.shadowBlur = 20; if (dash) ctx.setLineDash(dash); ctx.beginPath(); pts.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); ctx.stroke(); ctx.restore(); };
  const zoneFill = (A, B, c) => { if (A.length < 2) return; ctx.save(); ctx.fillStyle = c; ctx.beginPath(); A.forEach(([x, y], i) => (i ? ctx.lineTo(x, y) : ctx.moveTo(x, y))); for (let i = B.length - 1; i >= 0; i--) ctx.lineTo(B[i][0], B[i][1]); ctx.closePath(); ctx.fill(); ctx.restore(); };
  const roads = (x0, x1, y0, y1) => { ctx.fillStyle = '#0E1018'; ctx.fillRect(-100, -100, W + 200, H + 200); ctx.fillStyle = '#23262F'; ctx.fillRect(x0, y0, x1 - x0, H + 100 - y0); ctx.fillRect(-100, y0, x1 + 100, y1 - y0);
    ctx.fillStyle = 'rgba(242,194,48,0.7)'; for (let y = y1 + 40; y < H; y += 120) ctx.fillRect((x0 + x1) / 2 - 4, y, 8, 60); for (let x = -80; x < x0 - 20; x += 120) ctx.fillRect(x, (y0 + y1) / 2 - 4, 60, 8); };
  const topBike = (x, y, ang = 0, s = 1) => { ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s); ctx.fillStyle = '#111'; ctx.fillRect(-7, -38, 14, 76); ctx.fillStyle = '#C8242F'; ctx.fillRect(-11, -14, 22, 30); ctx.fillStyle = '#1F7A4C'; ctx.beginPath(); ctx.arc(0, 2, 13, 0, TAU); ctx.fill(); ctx.strokeStyle = '#000'; ctx.lineWidth = 3; ctx.stroke(); glow(0, -45, 60, 'rgba(255,230,160,0.7)'); ctx.restore(); };
  const O = { sc: 40, xc: 330, yc: 1040, R: 360, D: 900, Lt: 12, after: 700 };

  // 0: night junction top-down, trailer turning left, bike trapped on the inside
  add({ id: 'J0', at: 0, zoom: 0.1, cam: [500, 1100], xfade: 0, draw(lt, d, t) {
    roads(430, 820, 520, 860); const u = lerp(0.3, 0.72, eio(seg(lt, 0, d)));
    const st = sim(u, O); const fin = sim(0.78, O), bp = fin.rT[fin.rT.length - 1]; const danger = clamp((u - 0.5) * 5);
    glow(bp[0] - 50, bp[1] + 30, 170, `rgba(255,40,40,${0.25 + 0.4 * danger * (0.6 + 0.4 * Math.sin(t * 12))})`); topBike(bp[0] - 50, bp[1] + 30, -0.3); drawArtic(st); glow(-999, -999, 1, `rgba(255,40,40,${0.25 + 0.4 * danger * (0.6 + 0.4 * Math.sin(t * 12))})`);
  } });
  // 1: side view: bike beside the trailer thinking the gap is free
  add({ id: 'S1', at: cut(1), zoom: 0.08, cam: [540, 1150], xfade: 0, draw(lt, d, t) {
    nightSide(t, t * 120, { ry: 1200, ry1: 1360 }); const x = lerp(-40, 60, lt / d);
    truck(x + 200, 1360, 92, { roll: t * 2, empty: true, beam: 0.6 }); bike(x + 330, 1360, 1.05, { light: false });
  } });
  // 2: blueprint: front path vs rear-wheel path, red zone grows
  add({ id: 'B2', at: cut(2), zoom: 0.05, xfade: 0, draw(lt, d, t) {
    sky([[0, '#03101E'], [1, '#08203A']]); grid('#6FE3F5', 0.1); const u = lerp(0.2, 0.85, eo(seg(lt, 0, d * 0.85)));
    const st = sim(u, O); zoneFill(st.fT, st.rT, 'rgba(255,60,60,0.25)'); trace(st.fT, '#FFC83D'); trace(st.rT, '#FF4D4D'); drawArtic(st, '#6FE3F5');
  } });
  // 3: short vs long trailer side by side
  add({ id: 'C3', at: cut(3), zoom: 0.04, xfade: 0, draw(lt, d, t) {
    sky([[0, '#140A02'], [1, '#2A1606']]); grid('#FFC83D', 0.07); const u = lerp(0.25, 0.8, eo(seg(lt, 0, d * 0.8)));
    for (const [ox, Lt] of [[-60, 6], [440, 13]]) { const o = { sc: 24, xc: ox + 140, yc: 1050, R: 240, D: 520, Lt, after: 300 }; const st = sim(u, o);
      zoneFill(st.fT, st.rT, 'rgba(255,60,60,0.3)'); trace(st.fT, '#FFC83D', 6); trace(st.rT, '#FF4D4D', 6); drawArtic(st, '#FFC83D'); }
  } });
  // 4: Ramesh's way: go straight further, wide turn, green traces, bike safe
  add({ id: 'G4', at: cut(4), zoom: 0.06, xfade: 0, draw(lt, d, t) {
    roads(560, 820, 460, 720); const o = { sc: 40, xc: 300, yc: 960, R: 480, D: 950, Lt: 12, after: 700 };
    const u = lerp(0.15, 0.7, eo(seg(lt, 0, d))); const st = sim(u, o); trace(st.rT, '#5BE38A', 7, [20, 16]); trace(st.fT, '#5BE38A', 7);
    drawArtic(st); topBike(610, 1500, 0); glow(610, 1500, 140, 'rgba(91,227,138,0.35)');
  } });
  // 5: left side mirror: bike seen, checked again
  add({ id: 'M5', at: cut(5), zoom: 0.06, xfade: 0, draw(lt, d, t) {
    sky([[0, '#06070C'], [1, '#121621']]); bokeh(t, 12, 4, [0, 200, W, 600], ['255,200,120', '120,160,255'], 0.3);
    ctx.fillStyle = '#0B0E18'; ctx.fillRect(0, 0, 170, H); sideMirror(560, 900, 520, 760, () => { sky([[0, '#0C1426'], [1, '#05070C']]); ctx.fillStyle = '#23262F'; ctx.fillRect(0, 980, W, 600);
      ctx.fillStyle = '#3A3F49'; ctx.fillRect(560, 520, 260, 900); bike(420 + Math.sin(t * 2) * 10, 1180, 0.8, { light: true }); });
    const k = Math.abs(Math.sin(lt * 2.2)); glow(560, 900, 420, `rgba(255,200,60,${0.12 + 0.2 * k})`);
  } });
  // 6: sunrise, bike waits behind the line, truck completes the turn
  add({ id: 'E6', at: cut(6), zoom: 0.08, cam: [540, 1150], xfade: 0, draw(lt, d, t) {
    sky([[0, '#2A1A3A'], [0.45, '#E0784A'], [0.62, '#FFC46A'], [1, '#2A1A14']]); glow(540, 1010, 420, 'rgba(255,210,120,0.6)'); rays(540, 1000, 9, 900, 0.1, '255,210,150', t);
    hills(1120, 160, '#5A3040', 2, 0); trees(1210, 120, '#1A0E12', 4, 0); roadSide(1220, 1380, 0, 0.3);
    ctx.fillStyle = '#F7F2E8'; ctx.fillRect(300, 1230, 10, 150); truck(lerp(360, 1200, eo(seg(lt, 0.3, d))), 1380, 66, { roll: lt * 10, empty: true }); bike(170, 1380, 0.95, { light: true });
  } });
  return { shots: S, cues: [] };
}
