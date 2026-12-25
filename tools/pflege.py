"""Redaktionelle Eingriffe ins Quellmaterial: Zusammenführungen, Querverweise, Titel, ersetzte Texte.

Wird von build.py (französisch) und build_de.py (deutsch) angewandt; danach node tools/netz/build.mjs.
"""

_PENSEE = 'apres-les-verbes-de-pensee-et-de-declaration-a-la-forme-negative-ou-interrogative'

# Doppelseite -> bleibende Seite. Alte Adressen, Übungen, Verweise und gespeicherter Fortschritt ziehen um.
MERGE = {
    'vocabulaire-rire': 'vocabulaire-rire-explication', 'vocabulaire-courir': 'vocabulaire-courir-aide',
    'tableau-conjugaison-de-chantal-modele': 'tableau-conjugaison-de-chantal-2',
    'temps-de-l-indicatif-notions-de-base-2': 'temps-de-l-indicatif-notions-de-base',
    'temps-de-l-indicatif-notions-de-base-3': 'temps-de-l-indicatif-notions-de-base',
    'tps-indicatif-notions': 'temps-de-l-indicatif-notions-de-base',
    f'subjonctif-{_PENSEE}-2': f'subjonctif-{_PENSEE}',
    _PENSEE: f'subjonctif-{_PENSEE}',
    'formation-de-l-adverbe-qui-se-termine-par-ment-2': 'formation-de-l-adverbe-qui-se-termine-par-ment',
    'valeurs-de-l-imparfait-2': 'principales-valeurs-de-l-imparfait',
    'valeurs-du-futur-simple': 'principales-valeurs-du-futur-simple',
    'ni-ni': '3-1-42-ni',
    'quiu': 'qui',
    'la-completive-par-que': 'la-proposition-completive-par-que',
    'quel': '4-2-29-quel',
    'tout-accord': '4-2-38-tout',
    'groupe-nominal-fonctions-du-nom': 'groupe-nominal',
    # leere Seiten: Adresse führt zur Seite mit dem Inhalt
    'regles-generales-de-l-accord-de-l-adjectif': 'accord-de-l-adjectif-regles-generales',
    'pour-la-conjurgaison': 'conjugaison',
}

# keine Regel (Übungstext mit abgeschnittenen Wörtern)
REMOVE = ['trois-personnes-sont-mortes-mercredi-a-athenes']

