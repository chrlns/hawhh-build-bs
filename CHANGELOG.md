# CHANGELOG

Agent-geführtes Änderungsprotokoll (AGENTS.md §10). Neuste Einträge oben.
Alle Einträge sind getaggt mit `added`, `generated`, `changed`, `translated`,
`fixed` oder `orphaned-source`.

## 2026-12-17 — Mehrsprachige Struktur: Sprach-Landing, englische Übersetzung, i18n-Build

Umsetzung des Dozenten-Auftrags vom 2026-12-17 (Sprachauswahl wie im Nachbarrepo
`hawhh-build-evoalg`, Englisch als erste Übersetzung, jederzeit wechselbar).

- **added**: **Sprach-Landing `site/index.html`** (neu): Kachel-Raster aller verfügbaren Sprachen mit Flaggen-Badge, Modulbeschreibung, Theme-Switch oben rechts; Deutsch als Originalfassung markiert, Englisch als „maschinell übersetzt“ ausgewiesen. Verlinkt aus allen Sprachversionen über den Sprach-Umschalter („Alle Sprachen“).
- **added**: **Sprach-Umschalter** in Kopfzeile aller Seiten (DE/EN + „Alle Sprachen“); wechselt jederzeit zur jeweils gleichen Seite/Lektion in der anderen Sprache. CSS-Komponenten `.lang-switch`, `.landing*` in `site.css` (inkl. RTL-Grundlagen).
- **added**: **Pro Sprachversion vollständiger Site-Output** unter `site/<lang>/` (pages, index, data/manifest.json, assets/css, assets/js, assets/media). `site/data/manifest.json` enthält jetzt zusätzlich den Schlüssel `language`.
- **added**: **UI-Strings lokalisiert** (`tools/site/app.js`): Fortschrittsanzeige, Abhake-Button und alle Quiz-Feedback-Texte werden pro Sprache aus einem `<script id="ui-strings">`-JSON im jeweiligen HTML ausgeliefert (deutsche Fallbacks im JS). Fortschritts-Keys bleiben sprachneutral (`betriebssysteme.*`), geteilte localStorage-Keys.
- **added**: **Build-Support für Mehrsprachigkeit** (`tools/build.py`): `load_lang`, `set_strings`/`t()`-Übersetzungsschicht, Per-Sprache-Loop (Index, Seiten, Manifest, Assets), Stale-Cleanup pro Sprachversion, automatisch erkannte Sprachen = `site-config.json` ∩ vorhandene `content/<lang>/`-Ordner. Neue Sprachen werden ohne Code-Änderung übernommen, sobald `content/<lang>/` existiert.
- **translated**: **Gesamtes Modul → Englisch (10 Kapitel, 102 Lektionsseiten, 89 Quiz-Dateien mit 308 Elementen, 10 `chapter.json`)** — **alles als `machine_translated: true` markiert, Review dringend empfohlen.** Übersetzung parallel durch Agenten mit gegenseitiger Qualitätsprüfung; Terminologie konsistent (z. B. „page fault“, „semaphore“, „thrashing“).
- **translated**: Vorwort (`content/en/vorwort.md`) und alle englischen `chapter.json`-Metadaten (Titel, Beschreibungen, Lektions-Titel).
- **changed**: **Strukturänderung im Output**: `site/pages/`, `site/data/manifest.json` und `site/assets/` (altes Layout) entfernt; Inhalte liegen jetzt unter `site/<lang>/`. `site/assets/css|js/` existiert nur noch neutral (Theme-Grundgerüst für die Landing); die Sprachseiten nutzen `site/<lang>/assets/`. **Hinweis für den Dozenten:** Da GitHub Pages `publish_dir` als Wurzel ausrollt, muss `site-config.json` ggf. auf ein pro Sprachversion statisches Setup umgestellt werden, wenn nur eine Sprache veröffentlicht werden soll — aktuell werden beide Sprachen unter einem Domain-Pfad ausgeliefert, was so gewünscht ist.
- **fixed**: **Media-URLs korrigiert** (vorbestehender Bug): `<img>`-Pfade waren absolut von der Site-Wurzel, die Lektionsseiten liegen aber zwei Ebenen tiefer (`site/<lang>/pages/…`) — Bilder wären im Live-Betrieb durchgewiesen. Jetzt relativer Präfix pro Seitentyp; Build verifiziert mit 23 298 geprüften relativen Links, 0 defekte.
- **fixed**: Landing `site/index.html` wurde mit unbearbeitetem `@@LANG@@`-Platzhalter und deutschen Strings der falschen Zielsprache gerendert — jetzt korrekte Default-Sprache.
- **fixed**: `build.py`-Fehler: ungültiger `esc(…, quote=False)`-Aufruf (Parameter existiert nicht), fehlender `media_prefix` im Seiten-Kontext.
- **orphaned-source**: keine
- **open questions / Unsicherheiten der Übersetzung:**
  - **Nicht übersetzt (bewusst belassen):** deutschsprachiger Text innerhalb von Formeln (`\text{…}` in 02-13), deutschsprachige Inline-Code-Beispiele in 01-01, Kommentare in Code-Blöcken (Java in 03-14, Pseudocode in 03-17) — Regel: Code bleibt unangetastet. Bei Bedarf nachübersetzbar.
  - **`*[in Arbeit]*`-Platzhalter** (10 Lektionen, siehe früherer Eintrag) wurden als Fließtext übersetzt („*[in progress]*“), enthalten aber weiterhin keinen Inhalt.
  - **Abbildungen sind sprachneutral** (SVGs ohne Text bzw. mit generischen Labels); die englische Version nutzt die deutschen Media-Dateien (nach `site/en/assets/media/` kopiert, identischer Hash).
  - Übersetzungen wurden von Übersetzungs-Agenten gegengeprüft, aber **nicht** von einem Muttersprachler validiert — Review durch den Dozenten ausstehend.

