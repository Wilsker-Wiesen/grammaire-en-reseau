// Hauptstränge und Cluster des Netzes. Jede Regel landet im ersten Cluster, dessen Muster auf ihre Kennung passt.
export const STRANDS = [
  { id: 'wort', de: 'Wortarten', fr: 'Classes de mots' },
  { id: 'wahl', de: 'Wortwahl', fr: 'Choix du mot' },
  { id: 'satz', de: 'Satzbau', fr: 'La phrase' },
  { id: 'accord', de: 'Angleichung', fr: 'Accords' },
  { id: 'ortho', de: 'Rechtschreibung', fr: 'Orthographe' },
  { id: 'verb', de: 'Verb', fr: 'Le verbe' },
  { id: 'konstr', de: 'Konstruktionen', fr: 'Constructions' },
];

export const CLUSTERS = [
  // Wortwahl
  ['homo', 'wahl', 'Homophone', 'Homophones', /^2-1-/],
  ['paro', 'wahl', 'Paronyme', 'Paronymes', /^2-2-/],
  ['vocab', 'wahl', 'Redewendungen & Wortschatz', 'Locutions & vocabulaire', /^(locutions\d-expl|vocabulaire-)/],
  // Angleichung
  ['pp', 'accord', 'Participe passé', 'Participe passé', /^(4-1-0[5-9]-accord-du-parti|accord-du-participe|accord-de-(etant|ci-annexe|coute|dit-cru)|participe-passe-des-temps|participe-passe-definition)/],
  ['averb', 'accord', 'Angleichung des Verbs', 'Accord du verbe', /^(4-1-1[01]-accord-du-verbe|accord-du-verbe|accord-des-verbes|l-un-ou-et|sujet-nom-collectif|categories$|4-1-regle)/],
  ['acas', 'accord', 'Sonderfälle', 'Cas particuliers', /^(4-2-|tel$|tout$|tout-accord|quel$|quelque$|avoir-l-air|nul-aucun|chaque-meme|meme-adj|des-plus-des)/],
  ['aadj', 'accord', 'Adjektiv & Begleiter', 'Adjectif & déterminant', /^(4-1-|accord-de-l-adjectif|accord-du-determinant|l-accord-|regles-generales-de-l-accord)/],
  // Rechtschreibung
  ['ponct', 'ortho', 'Zeichensetzung', 'Ponctuation', /^5-(1-|orthographe)/],
  ['maj', 'ortho', 'Großschreibung', 'Majuscules', /^5-2-/],
  ['neu', 'ortho', 'Neue Rechtschreibung', 'Nouvelle orthographe', /^(regle-[a-g]\d|nouvelle-orth|liste-mots-nouv)/],
  ['akz', 'ortho', 'Akzente & Bindestrich', 'Accents & trait d’union', /^(5-3-|5-4-|elision)/],
  ['plur', 'ortho', 'Plural', 'Pluriel', /^(5-5-|le-pluriel|pluriel-|noms-composes|liste-de-noms-composes|nombre-tableau)/],
  // Verb
  ['subj', 'verb', 'Subjonctif', 'Subjonctif', /^(1-1-20|subjonctif|conjugaison-(a-l-imparfait-du-subj|des-verbes-reguliers-au-subj|du-plus-que-parfait-du-subj|du-subj)|conjugaisons-irr|emploi-d|choix-entre|grammaire-ii-32|on-emploie|que-indicatif|relatives-ind|locutions-conjonctives-et|apres-les-verbes|diff-|malgre-que|quel-mode)/],
  ['v3', 'verb', 'Verbtabellen', 'Tableaux de verbes', /^(verbe-(?!description|tableau)|liste-alphabetique-des-verbes|liste-des-verbes|verbes-defectifs|finir$|hair$|tableau-conjugaison|verbes-les-3)/],
  ['zeit', 'verb', 'Zeiten', 'Les temps', /^(1-1-1[78]-|concordance|conjugaison-(futur|present)|futur|imparfait|indicatif$|passe|plus-que|present$|principales-valeurs|valeurs-|temps-|tps-|regle-1-3|trois-personnes)/],
  ['modus', 'verb', 'Modi & Partizipien', 'Modes & participes', /^(1-1-(16|19|2[123])-|conditionnel$|imperatif|infinitif|gerondif|participe|construction-du-participe|modes-|injonctives)/],
  ['verbe', 'verb', 'Verb allgemein', 'Le verbe en général', /^(1-1-(1[345]|2[4567])-|verbe-|verbes-|voix-|auxiliaires|conjugaison|personnes-gram|transitif|pour-la-conj|groupe-verbal)/],
  // Satzbau
  ['neben', 'satz', 'Nebensätze', 'Subordonnées', /^(1-2-0[4567]-|la-(proposition-(?!tableau|indep|principale|elliptique|incise)|completive)|subordonnee|subordination|fonctions-des-sub|que-conj|si-et-que|que$)/],
  ['prop', 'satz', 'Satz & Teilsatz', 'Phrase & proposition', /^(1-2-|la-proposition|proposition|phrase|analyse-de|coordination|juxta|interrogation$|nominalisation)/],
  ['fonk', 'satz', 'Satzfunktionen', 'Fonctions', /^(1-3-|attribut|epithete|apposition|autres-fonctions|complement|les-fonctions|nom-en-apostrophe|sujet-|qui$)/],
  // Konstruktionen
  ['stell', 'konstr', 'Stellung & Vergleich', 'Place & comparaison', /^(3-1-(07|14|3[12]|33|3[789]|4[01678]|5[023])-|place-du|superlatif|comparatifs|expletif|ordre-des)/],
  ['klein', 'konstr', 'Kleine Wörter', 'Petits mots', /^(3-1-|ni-ni|presentatifs|ou$|ce$)/],
  // Wortarten
  ['pron', 'wort', 'Pronomen', 'Pronoms', /^(1-1-1[012]-|pronom|groupe-pron|quiu|interrogatifs|neutre)/],
  ['adj', 'wort', 'Adjektive', 'Adjectifs', /^(1-1-09|adjectif|feminin-des-adj|groupe-adj|types-dadj|pluriel-des-adj)/],
  ['det', 'wort', 'Begleiter & Artikel', 'Déterminants & articles', /^(1-1-0[45678]-|article|determinant|omission|repetition)/],
  ['nom', 'wort', 'Nomen', 'Le nom', /^(1-1-0[23]-|6-3|nom-|noms-coll|feminin-des-noms|genre|dictionnaire-genre|groupe|syntagme)/],
  ['inv', 'wort', 'Unveränderliche Wörter', 'Mots invariables', /^(1-1-(28|29|3\d)-|adverbe|formation-de-l-adv|preposition|principales-prep|conjonction|locutions$|interjection)/],
  ['grund', 'wort', 'Grundbegriffe', 'Notions de base', /^(1-1-|les-grandes|les-types|mot$)/],
].map(([id, strand, de, fr, re]) => ({ id, strand, de, fr, re }));

