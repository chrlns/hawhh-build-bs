---
title: Authenticatiemechanismen
chapter: 07-sicherheitsaspekte
lesson: 07-05-authentifizierung
order: 5
machine_translated: true
---
De authenticatie van gebruikers zorgt ervoor dat alleen bevoegde personen toegang krijgen tot systemen en bronnen. In dit deel worden verschillende authenticatiemechanismen voorgesteld die op verschillende beginselen steunen: iets wat de gebruiker weet, bezit of is.

:::image{src="../media/authentifizierung-faktoren.svg" alt="Drie categorieën van authenticatie: wat men weet (wachtwoord, PIN), wat men bezit (chipkaart, token, smartphone), wat men is (biometrisch)" caption="De drie authenticatie-categorieën en typische methoden"}:::

### Wachtwoordbeveiliging

De wachtwoordbeveiliging is nog steeds een van de meest verspreide authenticatiemethoden. Gebruikers identificeren zich hierbij door het invoeren van een gebruikersnaam en een behorend wachtwoord. Ondanks zijn eenvoud en verspreiding kent deze benadering een aantal inherente zwakke punten.

Een hoofdprobleem van de wachtwoordbeveiliging ligt in de menselijke neiging om zwakke of gemakkelijk te raden wachtwoorden te kiezen. Bovendien hebben gebruikers de neiging wachtwoorden over meerdere systemen heen te hergebruiken, wat de veiligheid nog verder compromitteert. De vergetelheid van de gebruikers vormt een verdere uitdaging die vaak leidt tot onveilige praktijken zoals het opschrijven van wachtwoorden.

Om deze problemen het hoofd te bieden, zetten moderne systemen vaak in op wachtwoordbeleid, dat minimumeisen stelt aan de complexiteit en lengte van wachtwoorden. Additioneel worden mechanismen zoals de twee-factor-authenticatie geïmplementeerd om de veiligheid te verhogen.

### Eenmalige wachtwoorden (One-Time-Passwords)

Eenmalige wachtwoorden (OTP's) stellen een verbetering voor ten opzichte van statische wachtwoorden, doordat zij voor elke authenticatie een nieuw, eenmalig wachtwoord gebruiken. Een klassieke benadering hiervoor is de Lamport-methode, die steunt op een eenrichtingshashketen.

Bij de Lamport-methode wordt allereerst een geheim wachtwoord «s» gekozen en een aantal $n$ gewenste eenmalige wachtwoorden vastgelegd. De eenmalige wachtwoorden worden dan gegenereerd door herhaaldelijke toepassing van een cryptografische hashfunctie $f$:

- $P_n = f(f(f(f(s))))$
- $P_{n-1} = f(f(f(s)))$
- $P_{n-2} = f(f(s))$
- ...

Bij elke authenticatie wordt het volgende wachtwoord in de keten gebruikt en daarna verworpen. Deze methode biedt een hogere veiligheid dan statische wachtwoorden, omdat zelfs bij het onderscheppen van een wachtwoord geen conclusies over toekomstige wachtwoorden mogelijk zijn.

Laten we de methode aan een eenvoudig voorbeeld bekijken: in plaats van een tekstueel wachtwoord gebruiken we gewoon getallen en onze hashfunctie is zeer eenvoudig (en beslist niet cryptografisch veilig). We kiezen $f(x) = (3 x^2 + 5) \mod 11$ en willen drie wachtwoorden genereren ($n=3$). Als geheim uitgangswachtwoord nemen we het getal $13$.

We berekenen dus drie eenmalige wachtwoorden:

- $P_1 = f(13) = (3\cdot 13^2 + 5) \mod 11 = 6$
- $P_2 = f(f(13)) = f(P_1) = f(6) = 3$
- $P_3 = f(P_2) = 10$

Voor de authenticatie wordt nu het wachtwoord met het grootste nummer gebruikt. Zodra het succesvol gebruikt is, wordt het verworpen. Het onderscheppen van het wachtwoord helpt een aanvaller niet, omdat hij daarvoor de (cryptografische) hashfunctie zou moeten breken. (In ons voorbeeld zou dat triviaal zijn)

:::quiz{src="07-05-authentifizierung.quiz.json"}:::