---
title: Authentifizierungsmechanismen
chapter: 07-sicherheitsaspekte
lesson: 07-05-authentifizierung
order: 5
---
Die Authentifizierung von Benutzern stellt sicher, dass nur autorisierte Personen Zugang zu Systemen und Ressourcen erhalten. In diesem Abschnitt werden verschiedene Authentifizierungsmechanismen vorgestellt, die auf unterschiedlichen Prinzipien basieren: etwas, das der Benutzer weiß, besitzt oder ist.

:::image{src="../media/authentifizierung-faktoren.svg" alt="Drei Kategorien der Authentifizierung: was man weiß (Passwort, PIN), was man besitzt (Chipkarte, Token, Smartphone), was man ist (biometrisch)" caption="Die drei Authentifizierungs-Kategorien und typische Verfahren"}:::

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

Schauen wir uns das Verfahren an einem einfachen Beispiel an: Statt eines textuellen Passworts verwenden wir einfach nur Zahlen und unsere Hashfunktion ist sehr einfach (und definitiv nicht kryptografisch sicher). Wir wählen $f(x) = (3 x^2 + 5) \mod 11$ und wollen drei Passwörter generieren ($n=3$). Als geheimes Ausgangspasswort nehmen wir die Zahl $13$.

Wir berechnen also drei Einmalpasswörter:

- $P_1 = f(13) = (3\cdot 13^2 + 5) \mod 11 = 6$
- $P_2 = f(f(13)) = f(P_1) = f(6) = 3$
- $P_3 = f(P_2) = 10$

Zur Authentifizierung wird nun das Passwort mit der größten Nummer verwendet. Sobald es erfolgreich verwendet wurde, wird es verworfen. Einem Angreifer hilft das Abfangen des Passworts nicht, da er dazu die (kryptografische) Hashfunktion brechen müsste. (In unserem Beispiel wäre das trivial)

:::quiz{src="07-05-authentifizierung.quiz.json"}:::
