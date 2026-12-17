---
title: Dateioperationen und Verzeichnisoperationen
chapter: 05-dateisysteme
lesson: 05-02-dateioperationen-und-verzeichnisoperationen
order: 2
---
### Dateioperationen und Verzeichnisoperationen

Betriebssysteme stellen eine Reihe von Operationen zur Verfügung, um mit Dateien und Verzeichnissen zu interagieren.

Zu den grundlegenden Dateioperationen gehören das Erstellen (`create`), Löschen (`remove`), Öffnen (`open`), Schließen (`close`), Lesen (`read`), Schreiben (`write`), Anhängen (`append`) und das Setzen der Lese-/Schreibposition (`seek`). Darüber hinaus können Attribute gelesen und gesetzt, Dateien umbenannt und symbolische oder direkte Verweise (Links) erstellt werden. Diese Operationen stehen typischerweise als Systemaufrufe zur Verfügung.

POSIX-kompatible Systeme bieten standardisierte Funktionen wie `open()`, `close()`, `read()`, `write()` und `fcntl()` an. Diese Funktionen arbeiten typischerweise synchron (blockierend), können aber in erweiterten Implementierungen auch asynchron ausgeführt werden.

Eine besondere Form des Dateizugriffs stellen Memory Mapped Files dar, bei denen Dateien direkt in den virtuellen Speicher eingeblendet werden, was einen parallelen und wahlfreien Zugriff mehrerer Prozesse ermöglicht. Zudem können auf diese Weise sehr große Dateien geöffnet und bearbeitet werden, die ansonsten nicht in den Arbeitsspeicher passen würden.

Verzeichnisoperationen umfassen das Erstellen (`mkdir`), Löschen (`rmdir`), Öffnen (`opendir`), Schließen (`closedir`) und Lesen (`readdir`) von Verzeichnissen. Diese speziellen Operationen ergänzen die allgemeinen Dateioperationen, da Verzeichnisse letztlich auch als spezielle Dateien betrachtet werden können.

:::quiz{src="05-02-dateioperationen-und-verzeichnisoperationen.quiz.json"}:::
