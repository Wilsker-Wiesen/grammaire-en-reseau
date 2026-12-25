// Prüft die fertigen Daten vor jeder Veröffentlichung. Aufruf: node tools/pruefen.mjs
// Bricht mit Fehler ab, wenn Verweise ins Leere gehen, Lücken nicht passen, Lösungen nicht gelten oder die Rechtschreibregeln (1990) falsch arbeiten.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const APP = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'app'), lies = (f) => fs.readFileSync(path.join(APP, f), 'utf8');
const fehler = [], F = (...a) => fehler.push(a.join(' '));
const w = {}; for (const f of ['data.js', 'data_de.js']) new Function('window', lies(f))(w);
const D = w.GRAMMAIRE, DE = w.GRAMMAIRE_DE, R = Object.values(D.rules).filter((r) => !r.stub), E = D.exercises, xa = D.exAlias || {};
for (const f of fs.readdirSync(path.join(APP, 'js'))) { try { new Function(lies('js/' + f)); } catch (e) { F('Skriptfehler', f, e.message); } }

// Verweise
const regel = (k) => D.rules[D.alias[k] || k], ueb = (k) => E[k] || E[(xa[k] || [])[0]];
const links = (h, wo) => { for (const m of String(h || '').matchAll(/#\/(regle|exercice)\/([^"\/\\]+)/g)) if (!(m[1] === 'regle' ? regel : ueb)(decodeURIComponent(m[2]))) F('toter Verweis', wo, '→', m[2]); };
for (const r of R) { links(r.html, r.id); links(DE.rules[r.id] && DE.rules[r.id].html, 'DE ' + r.id); for (const o of r.out) if (!regel(o)) F('Verweis', r.id, o); for (const x of r.ex) if (!E[x]) F('Übung fehlt', r.id, x); if (!DE.rules[r.id]) F('ohne deutsche Fassung', r.id); }
links(JSON.stringify([E, D.themes, D.sommaire, D.collections]), 'Übungen/Verzeichnisse');
for (const [a, b] of Object.entries(D.alias)) if (!D.rules[b]) F('Umleitung', a, b);
for (const [a, b] of Object.entries(xa)) if (!E[b[0]] || E[a]) F('Übungs-Umleitung', a, b[0]);
for (const [n, f] of [['DE', (r) => (DE.rules[r.id] || r).title], ['FR', (r) => r.title]]) { const g = {}; for (const r of R) (g[f(r)] = g[f(r)] || []).push(r.id); for (const [t, k] of Object.entries(g)) if (k.length > 1) F('Titel doppelt', n, t, k); }
for (const m of JSON.stringify([D, DE]).matchAll(/assets\/([\w.-]+)/g)) if (!fs.existsSync(path.join(APP, 'assets', m[1]))) F('Bild fehlt', m[1]);
if (!lies('netz.html').includes(`"${R[R.length - 1].id}"`) || R.some((r) => !lies.netz && !(lies.netz = lies('netz.html')) || !lies.netz.includes(`"${r.id}"`))) F('netz.html ist nicht auf dem Stand der Daten: node tools/netz/build.mjs');

// Übungen
const src = lies('js/core.js'), G = {}; new Function('G', src.slice(src.indexOf('  G.normAnswer = function'), src.lastIndexOf('})();')))(G);
let n = 0;
for (const e of Object.values(E)) {
  if (e.gaps) { const i = [...e.body.matchAll(/data-i="(\d+)"/g)].map((m) => +m[1]); if (new Set(i).size !== e.gaps.length || i.some((x) => x >= e.gaps.length)) F('Lücken passen nicht', e.id); }
  for (const g of e.gaps || []) { n++; const o = g.opts || g.h;
    for (const a of g.a) if (!G.isCorrect(a, g.a, e.caseSensitive)) F('Lösung wird abgelehnt', e.id, a);
    if (o && !o.some((x) => G.isCorrect(x, g.a, e.caseSensitive))) F('Lösung fehlt im Menü', e.id, g.a[0]);
    for (const x of o || []) if (G.isCorrect(x, g.a, e.caseSensitive) && !g.a.some((a) => G.normAnswer(a, e.caseSensitive) === G.normAnswer(x, e.caseSensitive))) F('falscher Menüwert gilt', e.id, x); }
}
// Rechtschreibung 1990: gilt / gilt nicht
const paar = (t) => t.split(', ').map((x) => x.split('/'));
for (const [a, b] of paar("connaître/connaitre, connaît/connait, goûter/gouter, crûment/crument, sûrement/surement, naîtras/naitras, posséderai/possèderai, compléterons/complèterons, vingt et un/vingt-et-un, cent vingt/cent-vingt, événement/évènement, oignons/ognons, aiguë/aigüe, renouvellerai/renouvèlerai, relais/relai, week-end/weekend")) if (!G.isCorrect(b, [a]) || !G.isCorrect(a, [b])) F('sollte gelten:', a, b);
for (const [a, b] of paar("dû/du, sûr/sur, mûr/mur, fût/fut, vînt/vint, eût/eut, prîmes/primes, fûmes/fumes, croît/croit, jeûne/jeune, appelle/appèle, jette/jète, côte/cote, céder/cèder, à/a")) if (G.isCorrect(b, [a])) F('sollte falsch sein:', a, b);

console.log(`${R.length} Regeln, ${Object.keys(E).length} Übungen, ${n} Lücken geprüft: ${fehler.length ? fehler.length + ' Fehler' : 'alles in Ordnung'}`);
fehler.slice(0, 60).forEach((x) => console.log(' -', x)); process.exit(fehler.length ? 1 : 0);
