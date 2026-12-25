# Grammaire en réseau

Französische Grammatik als Netz: Regeln, Übungen und Spiele, die aufeinander verweisen. Ein Programm von Jan Wilsker-Wiesen, erstellt mit Claude.

**Web-App:** https://wilsker-wiesen.github.io/grammaire-en-reseau/ (installierbar, offline nutzbar). Jeder Push auf `main` veröffentlicht sie automatisch neu.

**Als Artifact:** https://claude.ai/artifact/RJpL9DiriCm42kpKqjq44T (nur mit eigenem Claude-Konto). Lokal: `python3 tools/build_site.py && python3 -m http.server 8765 --directory _site`.

## Inhalt

- **725 Regeln**, thematisch (fünf große Themen mit nummerierten Abschnitten) und alphabetisch (Sommaire von A bis Z).
- **275 Übungen** mit **3 865 Aufgaben**: Lückentexte (mit Eingabe oder Auswahlmenü, bei 42 Übungen zuschaltbar), Fragebögen und Zuordnungen.
- **3 895 Verweise** zwischen den Texten, in beide Richtungen sichtbar.

## Funktionen

- Suche über alles (Strg K), akzentunabhängig.
- Passende Regel seitlich neben der Übung, Vorschau beim Überfahren von Links.
- Alte und neue französische Rechtschreibung (1990) werden beide als richtig anerkannt.
- Akzentleiste beim Tippen (à â ç é è ê ë î ï ô œ ù û ü …).
- Wiederholung mit Abstand (1, 3, 7, 16, 35 Tage), Tagesziel und Serie.
- Spiele: Redewendungs-Express (vier Spielarten, Lernkarten, Aussprache), Tagesquiz, Wettlauf gegen die Zeit, Redewendungs-Memo, Regelpfad.
- Regelnetz: Karte aller Regeln und ihrer Querverweise.
- Großes Netz (`netz.html`): alle 725 Regeln in 7 Hauptsträngen und 28 Clustern, stufenlos zoombar, mit Nachbarschaftsring und Wegsuche. Funktioniert auch einzeln per Doppelklick.
- Zweisprachig: Bedienung, Erklärungen und Anweisungen auf Deutsch oder Französisch (Umschalter oben); Beispiele, Übungssätze und Lösungen immer Französisch.
- Anleitung, Fortschrittsseite, Merkliste, Notizen, Hell- und Dunkelmodus, Offline-Modus.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `app/` | die App (läuft auch als Claude-Artifact), Daten in `app/data.js` |
| `tools/extract.py`, `tools/build.py` | erzeugen `app/data.js` aus dem Quellmaterial (nur lokal vorhanden) |
| `tools/pflege.py` | redaktionelle Eingriffe: Zusammenführungen, „Siehe auch“, eindeutige Titel, neu geschriebene Texte |
| `tools/lektorat.json`, `tools/lektorat.py` | Korrekturen an Lösungen, Aufgaben- und Regeltexten; passt ein Eintrag nicht mehr, bricht der Bau ab |
| `tools/uebungen.py` | Übungen: zusammengelegte Doppel, entfernte fremde Texte, Ergänzungen, selbst verfasste Übungen, Auswahlhilfe |
| `tools/eigene_texte.py` | selbst verfasste Übungstexte anstelle von Texten unbekannter Herkunft |
| `app/fonts/` | Schriften, selbst ausgeliefert (SIL Open Font License, Lizenztexte liegen bei) |
| `tools/pruefen.mjs` | prüft Verweise, Lücken, Lösungen und Rechtschreibregeln; läuft vor jeder Veröffentlichung automatisch |
| `tools/build_de.py`, `tools/check_de.py` | bauen und prüfen die deutsche Fassung (`app/data_de.js`) aus `build/de/` |
| `tools/build_site.py` | baut `_site/` für GitHub Pages |
| `tools/netz/build.mjs` | erzeugt `app/netz.html` aus `app/data.js` und `app/data_de.js`; Zuordnung der Cluster in `cluster.mjs`, Gestaltung in `vorlage.html` |
| `tools/make_icons.py` | erzeugt die App-Symbole |
| `KORREKTUREN.md` | Liste der korrigierten Tippfehler und Lösungen |
