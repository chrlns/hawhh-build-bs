---
title: Authentifizierungsmechanismen
chapter: 07-sicherheitsaspekte
lesson: 07-03-authentifizierung
order: 3
---
Die Authentifizierung von Benutzern stellt sicher, dass nur autorisierte Personen Zugang zu Systemen und Ressourcen erhalten. In diesem Abschnitt werden verschiedene Authentifizierungsmechanismen vorgestellt, die auf unterschiedlichen Prinzipien basieren: etwas, das der Benutzer weiß, besitzt oder ist.

### Passwortschutz

Der Passwortschutz ist nach wie vor eine der am weitesten verbreiteten Authentifizierungsmethoden. Benutzer identifizieren sich hierbei durch die Eingabe eines Benutzernamens und eines zugehörigen Passworts. Trotz seiner Einfachheit und Verbreitung weist dieser Ansatz einige inhärente Schwächen auf.

Ein Hauptproblem des Passwortschutzes liegt in der menschlichen Tendenz, schwache oder leicht zu erratende Passwörter zu wählen. Zudem neigen Benutzer dazu, Passwörter über mehrere Systeme hinweg wiederzuverwenden, was die Sicherheit zusätzlich kompromittiert. Die Vergesslichkeit der Nutzer stellt eine weitere Herausforderung dar, die oft zu unsicheren Praktiken wie dem Aufschreiben von Passwörtern führt.

Um diesen Problemen zu begegnen, setzen moderne Systeme oft auf Passwortrichtlinien, die Mindestanforderungen an die Komplexität und Länge von Passwörtern stellen. Zusätzlich werden Mechanismen wie die Zwei-Faktor-Authentifizierung implementiert, um die Sicherheit zu erhöhen.

### Einmalpasswörter (One-Time-Passwords)

Einmalpasswörter (OTP) stellen eine Verbesserung gegenüber statischen Passwörtern dar, indem sie für jede Authentifizierung ein neues, einmaliges Passwort verwenden. Ein klassischer Ansatz hierfür ist die Lamport-Methode, die auf einer Einweg-Hashkette basiert.

Bei der Lamport-Methode wird zunächst ein geheimes Passwort „s" gewählt und eine Anzahl $n$ gewünschter Einmalpasswörter festgelegt. Die Einmalpasswörter werden dann durch wiederholtes Anwenden einer kryptografischen Hashfunktion $f$ generiert:

- $P_n = f(f(f(f(s))))$
- $P_{n-1} = f(f(f(s)))$
- $P_{n-2} = f(f(s))$
- ...

Bei jeder Authentifizierung wird das nächste Passwort in der Kette verwendet und anschließend verworfen. Dieses Verfahren bietet eine höhere Sicherheit als statische Passwörter, da selbst bei Abfangen eines Passworts keine Rückschlüsse auf zukünftige Passwörter möglich sind.

Schauen wir uns das Verfahren an einem einfachen Beispiel an: Statt eines textuellen Passworts verwenden wir einfach nur Zahlen und unsere Hashfunktion ist sehr einfach (und definitiv nicht kryptografisch sicher). Wir wählen $f(x) = (3 x^2 + 5) \mod 11$ und wollen drei Passwörter generien ($n=3$). Als geheimes Ausgangspasswort nehmen wir die Zahl $13$.

Wir berechnen also drei Einmalpasswörter:

- $P_1 = f(13) = (3\cdot 13^2 + 5) \mod 11 = 6$
- $P_2 = f(f(13)) = f(P_1) = f(6) = 3$
- $P_3 = f(P_2) = 10$

Zur Authentifizierung wird nun das Passwort mit der größten Nummer verwendet. Sobald es erfolgreich verwendet wurde, wird es verworfen. Einem Angreifer hilft das Abfangen des Passworts nicht, da er dazu die (kryptografische) Hashfunktion brechen müsste. (In unserem Beispiel wäre das trivial)

### Challenge-Response-Verfahren

Bei Challenge-Response-Verfahren sendet der Server eine Herausforderung (Challenge) an den Client, der darauf mit einer entsprechenden Antwort (Response) reagieren muss.

Ein einfaches Beispiel für ein solches Verfahren könnte wie folgt aussehen:

1. Der Client wählt einen geheimen Algorithmus, z.B. $f(x) = x^2$.
2. Bei der Anmeldung wählt der Server eine zufällige Zahl, z.B. $x = 7$, und berechnet $f(7) = 7^2 = 49$.
3. Der Server sendet die Challenge $y_1 = 7$ an den Client.
4. Der Client, der den Algorithmus kennt, berechnet ebenfalls $f(7) = 7^2 = 49$.
5. Der Client sendet die Response $y_2 = 49$ an den Server.
6. Der Server vergleicht $y_1$ und $y_2$ und gewährt bei Übereinstimmung den Zugang.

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

### WebAuthn und Passkeys

WebAuthn (Web Authentication) ist ein moderner Standard für die Authentifizierung im Web, der von der FIDO Alliance und dem World Wide Web Consortium (W3C) entwickelt wurde. Er ermöglicht sichere, passwortlose Anmeldungen durch starke Multi-Faktor-Authentifizierung.

Das Konzept der Passkeys baut auf WebAuthn auf und stellt eine benutzerfreundliche Implementierung dar. Passkeys funktionieren nach dem Prinzip der Public-Key-Kryptografie:

1. Bei der Registrierung generiert der Authentifikator (z.B. ein Smartphone oder ein spezieller Sicherheitsschlüssel) ein Schlüsselpaar.
2. Der öffentliche Schlüssel wird an den Dienst gesendet und mit dem Benutzerkonto verknüpft.
3. Der private Schlüssel bleibt sicher auf dem Gerät des Benutzers gespeichert.
4. Bei der Anmeldung fordert der Dienst eine Signatur an, die mit dem privaten Schlüssel erstellt und mit dem öffentlichen Schlüssel verifiziert wird.

Die Vorteile von WebAuthn und Passkeys sind vielfältig:

- Erhöhte Sicherheit: Schutz vor Phishing, Passwort-Diebstahl und Wiederverwendung von Passwörtern
- Verbesserte Benutzerfreundlichkeit: Einfachere und schnellere Anmeldung ohne die Notwendigkeit, komplexe Passwörter zu merken
- Datenschutz: Minimierung des Risikos von Datenlecks, da keine sensiblen Anmeldeinformationen auf Servern gespeichert werden

Die Implementierung von WebAuthn und Passkeys stellt eine vergleichsweise sicherere und benutzerfreundlichere Authentifizierung dar. Sie kombiniert die Vorteile der Authentifizierung durch Besitz (das Gerät des Benutzers) mit biometrischen Methoden oder PINs für die lokale Entsperrung, was eine robuste Multi-Faktor-Authentifizierung ermöglicht.

Zusammenfassend lässt sich sagen, dass moderne Betriebssysteme und Anwendungen zunehmend auf eine Kombination verschiedener Authentifizierungsmechanismen setzen, um ein optimales Gleichgewicht zwischen Sicherheit und Benutzerfreundlichkeit zu erreichen. Die Wahl der geeigneten Methode hängt von den spezifischen Anforderungen des Systems, dem Sicherheitsbedarf und dem Nutzungskontext ab.