"""Korrekturen aus dem Lektorat (tools/lektorat.json).

uebungen : [Kennung, Lücke oder null, alt, neu]   Lücke null = Aufgabentext, Lücken darin als [[Lösung/Zweitlösung]]
fragen   : [Kennung, Frage, Antworttext, {"t": …, "ok": …, "fb": …}]  (Antworttext null: "q" der Frage)
regeln   : [Kennung, alt, neu, "alle"?]           französische Regeltexte, Tags zwischen den Zeichen sind erlaubt
titel    : [alt, neu]                              Titel und Anweisungen der Übungen (auch Schlüssel der deutschen Fassung)
Jeder Eintrag muss genau passen, sonst bricht der Bau ab.
"""
import difflib, json, os, re

L = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lektorat.json'), encoding='utf-8'))
TOKEN = re.compile(r'<[^>]+>|&[a-zA-Z#0-9]+;|.', re.S)
ENT = {'&amp;': '&', '&lt;': '<', '&gt;': '>', '&nbsp;': ' ', '&quot;': '"'}


def replace(html, alt, neu, alle=False):
    """Ersetzt alt durch neu im sichtbaren Text; Tags dazwischen bleiben stehen. Gibt (html, Anzahl) zurück."""
    n = html.count(alt)
    if n and ('<' in alt or '<' not in neu):
        return (html.replace(alt, neu), n) if alle or n == 1 else (html, n)
    # sichtbare Zeichen mit ihrer Stelle; Leerraum zu einem Zeichen zusammengefasst
    toks, text, pos = [m.group() for m in TOKEN.finditer(html)], [], []
    for i, t in enumerate(toks):
        if t.startswith('<') and len(t) > 1:
            continue
        c = ENT.get(t, t)
        if c.isspace():
            if text and text[-1] == ' ': continue
            c = ' '
        text.append(c); pos.append(i)
    s, a = ''.join(text), re.sub(r'\s+', ' ', alt)
    hits = [m.start() for m in re.finditer(re.escape(a), s)]
    if not hits or (len(hits) > 1 and not alle):
        return html, len(hits)
    for h in reversed(hits):
        for op, i1, i2, j1, j2 in reversed(difflib.SequenceMatcher(None, a, neu, autojunk=False).get_opcodes()):
            if op == 'equal': continue
            if i1 == i2:  # Einfügung hinter dem vorigen Zeichen
                k = pos[h + i1 - 1] if i1 else pos[h]
                toks[k] = toks[k] + neu[j1:j2] if i1 else neu[j1:j2] + toks[k]
            else:
                for q in range(i1, i2): toks[pos[h + q]] = ''
                toks[pos[h + i1]] = neu[j1:j2]
    return ''.join(toks), len(hits)


def ueberall(html):
    """œ statt oe (nur im sichtbaren Text) und Dateinamen als Linktext – für beide Sprachen gleich."""
    t = re.split(r'(<[^>]+>)', html)
    for i in range(0, len(t), 2):
        t[i] = re.sub(r'oe(?=u|il)', 'œ', t[i]); t[i] = re.sub(r'O[eE](?=u|il|U|IL)', 'Œ', t[i])
    return ''.join(t)


def titel(t):
    for a, b in L['titel']:
        if t and a in t: t = t.replace(a, b).strip()
    return t


def _cloze(e, items):
    old = [list(g['a']) for g in e['gaps']]
    txt = re.sub(r'<gap data-i="(\d+)"></gap>', lambda m: '[[' + '/'.join(old[int(m[1])]) + ']]', e['body'])
    order = [int(x) for x in re.findall(r'<gap data-i="(\d+)"></gap>', e['body'])]
    errs = []
    for _, st, alt, neu in items:
        if st is None:
            if alt in txt: txt, n = (txt.replace(alt, neu), 1) if txt.count(alt) == 1 else (txt, txt.count(alt))
            else: txt, n = replace(txt, alt, neu)
            if n != 1: errs.append((e['id'], alt, n))
    new = [x.split('/') for x in re.findall(r'\[\[(.*?)\]\]', txt)]
    gaps, k2 = [None] * len(new), {}
    if len(new) == len(order):
        for k, o in enumerate(order): gaps[k] = dict(e['gaps'][o]); k2[o] = k
    else:
        sm = difflib.SequenceMatcher(None, ['/'.join(old[o]) for o in order], ['/'.join(x) for x in new], autojunk=False)
        for a, b, n in sm.get_matching_blocks():
            for d in range(n): gaps[b + d] = dict(e['gaps'][order[a + d]]); k2[order[a + d]] = b + d
    for k, x in enumerate(new):
        gaps[k] = gaps[k] or {}
        gaps[k]['a'] = x
    for _, st, alt, neu in items:
        if st is not None:
            g = gaps[k2[st]]
            if '/'.join(g['a']) != alt: errs.append((e['id'], st, alt, g['a'])); continue
            g['a'] = neu.split('/')
    # Auswahllisten: die Lösung muss wählbar sein, eine nirgends mehr gebrauchte falsche Form fällt weg
    used = {a for g in gaps for a in g['a']}
    for o, k in k2.items():
        g = gaps[k]
        if g.get('opts') and g['a'][0] not in g['opts']:
            if g['a'][0].lower() in [x.lower() for x in g['opts']]: continue
            for g2 in gaps:
                if g2.get('opts') and g2['opts'] == e['gaps'][o]['opts']:
                    g2['opts'] = [g['a'][0] if x == old[o][0] and x not in used else x for x in g2['opts']]
                    if g['a'][0] not in g2['opts']: g2['opts'] = g2['opts'] + [g['a'][0]]
    it = iter(range(len(new)))
    e['body'] = re.sub(r'\[\[.*?\]\]', lambda m: f'<gap data-i="{next(it)}"></gap>', txt)
    e['gaps'] = gaps
    return errs


def anwenden(rules, exercises):
    errs, by = [], {}
    for it in L['uebungen']: by.setdefault(it[0], []).append(it)
    for k, items in by.items(): errs += _cloze(exercises[k], items)
    for k, qi, alt, neu in L['fragen']:
        q = exercises[k]['questions'][qi]
        if alt is None: q['q'], n = replace(q['q'], neu['alt'], neu['neu'])
        else:
            hit = [a for a in q['answers'] if a['t'] == alt]; n = len(hit)
            for a in hit: a.update(neu)
            n = min(n, 1)
        if n != 1: errs.append((k, qi, alt, n))
    for k, alt, neu, *alle in L['regeln']:
        rules[k]['html'], n = replace(rules[k]['html'], alt, neu, bool(alle))
        if not n or (n > 1 and not alle): errs.append((k, alt, n))
    for r in rules.values():  # « la forme » ist feminin
        r['html'] = re.sub(r'1<sup>er ?</sup> ?forme', '1<sup>re</sup> forme', r['html']).replace('1er forme', '1re forme')
        r['html'] = re.sub(r'>[Ll]ocutions(\d)\.htm<', r'>Vers l’exercice : locutions \1<', ueberall(r['html'])).replace('>Grammaire II-33-aide.htm<', '>Suite : exercice 33<')
    for e in exercises.values():
        for f in ('body', 'reading', 'subtitle', 'instructions'):
            if e.get(f): e[f] = ueberall(e[f])
        for g in e.get('gaps', []):
            for f in ('a', 'opts'):
                if g.get(f): g[f] = [ueberall(x) for x in g[f]]
        for f in ('title', 'subtitle', 'instructions'):
            if e.get(f): e[f] = titel(e[f])
    return errs
