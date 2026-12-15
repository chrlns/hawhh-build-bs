# Konversionsspezifikation: LaTeX-Skript → Markdown-Subset

Verbindlich für alle Konversionsläufe (Kapitel-Konversion, Übersetzungen).
Ziel: `content/de/<kapitel>/lessons/<lektion>.md` aus den LaTeX-Quellen unter
`materials/Skript/Betriebssysteme/`.

## Grundregeln

1. **Treue:** Der deutschen Quelle folgt der Wortlaut. Nicht zusammenfassen,
   nicht umformulieren, nicht übersetzen. Erlaubt sind nur strukturelle
   Anpassungen und das Entfernen von LaTeX-Markup.
2. **Eine Lektion pro Datei**, eine Datei pro `\section`. Der
   Kapitelanfang-Text (zwischen `\chapter{...}` und der ersten `\section{...}`)
   wird der **ersten Lektion** vorangestellt, überschrieben mit `## Überblick`.
3. **Keine erfundenen Inhalte.** Was in der Quelle fehlt (z. B. `\TODO`),
   wird als `*[in Arbeit]*` markiert, nicht ergänzt.
4. **Nur diese Dateien schreiben.** Keine anderen Dateien ändern, keinen Build
   ausführen, nichts committen.

## Dateiformat

Jede Lektionsdatei beginnt mit Frontmatter:

```
---
title: <Titel der Section, ohne Markup>
chapter: <Kapitel-ID, z. B. 02-prozesse>
lesson: <Lektions-ID, exakt wie in der Tabelle unten>
order: <fortlaufende Nummer innerhalb des Kapitels, 1-basiert>
---
```

Danach folgt der Rumpf. **Kein `# H1` im Rumpf** — der Seitentitel kommt aus
dem Frontmatter.

## Überschriften-Mapping

| LaTeX | Markdown-Subset |
|---|---|
| `\chapter{X}` | Kapiteltitel (steht in chapter.json, nicht in der Lektion) |
| `\section{X}` | Beginn einer neuen Lektionsdatei (Titel → Frontmatter) |
| `\subsection{X}` | `### X` |
| `\subsubsection{X}` | `#### X` |

