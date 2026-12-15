---
title: Betriebssystem-Strukturen
chapter: 01-einfuehrung
lesson: 01-04-strukturen
order: 4
---
Die Struktur eines Betriebssystems bestimmt maßgeblich seine Leistungsfähigkeit, Flexibilität, Sicherheit und Wartbarkeit. Im Laufe der Entwicklung von Betriebssystemen haben sich verschiedene Ansätze herausgebildet, jeder mit spezifischen Vor- und Nachteilen. In diesem Abschnitt werden wir die wichtigsten Betriebssystem-Strukturen untersuchen und ihre Eigenschaften vergleichen.

### Monolithische Systeme

Monolithische Systeme stellen den traditionellen Ansatz der Betriebssystem-Architektur dar. In dieser Struktur läuft das gesamte Betriebssystem als „ein Programm“ im Kernelmodus. Alle Funktionen des Betriebssystems sind eng miteinander verwoben und teilen sich einen gemeinsamen Adressraum. Dies führt zu einer sehr effizienten Kommunikation zwischen den verschiedenen Teilen des Systems, da Funktionsaufrufe direkt und ohne Overhead erfolgen können. Technisch sind alle Teile des Kernels in ein Programm gelinkt.

Frühe Versionen von Unix und der Linux-Kernel (obwohl der moderne Linux-Kernel als hybrider Kernel betrachtet werden kann) sind Beispiele für monolithische Systeme. Der Hauptvorteil dieser Struktur liegt in ihrer Leistungsfähigkeit, da der direkte Zugriff auf Hardwareressourcen und die enge Integration aller Komponenten eine schnelle Ausführung ermöglichen.

Allerdings bringt diese Struktur auch erhebliche Nachteile mit sich. Die Komplexität und die vielfältigen Abhängigkeiten zwischen den Funktionen machen monolithische Systeme schwer zu warten und zu erweitern. Ein Fehler in einem Teil des Systems kann potenziell das gesamte System zum Absturz bringen, was die Stabilität und Zuverlässigkeit beeinträchtigt.

### Mikrokerne

Als Reaktion auf die Nachteile monolithischer Systeme entwickelte sich der Mikrokernel-Ansatz. Bei dieser Struktur enthält der Kernel nur die minimal notwendigen Funktionen, während der Großteil der Betriebssystemdienste in den Benutzermodus ausgelagert wird.

Der Mikrokernel ist typischerweise für grundlegende Aufgaben wie die Prozessverwaltung, einfache Interprozesskommunikation und grundlegende Speicherverwaltung zuständig. Andere Dienste wie Dateisysteme, Gerätetreiber und Netzwerkprotokolle laufen als separate Prozesse im Benutzermodus (oder in einem Modus mit reduzierten Rechten, etwa Ring 1/2 bei der x86-Architektur).

Diese modulare Struktur bietet mehrere Vorteile. Sie verbessert die Systemstabilität, da ein Fehler in einem Dienst nicht zwangsläufig das gesamte System beeinträchtigt. Beispielsweise kann ein abgestürzter Dienst vom Kernel einfach neu gestartet werden. Dienste laufen separiert, ein Zugriff von einem Dienst auf einen anderen ist nur über definierte Schnittstellen möglich. Zudem erleichtert die modulare Struktur die Erweiterbarkeit und Wartbarkeit des Systems, da Komponenten leichter ausgetauscht oder aktualisiert werden können.

Der Preis für diese Flexibilität ist jedoch im Vergleich zum monolithischen Kern oft eine geringere Leistung aufgrund des Overheads durch häufige Kontextwechsel (also den Wechsel zwischen laufenden Programmen) und Interprozesskommunikation (Kommunikation zwischen laufenden Programmen). Der Wechsel zwischen unterschiedlichen Berechtigungsstufe der, z. B. zwischen Ring 0 und Ring 3, war bei alten Prozessorarchitekturen aus Performancesicht ungünstig, da in vielen Fällen bei diesen Wechseln Caches invalidiert werden mussten, damit nicht versehentlich Daten von einer Berechtigungsstufe in einer anderen sichtbar waren. Dies ist durch das Markieren (Taggen) der Cache-Lines heute in der Regel nicht mehr notwendig (ARM 2009).

