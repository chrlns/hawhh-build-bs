---
title: Message Passing
chapter: 03-synchronisation
lesson: 03-12-message-passing
order: 12
---
Message Passing ist ein Kommunikationsparadigma, bei dem Prozesse oder Threads Daten durch den Austausch von Nachrichten miteinander teilen. Im Gegensatz zu Shared-Memory-Ansätzen (kommt später) ermöglicht Message Passing eine klare Trennung der Adressräume und eignet sich besonders gut für verteilte Systeme.

Die grundlegenden Operationen beim Message Passing sind:

- `send(destination, &message)`: Sendet eine Nachricht an einen bestimmten Empfänger
- `receive(source, &message)`: Empfängt eine Nachricht von einem bestimmten Sender

Message Passing ist vorteilhaft, weil die Kommunikation auf das klare Senden und Empfangen und Nachrichten reduziert ist und auch mit vielen Kommunikationsteilnehmern gut skaliert.

### Synchronisationsverhalten

Das Synchronisationsverhalten beim Message Passing kann in vier Kategorien eingeteilt werden:

1. Blockierendes Senden: Der Sender wird blockiert, bis die Nachricht vom Empfänger bestätigt wurde.
2. Nicht-blockierendes Senden: Der Sender setzt seine Ausführung fort, sobald die Nachricht abgeschickt wurde.
3. Blockierendes Empfangen: Der Empfänger wird blockiert, bis eine Nachricht eintrifft.
4. Nicht-blockierendes Empfangen: Der Empfänger prüft auf eingehende Nachrichten und setzt seine Ausführung fort, unabhängig davon, ob eine Nachricht verfügbar ist.

Die Wahl des Synchronisationsverhaltens hängt von den spezifischen Anforderungen der Anwendung ab und beeinflusst die Leistung und das Verhalten des Systems.

### Adressierung

Bei der Adressierung im Message Passing unterscheidet man zwischen direkter und indirekter Adressierung:

- Direkte Adressierung: Der Sender spezifiziert explizit den Empfänger der Nachricht. Dies erfordert, dass der Sender die Identität des Empfängers kennt.
- Indirekte Adressierung: Nachrichten werden an eine Zwischenstation (z.B. eine Mailbox oder einen Port) gesendet, von der aus sie vom Empfänger abgeholt werden können. Dies ermöglicht eine Entkopplung von Sender und Empfänger.

Indirekte Adressierung kann verschiedene Formen annehmen:

- n:m-Beziehung: Allgemeine Mailbox mit beliebigem Zugriff
- n:1-Beziehung: Port (nur ein Empfänger darf zugreifen)
- 1:m-Beziehung: Broadcast-Kommunikation
- 1:1-Beziehung: Pipe (Nachricht als Bytestrom)

Message Passing kann auf vielfältige Weise implementiert werden, in Java könnte dies beispielsweise über Pipes realisiert werden, die wir uns im folgenden Abschnitt genauer ansehen.

:::quiz{src="03-12-message-passing.quiz.json"}:::
