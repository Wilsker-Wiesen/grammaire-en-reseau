"""Übungen: fremde Texte entfernen, Doppelungen zusammenlegen, unvollständige ergänzen, eigene hinzufügen.

anwenden(exercises, nav) läuft nach dem Lektorat und vor dem Aufbau der Sammlungen.
Rückgabe: Umleitungen {alt: [neu, gleiche_Lücken]} für alte Adressen und gespeicherte Lernstände.
"""
import eigene_texte
import re

# Geschützte Texte (Liedtexte, Presseartikel, längere Literaturauszüge), für die eine Quellenangabe nicht genügt
ENTFERNT = {
    'conjugaison-futur-2': 'Liedtext (Barbara)', 'subjonctif-indicatif-2': 'Liedtext (Barbara)',
    'grammaire-ii-35': 'Liedtext (Barbara)', 'grammaire-ii-35-aide': 'Liedtext (Barbara)',
    'conjugaison-present-indicatif-mix-1': 'Liedtext (Lynda Lemay)', 'subjonctif-8': 'Liedtext (Lynda Lemay)',
    'c-test-athenes': 'Presseartikel', 'texte-a-trous-athenes': 'Presseartikel', 'texte-a-trous-athenes-aide': 'Presseartikel',
    'texte-a-trous-athenes-voc': 'Presseartikel', 'texte-a-trous-athenes2': 'Presseartikel',
    'texte-a-trous-athenes2-aide': 'Presseartikel', 'texte-a-trous-athenes2-voc': 'Presseartikel',
    'texte-a-trous-coup-de-mer': 'Presseartikel', 'texte-a-trous-coup-de-mer-aide': 'Presseartikel',
    'texte-a-trous-lacunes-scolaires': 'Presseartikel', 'texte-a-trous-lacunes-scolaires-aide': 'Presseartikel',
    'texte-a-trous-lacunes-scolaires-voc': 'Presseartikel',
    'prepositions-1': 'Presseartikel (Le Nouvel Observateur)', 'prepositions-2': 'Presseartikel (Le Nouvel Observateur)',
    'prepositions-3': 'Presseartikel (Le Nouvel Observateur)', 'i-1': 'vermutlich Presseartikel',
    'genre-10': 'Romanauszug (Olivier Desvignes)', 'articles-1': 'Auszug (Marcel Pagnol)',
    'articles-3': 'Auszug (Simone de Beauvoir)', 'adjectifs-possessifs-3': 'Auszug (Simone de Beauvoir)',
    'articles-6': 'Auszug (Jacques de Lacretelle)', 'grammaire-ii-9': 'Romanauszug (Jean Giono)',
    'grammaire-ii-9-aide': 'Romanauszug (Jean Giono)',
}
BILDER_ENTFERNT = ['athenes.jpeg', 'coup-de-mer.jpg', 'barbara-revienne.jpg']

