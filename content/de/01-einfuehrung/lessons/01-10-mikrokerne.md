---
title: Mikrokerne
chapter: 01-einfuehrung
lesson: 01-10-mikrokerne
order: 10
---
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


[^fn1]: https://www.minix3.org/
[^fn2]: https://www.gnu.org/software/hurd/

:::quiz{src="01-10-mikrokerne.quiz.json"}:::
