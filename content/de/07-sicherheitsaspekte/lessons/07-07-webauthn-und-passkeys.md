---
title: WebAuthn und Passkeys
chapter: 07-sicherheitsaspekte
lesson: 07-07-webauthn-und-passkeys
order: 7
---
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

:::quiz{src="07-07-webauthn-und-passkeys.quiz.json"}:::
