// Baut app/netz.html: das ganze Regelnetz als eine einzige, eigenständige Seite.
// Aufruf: node tools/netz/build.mjs   (nach jeder Änderung an app/data.js oder app/data_de.js)
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { STRANDS, CLUSTERS, SUFFIX } from './cluster.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const APP = path.join(HERE, '..', '..', 'app');
const win = {};
for (const f of ['data.js', 'data_de.js']) new Function('window', fs.readFileSync(path.join(APP, f), 'utf8'))(win);
const D = win.GRAMMAIRE, DE = win.GRAMMAIRE_DE;

// ---------------------------------------------------------------- Zufall mit festem Startwert (gleiche Daten, gleiches Bild)
const rng = (a) => () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };

// ---------------------------------------------------------------- Texte
const ENT = { nbsp: ' ', amp: '&', lt: '<', gt: '>', quot: '"', '#39': "'" };
const strip = (h) => String(h || '').replace(/<[^>]+>/g, ' ').replace(/&(nbsp|amp|lt|gt|quot|#39);/g, (_, e) => ENT[e]).replace(/\s+/g, ' ').replace(/ ([,.;)“])/g, '$1').replace(/([(„]) /g, '$1').trim();
const excerpt = (html, title, n = 260) => {
  let t = strip(html).replace(/^[>\s]+/, ''); if (t.toLowerCase().startsWith(title.toLowerCase())) { const rest = t.slice(title.length).replace(/^[\s:.–-]+/, ''); if (/^[^a-zà-ÿ]/.test(rest)) t = rest; }
  if (t.length <= n) return t; const c = t.slice(0, n); return c.slice(0, Math.max(c.lastIndexOf(' '), n - 30)) + ' …';
};
const clean = (t) => { t = t.replace(/\s*\*$/, '').replace(/\s+/g, ' ').replace(/^"|"$/g, (m) => m).trim(); return t.length > 8 && t === t.toUpperCase() ? t[0] + t.slice(1).toLowerCase() : t[0].toUpperCase() + t.slice(1); };

// ---------------------------------------------------------------- Knoten
const rules = Object.values(D.rules).filter((r) => !r.stub);
const cIdx = new Map(CLUSTERS.map((c, i) => [c.id, i])), sIdx = new Map(STRANDS.map((s, i) => [s.id, i]));
const nodes = rules.map((r) => {
  const c = CLUSTERS.findIndex((c) => c.re.test(r.id));
  if (c < 0) throw new Error(`Regel ohne Cluster: ${r.id} – bitte in cluster.mjs zuordnen`);
  const de = DE.rules[r.id] || r; let tde = clean(de.title), tfr = clean(r.title);
  const m32 = r.id.match(/grammaire-ii-32-aide-explications-(\d+)/);
  if (m32) { tde = `Übung 32, Erklärung ${m32[1]}`; tfr = `Exercice 32, explication ${m32[1]}`; }
  if (SUFFIX[r.id]) { tde += ` (${SUFFIX[r.id][0]})`; tfr += ` (${SUFFIX[r.id][1]})`; }
  return { id: r.id, r, c, s: sIdx.get(CLUSTERS[c].strand), tde, tfr, xde: excerpt(de.html, de.title), xfr: excerpt(r.html, r.title) };
});
// verbleibende Dubletten: Themenseite und Registerseite auseinanderhalten
for (const [k, th, reg] of [['tde', 'Thema', 'Register'], ['tfr', 'thème', 'sommaire']]) {
  const by = new Map(); nodes.forEach((n) => by.set(n[k], [...(by.get(n[k]) || []), n]));
  for (const g of by.values()) if (g.length > 1) {
    const T = g.filter((n) => n.r.th), R = g.filter((n) => !n.r.th);
    if (T.length > 1) T.forEach((n) => { n[k] += ` (${CLUSTERS[n.c][k === 'tde' ? 'de' : 'fr']})`; });
    if (T.length === 1 && R.length) T[0][k] += ` (${th})`;
    R.forEach((n, i) => { n[k] += R.length > 1 ? ` (${i + 1})` : ` (${reg})`; });
  }
}
const nIdx = new Map(nodes.map((n, i) => [n.id, i]));

// ---------------------------------------------------------------- Fäden: [von, nach, gegenseitig]
const E = new Map();
nodes.forEach((n, i) => n.r.out.forEach((o) => {
  const j = nIdx.get(D.alias[o] || o); if (j == null || j === i) return;
  if (E.has(j + '>' + i)) E.get(j + '>' + i)[2] = 1; else E.set(i + '>' + j, [i, j, 0]);
}));
const edges = [...E.values()];
nodes.forEach((n) => { n.deg = 0; n.in = 0; n.nb = []; });
edges.forEach(([a, b, m]) => { nodes[a].deg++; nodes[b].deg++; nodes[b].in++; if (m) nodes[a].in++; nodes[a].nb.push(b); nodes[b].nb.push(a); });
const radius = (n) => 4 + Math.sqrt(n.in) * 1.9;

// ---------------------------------------------------------------- Layout 1: Cluster als Kreise
const C = CLUSTERS.map((c, i) => ({ i, s: sIdx.get(c.strand), m: nodes.map((n, k) => k).filter((k) => nodes[k].c === i) }));
C.forEach((c) => { c.r = 24 + 21 * Math.sqrt(c.m.length); });
C.push({ i: C.length, s: 0, m: { length: 14 }, r: 128 }); // Platzhalter: „Wortarten“ liegt mitten im Netz und braucht dort Raum für die Beschriftung
const W = C.map(() => C.map(() => 0));
edges.forEach(([a, b]) => { const x = nodes[a].c, y = nodes[b].c; if (x !== y) { W[x][y]++; W[y][x]++; } });
const separate = (P) => { for (let i = 0; i < C.length; i++) for (let j = i + 1; j < C.length; j++) { // Cluster dürfen sich nie überlappen
  const dx = P[j][0] - P[i][0], dy = P[j][1] - P[i][1], d = Math.hypot(dx, dy) || 1, m = C[i].r + C[j].r + (C[i].s === C[j].s ? 46 : 92) - d;
  if (m > 0) { P[i][0] -= dx / d * m / 2; P[i][1] -= dy / d * m / 2; P[j][0] += dx / d * m / 2; P[j][1] += dy / d * m / 2; }
} };
function layoutClusters(seed) {
  const R = rng(seed), P = C.map((c) => { const a = (c.s / STRANDS.length) * 6.283 + seed, d = 600; return [Math.cos(a) * d + (R() - .5) * 500, Math.sin(a) * d + (R() - .5) * 500]; });
  for (let it = 0; it < 1500; it++) {
    const heat = 1 - it / 1500, F = C.map(() => [0, 0]);
    const cen = STRANDS.map((_, s) => { const g = C.filter((c) => c.s === s); return [0, 1].map((k) => g.reduce((q, c) => q + P[c.i][k] * c.m.length, 0) / g.reduce((q, c) => q + c.m.length, 0)); });
    for (let i = 0; i < C.length; i++) {
      F[i][0] -= P[i][0] * .004; F[i][1] -= P[i][1] * .0085; // Bildschirme sind breit
      for (const k of [0, 1]) F[i][k] += (cen[C[i].s][k] - P[i][k]) * .035;
      for (let j = i + 1; j < C.length; j++) {
        const dx = P[j][0] - P[i][0], dy = P[j][1] - P[i][1], d = Math.hypot(dx, dy) || 1, gap = C[i].s === C[j].s ? 60 : 120, min = C[i].r + C[j].r + gap;
        let f = Math.min(3, Math.sqrt(W[i][j]) * .22) * (d > min ? 1 : 0);
        if (d < min) f = -(min - d) * (.2 + .3 * (1 - heat));
        F[i][0] += dx / d * f; F[i][1] += dy / d * f; F[j][0] -= dx / d * f; F[j][1] -= dy / d * f;
      }
    }
    P.forEach((p, i) => { p[0] += F[i][0] + (R() - .5) * 26 * heat ** 2; p[1] += F[i][1] + (R() - .5) * 26 * heat ** 2; });
    if (it > 700) for (let q = 0; q < 3; q++) separate(P);
  }
  for (let q = 0; q < 400; q++) separate(P);
  let cost = 0;
  for (let i = 0; i < C.length; i++) for (let j = i + 1; j < C.length; j++) {
    const d = Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]);
    cost += d * Math.sqrt(W[i][j]) + Math.max(0, C[i].r + C[j].r + 30 - d) * 400;
    if (C[i].s === C[j].s) cost += d * 9;
    if (W[i][j] > 5) for (const c of C) if (c.i !== i && c.i !== j) { // Bündel sollen nicht quer durch fremde Cluster laufen
      const t = ((P[c.i][0] - P[i][0]) * (P[j][0] - P[i][0]) + (P[c.i][1] - P[i][1]) * (P[j][1] - P[i][1])) / (d * d);
      if (t > 0 && t < 1 && Math.hypot(P[i][0] + t * (P[j][0] - P[i][0]) - P[c.i][0], P[i][1] + t * (P[j][1] - P[i][1]) - P[c.i][1]) < c.r) cost += 60 * Math.sqrt(W[i][j]);
    }
  }
  const xs = C.flatMap((c) => [P[c.i][0] - c.r, P[c.i][0] + c.r]), ys = C.flatMap((c) => [P[c.i][1] - c.r, P[c.i][1] + c.r]);
  const w = Math.max(...xs) - Math.min(...xs), h = Math.max(...ys) - Math.min(...ys);
  cost += Math.max(w / 1.38, h) * 60;
  return { P, cost };
}
let best = null; for (let s = 1; s <= 90; s++) { const L = layoutClusters(s); if (!best || L.cost < best.cost) best = L; }
C.forEach((c, i) => { [c.x, c.y] = best.P[i]; });
const MID = C.pop();

