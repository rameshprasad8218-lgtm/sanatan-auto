// NRC shared helpers (rebuilt 12 Dec)
import { ctx, W, H, clamp, lerp, seg, eo, eio, rnd, TAU } from './lib.js';
import { K, sky, glow, stars, moon, fog, motes, hills, trees, roadSide, truck, ramesh, lit, linGrad } from './kahani.js';
import { ridge, rain, bokeh, wetRoad, lightSweep, sweepK } from './v3.js';

export function nightSide(t, off, o = {}) {
  sky([[0, K.night0], [0.55, K.night1], [0.72, K.night2], [1, '#05060A']]); stars(t, 90, 3, 900); moon(o.mx ?? 820, o.my ?? 360, 44);
  ridge(1060, 300, '#18244A', '#0B1226', 1.3, off * 0.03, 420);
  ridge(1140, 200, '#101A36', '#070C1A', 2.7, off * 0.1, 300, 'rgba(255,190,120,0.25)');
  fog(t, 1060, 160, 0.2, '170,190,230', 12, 4, 6); trees(1190, 140, '#060A15', 3, off * 0.35, 170);
  roadSide(o.ry ?? 1200, o.ry1 ?? 1330, off, 0.6);
}
export function bike(x, y, s = 1, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s * (o.flip ? -1 : 1), s);
  const ink = '#120A06'; ctx.lineWidth = 8; ctx.strokeStyle = ink;
  for (const wx of [-70, 70]) { ctx.fillStyle = '#15161B'; ctx.beginPath(); ctx.arc(wx, -40, 40, 0, TAU); ctx.fill(); ctx.stroke(); ctx.fillStyle = '#8C95A3'; ctx.beginPath(); ctx.arc(wx, -40, 14, 0, TAU); ctx.fill(); }
  ctx.fillStyle = '#C8242F'; ctx.beginPath(); ctx.moveTo(-60, -70); ctx.lineTo(40, -95); ctx.lineTo(80, -70); ctx.lineTo(60, -50); ctx.lineTo(-40, -45); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#2B3E63'; ctx.beginPath(); ctx.moveTo(-10, -100); ctx.lineTo(20, -175); ctx.lineTo(45, -170); ctx.lineTo(30, -95); ctx.closePath(); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#E8DFC9'; ctx.beginPath(); ctx.arc(32, -195, 26, 0, TAU); ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#1F7A4C'; ctx.beginPath(); ctx.arc(32, -200, 28, Math.PI, TAU); ctx.fill(); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(30, -150); ctx.lineTo(75, -105); ctx.stroke();
  ctx.restore();
  if (o.light) glow(x + 85 * s * (o.flip ? -1 : 1), y - 75 * s, 160 * s, 'rgba(255,230,160,0.8)');
}
export function gauge(x, y, r, v, label, color = K.gold, ticks = ['0', '', '', '', 'MAX']) {
  glow(x, y, r * 1.8, 'rgba(255,190,110,0.18)');
  ctx.save(); ctx.fillStyle = '#0C0E15'; ctx.strokeStyle = '#2C3040'; ctx.lineWidth = 14; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); ctx.stroke();
  const a0 = Math.PI * 0.75, a1 = Math.PI * 2.25;
  ctx.lineWidth = 18; ctx.strokeStyle = 'rgba(255,255,255,0.12)'; ctx.beginPath(); ctx.arc(x, y, r * 0.82, a0, a1); ctx.stroke();
  ctx.strokeStyle = color; ctx.shadowColor = color; ctx.shadowBlur = 25; ctx.beginPath(); ctx.arc(x, y, r * 0.82, a0, lerp(a0, a1, clamp(v))); ctx.stroke(); ctx.shadowBlur = 0;
  ctx.font = '900 44px Inter'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = 'rgba(247,242,232,0.8)';
  ticks.forEach((tk, i) => { if (!tk) return; const aa = lerp(a0, a1, i / (ticks.length - 1)); ctx.fillText(tk, x + Math.cos(aa) * r * 0.58, y + Math.sin(aa) * r * 0.58); });
  const a = lerp(a0, a1, clamp(v)); ctx.strokeStyle = '#FFF'; ctx.lineWidth = 10; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.cos(a) * r * 0.7, y + Math.sin(a) * r * 0.7); ctx.stroke();
  ctx.fillStyle = color; ctx.beginPath(); ctx.arc(x, y, 22, 0, TAU); ctx.fill();
  ctx.font = '600 38px Montserrat'; ctx.fillStyle = 'rgba(247,242,232,0.85)'; ctx.fillText(label, x, y + r * 0.55); ctx.restore();
}
export function rameshShot(t, lt, o = {}) {
  sky([[0, '#070A14'], [0.6, '#121A30'], [1, '#0A0706']]); bokeh(t, 14, 7, [0, 200, W, 700], ['255,190,110', '120,160,255'], 0.35); rain(t, 70, 0.22);
  ctx.fillStyle = '#0B0E18'; ctx.fillRect(0, 0, 130, H); ctx.fillRect(W - 110, 0, 110, H);
  const sw = sweepK(t, 1.7);
  lit('ramesh', () => ramesh(540, 960, 1.1, { lid: o.lid ?? (Math.sin(lt * 2.1) > 0.97 ? 1 : 0.15), wide: o.wide ?? 0, gaze: o.gaze ?? [0.15, 0], tilt: Math.sin(t * 0.8) * 0.03 + (o.tilt || 0), mouth: o.mouth ?? 0, breathe: 0.5 + 0.5 * Math.sin(t * 1.5), hands: o.hands || 'wheel' }),
    [[linGrad(0, 400, 0, 1800, [[0, 'rgba(255,170,90,0)'], [1, 'rgba(255,150,70,0.6)']]), 0.55], [linGrad(0, 0, 1080, 0, [[0, `rgba(255,190,110,${0.5 * sw})`], [0.6, 'rgba(0,0,0,0)']]), 1], [linGrad(0, 0, 1080, 0, [[0, 'rgba(120,150,255,0.45)'], [0.5, 'rgba(0,0,0,0)']]), 0.5]]);
  ctx.strokeStyle = '#0A0908'; ctx.lineWidth = 70; ctx.beginPath(); ctx.ellipse(540, 1760, 470, 300, 0, Math.PI * 1.08, Math.PI * 1.92); ctx.stroke();
  lightSweep(t, 1.7, '255,190,110', 0.25); motes(t, 20, 31, '255,220,160', [0, 200, W, 1300], 0.4, 6);
}