# behaltene Übung : gleiche Übungen, die in ihr aufgehen (Auswahlmenüs werden zur zuschaltbaren Hilfe)
ZUSAMMEN = {
    'pp-1': ['accordez-le-participe-passe-1', 'exopp1'], 'pp-2': ['accordez-le-participe-passe-2'],
    'adverbes-3': ['adverbes-3-2'], 'completez-le-texte-ects': ['completez-le-texte-ects-menu'],
    'completez-le-texte-erasmus': ['completez-le-texte-erasmus-menu'], 'concordance-1': ['concordance-1-menu'],
    'concordance-4': ['concordance-5'], 'conjugaison-imparfait-3': ['imparfait-conjugaison-4'],
    'conjugaison-futur-anterieur-1': ['futur-simple-futur-anterieur-1'],
    'passe-simple-4': ['grammaire-ii-1', 'grammaire-ii-1-aide'], 'passe-simple-5': ['grammaire-ii-2', 'grammaire-ii-2-aide'],
    'passe-simple-6': ['grammaire-ii-3', 'grammaire-ii-3-aide'], 'passe-simple-7': ['grammaire-ii-4', 'grammaire-ii-4-aide'],
    'passe-simple-3': ['grammaire-ii-5', 'grammaire-ii-5-aide'], 'passe-simple-8': ['grammaire-ii-8', 'grammaire-ii-8-aide'],
    'pronoms-demonstratifs-3': ['grammaire-ii-16'], 'pronoms-demonstratifs-1': ['grammaire-ii-17'],
    'pronoms-categories-1': ['grammaire-ii-18'], 'pronoms-10': ['grammaire-ii-19'],
    'pronoms-indefinis-1': ['grammaire-ii-20', 'pronoms-indefinis-1-aide'], 'pronoms-indefinis-2': ['pronoms-indefinis-2-aide'],
    'pronoms-indefinis-3': ['pronoms-indefinis-3-aide'],
    'pronoms-indefinis-4': ['grammaire-ii-25', 'grammaire-ii-25-aide', 'pronoms-indefinis-4-aide'],
    'pronoms-indefinis-5': ['grammaire-ii-21', 'pronoms-indefinis-5-aide'], 'pronoms-possessifs-1': ['pronoms-possessifs-1-aide'],
    'pronoms-11': ['grammaire-ii-22'], 'pronoms-7': ['grammaire-ii-23'],
    'grammaire-ii-28a': ['grammaire-ii-28a-aide'], 'grammaire-ii-28b': ['grammaire-ii-28', 'grammaire-ii-28b-aide'],
    'subjonctif-1': ['grammaire-ii-30', 'grammaire-ii-30-aide'], 'subjonctif-2': ['grammaire-ii-31', 'grammaire-ii-31-aide'],
    'subjonctif-3': ['grammaire-ii-32', 'grammaire-ii-32-aide'], 'subjonctif-4': ['subjonctif-5'],
    'subjonctif-indicatif-1': ['grammaire-ii-34', 'grammaire-ii-34-aide'],
    'subjonctif-indicatif-3': ['grammaire-ii-36', 'grammaire-ii-36-aide'],
    'subjonctif-indicatif-4': ['grammaire-ii-37', 'grammaire-ii-37-aide'],
    'subjonctif-indicatif-5': ['grammaire-ii-38', 'grammaire-ii-38-aide'],
    'subjonctif-indicatif-10': ['subjonctif-indicatif-11'], 'subjonctif-indicatif-14': ['subjonctif-23'],
    'i-9-adjectif-possessif': ['i-9', 'i-9-adjectif-possessif-2'],
    'i-13-mettez-a-la-forme-negative': ['i-13-mettez-a-la-forme-negative-corr'],
    'pluriel-10': ['pluriel-15'], 'tout-1': ['tout-8'], 'vocabulaire-1': ['vocabulaire-2'], 'grammaire-ii-13': ['grammaire-ii-13-aide'],
    'transformez-subjonctif-infinitif-deux-constructions-1': ['transformez-subjonctif-infinitif-deux-constructions-1-2'],
    **{f'grammaire-ii-{n}': [f'grammaire-ii-{n}-aide'] for n in (6, 7, 10, 11, 12, 14, 15, 24, 26, 27, 29, 33)},
}
# hier haben alt und neu verschiedene Lücken: „À revoir“-Einträge nicht übernehmen
ANDERE_LUECKEN = {'i-9', 'tout-8', 'vocabulaire-1', 'vocabulaire-2', 'grammaire-ii-13', 'grammaire-ii-13-aide'}

PB = '<span class="pb"></span>'


def luecken(text, menues=None, hilfe=None):
    """[[a/b]] → Lücke; [[=a]] → Lücke mit Auswahlmenü aus menues; hilfe = zuschaltbare Menüs."""
    gaps = []
    def f(m):
        t = m.group(1)
        g = {'a': t.lstrip('=').split('/')}
        if t.startswith('='): g['opts'] = menues
        elif hilfe: g['h'] = hilfe
        gaps.append(g)
        return f'<gap data-i="{len(gaps) - 1}"></gap>'
    return re.sub(r'\[\[(.*?)\]\]', f, text), gaps


def _num(sätze):
    return PB.join(f'{i}) {s}' for i, s in enumerate(sätze, 1))


