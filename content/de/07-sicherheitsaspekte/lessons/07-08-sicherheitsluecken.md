---
title: Ausnutzen von Sicherheitslücken
chapter: 07-sicherheitsaspekte
lesson: 07-08-sicherheitsluecken
order: 8
---
Das Ausnutzen von Sicherheitslücken in Betriebssystemen und Anwendungen stellt eine ernsthafte Bedrohung für die Integrität und Sicherheit von Computersystemen dar. In diesem Abschnitt werden verschiedene Techniken zur Ausnutzung von Schwachstellen sowie Gegenmaßnahmen diskutiert, die in modernen Betriebssystemen implementiert sind.

### Pufferüberlaufangriffe

Pufferüberlaufangriffe gehören zu den klassischen Techniken, um Sicherheitslücken in Softwaresystemen auszunutzen. Bei dieser Art von Angriff wird mehr Daten in einen Puffer geschrieben, als dieser aufnehmen kann, wodurch angrenzende Speicherbereiche überschrieben werden. Dies kann dazu führen, dass der Angreifer den Kontrollfluss des Programms manipuliert und eigenen Code zur Ausführung bringt.

Ein typisches Beispiel für einen Pufferüberlauf ist die Verwendung von unsicheren Funktionen wie `strcpy` in C, die keine Überprüfung der Puffergröße vornehmen. Durch gezielte Überschreibung des Rücksprungzeigers auf dem Stack kann ein Angreifer die Programmausführung an eine beliebige Adresse umleiten, typischerweise zu eingeschleustem Schadcode.

### Datenausführungsschutz und Return-to-libc

Als Reaktion auf Pufferüberlaufangriffe wurde der Datenausführungsschutz (Data Execution Prevention, DEP) eingeführt. Moderne CPUs unterstützen dies durch das NX-Bit (No-eXecute), welches verhindert, dass Daten in Nicht-Code-Segmenten ausgeführt werden können. Dies macht es für Angreifer schwieriger, eingeschleusten Code direkt auszuführen.

Als Antwort auf diese Schutzmaßnahme entwickelten Angreifer die „Return-to-libc“-Technik. Anstatt eigenen Code einzuschleusen, wird der Rücksprung so manipuliert, dass er auf eine bereits im Speicher vorhandene Bibliotheksfunktion zeigt. Ein häufiges Ziel ist die `system()`-Funktion in der C-Standardbibliothek, die es ermöglicht, beliebige Shellbefehle auszuführen.

### Code-Reuse-Angriffe

Code-Reuse-Angriffe, wie Return-Oriented Programming (ROP), stellen eine Weiterentwicklung des Return-to-libc-Ansatzes dar. Bei dieser Technik sucht der Angreifer nach kurzen Codesequenzen (sogenannten *Gadgets*) im vorhandenen Programmcode, die mit einem Rücksprungbefehl enden. Durch geschickte Verkettung dieser Gadgets kann komplexes Verhalten erzeugt werden, ohne eigenen Code einzuschleusen.

Diese Art von Angriff ist besonders effektiv gegen Systeme mit aktiviertem Datenausführungsschutz, da nur bereits vorhandener, ausführbarer Code verwendet wird.

### Address Space Layout Randomization (ASLR)

Um Code-Reuse-Angriffe zu erschweren, wurde die Address Space Layout Randomization (ASLR) eingeführt. ASLR randomisiert die Speicheradressen von Programmsegmenten und Bibliotheken bei jedem Programmstart. Dies macht es für Angreifer schwieriger, die genauen Adressen von Funktionen oder Gadgets vorherzusagen.

Während ASLR die Sicherheit erheblich verbessert, ist es nicht unüberwindbar. Angreifer haben Techniken entwickelt, um ASLR zu umgehen, beispielsweise durch das Ausnutzen von Speicherlecks oder durch wiederholte Angriffe, die auf statistische Wahrscheinlichkeiten setzen.

### Angriffe ohne Kontrollflussänderung

Nicht alle Angriffe zielen darauf ab, den Kontrollfluss eines Programms zu verändern. Manche Angriffe manipulieren stattdessen Datenwerte, um das Verhalten des Programms zu beeinflussen oder sensible Informationen zu extrahieren. Diese Art von Angriffen, oft als „Data-Only Attacks“ bezeichnet, sind besonders schwer zu erkennen und zu verhindern, da sie keine offensichtlichen Anomalien im Programmablauf verursachen.

:::quiz{src="07-08-sicherheitsluecken.quiz.json"}:::