# „Siehe auch“ in beide Richtungen
PAIRS = [
    ('4-2-38-tout', 'tout'), ('4-2-36-tel', 'tel'), ('4-2-31-quelque', 'quelque'), ('4-2-03-avoir-lair', 'avoir-l-air'),
    ('3-1-13-chacun-chaque', '4-2-06-chacun-chaque'),
    ('3-1-52-superlatif', 'superlatif'), ('3-1-48-place-du-suject', 'place-du-sujet'), ('1-3-04-lattribut', 'attribut'),
    ('1-3-07-lepithete', 'epithete'), ('1-3-05-le-complement-circonstanciel', 'complement-circonstanciel'),
    ('1-3-06-le-complement-dagent', 'complement-d-agent'),
    ('1-1-13-le-verbe', 'verbe-description'), ('1-1-14-la-conjugaison', 'conjugaison'),
    ('1-1-18-la-concordance-des-temps', 'concordance-des-temps'), ('1-1-19-le-conditionnel', 'conditionnel'),
    ('1-1-20-le-subjonctif', 'subjonctif'), ('1-1-21-limperatif', 'imperatif'), ('1-1-22-linfinitif', 'infinitif'),
    ('1-1-23-le-gerondif', 'gerondif'), ('1-1-27-les-verbes-pronominaux', 'verbes-pronominaux'),
    ('4-1-03-accord-de-ladjectif-de-couleur', 'accord-de-l-adjectif-de-couleur'),
    ('4-1-07-accord-du-participe-passe-des-verbes-pronominaux', 'accord-du-participe-passe-des-verbes-pronominaux'),
    ('5-5-04-pluriel-des-mots-composes', 'pluriel-des-noms-composes'),
    ('1-1-29-la-preposition', 'preposition'), ('1-1-32-linterjection', 'interjection'),
    # Inseln
    ('nouvelle-orthographe', '5-3-01-trait-dunion'), ('nouvelle-orthographe', '5-4-01-les-accents'),
    ('nouvelle-orthographe', '5-5-04-pluriel-des-mots-composes'),
    ('5-4-accents-et-cedille', '5-orthographe-et-typographie'),
    ('temps-de-l-indicatif-notions-de-base', 'indicatif'), ('temps-de-l-indicatif-notions-de-base', 'concordance-des-temps'),
    ('principales-valeurs-de-l-imparfait', 'imparfait'), ('principales-valeurs-du-present-de-l-indicatif', 'present'),
    ('principales-valeurs-du-futur-simple', 'futur'), ('principales-valeurs-du-futur-anterieur', 'futur'),
    ('principales-valeurs-du-passe-compose', 'passe'), ('principales-valeurs-du-plus-que-parfait', 'plus-que-parfait'),
    ('principales-valeurs-du-conditionnel-present', 'conditionnel'), ('principales-valeurs-du-conditionnel-passe', 'conditionnel'),
    ('grammaire-ii-32-aide-explications-1', 'que-indicatif-ou-subjonctif'),
    ('liste-des-verbes-du-2-groupe', 'verbes-les-3-groupes'), ('liste-des-verbes-du-2-groupe', 'conjugaison'),
    ('futur-proche', 'futur'), ('passe-proche', 'passe'),
    ('chaque-meme', '4-2-06-chacun-chaque'), ('meme-adjectif-pronom-adverbe-2', '4-2-19-meme'),
    ('pluriel-des-noms-composes', 'noms-composes'),
    # lose Regeln
    ('conjugaison-present-indicatif', 'present'), ('conjugaison-present-indicatif', 'indicatif'),
    ('conjugaison-futur-simple-et-conditionnel-present', 'futur'), ('conjugaison-futur-simple-et-conditionnel-present', 'conditionnel'),
    ('conjugaison-verbes-en-er', 'conjugaison'), ('conjugaison-verbes-en-er', 'verbes-les-3-groupes'),
    ('concordance-des-temps-notions', 'concordance-des-temps'),
    ('imparfait-et-passe-simple', 'imparfait'), ('imparfait-et-passe-simple', 'valeurs-du-passe-simple'),
    ('valeurs-du-passe-simple', 'passe-simple-verbes-reguliers-du-1er-groupe'), ('valeurs-du-passe-simple', 'passe'),
    ('conjugaison-du-plus-que-parfait-du-subjonctif', 'subjonctif-tableau'),
    ('conjugaison-du-plus-que-parfait-du-subjonctif', 'emploi-du-plus-que-parfait-du-subjonctif'),
    ('emploi-du-plus-que-parfait-du-subjonctif', 'subjonctif'), ('emploi-du-plus-que-parfait-du-subjonctif', 'emploi-de-l-imparfait-du-subjonctif'),
    ('le-pluriel-des-noms-simples', 'pluriel-des-noms'), ('pluriel-des-noms-cas-particuliers', 'pluriel-des-noms'),
    ('pluriel-des-noms-cas-particuliers', 'le-pluriel-des-noms-simples'),
    ('pronoms-caracteristiques', 'pronoms-definition'), ('quelque', 'adjectifs-indefinis'), ('dictionnaire-genre-3', 'genre'),
    ('tableau-conjugaison-de-chantal', 'verbe-aller'), ('tableau-conjugaison-de-chantal-2', 'conjugaison-verbes-en-er'),
    ('vocabulaire-courir-aide', 'verbe-courir'),
    ('vocabulaire-rire-explication', 'verbe-rire'),
    ('locutions1-explications', '1-1-33-la-locution'), ('locutions2-explications', '1-1-33-la-locution'), ('locutions3-explications', '1-1-33-la-locution'),
    # aus der zusammengeführten Doppelseite übernommen
    ('groupe-nominal', 'epithete'),
]