Bekannte Beispiele für Mikrokernel-Systeme sind MINIX[^fn1] oder GNU Hurd[^fn2].

### Client-Server-Modell

Das Client-Server-Modell erweitert das Mikrokernel-Konzept und ist besonders für verteilte Systeme und große Cluster-Rechner geeignet. In dieser Struktur basiert das System auf einem Mikrokernel, aber Dienste können über ein Netzwerk bereitgestellt werden.

Diese Architektur ermöglicht eine hohe Skalierbarkeit und Flexibilität, da Dienste dynamisch hinzugefügt oder entfernt werden können und sogar über mehrere physische Maschinen verteilt sein können. Es eignet sich besonders gut für Anwendungen in verteilten Umgebungen und Cloud-Computing-Szenarien.

Die Herausforderungen bei diesem Modell liegen in der Komplexität der Kommunikation und Synchronisation zwischen den verteilten Komponenten sowie in definitiv höheren Latenzen bei der Netzwerkkommunikation.

### Virtuelle Maschinen

Virtuelle Maschinen bieten eine Abstraktionsebene über der physischen Hardware und ermöglichen das gleichzeitige Ausführen mehrerer Betriebssysteme auf einem physischen Host. Ein Hypervisor (oder Virtual Machine Monitor) verwaltet die Ressourcenzuteilung zwischen den verschiedenen virtuellen Maschinen.

Dieser Ansatz bietet erhebliche Vorteile in Bezug auf Isolation und Ressourcennutzung. Verschiedene Betriebssysteme können nebeneinander auf derselben Hardware laufen, ohne sich gegenseitig zu beeinflussen. Dies ist besonders nützlich in Serverumgebungen, wo es eine effiziente Konsolidierung von Ressourcen ermöglicht.

Die Herausforderungen bei virtuellen Maschinen liegen im Overhead durch die zusätzliche Abstraktionsschicht und in der komplexen Ressourcenverwaltung und dem Scheduling durch den Hypervisor. Wir werden uns dem Thema Virtualisierung in [Kapitel 8: Virtualisierung](../../pages/08-virtualisierung/08-01-vorteile.html) widmen.

### Hybride Ansätze

In der Praxis verwenden viele moderne Betriebssysteme hybride Ansätze, die Eigenschaften verschiedener Strukturen kombinieren. Der Linux-Kernel beispielsweise, obwohl ursprünglich monolithisch konzipiert, hat durch die Einführung von ladbaren Kernelmodulen einige Eigenschaften eines modularen Systems übernommen.

Windows NT und macOS (Darwin) sind weitere Beispiele für hybride Kernel, die versuchen, die Vorteile verschiedener Ansätze zu nutzen. Sie kombinieren einen kleinen Kernel mit zusätzlichen Diensten, die teilweise im Kernelmodus und teilweise im Benutzermodus laufen.

Diese hybriden Ansätze streben einen Kompromiss zwischen Leistung, Flexibilität und Wartbarkeit an. Sie erlauben es, die Vorteile verschiedener Strukturen zu nutzen und gleichzeitig ihre jeweiligen Nachteile zu minimieren.

Die Wahl der Betriebssystem-Struktur hängt von verschiedenen Faktoren ab, einschließlich der Zielplattform, der Leistungsanforderungen und der gewünschten Flexibilität. Jeder Ansatz hat seine spezifischen Stärken und Schwächen.
Ein Betriebssystem für ein fest definiertes Computersystem, z. B. ein embedded design, vielleicht mit geringen Ressourcen, wird mit einem fest definierten monolithischen Kern möglicherweise sinnvoller betrieben als mit einem flexiblen, aber komplexeren Microkernel.

[^fn1]: https://www.minix3.org/
[^fn2]: https://www.gnu.org/software/hurd/