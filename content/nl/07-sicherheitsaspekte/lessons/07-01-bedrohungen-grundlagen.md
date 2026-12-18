---
title: Bedreigingen en grondslagen van de besturingssysteembeveiliging
chapter: 07-sicherheitsaspekte
lesson: 07-01-bedrohungen-grundlagen
order: 1
machine_translated: true
---
## Overzicht

In de met netwerken verbonden en gedigitaliseerde wereld spelen de beveiligingsaspecten van besturingssystemen een centrale rol. Zij vormen de fundering voor de bescherming van gegevens, de integriteit van systemen en de beschikbaarheid van diensten. Dit hoofdstuk wijdt zich aan het thema van de besturingssysteembeveiliging.

We beginnen met een overzicht van het bedreigingslandschap en de motivatie van verschillende aanvallertypen. Deze beschouwing leidt ons naar de fundamentele vraag of het überhaupt mogelijk is om volledig veilige systemen te construeren. In deze context wordt het concept van de Trusted Computing Base geïntroduceerd.

Een nadruk van het hoofdstuk ligt op de mechanismen voor toegangscontrole en bronnenbeheer. We onderzoeken de concepten van beveiligingsdomeinen, access control lists en capabilities, die besturingssystemen in staat stellen om de toegang tot kritieke bronnen precies te sturen en te bewaken.

De authenticatie van gebruikers vormt een verdere component van de systeembeveiliging. We analyseren verschillende authenticatiemethoden, van klassieke wachtwoordmethoden via technieken zoals eenmalige wachtwoorden en challenge-response-methoden tot biometrische benaderingen en moderne standaarden zoals WebAuthn.

Tot slot wijden we ons aan het onderzoek van specifieke beveiligingslekken en aanvalstechnieken. We beschouwen bufferoverflow-aanvallen, code-reuse-aanvallen en subtilere methoden zoals formatstring-aanvallen. Daarbij bespreken we ook tegenmaatregelen zoals Data Execution Prevention en Address Space Layout Randomization, die door moderne besturingssystemen worden geïmplementeerd om dergelijke aanvallen te bemoeilijken.

De veiligheid van besturingssystemen is van groot belang voor de integriteit en betrouwbaarheid van moderne IT-systemen. Besturingssystemen vormen de basis voor alle daarop gebouwde applicaties en diensten, waardoor hun veiligheid een centrale rol speelt voor de totale veiligheid van een systeem. De motivatie om zich intensief met besturingssysteembeveiliging bezig te houden, vloeit voort uit de verscheidenheid aan bedreigingen waaraan IT-systemen worden blootgesteld.

Deze bedreigingen kunnen worden ingedeeld in drie hoofdcategorieën, die rechtstreeks corresponderen met de fundamentele beschermingsdoelen van de IT-beveiliging: vertrouwelijkheid, integriteit en beschikbaarheid. Het gevaar van openbaring van vertrouwelijke gegevens bedreigt de vertrouwelijkheid, terwijl de mogelijkheid van gegeven-manipulatie de integriteit in gevaar brengt. Aanvallen die op dienstweigering (Denial of Service) gericht zijn, bedreigen de beschikbaarheid van systemen en diensten.

Om deze bedreigingen effectief het hoofd te bieden, is het essentieel om robuuste beschermingsmechanismen in besturingssystemen te implementeren. Deze mechanismen moeten in staat zijn om de toegang tot bronnen precies te sturen en een betrouwbare authenticatie van gebruikers te garanderen. Daarnaast is het van groot belang om typische softwarefouten te vermijden, die kunnen leiden tot beveiligingslekken en zwakke punten in systeemnabije software.

:::quiz{src="07-01-bedrohungen-grundlagen.quiz.json"}:::