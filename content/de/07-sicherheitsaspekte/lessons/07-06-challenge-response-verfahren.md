---
title: Challenge-Response-Verfahren
chapter: 07-sicherheitsaspekte
lesson: 07-06-challenge-response-verfahren
order: 6
---
### Challenge-Response-Verfahren

Bei Challenge-Response-Verfahren sendet der Server eine Herausforderung (Challenge) an den Client, der darauf mit einer entsprechenden Antwort (Response) reagieren muss.

Ein einfaches Beispiel für ein solches Verfahren könnte wie folgt aussehen:

1. Der Client wählt einen geheimen Algorithmus, z.B. $f(x) = x^2$.
2. Bei der Anmeldung wählt der Server eine zufällige Zahl, z.B. $x = 7$, und berechnet $f(7) = 7^2 = 49$.
3. Der Server sendet die Challenge $y_1 = 7$ an den Client.
4. Der Client, der den Algorithmus kennt, berechnet ebenfalls $f(7) = 7^2 = 49$.
5. Der Client sendet die Response $y_2 = 49$ an den Server.
6. Der Server vergleicht die Response $y_2$ mit dem in Schritt 2 vorberechneten erwarteten Wert $f(7) = 49$ und gewährt bei Übereinstimmung den Zugang.

In der Praxis werden natürlich komplexere Funktionen verwendet, oft kryptografische Hashfunktionen, die je nach Tageszeit oder anderen Faktoren variieren können. Dieses Verfahren bietet den Vorteil, dass das eigentliche Geheimnis (der Algorithmus) nie über das Netzwerk übertragen wird.

### Authentifizierung durch Besitz

Bei der Authentifizierung durch Besitz wird der Zugang gewährt, wenn der Benutzer im physischen Besitz eines bestimmten Geräts oder Tokens ist. Ein typisches Beispiel hierfür sind Smartcards.

Smartcards enthalten einen integrierten Mikrochip, der kryptografische Operationen durchführen kann. Bei der Authentifizierung kommuniziert das System mit der Smartcard, ähnlich wie beim Challenge-Response-Verfahren. Der Vorteil liegt darin, dass der private Schlüssel die Smartcard nie verlässt, was die Sicherheit erhöht.

Implementierungen dieses Konzepts umfassen auch Hardware-Sicherheitsschlüssel oder die Verwendung von Smartphones als Authentifizierungsgeräte.

### Biometrische Authentifizierung

Die biometrische Authentifizierung nutzt einzigartige körperliche Merkmale oder Verhaltensweisen zur Identifikation von Benutzern. Zu den gängigen biometrischen Merkmalen gehören:

- Fingerabdrücke
- Gesichtserkennung
- Irismuster
- Stimmprofile
- Handgeometrie
- Ganganalyse

Biometrische Verfahren bieten den Vorteil, dass sie nicht vergessen oder verloren werden können wie Passwörter oder Tokens. Allerdings bringen sie auch eigene Herausforderungen mit sich, wie die Notwendigkeit spezieller Hardware zur Erfassung der Merkmale und ethische Bedenken hinsichtlich der Speicherung und Verarbeitung biometrischer Daten.

Ein weiterer wichtiger Aspekt ist die Unveränderlichkeit biometrischer Merkmale: Während ein kompromittiertes Passwort einfach geändert werden kann, ist dies bei einem Fingerabdruck nicht möglich. Daher müssen biometrische Systeme besonders sorgfältig gegen Fälschungen und Replay-Angriffe geschützt werden.

:::quiz{src="07-06-challenge-response-verfahren.quiz.json"}:::