In Überschriften kein Inline-Markup (`**`, `*`, `` ` ``) verwenden.

## Inline-Markup-Mapping

| LaTeX | Markdown-Subset |
|---|---|
| `\textbf{X}` | `**X**` |
| `\emph{X}`, `\en{X}` | `*X*` (englische Fachbegriffe likewise) |
| `\texttt{X}` | `` `X` `` |
| `\tech{X}` | `X` (plain) |
| `\enquote{X}` | „X“ |
| `\gls{X}`, `\glspl{X}` | `X` (Term plain; Akronyme schon ausgeschrieben) |
| `\index{X}` | entfällt |
| `\label{...}` | entfällt |
| `\url{U}` | `[U](U)` |
| `\footnote{T}` | Referenz `[^fnN]` im Fließtext; Definition `[^fnN]: T` am Dateiende (N durchlaufend pro Datei) |
| `\FloatBarrier` | entfällt |
| `%`-Kommentare | entfallen |
| `\TODO` | `*[in Arbeit]*` |
| `$...$`, `$$...$$` | unverändert übernehmen (der Build rendert eine Minimal-Menge: `^{...}`, `_{...}`, `\frac{}{}`, griechische Buchstaben, `≤ ≥ ≠ × · →` usw.) |

## Zitate

`\citep[...]{key}` und `\cite{key}` werden als Klammerverweis mit Kurzform
ersetzt; optionale Seitenangaben (`[S. 4ff]`) bleiben erhalten:

| BibTeX-Key | Kurzform |
|---|---|
| `Tanenbaum1995` | Tanenbaum 1995 |
| `Tanenbaum2006` | Tanenbaum/Woodhull 2006 |
| `mandl2020` | Mandl 2020 |
| `silberschatz2018` | Silberschatz et al. 2018 |
| `torvalds2001` | Torvalds 2001 |
| `coffman1971` | Coffman/Elphick/Shoshani 1971 |
| `wolpermacready1997` | Wolpert/Macready 1997 |
| `ARM1176JZFS_TRM` | ARM 2009 |

Beispiel: `\citep[S. 4ff]{Tanenbaum2006}` → `(Tanenbaum/Woodhull 2006, S. 4 ff.)`
Einzelner Verweis ohne Textbezug darf auch am Satzende stehen: `... (ARM 2009).`

## Querverweise

- `\ref{chap:X}` / `\vref{chap:X}` (andere Kapitel): als Link auf die
  erste Lektion des Zielpunkts, z. B.
  `[Sicherheitsaspekte](../../pages/07-sicherheitsaspekte/07-01-bedrohungen-grundlagen.html)`
  — Pfad relativ von `pages/<eigenes-kapitel>/` aus. Nur auf Lektions-IDs
  verlinken, die in der Tabelle unten existieren; sonst nur Kapitelname als
  Text.
- `\ref{fig:...}`, `\ref{tab:...}`, `\ref{sec:...}` innerhalb derselben oder
  einer anderen Lektion: durch den Namen des Ziels ersetzen, z. B.
  `(siehe Abbildung ENIAC)` — ohne kaputte Anker.

## Listen

- `itemize` → `- `
- `enumerate` → `1. ` ( fortlaufende Nummerierung, `label=`-Optionen entfallen)
- Verschachtelung mit 2 Leerzeichen Einrückung.
- Listenpunkte dürfen Absätze, Code und Boxen enthalten (dann einrücken).

## Code und Bildschirmausgaben

`\begin{verbatim} ... \end{verbatim}` → fenced Code-Block:

````
```
<Inhalt unverändert, incl. Umlaute und Leerzeichen>
```
````

Sprach-Tag nur, wenn eindeutig: `c`, `java`, `shell`, `xml`. Pseudocode
bleibt ohne Tag. `lstlisting`/`algorithm`-Umgebungen werden ebenfalls als
Code-Block mit Überschrift davor gesetzt, z. B.
`### Algorithmus: Banker-Algorithmus` (falls eine solche Überschrift fehlt
und der Algorithmus benannt ist).

## Textkästen

| LaTeX | Markdown-Subset |
|---|---|
| `\begin{implementierungsbox}{T} ... \end{implementierungsbox}` | `:::info{title="T"}` … `:::` |
| `\begin{anwendungsbox}{T} ... \end{anwendungsbox}` | `:::try{title="T"}` … `:::` |

Inhalt der Boxen ist Markdown (Absätze, Listen, Code). Leerzeilen innerhalb
der Box sind erlaubt.

## Bilder

`\begin{figure} ... \includegraphics[...]{images/NAME} ... \caption{C} ... \end{figure}`
wird zu:

```
:::image{src="images/NAME" alt="C" caption="C"}:::
```

Wichtig: Die Bilddateien fehlen aktuell im materials-Submodule. Der Marker
bleibt trotzdem vollständig stehen (mit `alt` und `caption` aus der Quelle),
damit der Build beim Erscheinen der Dateien automatisch scharf schaltet.
`\floatdescription{...}` dem `caption`-Attribut voranstellen, falls vorhanden.

## Videos/Audio

Derzeit keine in den Quellen. Schema für später:
`:::video{src="assets/media/NAME.mp4" caption="..."}:::`,
`:::audio{src="..." caption="..."}:::`.

## Übungen

Die Section „Übungen und Aufgaben“ wird als eigene Lektion konvertiert
(`*-uebungen`), die Listen werden zu nummerierten Listen. Keine Antworten
erfinden. Wo die Quelle selbst `%`-Kommentare mit Schwierigkeitsstufen
(Leicht/Mittel/Schwer/Komplex) enthält, dürfen diese als Zwischenüberschriften
(`### Leicht` usw.) übernommen werden.