COURIR_RIRE = _num([
    'Rien ne sert de [[courir]] ; il faut partir à point. (La Fontaine)', 'Plus on est de fous, plus on [[rit]].',
    'Il ne faut pas [[courir]] deux lièvres à la fois.', 'Tel qui [[rit]] vendredi, dimanche pleurera.',
    'Elle a toujours le mot pour [[rire]].', 'C’est un risque à [[courir]].', '[[Rira]] bien qui [[rira]] le dernier.',
    'Quand il a vu le chien, il s’est mis à [[courir]] ventre à terre.',
    'Cette histoire était si drôle que nous avons [[ri]] aux larmes.', 'Tu peux toujours [[courir]] : je ne te prêterai pas ma moto !',
    'Il n’y a pas de quoi [[rire]].', 'Avec les dettes qu’elle a aujourd’hui, l’entreprise [[court]] à la faillite.', 'Vexé, il a [[ri]] jaune.',
    'Il commence à me [[courir]] sur le haricot ! (fam.)', 'Pendant que le professeur parlait, les élèves [[riaient]] sous cape.',
    'Elle a [[couru]] à perdre haleine pour attraper le train.', 'Ne t’en fais pas, laisse [[courir]] !',
    'Vous voulez [[rire]] ? Je n’ai jamais dit cela !', 'Ce film est à mourir de [[rire]].', 'Jean qui pleure et Jean qui [[rit]].'])

VERBES_PS = [('partageâtes', 'partager', 1), ('périrent', 'périr', 2), ('naquit', 'naître', 3), ('remplîmes', 'remplir', 2),
             ('haïrent', 'haïr', 2), ('brossèrent', 'brosser', 1), ('furent', 'être', 0), ('vernit', 'vernir', 2), ('bûtes', 'boire', 3),
             ('eurent', 'avoir', 0), ('vinrent', 'venir', 3), ('agîtes', 'agir', 2), ('plut', 'pleuvoir/plaire', 3), ('tinrent', 'tenir', 3),
             ('suggérâtes', 'suggérer', 1), ('moulus', 'moudre', 3), ('joignit', 'joindre', 3), ('fis', 'faire', 3),
             ('crurent', 'croire', 3), ('mîmes', 'mettre', 3), ('vainquirent', 'vaincre', 3), ('obéirent', 'obéir', 2)]
GROUPES = ['1er groupe', '2e groupe', '3e groupe', 'auxiliaire']
TABLE_PS = ('<table class="tbl"><tr><th>Passé simple</th><th>Infinitif</th><th>Groupe</th></tr>' + ''.join(
    f'<tr><td>{v}</td><td>[[{i}]]</td><td>[[={GROUPES[(g or 4) - 1]}]]</td></tr>' for v, i, g in VERBES_PS) + '</table>')

PREP_VERBES = _num([
    'Nous avons commencé [[à/de]] apprendre le français en sixième.', 'Elle refuse [[de]] répondre à cette question.',
    'Je compte [[sur]] toi pour demain.', 'N’oublie pas [[de]] fermer la porte à clé.', 'Mon frère s’intéresse [[à]] la musique classique.',
    'Cet exercice est facile [[à]] comprendre.', 'Il est difficile [[de]] comprendre cet accent.', 'Tout à coup, le bébé s’est mis [[à]] pleurer.',
    'Je me souviens très bien [[de]] cette soirée.', 'Elle a remercié ses amis [[de/pour]] leur aide.', 'Nous avons réussi [[à]] trouver un hôtel.',
    'Après de longues discussions, il a fini [[par]] accepter notre proposition.', 'Est-ce que tu viendras ? – Cela dépend [[de]] mes parents.',
    'Elle ressemble beaucoup [[à]] sa grand-mère.', 'Marie s’est mariée [[avec/à]] un Québécois.', 'Attention, ce verre est plein [[de]] limonade !',
    'Je tiens [[à]] vous remercier personnellement.', 'Trop tard, le bus vient [[de]] partir.', 'Cette table est [[en/de]] bois massif.',
    'Les enfants se sont moqués [[de]] lui.'])