// ---------------------------------------------------------------- Layout 2: Regeln in ihrem Cluster
const R0 = rng(42);
for (const c of C) {
  const order = c.m.slice().sort((a, b) => nodes[b].deg - nodes[a].deg);
  order.forEach((k, i) => { const a = i * 2.39996, d = (c.r - 18) * Math.sqrt(i / order.length); nodes[k].x = c.x + Math.cos(a) * d; nodes[k].y = c.y + Math.sin(a) * d; });
}
for (let it = 0; it < 700; it++) {
  const h = 1 - it / 700;
  for (const c of C) for (const k of c.m) { const n = nodes[k]; n.fx = (c.x - n.x) * .004; n.fy = (c.y - n.y) * .004; }
  for (const [a, b] of edges) {
    const A = nodes[a], B = nodes[b], dx = B.x - A.x, dy = B.y - A.y, d = Math.hypot(dx, dy) || 1, same = A.c === B.c;
    const f = same ? Math.max(-2, Math.min(2.4, (d - 60) * .025)) : .45;
    const fa = f / Math.sqrt(A.deg), fb = f / Math.sqrt(B.deg);
    A.fx += dx / d * fa; A.fy += dy / d * fa; B.fx -= dx / d * fb; B.fy -= dy / d * fb;
  }
  for (const c of C) {
    for (let i = 0; i < c.m.length; i++) for (let j = i + 1; j < c.m.length; j++) {
      const A = nodes[c.m[i]], B = nodes[c.m[j]]; let dx = B.x - A.x, dy = B.y - A.y; let d = Math.hypot(dx, dy); if (d < .01) { dx = R0() - .5; dy = R0() - .5; d = 1; }
      const min = radius(A) + radius(B) + 20, f = 1500 / (d * d) + (d < min ? (min - d) * .3 : 0);
      A.fx -= dx / d * f; A.fy -= dy / d * f; B.fx += dx / d * f; B.fy += dy / d * f;
    }
    for (const k of c.m) {
      const n = nodes[k], L = Math.hypot(n.fx, n.fy), m = Math.min(L, 2 + 9 * h); if (L) { n.x += n.fx / L * m; n.y += n.fy / L * m; }
      const dx = n.x - c.x, dy = n.y - c.y, d = Math.hypot(dx, dy), max = c.r - radius(n) - 5; if (d > max) { n.x = c.x + dx / d * max; n.y = c.y + dy / d * max; }
    }
  }
}