## Vollständige Kapitel- und Lektions-Tabelle

| Kapitel-ID | Kapitel | Lektions-IDs (Reihenfolge = `order`) |
|---|---|---|
| `01-einfuehrung` | 1. Einführung | `01-01-was-ist-ein-betriebssystem`, `01-02-geschichte`, `01-03-konzepte`, `01-04-strukturen`, `01-05-linux-grundlagen`, `01-06-uebungen` |
| `02-prozesse` | 2. Prozesse | `02-01-prozessmodell`, `02-02-prozessverwaltung`, `02-03-threads`, `02-04-implementierung`, `02-05-prozess-scheduling`, `02-06-multiprozessor-scheduling`, `02-07-cfs`, `02-08-echtzeit-scheduling`, `02-09-uebungen` |
| `03-synchronisation` | 3. Synchronisation und Deadlocks | `03-01-grundlagen`, `03-02-aktives-warten`, `03-03-semaphore`, `03-04-barrieren`, `03-05-monitore`, `03-06-message-passing`, `03-07-posix-synchronisation`, `03-08-windows-synchronisation`, `03-09-deadlocks`, `03-10-uebungen` |
| `04-speicherverwaltung` | 4. Speicherverwaltung | `04-01-grundlagen`, `04-02-virtueller-speicher`, `04-03-uebungen` |
| `05-dateisysteme` | 5. Dateisysteme | `05-01-grundlagen`, `05-02-implementierung`, `05-03-geteilte-dateien`, `05-04-dateisystem-beispiele`, `05-05-zuverlaessigkeit`, `05-06-uebungen` |
| `06-eingabeausgabe` | 6. Input/Output | `06-01-io-hardware`, `06-02-io-software`, `06-03-hardware-komponenten`, `06-04-io-scheduling`, `06-05-uebungen` |
| `07-sicherheitsaspekte` | 7. Sicherheitsaspekte | `07-01-bedrohungen-grundlagen`, `07-02-zugriffskontrolle`, `07-03-authentifizierung`, `07-04-sicherheitsluecken`, `07-05-uebungen` |
| `08-virtualisierung` | 8. Virtualisierung | `08-01-vorteile`, `08-02-typen`, `08-03-bausteine`, `08-04-beispiele`, `08-05-zusammenfassung`, `08-06-uebungen` |
| `09-schluss` | 9. Schlussbemerkungen | `09-01-schlussbemerkungen` |
| `99-anhang` | Anhang | `99-01-kurseinfuehrung-c` |

Abweichungen von dieser Tabelle (z. B. fehlende oder zusätzliche Sections in
der Quelle) sind erlaubt, dann aber: neue IDs nach demselben Muster
`<kapitel>-<nummer>-<slug>` bilden, `order` lückenlos fortlaufen lassen und
die Abweichung im Rückmeldebericht nennen.

## Mini-Beispiel

```
---
title: Was ist ein Betriebssystem?
chapter: 01-einfuehrung
lesson: 01-01-was-ist-ein-betriebssystem
order: 1
---
## Überblick

Betriebssysteme bilden das Fundament moderner Computersysteme …

### Definition und Aufgaben

Ein Betriebssystem ist eine komplexe Software …

- Initialisierung und Verwaltung der Hardwareressourcen
- Bereitstellung einer einheitlichen Schnittstelle

:::info{title="Kernel-Modus und User-Modus"}
Das Umschalten zwischen Kernel-Modus und User-Modus ist Aufgabe des Kerns.
:::

```
c
int main() {
    return 0;
}
```

:::image{src="images/ENIAC1.jpeg" alt="ENIAC" caption="ENIAC auf einem Bild der US-Armee"}:::

[^fn1]: https://de.wikipedia.org/wiki/ENIAC
```