// Zusätze, damit gleichnamige Regeln im Netz unterscheidbar sind: [deutsch, französisch]
export const SUFFIX = {
  'conjugaison-a-l-imparfait-du-subjonctif': ['imparfait, Bildung', 'imparfait, formation'],
  'conjugaison-des-verbes-reguliers-au-subjonctif-present': ['présent, regelmäßig', 'présent, réguliers'],
  'emploi-de-l-imparfait-du-subjonctif': ['imparfait, Gebrauch', 'imparfait, emploi'],
  'emploi-du-plus-que-parfait-du-subjonctif': ['plus-que-parfait, Gebrauch', 'plus-que-parfait, emploi'],
  'subjonctif-apres-certains-verbes': ['nach bestimmten Verben', 'après certains verbes'],
  'subjonctif-tableau': ['Tabelle', 'tableau'],
  'subjonctif-emploi-du-subjonctif-dans-les-propositions-subordonnees-completives': ['in Ergänzungssätzen', 'dans les complétives'],
  'subjonctif-apres-les-verbes-de-pensee-et-de-declaration-a-la-forme-negative-ou-interrogative-2': ['nach Denken und Sagen', 'après pensée et déclaration'],
  'passe-simple-conjugaisons-irregulieres': ['unregelmäßig', 'irréguliers'],
  'passe-simple-verbes-reguliers-du-1er-groupe': ['1. Gruppe', '1er groupe'],
  'passe-simple-verbes-reguliers-du-2e-groupe-et-du-3e-groupe-en-re': ['2. und 3. Gruppe', '2e et 3e groupes'],
  'subjonctif-verbes-marquant-la-volonte-le-doute-le-sentiment-l-ordre-le-desir': ['Wille, Zweifel, Gefühl', 'volonté, doute, sentiment'],
  'subjonctif-apres-certaines-expressions-impersonnelles': ['unpersönliche Ausdrücke', 'expressions impersonnelles'],
  '2-1-les-homophones': ['Homophone', 'homophones'],
  '2-2-les-paronymes': ['Paronyme', 'paronymes'],
  'diff-croire': ['indicatif oder subjonctif', 'indicatif ou subjonctif'],
  'verbe-croire': ['Konjugation', 'conjugaison'], 'verbe-aller': ['Konjugation', 'conjugaison'],
  'tableau-conjugaison-de-chantal': ['Übersicht', 'aperçu'], 'verbe-s-asseoir': ['s’asseoir', 's’asseoir'],
  'verbe-rire': ['Konjugation', 'conjugaison'], 'vocabulaire-rire': ['Wortschatz', 'vocabulaire'],
  'vocabulaire-rire-explication': ['Wortschatz, Erklärung', 'vocabulaire, explication'],
  'accord-du-participe-passe-regles-generales': ['Grundregeln', 'règles générales'],
  'accord-du-verbe-regles-generales': ['Grundregeln', 'règles générales'],
};
