---
title: Zugriffskontrolle und Ressourcenverwaltung
chapter: 07-sicherheitsaspekte
lesson: 07-02-zugriffskontrolle
order: 2
---
Die effektive Kontrolle des Zugriffs auf Ressourcen und deren Verwaltung sind fundamentale Aspekte der Betriebssystemsicherheit. In diesem Abschnitt werden drei zentrale Konzepte behandelt: Schutzdomänen, Zugriffskontrolllisten und Capabilities. Diese Mechanismen bilden die Grundlage für die Implementierung von Sicherheitsrichtlinien in modernen Betriebssystemen.

### Schutzdomänen

Schutzdomänen stellen ein Konzept zur Strukturierung und Kontrolle von Zugriffsrechten in Betriebssystemen dar. Eine Domäne kann als eine Menge von (Objekt, Rechte)-Paaren definiert werden, wobei jedes Paar ein spezifisches Objekt und eine Teilmenge von Operationen spezifiziert, die auf diesem Objekt ausgeführt werden dürfen.

In der Praxis wird oft für jeden Benutzer eine eigene Schutzdomäne eingerichtet, die festlegt, welche Aktionen dieser Benutzer ausführen darf. Ein wesentliches Merkmal von Schutzdomänen ist, dass ein Prozess stets innerhalb einer bestimmten Schutzdomäne ausgeführt wird. Dies ermöglicht eine granulare Kontrolle der Zugriffsrechte auf Systemebene.

Ein anschauliches Beispiel für die Implementierung von Schutzdomänen findet sich in UNIX-basierten Systemen (einschließlich Linux). Hier wird eine Domäne durch die Kombination von User ID (UID) und Group ID (GID) definiert. Beim Anmeldevorgang werden dem Benutzer bzw. der Benutzershell diese IDs zugewiesen. Prozesse erben diese Werte, die dann zur Überprüfung von Zugriffsrechten verwendet werden.

Die Verwendung von Schutzdomänen ermöglicht es Betriebssystemen, das Prinzip der geringsten Privilegien (Principle of Least Privilege) umzusetzen. Dieses Prinzip besagt, dass jeder Prozess nur mit den minimal notwendigen Rechten ausgestattet sein sollte, um seine Aufgaben zu erfüllen. Dadurch wird das potenzielle Schadensausmaß im Falle einer Kompromittierung erheblich reduziert.

### Zugriffskontrolllisten (Access Control Lists)

Zugriffskontrolllisten (ACLs) stellen einen flexiblen Mechanismus zur Implementierung feingranularer Zugriffskontrollen dar. Bei diesem Ansatz wird für jedes zu schützende Objekt eine Liste geführt, die festlegt, welche Subjekte (zugreifende Prozesse oder Benutzer) welche Rechte auf das Objekt haben.

Ein wesentlicher Vorteil von ACLs liegt in ihrer Flexibilität. Sie ermöglichen die Definition sehr spezifischer Zugriffsrechte, die über die klassischen Lese-, Schreib- und Ausführungsrechte (RWX) hinausgehen können. Dies erlaubt eine präzise Anpassung der Zugriffsrechte an die Anforderungen komplexer Systeme und Anwendungen.

Darüber hinaus unterstützen ACLs das Konzept der rollenbasierten Zugriffskontrolle (Role-Based Access Control, RBAC). Hierbei können Zugriffsrechte nicht nur einzelnen Benutzern, sondern auch Gruppen oder Rollen zugewiesen werden. Dies vereinfacht die Verwaltung von Zugriffsrechten in großen Organisationen erheblich, da Benutzer einfach Rollen zugewiesen werden können, anstatt individuelle Rechte für jeden Benutzer und jedes Objekt definieren zu müssen.

*[in Arbeit]*

Trotz ihrer Flexibilität haben ACLs auch Nachteile. Die Verwaltung von ACLs kann bei einer großen Anzahl von Objekten und Benutzern komplex werden. Zudem kann die Überprüfung von Zugriffsrechten bei umfangreichen ACLs zu Performanzeinbußen führen, da für jeden Zugriff die entsprechende Liste durchsucht werden muss.

### Capabilities

Capabilities stellen einen alternativen Ansatz zur Zugriffskontrolle dar, der sich von ACLs unterscheidet. Bei diesem Konzept werden die Zugriffsrechte nicht pro Objekt, sondern pro Subjekt (Prozess oder Benutzer) gespeichert. Jeder Prozess verfügt über eine Liste von Capabilities, die seine erlaubten Operationen auf bestimmte Objekte definieren.

Ein wesentlicher Vorteil von Capabilities liegt in ihrer Effizienz bei der Ausführung. Da ein Prozess seine Zugriffsrechte direkt mit sich führt, ist kein zeitaufwändiges Durchsuchen von ACLs erforderlich. Dies kann insbesondere in Systemen mit häufigen Zugriffsüberprüfungen zu erheblichen Performanzverbesserungen führen.

Darüber hinaus unterstützen Capabilities das Prinzip der Kapselung von Prozessen sehr gut. Ein Prozess kann nur auf die Objekte zugreifen, für die er explizit Capabilities besitzt. Dies erleichtert die Implementierung des Prinzips der geringsten Privilegien und kann die Sicherheit des Gesamtsystems erhöhen.

Allerdings bringt der Capability-Ansatz auch Herausforderungen mit sich. Ein wesentlicher Nachteil ist die Schwierigkeit, Zugriffsrechte auf ein bestimmtes Objekt zu entziehen oder zu modifizieren. Da die Rechte dezentral bei den Prozessen gespeichert sind, erfordert eine solche Änderung potenziell das Durchsuchen und Aktualisieren aller Prozesse im System.

Trotz dieser Herausforderungen finden Capabilities in verschiedenen modernen Betriebssystemen und Sicherheitsarchitekturen Anwendung, oft in Kombination mit anderen Zugriffskontrollmechanismen. Sie bieten insbesondere in verteilten Systemen und Mikrokernel-Architekturen interessante Möglichkeiten zur Implementierung feingranularer Zugriffskontrolle.

Die Wahl zwischen ACLs und Capabilities - oder einer Kombination beider Ansätze - hängt von den spezifischen Anforderungen und Charakteristika des jeweiligen Systems ab. Moderne Betriebssysteme tendieren dazu, flexible Frameworks zu implementieren, die verschiedene Zugriffskontrollmechanismen unterstützen und so eine optimale Anpassung an unterschiedliche Sicherheitsanforderungen ermöglichen.