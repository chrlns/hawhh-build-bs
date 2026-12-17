---
title: Linux Kernel Development Community
chapter: 01-einfuehrung
lesson: 01-14-linux-kernel-development-community
order: 14
---
### Linux Kernel Development Community

Eine der damals bemerkenswertesten Aspekte von Linux ist seine Entwicklungsgemeinschaft. Der offene Entwicklungsprozess des Linux-Kernels ist ein Paradebeispiel für erfolgreiche Open-Source-Entwicklung und verteilte Zusammenarbeit und hat insgesamt die Open-Source-Gemeinschaft beflügelt. Auch das Versionsverwaltungssystem Git entstand zunächst für die Entwicklung des Linux-Kernels (Linus Torvalds hatte auch hier seine Finger im Spiel).

Die aktuellen Linux-Quellen sind unter [https://www.kernel.org](https://www.kernel.org) verfügbar und die Kommunikation der Community läuft hauptsächlich über die Linux Kernel Mailing List (lkml). Die Codebase ist in Subsysteme aufgeteilt, wobei jedes Subsystem einen eigenen Maintainer hat. Diese Struktur ist hierarchisch organisiert, mit Linus Torvalds an der Spitze als ultimative Entscheidungsinstanz für Änderungen am Kernel.

Diese Kombination aus technischer Leistungsfähigkeit und gemeinschaftlicher Entwicklung macht Linux zu einem interessanten Studienobjekt für jeden, der sich mit Betriebssystemen beschäftigt. Es verkörpert viele der Prinzipien und Konzepte, die wir hier diskutieren werden, und bietet gleichzeitig praktische Einblicke in die Herausforderungen und Lösungen der modernen Betriebssystementwicklung. Für uns Grund genug, Linux im Verlauf des Dokuments immer wieder als praktisches Beispiel heranzuziehen.

:::info{title="Welche Programmiersprache?"}
Die Frage, in welcher Programmiersprache Betriebssystem-Kerne erstellt werden, kann recht schnell beantwortet werden: Fast immer C, mit etwas Assembler.

Es gibt experimentelle Betriebssysteme, die beispielsweise Java versuchen in den Kernel zu integrieren, allerdings ist die praktische Tauglichkeit hier fraglich. Interessanter sind Ansätze, welche die vergleichsweise neue Programmiersprache Rust verwenden, die recht gut mit C-Modulen kompatibel ist. Linus Torvalds hat angekündigt, Rust-Code im Linux-Kernel zu akzeptieren.

Es steht zu vermuten, dass Rust langfristig die Sprache C als Hauptsprache für die Systementwicklung ablösen wird.
:::

:::quiz{src="01-14-linux-kernel-development-community.quiz.json"}:::