# Titelzusätze für gleichnamige Regeln: Kennung -> (deutsch, französisch)
SUFFIX = {
    '1-1-20-le-subjonctif': ('Grundlagen', 'notions de base'),
    'conjugaison-a-l-imparfait-du-subjonctif': ('imparfait, Bildung', 'imparfait, formation'),
    'conjugaison-des-verbes-reguliers-au-subjonctif-present': ('présent, regelmäßig', 'présent, réguliers'),
    'emploi-de-l-imparfait-du-subjonctif': ('imparfait, Gebrauch', 'imparfait, emploi'),
    'emploi-du-plus-que-parfait-du-subjonctif': ('plus-que-parfait, Gebrauch', 'plus-que-parfait, emploi'),
    'subjonctif-apres-certains-verbes': ('nach bestimmten Verben', 'après certains verbes'),
    'subjonctif-tableau': ('Tabelle', 'tableau'),
    'subjonctif-emploi-du-subjonctif-dans-les-propositions-subordonnees-completives': ('in Ergänzungssätzen', 'dans les complétives'),
    'subjonctif-verbes-marquant-la-volonte-le-doute-le-sentiment-l-ordre-le-desir': ('Wille, Zweifel, Gefühl', 'volonté, doute, sentiment'),
    'subjonctif-apres-certaines-expressions-impersonnelles': ('unpersönliche Ausdrücke', 'expressions impersonnelles'),
    'passe-simple-conjugaisons-irregulieres': ('unregelmäßig', 'irréguliers'),
    'passe-simple-verbes-reguliers-du-1er-groupe': ('1. Gruppe', '1er groupe'),
    'passe-simple-verbes-reguliers-du-2e-groupe-et-du-3e-groupe-en-re': ('2. und 3. Gruppe', '2e et 3e groupes'),
    '1-1-21-limperatif': ('Grundlagen', 'notions de base'), '1-1-22-linfinitif': ('Grundlagen', 'notions de base'),
    '1-1-32-linterjection': ('Grundlagen', 'notions de base'), '1-2-04-la-proposition-relative': ('Grundlagen', 'notions de base'),
    '1-3-04-lattribut': ('erkennen', 'reconnaître'), '1-3-05-le-complement-circonstanciel': ('erkennen', 'reconnaître'),
    '1-3-07-lepithete': ('erkennen', 'reconnaître'),
    '1-1-les-parties-du-discours': ('Wortarten, mit Untertiteln', 'parties du discours, détaillé'),
    '1-1-les-parties-du-discours-2': ('Wortarten', 'parties du discours'),
    '1-2-les-composants-de-la-phrase': ('Bestandteile des Satzes', 'composants de la phrase'),
    '2-1-les-homophones': ('Homophone', 'homophones'), '2-2-les-paronymes': ('Paronyme', 'paronymes'),
    '3-1-13-chacun-chaque': ('Gebrauch', 'emploi'), '4-2-06-chacun-chaque': ('Angleichung', 'accord'),
    '3-1-43-on': ('Bedeutung', 'sens'), '4-2-25-on': ('Angleichung', 'accord'),
    '3-1-48-place-du-suject': ('ausführlich', 'détaillé'), '3-1-52-superlatif': ('ausführlich', 'détaillé'),
    '4-1-03-accord-de-ladjectif-de-couleur': ('ausführlich', 'détaillé'),
    '4-1-07-accord-du-participe-passe-des-verbes-pronominaux': ('ausführlich', 'détaillé'),
    '4-1-09-accord-du-partisipe-passe-avec-un-infinitif': ('ausführlich', 'détaillé'),
    '4-2-03-avoir-lair': ('Angleichung, ausführlich', 'accord, détaillé'),
    '4-2-31-quelque': ('Singular oder Plural', 'singulier ou pluriel'), 'quelque': ('Adverb oder Adjektiv', 'adverbe ou adjectif'),
    '4-2-36-tel': ('Angleichung', 'accord'), '4-2-38-tout': ('Angleichung', 'accord'),
    '5-1-ponctuation': ('Zeichensetzung, mit Untertiteln', 'ponctuation, détaillé'), '5-1-ponctuation-2': ('Zeichensetzung', 'ponctuation'),
    '5-5-04-pluriel-des-mots-composes': ('variable Teile', 'mots variables'),
    'accord-du-determinant': ('Grundregeln', 'règles générales'),
    'accord-du-participe-passe-regles-generales': ('Grundregeln', 'règles générales'),
    'accord-du-verbe-regles-generales': ('Grundregeln', 'règles générales'),
    'diff-croire': ('indicatif oder subjonctif', 'indicatif ou subjonctif'), 'verbe-croire': ('Konjugation', 'conjugaison'),
    'pronoms-possessifs-categories': ('Arten', 'catégories'),
    'verbe-rire': ('Konjugation', 'conjugaison'),
}

