---
title: Linux-Grundlagen
chapter: 01-einfuehrung
lesson: 01-05-linux-grundlagen
order: 5
---
Linux hat sich seit seiner Entstehung zu einem der wichtigsten und einflussreichsten Betriebssysteme (oder Betriebssystem-*Kern*) der Welt entwickelt. Es bildet nicht nur die Grundlage für eine Vielzahl von Servern und Supercomputern, sondern auch für mobile Geräte (Android) und eingebettete Systeme. In diesem Abschnitt werden wir die Ursprünge von Linux, seine Struktur und die Entwicklungsgemeinschaft betrachten, die es zu dem gemacht hat, was es heute ist.

### Geschichte und Entwicklung von Linux

Die Geschichte von Linux beginnt im Jahr 1991 mit einem jungen finnischen Studenten namens Linus Torvalds. Ursprünglich als Terminal-Emulator konzipiert, entstand Linux aus Torvalds' Wunsch, die Unix-Server der Universität Helsinki von zu Hause aus zu nutzen. Unzufrieden mit den Beschränkungen von MINIX und DOS, begann Torvalds, sein eigenes Betriebssystem zu entwickeln, das zunächst speziell für den Intel 80386 Prozessor ausgelegt war. Eigentlich wollte er zunächst nur einen Terminal-Emulator und einen Treiber für das Diskettenlaufwerk erstellen, merkte aber dann, dass für einen minimalen Betriebssystemkern nicht mehr viel fehlte und machte dann einfach weiter. (Torvalds 2001)

Von Anfang an war Linux als freie Software unter der GNU General Public License[^fn1] (GPLv2) verfügbar. Dies ermöglichte eine schnelle Verbreitung und Weiterentwicklung durch eine wachsende Gemeinschaft von Freiwilligen. Die Ankündigung und frühe Diskussionen über Linux fanden in der Newsgroup `comp.os.minix` statt, was die enge Verbindung zur akademischen und Hacker-Kultur dieser Zeit verdeutlicht. Legendär ist der Zwist zwischen Prof. Tanenbaum, dem Autor des elegant gestalteten MINIX-Microkernels, und Linus Torvalds' Bastelprojekt Linux. Die Zeit hat eindrücklich gezeigt, welcher Ansatz erfolgreicher ist. Dies hat jedoch eher Gründe in der Lizenzierung als in der Technik, da Linux dank GPL frei verfügbar war – im Gegensatz zu MINIX in dieser Zeit.

### Überblick über das Linux-System

Obwohl Linux oft als *Betriebssystem* bezeichnet wird, ist es technisch gesehen nur der Kern. Ein vollständiges Linux-System, oft als *Distribution* bezeichnet, umfasst den Linux-Kernel zusammen mit einer Vielzahl von Anwendungen, Dienstprogrammen und Bibliotheken.

Der Linux-Kernel bildet das Herzstück jedes Linux-Systems. Er ist grundsätzlich monolithisch aufgebaut, was bedeutet, dass er als einzelnes großes Programm im privilegierten Kernelmodus läuft. Dennoch hat er durch die Verwendung von ladbaren Kernelmodulen einige Eigenschaften eines modularen Systems übernommen.

Linux ist kein „echtes“ Unix im rechtlichen Sinne, sondern ein Unix-Klon, der die Funktionalität und das Verhalten von Unix nachahmt. Viele Unix-Varianten waren in den 90er-Jahren des 20. Jahrhunderts noch nicht als *Freie Software* verfügbar, teilweise ist das heute noch nicht der Fall. Linux hat sich jedenfalls zu einem äußerst vielseitigen System entwickelt, das auf nahezu jeder Computerplattform läuft - von eingebetteten Systemen und Smartphones bis hin zu Supercomputern. Selbst auf eher exotischen Computersystemen wie Kaffeemaschinen und Smartcards.

Es gibt eine Vielzahl von Linux-Distributionen, die auf unterschiedliche Bedürfnisse und Anwendungsfälle zugeschnitten sind. Zu den bekanntesten gehören Debian[^fn2] (mit seinen Ablegern Ubuntu und Mint), Red Hat/Fedora[^fn3], SuSE[^fn4] und Arch[^fn5]. Jede Distribution hat ihre eigenen Schwerpunkte und Philosophien, es gibt nicht die eine beste Distribution. Debian legt Wert auf eine freie und gemeinschaftliche Entwicklung und ein sehr stabiles System, Red Hat ist kommerziell getrieben und richtet sich an Firmenkunden wohingegen sich Arch eher an Profis richtet, die gerne die aktuellsten Softwarepakete verwenden und dafür den Mehraufwand und die Einbußen bei Stabilität in Kauf nehmen.

### Linux Kernel Development Community

Eine der damals bemerkenswertesten Aspekte von Linux ist seine Entwicklungsgemeinschaft. Der offene Entwicklungsprozess des Linux-Kernels ist ein Paradebeispiel für erfolgreiche Open-Source-Entwicklung und verteilte Zusammenarbeit und hat insgesamt die Open-Source-Gemeinschaft beflügelt. Auch das Versionsverwaltungssystem Git entstand zunächst für die Entwicklung des Linux-Kernels (Linus Torvalds hatte auch hier seine Finger im Spiel).

Die aktuellen Linux-Quellen sind unter [https://www.kernel.org](https://www.kernel.org) verfügbar und die Kommunikation der Community läuft hauptsächlich über die Linux Kernel Mailing List (lkml). Die Codebase ist in Subsysteme aufgeteilt, wobei jedes Subsystem einen eigenen Maintainer hat. Diese Struktur ist hierarchisch organisiert, mit Linus Torvalds an der Spitze als ultimative Entscheidungsinstanz für Änderungen am Kernel.

Diese Kombination aus technischer Leistungsfähigkeit und gemeinschaftlicher Entwicklung macht Linux zu einem interessanten Studienobjekt für jeden, der sich mit Betriebssystemen beschäftigt. Es verkörpert viele der Prinzipien und Konzepte, die wir hier diskutieren werden, und bietet gleichzeitig praktische Einblicke in die Herausforderungen und Lösungen der modernen Betriebssystementwicklung. Für uns Grund genug, Linux im Verlauf des Dokuments immer wieder als praktisches Beispiel heranzuziehen.

:::info{title="Welche Programmiersprache?"}
Die Frage, in welcher Programmiersprache Betriebssystem-Kerne erstellt werden, kann recht schnell beantwortet werden: Fast immer C, mit etwas Assembler.

Es gibt experimentelle Betriebssysteme, die beispielsweise Java versuchen in den Kernel zu integrieren, allerdings ist die praktische Tauglichkeit hier fraglich. Interessanter sind Ansätze, welche die vergleichsweise neue Programmiersprache Rust verwenden, die recht gut mit C-Modulen kompatibel ist. Linus Torvalds hat angekündigt, Rust-Code im Linux-Kernel zu akzeptieren.
Es steht zu vermuten, dass Rust langfristig die Sprache C als Hauptsprache für die Systementwicklung ablösen wird.
:::

[^fn1]: https://www.gnu.org/licenses/
[^fn2]: https://www.debian.org/
[^fn3]: https://fedoraproject.org/de/
[^fn4]: https://www.suse.com/de-de/
[^fn5]: https://archlinux.org