PREP_LIEU = _num([
    'Ma sœur habite [[à]] Lyon.', 'L’été prochain, nous irons [[en]] Italie.', 'Ils ont vécu deux ans [[au]] Portugal.',
    'Elle travaille [[aux]] États-Unis.', 'Ce soir, mes grands-parents nous invitent à dîner [[chez]] eux.', 'J’apprends le français [[depuis]] trois ans et je continue.',
    'Il a lu ce roman [[en]] deux jours : un record !', 'Dépêche-toi, le train part [[dans]] dix minutes !', 'Hier, il a plu [[pendant/durant]] trois heures.',
    'La Révolution française a éclaté [[en]] 1789.', '[[Au]] printemps, les arbres fleurissent.', '[[En]] hiver, il fait nuit très tôt.',
    'Elle va au lycée [[à]] pied.', 'Le musée est ouvert [[de]] neuf heures [[à/jusqu’à]] midi.', 'La boulangerie se trouve [[entre]] la poste et la banque.',
    'Ils se sont rencontrés [[il y a/voilà]] dix ans, dans un café.', 'Tu dois rendre ce devoir [[avant]] vendredi, donc jeudi au plus tard.',
    'Il y a trop de livres [[dans]] mon sac.'])

ERGAENZT = {
    'grammaire-ii-13': dict(zip(('body', 'gaps'), luecken(TABLE_PS, GROUPES))),
    'vocabulaire-1': dict(zip(('body', 'gaps'), luecken(COURIR_RIRE)), title='Courir ou rire ?',
                          subtitle='Complétez les expressions et les proverbes avec le verbe courir ou le verbe rire, à la forme qui convient.'),
}
DET2 = [
    ('(sa, ses) … le rend(ent) sympathique', '(sa, ses) [[sa gaieté]] le rend sympathique'), ('prendre part (à la, aux) … du régiment', 'prendre part (à la, aux) [[aux gaietés]] du régiment'),
    ('a fait preuve de … J’aime faire … et voir', 'a fait preuve de [[générosité]]. J’aime faire [[des générosités]] et voir'),
    ('se font … La fille d’Evelyne a beaucoup de …, pour', 'se font [[des grâces]]. La fille d’Evelyne a beaucoup de [[grâce]], pour'), ('De …, cessez de crier', 'De [[grâce]], cessez de crier'),
    ('intelligences) … de cet élève', 'intelligences) [[L’intelligence]] de cet élève'),
    ('L’agent nous … dans cette ville.', 'L’espion avait (une, des) [[des intelligences]] dans la ville ennemie.'),
    ('a (une, des) grande(s) … de la scène', 'a (une, des) [[une grande intelligence]] de la scène'),
]
H_PREP = [{'label': 'Prépositions', 'href': '#/regle/preposition-tableau'}]
NEU = {
    'prepositions-4': dict(zip(('body', 'gaps'), luecken(PREP_VERBES, None, ['à', 'avec', 'de', 'en', 'par', 'pour', 'sur'])),
                           title='Les prépositions après un verbe ou un adjectif', subtitle='Ajoutez la préposition qui convient.'),
    'prepositions-5': dict(zip(('body', 'gaps'), luecken(PREP_LIEU, None, ['à', 'au', 'aux', 'avant', 'chez', 'dans', 'de', 'depuis', 'en', 'entre', 'il y a', 'pendant'])),
                           title='Les prépositions de lieu et de temps', subtitle='Ajoutez la préposition qui convient.'),
}
CD = re.compile(r'(?:<div class="box[^"]*">\s*)?<p[^>]*>(?:\s*<(?:strong|b|span)[^>]*>)*\s*Pour la conjugaison des verbes, veuillez consulter le logiciel.*?</p>(?:\s*</div>)?', re.S)
AIDE = re.compile(r'\s*(?:-\s*)?(?:<a [^>]*>)?\s*Le même exercice (?:avec|sans)(?: une)? aide\s*(?:</a>)?\s*(?::\s*un menu déroulant avec les solutions\.)?', re.S)