# ganz neue Titel: Kennung -> (deutsch, französisch)
TITLE = {
    'tableau-conjugaison-de-chantal': ('Konjugationstabelle: aller, s’asseoir, avoir, battre', 'Tableau de conjugaison : aller, s’asseoir, avoir, battre'),
    'tableau-conjugaison-de-chantal-2': ('Konjugationstabelle: céder, conduire, être, jeter', 'Tableau de conjugaison : céder, conduire, être, jeter'),
    'vocabulaire-rire-explication': ('Rire: Wendungen und Sprichwörter', 'Rire : locutions et proverbes'),
    'vocabulaire-courir-aide': ('Courir: Wendungen und Sprichwörter', 'Courir : locutions et proverbes'),
    'accord-du-participe-passe-avec-la-particule-l': ('Angleichung des participe passé mit dem Pronomen „l’“', 'Accord du participe passé avec le pronom « l’ »'),
    'temps-de-l-indicatif-notions-de-base': ('Die Zeiten des indicatif – Grundlagen', 'Les temps de l’indicatif – notions de base'),
    'pluriel-des-noms-composes': ('Plural der zusammengesetzten Nomen', 'Pluriel des noms composés'),
    'verbe-s-asseoir': ('S’asseoir', 'S’asseoir'),
    'imparfait-et-passe-simple': ('Imparfait oder passé simple?', 'Imparfait ou passé simple ?'),
}
for _n in range(1, 11):
    TITLE[f'grammaire-ii-32-aide-explications-{_n}'] = (f'Übung 32, Erklärung {_n}: subjonctif', f'Exercice 32, explication {_n} : subjonctif')


def title(rid, old, lang):
    i = 0 if lang == 'de' else 1
    if rid in TITLE: return TITLE[rid][i]
    return f'{old} ({SUFFIX[rid][i]})' if rid in SUFFIX else old


# ---------------------------------------------------------------- ersetzte Texte (gleiche HTML-Struktur in beiden Sprachen)
def _egal(t):
    n, d = '<a href="#/regle/1-1-02-le-nom-ou-substantif">', '<a href="#/regle/1-1-09-ladjectif">'
    return (f'<p>{t[0].format(d=d)}</p><h3>{t[1]}</h3><p>{t[2]}</p>'
            '<div class="center"><p><em>Sa patience n\'a d\'égal que sa gentillesse.</em></p><p><em>Ces acteurs n\'ont d\'égal que leurs modèles.</em></p></div>'
            f'<h3>{t[3]}</h3><p>{t[4].format(n=n)}</p>'
            f'<ul><li>{t[5]}<br/><em>Sa patience n\'a d\'égale que son courage.</em></li><li>{t[6]}<br/><em>Son courage n\'a d\'égale que sa patience.</em></li></ul>'
            f'<div class="box t-green"><p>{t[7]}</p></div><div class="box t-blue"><p>{t[8]}</p></div>')


_EGAL_FR = _egal([
    'L\'expression <em>n\'avoir d\'égal que</em> signifie « n\'être égalé que par ». L\'{d}adjectif</a> <em>égal</em> peut y rester invariable ou s\'accorder.',
    'Le plus simple : <em>égal</em> invariable', 'L\'invariabilité est l\'usage le plus fréquent, et elle est toujours correcte.',
    'L\'accord est possible', '<em>Égal</em> peut aussi s\'accorder avec l\'un des deux {n}noms</a> comparés :',
    'avec le nom qui précède (le sujet) :', 'avec le nom qui suit :',
    'On évite le masculin pluriel <em>égaux</em> : on laisse alors <em>égal</em> invariable.',
    'Fiche rédigée pour ce programme : la page d\'origine reprenait par erreur le texte d\'une autre règle.'])