## 2026-12-17 — Korrekturlauf: Tippfehler (Paket A), sachliche Korrekturen (Paket B), Stale-Cleanup im Build (Paket D)

Auf Grundlage der Freigabe des Dozenten vom 2026-12-17 („A + B + D") nach PR #3;
bezieht sich auf die open questions des Eintrags 2026-12-15.

- **fixed**: **Paket A — 20 eindeutige Tipp-/Grammatikfehler** wortnah korrigiert (sinnerhaltend, keine Inhaltsänderung): 1.1 „die zentrale Aufgaben" → „die zentralen Aufgaben"; 1.2 „bietet das Betriebssysteme" → „bietet das Betriebssystem" und „dass er erste Block des Dateisystem gelesen werden soll" → „dass der erste Block des Dateisystems gelesen werden soll"; 1.4 fehlendes Verb ergänzt („Die Leistung dieser frühen Computer **war** sehr gering"); 1.5 „BM System/360" → „IBM System/360" (Bildunterschrift) und „BDSUnix-Varianten" → „BSD-Varianten"; 1.10 unvollständiger Satz ergänzt („Der Wechsel zwischen unterschiedlichen Berechtigungsstufen, z. B. …"); 2.3 „Größer" → „größer" und „Gesamteffizient" → „Gesamteffizienz"; 2.7 „mit dem Elternprozess zu zeilen" → „zu teilen"; 2.8 „Betriebssystemem" → „Betriebssystemen"; 3.3 fehlendes Komma („Nehmen wir einmal an, wir haben …"); 4.1 „eine wichtige Aufgaben" → „eine wichtige Aufgabe" (dabei auch „wichtigsten Ressource" → „wichtigste Ressource", gleicher Satz); 5.5 „leistungsfähigerer" → „leistungsfähigere"; 5.9 fehlendes Hilfsverb ergänzt („sodass diese Fehler zumindest erkannt **werden** …"); 6.1 Dopplung „zwischen insbesondere zwischen" bereinigt; 6.2 „Block-weise verarbeiten" → „blockweise Verarbeiten"; 6.7 „von Betriebssysteme" → „von Betriebssystemen"; 7.5 „generien" → „generieren"; 7.9 „evolvierten" → „weiterentwickelten".
- **fixed**: **Paket B — sachliche Korrekturen** (freigegeben): **6.5** Tick-Rate-Aussage korrigiert (war spiegelbildlich vertauscht; jetzt: hohe Rate → genauere/reaktiver, aber geringerer Durchsatz); **7.6** Challenge-Response-Beispiel: Server vergleicht Response jetzt mit dem in Schritt 2 vorberechneten erwarteten Wert f(7)=49 (vorher wurde y₁ mit y₂ verglichen, was nicht aufgeht); **3.7** „Jeder Prozess darf P oder S aufrufen" → „P oder **V**" (S ist die Semaphore-Variable, die Operationen sind P/V); **5.5** Bootvorgang differenziert (Legacy-BIOS liest MBR; UEFI bootet über GPT/EFI-Systempartition, MBR nur via CSM); **3.19** Übung 2: „vier Anforderungen" → „sechs Kriterien" (Kongruenz mit Lektion 3.2); **3.10** Monitore-Zuschreibung verifiziert (Webschleife: Wikipedia „Monitor (synchronization)", ACM dl.acm.org/10.1145/355620.361161) und präzisiert: unabhängig voneinander von Per Brinch Hansen (1973) und C.A.R. Hoare (1974) — vorher waren beide fälschlich 1974 zugeschrieben; **2.8** SJF-Einsatzgebiet bereinigt (Batch-Processing-Systeme; Echtzeitsysteme nutzen die unterbrechbare Variante SRTN, Querverweis auf die nächste Lektion).
- **added**: **4.1 neuer Abschnitt „Thrashing"** (~90 Wörter): schließt die im Kapitelüberblick angekündigte, im Kapitel aber fehlende Erklärung (Übung 14 fragt danach). Eigenständig ergänzt, freigegeben durch den Dozenten (Paket B, 2026-12-17). Seite bleibt unter 450 Wörtern (414).
- **added**: **Stale-Cleanup in `tools/build.py`** (Paket D): Seiten unter `site/pages/`, die im aktuellen content/-Stand nicht mehr existieren, werden beim Build automatisch entfernt und einzeln geloggt (zuvor manuelle Bereinigung). Funktionstest mit Testseiten (entfernt, leere Verzeichnisse mitgeräumt); Rebuild danach byte-identisch (Determinismus geprüft).
- **orphaned-source**: keine
- **open questions**:
  - **Nachgeprüft und als NICHT fehlerhaft befunden (keine Änderung)**: 7.3 „welche Aktionen dieser Benutzer ausführen darf" (korrekte Nebensatzstellung, Modalverb auf „Benutzer"); 4.2 „Compilierens" (korrekter Gerundio; Duden lässt compilieren/kompilieren zu); 3.14 „16 Pages Puffer" (verifiziert via man7.org/pipe(7): `PIPE_DEF_BUFFERS` = 16 Pages ist seit Linux 2.6.11 Default — Text ist aktuell, der vorherige Verdacht war unbegründet).
  - Weiterhin offen aus der früheren Runde: **8.2** Typ-2-Aussage („Host und Gast wissen nicht, dass virtualisiert wird"), **4.3** „Seitengrößen 4/8/16 KiB" + SSD/Festplatte-Inkonsistenz, **2.4** „init PID 1 oder 0", **3.9/3.13** Barriere-Text vs. Semaphore-Code bzw. „POSIX-Synchronisation" ohne Signale-Kongruenz, **10 Lektionen mit `*[in Arbeit]*`** (inkl. 2.14 Echtzeit-Scheduling, fast leer), 5 fehlende Bilder im Submodule, nicht konvertierte PPTX-Folien, `*[cite{?}]*`-Platzhalter.
  - Review der 308 generierten Quiz-Elemente steht weiterhin aus.

## 2026-12-15 — Umstrukturierung: kleinere durchnummerierte Unterseiten, explizites Abhaken, Quizze, generierte Abbildungen

Umsetzung der Dozenten-Aufträge aus Review-Runde 1 (siehe auch AGENTS.md §13, Eintrag 2026-12-15).

- **added**: **Explizite Abhake-Checkbox** pro Seite („Als erledigt markieren“, rechtsbündig unterhalb des Inhalts; umkehrbar). Ein Seitenbesuch haakt **nichts** mehr automatisch ab — das alte `visited`-Schema (`betriebssysteme.progress.v1`) wird beim ersten Aufruf entfernt, erledigte Seiten liegen in `betriebssysteme.progress.done.v1` (Array von Slugs). Ohne JS bleibt der Button verborgen (Progressive Enhancement). Fortschrittsanzeige zählt jetzt „X von N Lektionen erledigt“, Sidebar/Übersicht markieren erledigte Lektionen.
- **added**: **Durchnummerierung** der Unterseiten unterhalb der Kapitelebene (1.1, 1.2, …) in Sidebar, Brotkrumen und Kapitelübersicht (`build.py`: `lesson_label`, `render_nav`).
- **changed**: **Seitenaufteilung**: Die 52 Lektionen des Erstbuilds wurden in **102 kleinere Unterseiten** geteilt (max. ~450 Wörter, Aufteilung an Abschnittsüberschriften; Fließtext wortgleich). Migrationsskript: `tools/split_lessons.py` (einmalig, Fußnoten wurden pro Teil-Seite neu verteilt). Wort-Integrität geprüft: 28 390 Wörter vor und nach der Teilung identisch. Veraltete Lektionsseiten wurden aus `site/pages/` entfernt (der Build löscht Stale-Dateien weiterhin nicht — siehe open questions).
- **added**: **Interaktive Quizzes**: 89 `.quiz.json`-Dateien mit **308 automatisch bewertbaren Elementen** — Mini-Quizzes (2–3 Fragen) auf den Inhalts-Unterseiten, Übungsseiten erhielten 3–5 Elemente aus den automatisierbarsten Aufgaben (offene Aufgaben bleiben als Text), plus je Kapitel eine neue Abschluss-Lektion „Wissens-Quiz“ (Kapitel 1–8; Kapitel 9 Schluss und Anhang ohne Quiz). Alle Fragen mit Erklärungen, korrekte Antworten positionsmäßig variiert.
- **added**: **12 generierte SVG-Abbildungen** (eigenhändig gezeichnet, HAW-Farben; da `<img>` keine CSS-Variablen erbt, themeschwaches helles Design): Schichtenmodell (1.2), Prozess-Zustandsdiagramm (2.3), Prozesslayout (2.2), FCFS/SJF-Gantt (2.8), kritischer Abschnitt (3.1), Coffman-Bedingungen (3.17), Paging-Adressübersetzung (4.3), TLB-Ablauf (4.5), MBR/Plattenlayout (5.5), E/A-Schichten (6.4), Authentifizierungsfaktoren (7.5), Hypervisortypen (8.2). Herkunft in `site/data/media-map.json` als „generiert: …“ dokumentiert.
- **generated**: **308 Quiz-Elemente** (alle Dateien mit `"generated": true`) — **Review dringend empfohlen**, insbesondere die Kapitelquizze. Erzeugt aus den Lektionstexten von acht parallel arbeitenden Agenten; Schema und Antwortvariierung maschinell validiert, Stichproben inhaltlich gegengeprüft.
- **changed**: **Text sinnerhaltend gekürzt** (Erlaubnis des Dozenten 2026-12-15): Lektion 3.5 „Softwarelösungen für aktives Warten“ — Erklär-Absatz und Beispielablauf zusammengefasst (568 → ~440 Wörter), inhaltlich deckungsgleich; dabei auch die kaputte Formulierung „durch die häufige weil aktive Prüfung“ geglättet („durch das häufige aktive Prüfen der Bedingungen“).
- **changed**: **Abbildung ergänzt statt fehlendem Original**: 2.2 behält den Platzhalter für das fehlende externe Bild `Memory-Layout-of-C-Program.png` bei; die neue SVG ist ein ergänzendes Überblicksbild.
- **fixed**: 1.8 „Das Arbeitsverzeichnis kann durch Systemaufrufe geändert werden **kann**“ — Dopplung bereinigt (eindeutiger Tippfehler aus dem LaTeX-Original).
- **fixed**: Quiz-JSON 7.9: Markdown-Escape-Reste `\\%n` etc. in den Antwortoptionen auf C-korrektes `%n` normalisiert (nur generierte Inhalte; im Lektionstext unverändert, siehe open questions).
- **orphaned-source**: keine
- **open questions — inhaltliche Fehler im Originalmaterial (gemeldet, NICHT korrigiert):**
  - **6.5 Hardware-Komponenten**: Tick-Rate-Aussage wirkt spiegelbildlich vertauscht („Ist die Tick-Rate niedrig, laufen die Timer mit hoher Genauigkeit, das System reagiert interaktiver…“ — üblich ist: hohe Rate → genauere/reaktiver, aber geringerer Durchsatz).
  - **7.6 Challenge-Response**: Beispiel rechnet sich nicht auf — Server „vergleicht y₁=7 und y₂=49“; prüfen müsste er y₂ gegen sein eigenes vorbereitetes f(7)=49.
  - **3.7 Semaphore**: „Jeder Prozess darf **P oder S** aufrufen“ — vermutlich „P oder **V**“ gemeint.
  - **8.2 Typen**: „Sowohl das Host- als auch das Gast-Betriebssystem wissen nicht, dass Virtualisierung stattfindet“ (Typ-2) — sachlich fragwürdig.
  - **3.19 Übung 2 vs. 3.2**: Übung fragt nach „vier Anforderungen“, die Lektion 3.2 listet sechs Kriterien.
  - **5.5 MBR**: „Bootvorgang … beginnt mit dem UEFI (früher BIOS), das den MBR einliest“ — MBR-Boot ist Legacy-BIOS-Verfahren, UEFI bootet über GPT/EFI-Systempartition.
  - **Kapitel 4 Speicherverwaltung**: Thrashing im Überblick (4.1) angekündigt, im Kapitel aber nirgends erklärt (Übung 14 fragt danach); 4.3 „typische Seitengrößen 4/8/16 KiB“ — 8/16 KiB unüblich; Begriffe SSD/Festplatte inkonsistent.
  - **3.14 Pipes**: „16 Pages Puffer (`PIPE_DEF_BUFFERS`)“ entspricht älteren Kernel-Versionen.
  - **3.10 Monitore**: Zuschreibung „1974 von C.A.R. Hoare und Per Brinch Hansen“ historisch zu prüfen.
  - **2.8 Scheduling**: SJF „nur auf Batch-Processing-Systemen wie Großrechnern **oder Echtzeitsystemen**“ — widersprüchliche Aufzählung; **2.4**: init „PID 1 oder 0“ irreführend.
  - **3.9/3.13**: Barriere-Text kündigt Mutex+Bedingungsvariablen an, der Code nutzt Semaphoren; „POSIX-Synchronisationsmechanismen“ (3.13) behandelt nur Signale.
- **open questions — Unvollständiges Originalmaterial:**
  - `*[in Arbeit]*`-Stellen (aus dem LaTeX-Skript): 2.6, 2.10, **2.14 Echtzeit-Scheduling (ganze Seite, 12 Wörter)**, 3.2, 4.2 (×2), 4.3, 5.8 (×3, ZFS-Abschnitt leer), 7.3, 8.1, 99.1 (×6). Diese Lektionen erhielten bewusst **kein** Mini-Quiz.
  - Aus dem Erstbuild weiterhin offen: fehlende `images/`-Dateien im Submodule (5 Stück), nicht konvertierte PPTX-Folien, Platzhalter-Zitate `\\cite{?}`.
- **open questions — Grammatik/Tippfehler im Original (gemeldet, nicht korrigiert):** u. a. 1.1 „die zentrale Aufgaben“, 1.2 „bietet das Betriebssysteme … erste Block des Dateisystem“, 1.4 „Die Leistung … sehr gering“ (Verb fehlt), 1.5 „BM System/360“ (IBM) und „BDSUnix“ (BSD), 1.10 unvollständiger Satz zu Berechtigungsstufen, 2.3 „Größer“/„Gesamteffizient“, 2.7 „mit dem Elternprozess zu **zeilen**“ (gemeint: teilen), 2.8 „Betriebssystemem“, 3.3 fehlendes Komma, 4.1 „eine wichtige Aufgaben“, 4.2 „Compilierens“, 5.5 „leistungsfähigerer“, 5.9 fehlendes Hilfsverb, 6.1 „zwischen insbesondere zwischen“, 6.2 „Block-weise“, 6.7 „von Betriebssysteme“, 7.3 „ausführen darf“, 7.5 „generien“, 7.9 „evolvierten“. **Bitte um Entscheidung**: soll ich eindeutige Fälle in einem Folge-Lauf korrigieren (dann als `fixed` protokolliert)?
- **Hinweis Build-Hygiene**: `tools/build.py` löscht weiterhin nicht veraltete Seiten unter `site/pages/` (dieser Lauf wurde manuell bereinigt). Vorschlag: Stale-Cleanup im Folge-Lauf ergänzen.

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