def anwenden(exercises, nav):
    alias = {}
    for k in ENTFERNT:
        if k not in exercises: raise SystemExit(f'uebungen.py: {k} fehlt')
        del exercises[k]
    for k, v in ERGAENZT.items(): exercises[k].update(v)
    e = exercises['determinants-2']
    neu, n0 = e['body'], len(e['gaps'])
    for a, b in DET2:
        if neu.count(a) != 1: raise SystemExit(f'uebungen.py: determinants-2: {a}')
        neu = neu.replace(a, b)
    def f(m):
        e['gaps'].append({'a': [m.group(1)]})
        return f'<gap data-i="{len(e["gaps"]) - 1}"></gap>'
    e['body'] = re.sub(r'\[\[(.*?)\]\]', f, neu)
    assert len(e['gaps']) == n0 + 10
    vorlage = exercises['pluriel-1']
    for k, v in NEU.items():
        exercises[k] = {'id': k, 'type': 'cloze', 'file': vorlage['file'] and '', 'caseSensitive': False, 'help': H_PREP, **v}

    for ziel, alte in ZUSAMMEN.items():
        z = exercises[ziel]
        for a in alte:
            x = exercises.pop(a)
            alias[a] = [ziel, 0 if a in ANDERE_LUECKEN else 1]
            for h in x.get('help', []):
                if h['href'] not in [y['href'] for y in z.get('help', [])]: z.setdefault('help', []).append(h)
            if z['type'] != 'cloze' or a in ('grammaire-ii-13-aide', 'vocabulaire-2'): continue
            if len(x['gaps']) == len(z['gaps']):
                for g, y in zip(z['gaps'], x['gaps']):
                    for s in y['a']:
                        if s.lower() not in [t.lower() for t in g['a']]: g['a'].append(s)
                    if y.get('opts') and not g.get('opts') and not g.get('h'): g['h'] = y['opts']
            elif a == 'tout-8':
                for g in z['gaps']: g['h'] = x['gaps'][0]['opts']
            elif a != 'i-9': raise SystemExit(f'uebungen.py: {a} passt nicht zu {ziel}')
    eigene_texte.anwenden(exercises, alias, luecken)
    for e in exercises.values():
        for f in ('body', 'subtitle', 'instructions'):
            if e.get(f): e[f] = AIDE.sub('', CD.sub('', e[f]))
        if 'dicoverb' in str(e): raise SystemExit(f'uebungen.py: CD-Hinweis übrig in {e["id"]}')

    # Verzeichnisse: alte Kennungen umleiten, jede Übung nur einmal je Gruppe
    def id_(h):
        m = re.match(r'#/exercice/([^/]+)', h or ''); return m and m.group(1)
    def liste(items):
        gesehen, out = set(), []
        for it in items:
            i = id_(it.get('href'))
            if i:
                i = alias[i][0] if i in alias else i
                if i not in exercises or i in gesehen: continue
                gesehen.add(i); it = dict(it, href='#/exercice/' + i)
            out.append(it)
        return out
    for c in nav['catalogue']:
        c['items'] = liste(c['items'])
        if c['title'] == 'Les prépositions': c['items'] += [{'href': '#/exercice/' + k, 'desc': NEU[k]['title']} for k in NEU]
        if c['title'] == 'Vocabulaire': c['items'].append({'href': '#/exercice/vocabulaire-1', 'desc': 'Courir ou rire ?'})
    nav['catalogue'] = [c for c in nav['catalogue'] if c['items']]
    # Cours II vollständig: auch die Nummern 13 und 31 bis 38, die bisher unter „Autres“ standen
    da = {id_(i['href']) for i in nav['coursII']}
    for n in (13, *range(31, 39)):
        k = f'grammaire-ii-{n}'
        if k not in da and (k in exercises or k in alias):
            nav['coursII'].append({'href': '#/exercice/' + k, 'desc': re.sub(r'^[\d\s.\-)]+', '', exercises[alias[k][0] if k in alias else k]['title'])})
    nr = lambda i: [int(x) for x in re.findall(r'grammaire-ii-(\d+)', i['href'])] or [99]
    nav['coursII'].sort(key=nr)
    for key in ('coursI', 'coursII', 'textes', 'locutions'): nav[key] = liste(nav[key])
    return alias


def links(html, alias):
    return re.sub(r'(#/exercice/)([^"/?]+)', lambda m: m[1] + (alias[m[2]][0] if m[2] in alias else m[2]), html)
