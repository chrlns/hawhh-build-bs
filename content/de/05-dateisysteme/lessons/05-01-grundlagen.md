---
title: Grundlagen
chapter: 05-dateisysteme
lesson: 05-01-grundlagen
order: 1
---
## Überblick

Dateisysteme stellen die Schnittstelle zwischen der abstrakten Konzeption von Daten in Anwendungsprogrammen und der physischen Speicherung auf Datenträgern dar. Sie ermöglichen die effiziente Organisation, Speicherung und den Zugriff auf Daten, wobei sie gleichzeitig die Komplexität der zugrunde liegenden Hardwarestrukturen vor dem Benutzer und den Anwendungen verbergen.

In diesem Kapitel werden wir die grundlegenden Konzepte und Implementierungstechniken von Dateisystemen eingehend untersuchen. Wir beginnen mit einer Betrachtung der elementaren Bausteine - Dateien und Verzeichnisse - und der Operationen, die auf ihnen ausgeführt werden können. Anschließend widmen wir uns den verschiedenen Methoden zur Organisation von Daten auf Speichermedien, einschließlich der Konzepte von zusammenhängender Belegung, verketteten Listen und indexbasierten Strukturen wie I-Nodes.

Ein besonderer Fokus liegt auf der Implementierung von (einfachen) Dateisystemen, an denen wir Grundprinzipien und Eigenschaften untersuchen, beispielsweise das Layout typischer Dateisysteme, die Bedeutung der Blockgröße und die Rolle des Master Boot Records und von Partitionen.

Zur Veranschaulichung der theoretischen Konzepte werden wir zwei konkrete Beispiele für Dateisysteme detailliert betrachten: das historisch bedeutsame UNIX-V7-Dateisystem und das etwas modernere (inzwischen aber auch alte) Linux ext2-Dateisystem. Diese Beispiele werden uns helfen, die praktische Umsetzung der diskutierten Prinzipien zu verstehen.

Abschließend befassen wir uns mit der Frage der Zuverlässigkeit von Dateisystemen. Wir untersuchen Methoden zur Konsistenzprüfung und -wiederherstellung, insbesondere das fsck-Tool, und diskutieren, wie Dateisysteme mit potenziellen Inkonsistenzen umgehen, die durch Systemabstürze oder Hardwarefehler entstehen können.

### Dateien und Verzeichnisse

Dateisysteme bilden die Grundlage für die persistente Speicherung von Daten in modernen Betriebssystemen. Sie organisieren Informationen in Form von Dateien, die als logische Einheiten von Daten betrachtet werden können. Dateien dienen sowohl als Datenquelle für Anwendungen als auch als langfristiger Speicher für Applikationsdaten. Um eine effiziente Verwaltung zu ermöglichen, werden Dateien in Verzeichnissen organisiert, die eine hierarchische Struktur bilden.

Ein Verzeichnis, auch als „Directory“ oder Ordner bezeichnet, erfüllt mehrere wichtige Funktionen. Es stellt eine Abbildung zwischen Dateinamen und den entsprechenden Dateien her und enthält eine Liste aller Dateinamen sowie zugehörige Verwaltungsinformationen. Zu diesen Informationen gehören typischerweise Attribute Größe, Speicherdatum, Status, eventuell Dateityp sowie Besitz- und Zugriffsrechte. Verzeichnisse selbst sind ebenfalls spezielle Dateien, die in den meisten Dateisystemen Teil einer hierarchischen Baumstruktur sind.

Die Benennung von Dateien folgt in der Regel einem Schema, bei dem ein Dateiname aus einem Namen und einer Endung besteht, wobei dies nicht zwingend erforderlich ist. Zur genaueren Identifizierung des Dateityps werden häufig MIME-Types verwendet. Dateien können verschiedene Typen aufweisen, wobei die grundlegendste Form ein Strom von Bytes ist.

In UNIX-Betriebssystemen sind spezielle Gerätedateien auch eine verbreitete Form, um Hardware im Benutzermodus verfügbar zu machen, beispielsweise sind Datenträger wie Festplatten auch als *eine* Datei zugreifbar. In Kapitel [Input/Output](../../pages/06-eingabeausgabe/06-01-io-hardware.html) wird näher auf diesen Aspekt eingegangen.

:::quiz{src="05-01-grundlagen.quiz.json"}:::
