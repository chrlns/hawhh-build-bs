---
title: I/O-Scheduling und Optimierung
chapter: 06-eingabeausgabe
lesson: 06-04-io-scheduling
order: 4
---
Die effiziente Verwaltung von Ein- und Ausgabeoperationen ist ein weiterer Aspekt von Betriebssysteme. I/O-Scheduling und Optimierung zielen darauf ab, die Leistung des Gesamtsystems zu verbessern, indem sie die Latenz minimieren, den Durchsatz maximieren und die Ressourcennutzung optimieren.

### Grundlagen des I/O-Schedulings

I/O-Scheduling bezieht sich auf die Reihenfolge, in der Ein- und Ausgabeanforderungen bearbeitet werden. Ein effektiver I/O-Scheduler muss verschiedene, oft konkurrierende Ziele berücksichtigen:

- Minimierung der Suchzeit (bei mechanischen Festplatten)
- Priorisierung zeitkritischer Anfragen
- Fairness zwischen verschiedenen Prozessen
- Maximierung des Gesamtdurchsatzes
- Einhalten von Timing-Bedingungen

### I/O-Scheduling-Algorithmen

Es existieren verschiedene Algorithmen für das I/O-Scheduling, die je nach Anwendungsfall und Hardwareeigenschaften zum Einsatz kommen. Klassische Ansätze sind:

#### First-Come, First-Served (FCFS)

Der einfachste Ansatz bearbeitet Anfragen in der Reihenfolge ihres Eintreffens. Obwohl fair, kann FCFS zu suboptimaler Leistung führen, insbesondere bei mechanischen Festplatten, da es die räumliche Lokalität nicht berücksichtigt.

#### Shortest Seek Time First (SSTF)

Dieser Algorithmus wählt die Anfrage aus, die die kürzeste Suchzeit von der aktuellen Position des Lesekopfes erfordert. SSTF kann den Durchsatz erhöhen, birgt aber die Gefahr der Verhungerung von Anfragen für weit entfernte Sektoren.

#### SCAN (Elevator Algorithm)

Der SCAN-Algorithmus bewegt den Lesekopf in eine Richtung über die Platte und bedient dabei alle Anfragen, bevor er die Richtung umkehrt. Dies reduziert die durchschnittliche Wartezeit und verhindert Verhungerung.

#### C-SCAN (Circular SCAN)

Eine Variation von SCAN, bei der der Lesekopf nach Erreichen des äußersten Tracks direkt zum Anfang zurückkehrt, ohne auf dem Rückweg Anfragen zu bedienen. Dies führt zu einer gleichmäßigeren Wartezeit für alle Tracks.

### Optimierungstechniken

Neben dem Scheduling gibt es weitere Techniken zur Optimierung der I/O-Leistung:

#### Caching und Buffering

Durch das Zwischenspeichern häufig zugegriffener Daten im Hauptspeicher können wiederholte Zugriffe auf langsamere Speichermedien vermieden werden. Der Linux-Kernel verwendet beispielsweise einen Cache, um Dateiinhalte und Metadaten im RAM vorzuhalten.

#### Read-Ahead und Write-Back

Read-Ahead-Techniken antizipieren zukünftige Lesezugriffe und laden Daten proaktiv in den Cache. Write-Back verzögert das Schreiben auf die Festplatte, um mehrere Schreibvorgänge zu bündeln und die Anzahl der physischen I/O-Operationen zu reduzieren.

#### I/O-Merging und Sorting

Benachbarte oder überlappende I/O-Anfragen können zusammengefasst werden, um die Anzahl der physischen Zugriffe zu reduzieren. Sorting ordnet die Anfragen nach ihrer physischen Position auf dem Speichermedium, um die Suchzeit zu minimieren.

### Linux I/O-Scheduler

Der Linux-Kernel bietet mehrere I/O-Scheduler, die je nach Workload und Hardwareeigenschaften ausgewählt werden können:

- CFQ (Completely Fair Queuing): Teilt die verfügbare I/O-Bandbreite fair zwischen allen Prozessen auf.
- Deadline: Garantiert eine maximale Latenz für Lese- und Schreibanfragen.
- NOOP: Ein einfacher FIFO-Scheduler, der hauptsächlich für Solid-State-Drives (SSDs) verwendet wird.

Die Wahl des optimalen Schedulers hängt von Faktoren wie der Art des Speichermediums, der Workload-Charakteristik und den Anforderungen der Anwendungen ab.

### Weitere Herausforderungen

Mit dem Aufkommen von Solid-State-Drives (SSDs) und Non-Volatile Memory Express (NVMe) haben sich die Anforderungen an I/O-Scheduling und Optimierung verändert. Diese Speichermedien bieten wesentlich geringere Latenzzeiten und höhere Parallelität als herkömmliche Festplatten, was zu einer Neubewertung traditioneller Scheduling-Algorithmen geführt hat.