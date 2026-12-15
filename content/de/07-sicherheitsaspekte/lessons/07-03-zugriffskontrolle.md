---
title: Zugriffskontrolle und Ressourcenverwaltung
chapter: 07-sicherheitsaspekte
lesson: 07-03-zugriffskontrolle
order: 3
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