// Punktwolke auf den Kreis zentrieren und aufspannen, danach nur noch Überlappungen lösen
for (const c of C) {
  const g = c.m.map((k) => nodes[k]), mx = g.reduce((q, n) => q + n.x, 0) / g.length, my = g.reduce((q, n) => q + n.y, 0) / g.length;
  const z = Math.min(1.8, (c.r - 16) / Math.max(1, ...g.map((n) => Math.hypot(n.x - mx, n.y - my) + radius(n))));
  g.forEach((n) => { n.x = c.x + (n.x - mx) * z; n.y = c.y + (n.y - my) * z; });
  for (let q = 0; q < 60; q++) for (const A of g) for (const B of g) if (A !== B) { const dx = B.x - A.x, dy = B.y - A.y, d = Math.hypot(dx, dy) || 1, m = radius(A) + radius(B) + 12 - d; if (m > 0) { A.x -= dx / d * m / 2; A.y -= dy / d * m / 2; B.x += dx / d * m / 2; B.y += dy / d * m / 2; } }
}

// ---------------------------------------------------------------- Beschriftung der Hauptstränge: freier Platz dicht am Strang
const LH = 74, placed = [];
const sLab = STRANDS.map((s, i) => {
  const g = C.filter((c) => c.s === i), w = s.de.length * 41 + 20; let b = null;
  const cx = g.reduce((q, c) => q + c.x, 0) / g.length, cy = g.reduce((q, c) => q + c.y, 0) / g.length;
  for (let x = cx - 1000; x <= cx + 1000; x += 20) for (let y = cy - 900; y <= cy + 900; y += 20) {
    const hit = C.some((c) => { const dx = Math.max(Math.abs(c.x - x) - w / 2, 0), dy = Math.max(Math.abs(c.y - 14 - y) - LH / 2, 0); return Math.hypot(dx, dy) < c.r + (c.s === i ? 38 : 20); })
      || placed.some((p) => Math.abs(p.x - x) < (p.w + w) / 2 + 20 && Math.abs(p.y - y) < LH + 20);
    if (hit) continue;
    const ds = g.map((c) => Math.hypot(c.x - x, c.y - y) - c.r).sort((a, b) => a - b);
    const other = Math.min(...C.filter((c) => c.s !== i).map((c) => Math.hypot(c.x - x, c.y - y) - c.r));
    const cost = ds[0] * 1.5 + (ds[1] || 0) * .5 + Math.hypot(x - cx, y - cy) * .12 - Math.min(other, 250) * .6 + (other < ds[0] + 25 ? 900 : 0);
    if (!b || cost < b.cost) b = { x, y, w, cost };
  }
  if (i === MID.s) b = { x: MID.x, y: MID.y, w };
  placed.push(b); return b;
});

