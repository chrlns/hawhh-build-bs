# CHANGELOG

Agent-geführtes Änderungsprotokoll (AGENTS.md §10). Neuste Einträge oben.
Alle Einträge sind getaggt mit `added`, `generated`, `changed`, `translated`,
`fixed` oder `orphaned-source`.

## 2026-12-15 — Farbschema-Umschalter Hell/Dunkel/Auto (oben rechts im Kopfbereich)

Umsetzung nach Vorgabe des Dozenten, Muster: Nachbarrepo `hawhh-build-evoalg`.

- **added**: Dreifach-Umschalter „Auto / Dunkel / Hell“ rechts oben in der Kopfzeile aller 53 Seiten (Startseite + 52 Lektionen). Standard ist **Auto** (System-Präferenz via `prefers-color-scheme`); die explizite Wahl wird in `localStorage` unter `betriebssysteme.theme.v1` gespeichert. Aktive Wahl via `aria-pressed` markiert.
- **added**: Dark-Palette in `site/assets/css/site.css` — alle bislang hartkodierten Farben (u. a. Quiz-Flächen, Buttons, Warn-Hinweisbox) auf CSS-Variablen umgestellt; HAW-Blau/Akzent in Dunkelvorschlägen abgewandelt, `color-scheme` für native Steuerelemente gesetzt.
- **added**: Inline-`<head>`-Snippet in `tools/build.py` (beide Templates) — wendet die gespeicherte Wahl vor dem ersten Rendern an (kein Aufblitzen) und setzt die `.js`-Klasse. **Ohne JS**: Schalter bleibt ausgeblendet (Progressive Enhancement), allein die System-Präferenz wirkt.
- **changed**: `site/assets/js/app.js` — `initTheme()` ergänzt (Zustand spiegeln, choices speichern); `tools/build.py` — `THEME_SNIPPET`/`THEME_SWITCH`-Bausteine; Site neu generiert (alle HTML-Seiten enthalten den Schalter, übriger Inhalt unverändert).
- **generated**: keine Inhalte generiert.
- **orphaned-source**: keine
- **open questions**: keine

## 2026-12-14 — Erstbuild: LaTeX-Skript → statische Lernplattform

- **added**: Repo-Struktur gemäß AGENTS.md §3 (`content/`, `site/`, `tools/`); Branch `agent/initial-build`
- **added**: `content/.source-manifest.json` — alle 43 Dateien im `materials/`-Submodule mit SHA-256, Größe und Rollen-Klassifikation (Generator: `tools/source_manifest.py`, Submodule-Stand `b603db0`)
- **added**: `tools/build.py` — statischer Build (Markdown-Subset → HTML); deterministisch (zweifacher Lauf = byte-identisch), mit Git-Guard gegen uncommittete manuellen Overrides in `site/` (§9.2), Media-Kopie mit Mapping unter `site/data/media-map.json`
- **added**: `tools/content-spec.md` — verbindliche Konversionsspezifikation LaTeX → Markdown-Subset (Markup-Mapping, Zitier-Kurzformen, Lektions-Tabelle)
- **added**: 52 Lektionen in `content/de/` — wortlauttreue Konversion des kompletten LaTeX-Skripts (`materials/Skript/Betriebssysteme/`): Kapitel 1–9 plus Anhang (Kurzeinführung C); Kapitelanfänge als `## Überblick` in der ersten Lektion jedes Kapitels
- **added**: `content/de/vorwort.md` — Vorbemerkungen als Einstieg der Startseite
- **added**: Site-Gerüst — `site/index.html` (Kapitelübersicht, Literatur aus `quellen.bib`), 52 Lektionsseiten mit Breadcrumb, Sidebar-Navigation (ohne JS funktionsfähig), Vor-/Zurück-Links, Fußnoten; `site/assets/css/site.css`; `site/assets/js/app.js` (Fortschrittsanzeige + Quiz-Engine, localStorage-only, Namespace `betriebssysteme.*`); `site/data/manifest.json`
- **added**: 10 `chapter.json` (Metadaten + Quellenbezug je Kapitel)
- **changed**: `site-config.json` — `chapter_order` von leer auf die 10 entdeckten Kapitel gefüllt; Modul-ID von `evo-algorithms` (Template-Rest) auf `betriebssysteme` korrigiert (localStorage-Namespace)
- **fixed**: Build — selbschließende `:::image{...}:::`-Marker und `$$...$$`-Display-Mathematik werden jetzt korrekt gerendert
- **generated**: keine Inhalte generiert; Konversion ist rein quellenbasiert
- **orphaned-source**: keine
- **open questions**:
  - **Fehlende Bilder:** Die von den tex-Dateien referenzierten `images/`-Dateien (ENIAC1.jpeg, 360-91-panel.jpg, fish-shell, Memory-Layout-of-C-Program.png, hawlogo.png) fehlen im Submodule. Die Lektionen rendern Platzhalter mit Alt-Text; sobald die Dateien im Submodule liegen, schalten sie beim nächsten Build automatisch scharf.
  - **PPTX-Folien nicht konvertiert:** `03_Vorlesung/` und `04_Seminar/` (ca. 160 MB) sind im Manifest erfasst, aber nicht verarbeitet — das LaTeX-Skript ist die primäre Textquelle (§8). Bitte rückmelden, ob die Folien ins Angebot sollen und welche der beiden „VL_BS_4_Speicherverwaltung“-Dateien maßgeblich ist („neu AT“).
  - **Quizze:** Die Sektionen „Übungen und Aufgaben“ sind offene Aufgaben und nicht als Single-/Multiple-Choice abbildbar; sie wurden als Inhaltslektionen konvertiert. Empfehlung: separate Quiz-Generierung je Kapitel im Folge-Lauf (würde als `generated` zum Review markiert). Die Quiz-Engine ist bereits implementiert und einsatzbereit.
  - **Platzhalter-Zitate:** Die Quelle enthält `\cite{?}` (02-prozesse/CFS, 06-eingabeausgabe/SCAN) — ohne Ersatz verlinkt entfernt.
  - **Anhang:** Drei Kapitel bestehen nur aus `\TODO` (Lösungen der Übungsaufgaben, ARM-Assembler, Liste von Betriebssystem-Kernen) — nicht als Lektionen angelegt.
  - **Quell-Tippfehler wortlauttreu übernommen**, u. a. „BM System/360“ (Bild-Caption 01-02), „Jave“ (02-03), „Größer“/„Gesamteffizient“ (02-02), „S“ statt „V“ bei Semaphore-Aufrufen (03-03) — Korrekturen auf Rückmeldung.
  - **Externe Links im Inhalt:** Fußnoten/Referenzen der Quelle verlinken externe Seiten (Wikipedia, kernel.org, Distributions-Seiten). Das sind Inhaltsreferenzen, keine Site-Abhängigkeiten; die Seite funktioniert vollständig offline. Bei anderer Auffassung können sie entfernt werden.