_EGAL_DE = _egal([
    'Der Ausdruck <em>n\'avoir d\'égal que</em> bedeutet „nur von … erreicht werden“, „seinesgleichen nur in … finden“. Das {d}Adjektiv</a> <em>égal</em> kann dabei unverändert bleiben oder angeglichen werden.',
    'Am einfachsten: <em>égal</em> unverändert', 'Die unveränderte Form ist am häufigsten und immer richtig.',
    'Angleichung ist möglich', '<em>Égal</em> kann sich auch an eines der beiden verglichenen {n}Nomen</a> angleichen:',
    'an das vorausgehende Nomen (das Subjekt):', 'an das folgende Nomen:',
    'Den maskulinen Plural <em>égaux</em> vermeidet man: Dann bleibt <em>égal</em> unverändert.',
    'Diese Regel wurde für das Programm neu geschrieben: Die ursprüngliche Seite enthielt versehentlich den Text einer anderen Regel.'])


def _imp(t):
    g, r = (lambda s: f'<span class="c-green">{s}</span>'), (lambda s: f'<span class="c-red">{s}</span>')
    rows = [
        (f'À midi et demi, il {g("faisait")} encore soleil.<br/>Elle {g("était")} encore malade.', f'Vers une heure, il {r("neigea")}, il {r("commença")} à neiger.<br/>Ce jour-là, elle {r("tomba")} malade.'),
        (f'Les négociations {g("duraient")} toujours.<br/>Il {g("marchait")} sans cesse.<br/>En 1681 {g("régnait")} Louis XIV.', f'Les négociations {r("durèrent")} un mois.<br/>Il {r("marcha")} trente jours, il {r("marcha")} trente nuits (V. Hugo).<br/>Louis XIV {r("régna")} de 1643 à 1715.'),
        (f'Pendant qu\'il {g("travaillait")}, sa femme {g("faisait")} sa correspondance, et les enfants {g("jouaient")} dans leur chambre.', f'Et tout le temps qu\'il {r("fut")} dans sa chambre, elle ne {r("cessa")} de le suivre des yeux (Ch. Plisnier).'),
        (f'Dès que j\'arrivais, elle se {g("mettait")} à parler (J. Giono).', f'Dès que le cheval noir {r("fut")} à sa portée, elle le {r("saisit")} fortement par la crinière (Mérimée).'),
        (f'Tous les ans ils {g("passaient")} leurs vacances à Menton.', f'Trois ans de suite ils {r("passèrent")} leurs vacances à Menton.'),
    ]
    tab = f'<table class="tbl"><tr><th>{g("Imparfait")}</th><th>{r("Passé simple")}</th></tr>' + ''.join(
        f'<tr><td class="t-yellow" colspan="2"><p class="center">{i + 1}.</p></td></tr><tr><td>{a}</td><td>{b}</td></tr>'
        f'<tr><td class="t-orange"><p class="center">({t[11][i][0]})</p></td><td class="t-orange"><p class="center">({t[11][i][1]})</p></td></tr>' for i, (a, b) in enumerate(rows)) + '</table>'
    return (f'<p>{t[0]}</p><ul><li>{t[1]}</li><li>{t[2]}</li></ul><h3>Imparfait</h3><p>{t[3]}</p><p>{t[4]} <em>{t[5]}</em></p><p>{t[6]}</p>'
            f'<h3>Passé simple</h3><p>{t[7]}</p><p>{t[4]} <em>{t[8]}</em></p><p>{t[9]}</p><h3>{t[10]}</h3>{tab}'
            f'<div class="box t-blue"><p>{t[12]}</p><p class="center"><em>La fosse se remplissait d\'eau à mesure que les moujiks la creusaient (A. Hermant).<br/>Moins il avait d\'argent, plus il buvait d\'eau-de-vie (A. France).</em></p></div>')


