---
title: Gemeinsam genutzte Dateien
chapter: 05-dateisysteme
lesson: 05-03-geteilte-dateien
order: 3
---
Die gemeinsame Nutzung von Dateien durch mehrere Benutzer oder Prozesse ist ein wichtiger Aspekt der Dateisystemfunktionalität. Dies wird durch verschiedene Mechanismen wie *Hard Links* und *Soft Links* sowie virtuelle Dateisysteme ermöglicht.

### Hard Links und Soft Links

Links sind ein Konzept in Unix-basierten Dateisystemen, das es ermöglicht, auf eine Datei unter verschiedenen Namen oder von verschiedenen Orten im Dateisystem zuzugreifen. Es gibt zwei Hauptarten von Links: Hard Links und Soft Links (auch als symbolische Links bekannt).

Hard Links stellen direkte Verweise auf die physischen Daten einer Datei dar. Technisch gesehen ist ein Hard Link ein zusätzlicher Verzeichniseintrag, der auf denselben I-Node wie die Originaldatei zeigt. Dies bedeutet, dass mehrere Dateinamen tatsächlich dieselbe Datei repräsentieren können. Hard Links haben einige wichtige Eigenschaften:

- Sie können nur innerhalb desselben Dateisystems erstellt werden.
- Die Originaldatei bleibt bestehen, solange mindestens ein Hard Link auf sie verweist.
- Änderungen an der Datei über einen Hard Link sind sofort für alle anderen Hard Links sichtbar.
- Hard Links können nicht auf Verzeichnisse verweisen.

Soft Links hingegen sind eigenständige Dateien, die lediglich den Pfad zu einer anderen Datei oder einem Verzeichnis enthalten. Sie ähneln in ihrer Funktionsweise den Verknüpfungen in Windows-Systemen. Soft Links bieten mehr Flexibilität:

- Sie können über Dateisystemgrenzen hinweg erstellt werden.
- Sie können auf Verzeichnisse verweisen.
- Wenn die Zieldatei gelöscht wird, wird der Soft Link ungültig („dangling link").

Die Erstellung von Links erfolgt in Unix-Systemen über den `ln` Befehl. Ein Hard Link wird mit `ln datei1 linkdateiname1` erstellt, während ein Soft Link mit `ln -s datei1 linkdateiname1` erzeugt wird.

Die Verwendung von Links bietet mehrere Vorteile:

- Effiziente Speichernutzung, da mehrere Verweise auf dieselben Daten möglich sind.
- Flexibilität in der Organisation von Dateien und Verzeichnissen.
- Möglichkeit, Dateien an mehreren Stellen im Dateisystem verfügbar zu machen, ohne sie zu duplizieren.

### Virtuelle Dateisysteme

Virtuelle Dateisysteme (VFS) stellen eine Abstraktionsschicht zwischen der Anwendungssoftware und den verschiedenen Implementierungen von Dateisystemen dar. Sie bieten eine einheitliche Schnittstelle für den Zugriff auf unterschiedliche Dateisystemtypen, sowohl lokale als auch netzwerkbasierte.

Das Konzept des VFS ermöglicht es Betriebssystemen, mehrere Dateisystemtypen gleichzeitig zu unterstützen, ohne dass Anwendungen spezifisch für jedes Dateisystem entwickelt werden müssen. Dies wird durch die Definition einer gemeinsamen Abstraktionsebene erreicht, die grundlegende Operationen wie Öffnen, Lesen, Schreiben und Schließen von Dateien standardisiert.

In Linux beispielsweise implementiert das VFS eine Reihe von Datenstrukturen und Funktionen, die von allen spezifischen Dateisystemen implementiert werden müssen. Dazu gehören:

- Superblock-Operationen: Verwaltung des gesamten Dateisystems
- I-Node-Operationen: Verwaltung einzelner Dateien
- Datei-Operationen: Handhabung von geöffneten Dateien
- Dentry-Operationen: Verwaltung von Verzeichniseinträgen

Das VFS ermöglicht es, verschiedene Dateisysteme nahtlos in das Betriebssystem zu integrieren. Wenn ein Dateisystem eingebunden („gemountet") wird, registriert es seine spezifischen Implementierungen der VFS-Operationen. Anwendungen können dann über die einheitliche VFS-Schnittstelle auf Dateien zugreifen, unabhängig davon, ob es sich um ein lokales ext4-Dateisystem, ein Netzwerk-Dateisystem wie NFS oder ein spezielles Dateisystem wie procfs handelt.

Die Vorteile des VFS-Konzepts sind vielfältig:

- Konsistente Behandlung von Dateien und Verzeichnissen über verschiedene Dateisystemtypen hinweg
- Möglichkeit, spezielle Dateisysteme für bestimmte Zwecke zu implementieren (z.B. procfs für Prozessinformationen)
- Erleichterte Entwicklung neuer Dateisysteme
- Vereinfachte Integration von Netzwerk-Dateisystemen