---
title: Challenge-response-methoden
chapter: 07-sicherheitsaspekte
lesson: 07-06-challenge-response-verfahren
order: 6
machine_translated: true
---
### Challenge-response-methoden

Bij challenge-response-methoden zendt de server een uitdaging (challenge) naar de client, die daarop met een passende response moet reageren.

Een eenvoudig voorbeeld van een dergelijke methode zou als volgt kunnen zien:

1. De client kiest een geheime algoritme, b.v. $f(x) = x^2$.
2. Bij de aanmelding kiest de server een willekeurig getal, b.v. $x = 7$, en berekent $f(7) = 7^2 = 49$.
3. De server zendt de challenge $y_1 = 7$ naar de client.
4. De client, die het algoritme kent, berekent eveneens $f(7) = 7^2 = 49$.
5. De client zendt de response $y_2 = 49$ naar de server.
6. De server vergelijkt de response $y_2$ met de in stap 2 vooraf berekende verwachte waarde $f(7) = 49$ en verleent bij overeenstemming de toegang.

In de praktijk worden natuurlijk complexere functies gebruikt, vaak cryptografische hashfuncties die naargelang van het tijdstip of andere factoren kunnen variëren. Deze methode biedt het voordeel dat het eigenlijke geheim (het algoritme) nooit via het netwerk wordt overgedragen.

### Authenticatie door bezit

Bij authenticatie door bezit wordt de toegang verleend wanneer de gebruiker in fysiek bezit is van een bepaald apparaat of token. Een typisch voorbeeld hiervoor zijn smartcards.

Smartcards bevatten een geïntegreerde microchip die cryptografische operaties kan uitvoeren. Bij de authenticatie communiceert het systeem met de smartcard, vergelijkbaar met de challenge-response-methode. Het voordeel zit daarin dat de privésleutel de smartcard nooit verlaat, wat de veiligheid verhoogt.

Implementaties van dit concept omvatten ook hardware-beveiligingskeys of het gebruik van smartphones als authenticatieapparaten.

### Biometrische authenticatie

De biometrische authenticatie gebruikt unieke lichamelijke kenmerken of gedragingen voor de identificatie van gebruikers. Tot de gangbare biometrische kenmerken behoren:

- Vingerafdrukken
- Gezichtsherkenning
- Irispatronen
- Stemprofielen
- Handgeometrie
- Ganganalyse

Biometrische methoden bieden het voordeel dat zij niet vergeten of verloren kunnen worden zoals wachtwoorden of tokens. Zij brengen echter ook eigen uitdagingen met zich mee, zoals de noodzaak van specifieke hardware voor het vastleggen van de kenmerken en ethische bezwaren met betrekking tot de opslag en verwerking van biometrische gegevens.

Een verder belangrijk aspect is de onveranderlijkheid van biometrische kenmerken: terwijl een gecompromitteerd wachtwoord eenvoudig gewijzigd kan worden, is dit bij een vingerafdruk niet mogelijk. Daarom moeten biometrische systemen bijzonder zorgvuldig worden beschermd tegen vervalsingen en replay-aanvallen.

:::quiz{src="07-06-challenge-response-verfahren.quiz.json"}:::