_IMP_FR = _imp([
    'Pour raconter au passé, on distingue deux points de vue :',
    'l\'imparfait <span class="c-red">ne délimite pas</span> l\'action ;', 'le passé simple <span class="c-red">délimite</span> l\'action.',
    'L\'imparfait désigne des actions inachevées, qui se déroulent ou se répètent sans limite précise, ainsi que des états déjà existants.',
    'Il répond le plus souvent à la question :', 'Qu\'est-ce qui était (déjà) en cours ?',
    'Dans le récit, c\'est le temps de l\'arrière-plan, du cadre, des actions secondaires et des circonstances. Il sert à décrire, à commenter, à présenter des situations, des habitudes et des coutumes.',
    'Le passé simple désigne des actions, des événements ou des états nouveaux, limités par un début et une fin, par une durée déterminée ou par un nombre déterminé de répétitions.',
    'Que se passa-t-il (alors) ?',
    'Il met une action en relief et la détache de son arrière-plan, présenté à l\'imparfait. C\'est donc le temps du premier plan : l\'action principale d\'un récit, les événements qui font l\'histoire.',
    'Comparaison dans des phrases isolées',
    [('encore en cours', 'événement nouveau'), ('déroulement, durée illimitée', 'durée limitée, action achevée'), ('actions simultanées non délimitées', 'actions simultanées délimitées'),
     ('répétition illimitée', 'action unique, délimitée'), ('répétition illimitée ; habitude', 'répétition limitée ; ensemble achevé')],
    'Remarque : <em>à mesure que</em> et <em>plus (moins) … plus (moins) …</em> expriment une progression sans limite précise. On ne les emploie donc pas avec le passé simple :'])
_IMP_DE = _imp([
    'Beim Erzählen in der Vergangenheit unterscheidet man zwei Blickwinkel:',
    'Das imparfait <span class="c-red">begrenzt</span> die Handlung nicht.', 'Das passé simple <span class="c-red">begrenzt</span> die Handlung.',
    'Das imparfait bezeichnet nicht abgeschlossene Handlungen, die ohne feste Grenze verlaufen oder sich wiederholen, sowie schon bestehende Zustände.',
    'Es antwortet meist auf die Frage:', 'Was war (schon)?',
    'In der Erzählung ist es das Tempus des Hintergrunds, des Rahmens, der Nebenhandlungen und Begleitumstände. Es dient zu Beschreibungen und Betrachtungen, zur Darstellung von Situationen, Gewohnheiten und Bräuchen.',
    'Das passé simple bezeichnet neu eintretende Handlungen, Geschehnisse oder Zustände, die durch Anfang und Ende, durch eine bestimmte Dauer oder durch eine bestimmte Anzahl von Wiederholungen begrenzt sind.',
    'Was geschah (dann)?',
    'Es lässt einen Vorgang hervortreten und hebt ihn von seinem Hintergrund ab, der im imparfait steht. Es ist also das Tempus des Vordergrunds: der Haupthandlung einer Erzählung, der Geschehnisse, die die Geschichte bilden.',
    'Vergleich in Einzelsätzen',
    [('noch andauernd', 'neu eintretend'), ('Verlauf, unbegrenzte Dauer', 'begrenzte Dauer, abgeschlossen'), ('gleichzeitige unbegrenzte Handlungen', 'gleichzeitige begrenzte Handlungen'),
     ('unbegrenzte Wiederholung', 'einmalig, begrenzt'), ('unbegrenzte Wiederholung; Gewohnheit', 'begrenzte Wiederholung; abgeschlossenes Ganzes')],
    'Anmerkung: <em>à mesure que</em> („in dem Maße wie“) und <em>plus (moins) … plus (moins) …</em> („je mehr/weniger … desto mehr/weniger“) bezeichnen ein unbegrenztes Fortschreiten. Sie stehen daher nicht mit dem passé simple:'])

def _konj(verben):
    zeit = ('imparfait indicatif', 'futur indicatif', 'passé simple', 'passé composé', 'présent subjonctif', 'présent indicatif')
    out = ''
    for name, *f in verben:
        z = [f'<td>({t}) {x}</td>' for t, x in zip(zeit, f)]
        out += (f'<table class="tbl"><tr><td class="t-orange" colspan="2"><p class="center">{name}</p></td></tr>'
                + ''.join(f'<tr>{z[i]}{z[i + 1]}</tr>' for i in (0, 2, 4)) + '</table>')
    return out


