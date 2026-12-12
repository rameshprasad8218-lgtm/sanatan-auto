// top-down road / truck, side mirror (rebuilt 12 Dec)
import { ctx, W, H, clamp, lerp, rnd, TAU } from './lib.js';
import { K, glow } from './kahani.js';
const OUT = '#0A0B0E';
export function topRoad(t, off, x0 = 120, x1 = 960, lanes = 4) {
  ctx.fillStyle = '#0B1220'; ctx.fillRect(-100, -100, W + 200, H + 200);
  for (let i = 0; i < 40; i++) { const side = i % 2 ? x1 + 40 + rnd(i) * 80 : x0 - 40 - rnd(i) * 80, y = ((rnd(i + 3) * (H + 300) + off * 0.98) % (H + 300)) - 150, r = 30 + rnd(i + 7) * 40;
    ctx.fillStyle = '#0E1A14'; ctx.beginPath(); ctx.arc(side, y, r, 0, TAU); ctx.fill(); ctx.fillStyle = 'rgba(80,120,90,0.25)'; ctx.beginPath(); ctx.arc(side - r * 0.25, y - r * 0.25, r * 0.5, 0, TAU); ctx.fill(); }
  const g = ctx.createLinearGradient(x0, 0, x1, 0); g.addColorStop(0, '#191C24'); g.addColorStop(0.5, '#22262F'); g.addColorStop(1, '#191C24'); ctx.fillStyle = g; ctx.fillRect(x0, -100, x1 - x0, H + 200);
  ctx.fillStyle = 'rgba(235,225,195,0.7)'; ctx.fillRect(x0 + 8, -100, 6, H + 200); ctx.fillRect(x1 - 14, -100, 6, H + 200);
  const lw = (x1 - x0) / lanes;
  for (let l = 1; l < lanes; l++) { const x = x0 + l * lw; ctx.fillStyle = l === lanes / 2 ? 'rgba(242,194,48,0.85)' : 'rgba(235,225,195,0.55)'; for (let y = (off % 160) - 160; y < H + 160; y += 160) ctx.fillRect(x - 4, y, 8, 80); }
  for (let i = 0; i < 6; i++) { const y = ((i * 380 + off) % (H + 400)) - 200; glow(x0 - 60, y, 260, 'rgba(255,190,110,0.10)'); glow(x1 + 60, y + 190, 260, 'rgba(255,190,110,0.10)'); }
  return lw;
}
export function topTruck(cx, top, s, o = {}) {
  const w = 2.5 * s, L = 10.5 * s, x = cx - w / 2;
  if (o.beam) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createLinearGradient(0, top, 0, top - 14 * s); g.addColorStop(0, `rgba(255,214,140,${0.45 * o.beam})`); g.addColorStop(1, 'rgba(255,214,140,0)'); ctx.fillStyle = g;
    ctx.beginPath(); ctx.moveTo(x + 4, top); ctx.lineTo(x - 2 * s, top - 14 * s); ctx.lineTo(x + w + 2 * s, top - 14 * s); ctx.lineTo(x + w - 4, top); ctx.fill(); ctx.restore(); }
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 12;
  const bt = top + 2.6 * s; ctx.fillStyle = '#3A3F49'; ctx.beginPath(); ctx.roundRect(x, bt, w, L - 2.6 * s, 6); ctx.fill(); ctx.restore();
  for (let i = 0; i < 4; i++) { const lx = x + 0.12 * s + i * (w - 0.24 * s) / 4, lw2 = (w - 0.24 * s) / 4 - 3; const g = ctx.createLinearGradient(lx, 0, lx + lw2, 0); g.addColorStop(0, K.logD); g.addColorStop(0.5, K.logL); g.addColorStop(1, K.logD);
    ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(lx, bt + 0.25 * s, lw2, L - 3.0 * s, lw2 / 2); ctx.fill(); ctx.strokeStyle = OUT; ctx.lineWidth = 2; ctx.stroke(); }
  ctx.fillStyle = '#9AA3B1'; ctx.fillRect(x - 2, top + 2.35 * s, w + 4, 0.18 * s);
  const cg = ctx.createLinearGradient(x, 0, x + w, 0); cg.addColorStop(0, '#B9551C'); cg.addColorStop(0.5, '#F08B3A'); cg.addColorStop(1, '#B9551C');
  ctx.fillStyle = cg; ctx.beginPath(); ctx.roundRect(x, top, w, 2.3 * s, 12); ctx.fill(); ctx.strokeStyle = OUT; ctx.lineWidth = 4; ctx.stroke();
  ctx.fillStyle = '#1F7A4C'; ctx.fillRect(x + 6, top + 0.15 * s, w - 12, 0.25 * s); ctx.fillStyle = 'rgba(20,30,50,0.85)'; ctx.fillRect(x + 8, top + 0.45 * s, w - 16, 0.5 * s);
  ctx.fillStyle = '#C3CBD6'; ctx.fillRect(x - 0.55 * s, top + 0.75 * s, 0.25 * s, 0.4 * s); ctx.fillRect(x + w + 0.3 * s, top + 0.75 * s, 0.25 * s, 0.4 * s);
  if (o.brake) { glow(x + 0.3 * s, top + L, 60, 'rgba(255,40,30,0.7)'); glow(x + w - 0.3 * s, top + L, 60, 'rgba(255,40,30,0.7)'); }
  return { x, y: top, w, L };
}
export function sideMirror(x, y, w, h, content, a = 1) {
  ctx.save(); ctx.globalAlpha = a;
  ctx.fillStyle = '#15171C'; ctx.fillRect(x + w / 2 - 10, y - h * 0.15, 260, 22); ctx.fillRect(x + w / 2 - 10, y + h * 0.15, 260, 22);
  ctx.beginPath(); ctx.roundRect(x - w / 2 - 22, y - h / 2 - 22, w + 44, h + 44, 40); ctx.fillStyle = '#20232A'; ctx.fill(); ctx.strokeStyle = OUT; ctx.lineWidth = 6; ctx.stroke();
  ctx.save(); ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 26); ctx.clip(); content();
  const gl = ctx.createLinearGradient(x - w / 2, y - h / 2, x + w / 2, y + h / 2); gl.addColorStop(0, 'rgba(255,255,255,0.18)'); gl.addColorStop(0.35, 'rgba(255,255,255,0)'); gl.addColorStop(1, 'rgba(255,255,255,0.06)'); ctx.fillStyle = gl; ctx.fillRect(x - w / 2, y - h / 2, w, h);
  ctx.restore(); ctx.restore();
}
