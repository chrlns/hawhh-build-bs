---
title: WebAuthn en passkeys
chapter: 07-sicherheitsaspekte
lesson: 07-07-webauthn-und-passkeys
order: 7
machine_translated: true
---
### WebAuthn en passkeys

WebAuthn (Web Authentication) is een moderne standaard voor authenticatie op het web, die door de FIDO Alliance en het World Wide Web Consortium (W3C) is ontwikkeld. Het maakt veilige, wachtwoordloze aanmeldingen mogelijk door sterke multi-factor-authenticatie.

Het concept van passkeys steunt op WebAuthn en stelt een gebruiksvriendelijke implementatie voor. Passkeys werken naar het principe van de public-key-cryptografie:

1. Bij de registratie genereert de authenticator (b.v. een smartphone of een speciale beveiligingskey) een sleutelpaar.
2. De openbare sleutel wordt naar de dienst gestuurd en gekoppeld aan het gebruikersaccount.
3. De privésleutel blijft veilig opgeslagen op het apparaat van de gebruiker.
4. Bij de aanmelding vraagt de dienst een handtekening aan, die met de privésleutel is gemaakt en met de openbare sleutel geverifieerd wordt.

De voordelen van WebAuthn en passkeys zijn verscheiden:

- Verhoogde veiligheid: bescherming tegen phishing, wachtwoorddiefstal en hergebruik van wachtwoorden
- Verbeterde gebruiksvriendelijkheid: eenvoudiger en snellere aanmelding zonder de noodzaak om complexe wachtwoorden te onthouden
- Gegevensbescherming: minimalisering van het risico op datalekken, omdat geen gevoelige inloggegevens op servers worden opgeslagen

De implementatie van WebAuthn en passkeys stelt een betrekkelijk veiligere en gebruiksvriendelijkere authenticatie voor. Zij combineert de voordelen van authenticatie door bezit (het apparaat van de gebruiker) met biometrische methoden of PIN's voor de lokale ontgrendeling, wat een robuuste multi-factor-authenticatie mogelijk maakt.

Samenvattend laat zich zeggen dat moderne besturingssystemen en applicaties toenemend een beroep doen op een combinatie van verschillende authenticatiemechanismen om een optimaal evenwicht tussen veiligheid en gebruiksvriendelijkheid te bereiken. De keuze van de geschikte methode hangt af van de specifieke eisen van het systeem, de beveiligingsbehoefte en de gebruikscontext.

:::quiz{src="07-07-webauthn-und-passkeys.quiz.json"}:::