_CHANTAL_1 = _konj([
    ('Aller', 'j\'allais', 'tu iras', 'il alla', 'nous sommes allés', 'que vous alliez', 'ils vont'),
    ('S\'asseoir', 'je m\'asseyais / je m\'assoyais', 'tu t\'assiéras / tu t\'assoiras', 'il s\'assit', 'nous nous sommes assis', 'que vous vous asseyiez / que vous vous assoyiez', 'ils s\'asseyent / ils s\'assoient'),
    ('Avoir', 'j\'avais', 'tu auras', 'il eut', 'nous avons eu', 'que vous ayez', 'ils ont'),
    ('Battre', 'je battais', 'tu battras', 'il battit', 'nous avons battu', 'que vous battiez', 'ils battent')])
_CHANTAL_2 = _konj([
    ('Céder', 'je cédais', 'tu céderas / tu cèderas', 'il céda', 'nous avons cédé', 'que vous cédiez', 'ils cèdent'),
    ('Conduire', 'je conduisais', 'tu conduiras', 'il conduisit', 'nous avons conduit', 'que vous conduisiez', 'ils conduisent'),
    ('Être', 'j\'étais', 'tu seras', 'il fut', 'nous avons été', 'que vous soyez', 'ils sont'),
    ('Jeter', 'je jetais', 'tu jetteras', 'il jeta', 'nous avons jeté', 'que vous jetiez', 'ils jettent')])

# Wörterliste mit eigenen, kurzen Erklärungen (vorher aus einem Wörterbuch übernommen)
_GENRE3 = [
    ('un haltère', 'barre avec un poids à chaque bout, pour se muscler', 'Hantel'), ('une omoplate', 'os plat en haut du dos, derrière l\'épaule', 'Schulterblatt'),
    ('une moustiquaire', 'voile qui protège des moustiques', 'Moskitonetz'), ('un pore', 'tout petit trou de la peau', 'Pore'),
    ('un emplâtre', 'pansement épais qui colle à la peau', 'Heilpflaster, Umschlag'), ('une équerre', 'outil pour tracer des angles droits', 'Zeichendreieck, Winkel'),
    ('un insigne', 'signe porté pour montrer un grade ou une fonction', 'Abzeichen'), ('un caramel', 'sucre fondu et bruni ; bonbon', 'Karamell'),
    ('un astérisque', 'signe en forme d\'étoile : *', 'Sternchen'), ('un en-tête', 'texte placé en haut d\'une page ou d\'une lettre', 'Briefkopf, Kopfzeile'),
    ('une écritoire', 'petit coffret qui contient de quoi écrire', 'Schreibkästchen'), ('un ovale', 'forme arrondie et allongée, comme un œuf', 'Oval'),
    ('une épithète', 'adjectif placé à côté du nom, sans verbe ; mot qui qualifie quelqu\'un ou quelque chose', 'attributives Adjektiv; Beiwort'), ('une orbite', 'cavité osseuse où se trouve l\'œil ; trajectoire d\'une planète', 'Augenhöhle; Umlaufbahn'),
    ('une atmosphère', 'couche d\'air qui entoure la Terre ; ambiance', 'Atmosphäre; Stimmung'), ('un chrysanthème', 'fleur d\'automne, souvent déposée sur les tombes', 'Chrysantheme'),
    ('une amnistie', 'loi qui efface des condamnations', 'Amnestie'), ('un élastique', 'lien en caoutchouc qui s\'étire', 'Gummiband'),
    ('une oasis', 'endroit du désert où il y a de l\'eau et des plantes', 'Oase'), ('un rail', 'barre d\'acier sur laquelle roulent les trains', 'Schiene')]
def _genre3(i, titel):
    return (f'<p><a href="#/exercice/genre-3">{titel}</a></p><table class="tbl">'
            + ''.join(f'<tr><td><strong>{w[0]}</strong></td><td>{w[i]}</td></tr>' for w in _GENRE3) + '</table>')


HTML = {  # Kennung -> (deutsch, französisch)
    'tableau-conjugaison-de-chantal': (_CHANTAL_1, _CHANTAL_1), 'tableau-conjugaison-de-chantal-2': (_CHANTAL_2, _CHANTAL_2),
    'dictionnaire-genre-3': (_genre3(2, 'Zur Übung'), _genre3(1, 'Vers l\'exercice')),
    '4-2-21-navoir-degal-que': (_EGAL_DE, _EGAL_FR),
    'imparfait-et-passe-simple': (_IMP_DE, _IMP_FR),
}
