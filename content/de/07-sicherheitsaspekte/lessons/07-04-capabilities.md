---
title: Capabilities
chapter: 07-sicherheitsaspekte
lesson: 07-04-capabilities
order: 4
---
### Capabilities

Capabilities stellen einen alternativen Ansatz zur Zugriffskontrolle dar, der sich von ACLs unterscheidet. Bei diesem Konzept werden die Zugriffsrechte nicht pro Objekt, sondern pro Subjekt (Prozess oder Benutzer) gespeichert. Jeder Prozess verfügt über eine Liste von Capabilities, die seine erlaubten Operationen auf bestimmte Objekte definieren.

Ein wesentlicher Vorteil von Capabilities liegt in ihrer Effizienz bei der Ausführung. Da ein Prozess seine Zugriffsrechte direkt mit sich führt, ist kein zeitaufwändiges Durchsuchen von ACLs erforderlich. Dies kann insbesondere in Systemen mit häufigen Zugriffsüberprüfungen zu erheblichen Performanzverbesserungen führen.

Darüber hinaus unterstützen Capabilities das Prinzip der Kapselung von Prozessen sehr gut. Ein Prozess kann nur auf die Objekte zugreifen, für die er explizit Capabilities besitzt. Dies erleichtert die Implementierung des Prinzips der geringsten Privilegien und kann die Sicherheit des Gesamtsystems erhöhen.

Allerdings bringt der Capability-Ansatz auch Herausforderungen mit sich. Ein wesentlicher Nachteil ist die Schwierigkeit, Zugriffsrechte auf ein bestimmtes Objekt zu entziehen oder zu modifizieren. Da die Rechte dezentral bei den Prozessen gespeichert sind, erfordert eine solche Änderung potenziell das Durchsuchen und Aktualisieren aller Prozesse im System.

Trotz dieser Herausforderungen finden Capabilities in verschiedenen modernen Betriebssystemen und Sicherheitsarchitekturen Anwendung, oft in Kombination mit anderen Zugriffskontrollmechanismen. Sie bieten insbesondere in verteilten Systemen und Mikrokernel-Architekturen interessante Möglichkeiten zur Implementierung feingranularer Zugriffskontrolle.

Die Wahl zwischen ACLs und Capabilities - oder einer Kombination beider Ansätze - hängt von den spezifischen Anforderungen und Charakteristika des jeweiligen Systems ab. Moderne Betriebssysteme tendieren dazu, flexible Frameworks zu implementieren, die verschiedene Zugriffskontrollmechanismen unterstützen und so eine optimale Anpassung an unterschiedliche Sicherheitsanforderungen ermöglichen.

:::quiz{src="07-04-capabilities.quiz.json"}:::