// ---------------------------------------------------------------- Übungen
const exIds = [...new Set(nodes.flatMap((n) => n.r.ex))], xIdx = new Map(exIds.map((x, i) => [x, i]));
const exs = exIds.map((id) => { const e = D.exercises[id]; return [id, DE.str[e.title] || e.title, e.title, e.n]; });

const f = (v) => Math.round(v * 10) / 10;
const data = {
  strands: STRANDS.map((s, i) => ({ de: s.de, fr: s.fr, x: sLab[i].x, y: sLab[i].y })),
  clusters: C.map((c) => ({ de: CLUSTERS[c.i].de, fr: CLUSTERS[c.i].fr, s: c.s, x: f(c.x), y: f(c.y), r: f(c.r) })),
  nodes: nodes.map((n) => [n.id, n.tde, n.tfr, n.c, f(n.x), f(n.y), n.xde, n.xfr, n.r.ex.map((x) => xIdx.get(x))]),
  edges, exs,
};
const html = fs.readFileSync(path.join(HERE, 'vorlage.html'), 'utf8').replace('/*DATEN*/null', () => JSON.stringify(data).replace(/</g, '\\u003c'));
fs.writeFileSync(path.join(APP, 'netz.html'), html);
const cross = edges.filter(([a, b]) => nodes[a].s !== nodes[b].s).length;
console.log(`app/netz.html: ${nodes.length} Regeln, ${edges.length} Fäden (${cross} zwischen Hauptsträngen), ${C.length} Cluster, ${nodes.filter((n) => !n.deg).length} ohne Verbindung, ${(html.length / 1e6).toFixed(2)} MB`);
