---
title: Besturingssysteemconcepten
chapter: 01-einfuehrung
lesson: 01-07-konzepte
order: 7
machine_translated: true
---
Moderne besturingssystemen zijn gebaseerd op een reeks fundamentele concepten die in de loop der tijd zijn ontwikkeld. Ze vormen de basis voor de complexe softwaresystemen die we vandaag gebruiken. In dit hoofdstuk zullen we de belangrijkste onderdelen van een besturingssysteem en hun functies nader beschouwen.

### Onderdelen van het besturingssysteem

Een modern besturingssysteem bestaat uit meerdere componenten die samenwerken om de hardware te beheren en een interface voor applicatieprogramma's aan te bieden. De hoofdcomponenten omvatten de kernel, de shell, stuurprogramma's en verschillende schedulers respectievelijk managers.

De **kernel** vormt het hart van het besturingssysteem en opereert in de bevoorrechte kernelmodus met directe toegang tot de hardware. Het is verantwoordelijk voor basistaken zoals procesbeheer, geheugenbeheer en de coördinatie van invoer- en uitvoeroperaties. De kernel zorgt ervoor dat de verschillende delen van het systeem soepel samenwerken en dat de bronnen efficiënt worden benut.

:::info{title="Kernelmodus en gebruikersmodus"}
Het omschakelen tussen kernelmodus en gebruikersmodus is taak van de kern. In de kernelmodus heeft de uitgevoerde code in principe volledige toegang tot de hardware en kan alle aspecten van de programmauitvoering en het geheugenbeheer beïnvloeden. Het is makkelijk te begrijpen dat deze modus niet is bedoeld voor de uitvoering van applicatieprogramma's. Daar is de gebruikersmodus (user-modus) voor bedoeld.

Op x86-cpu's (en ook op andere architecturen) zijn verschillende beveiligingsniveaus van ring 0 (het meest bevoorrecht) tot ring 3 (het minst bevoorrecht) beschikbaar. Theoretisch zou het besturingssysteem deze vier niveaus kunnen gebruiken om voor de processen verschillende beveiligingsklassen te definiëren. In de praktijk gebruiken alle moderne besturingssystemen alleen ring 0 (voor de kernel) en ring 3 (voor applicatieprogramma's). Het omschakelen tussen deze niveaus kost in bedrijf iets rekentijd.
:::

De **shell** dient als gebruikersinterface en kan ofwel grafisch (GUI) ofwel regelgebaseerd (commandoregelinterpreter, console, zie afbeelding fish-shell) zijn. Ze ontvangt opdrachten van de gebruiker, interpreteert deze en start of stopt processen dienovereenkomstig. De shell speelt een beslissende rol in de interactie tussen gebruiker en systeem en biedt vaak gereedschappen voor systeembeheer en automatisering van taken.

:::image{src="images/fish-shell" alt="Een tekstgebaseerde shell" caption="Een tekstgebaseerde shell"}:::

**Stuurprogramma's** zijn speciale softwarecomponenten die de communicatie tussen het besturingssysteem en specifieke hardware mogelijk maken. Ze abstractiseren de complexiteit van de hardware-interfaces en stellen het besturingssysteem een uniforme interface ter beschikking. Wanneer de fabrikant van de hardware het stuurprogramma aanlevert, hoeft het besturingssysteem zich niet met de afzonderlijke details van de specifieke hardware te bemoeien, maar kan het een gemeenschappelijke interface gebruiken, bijv. USB of PCI.

**Schedulers** en verschillende **managers** zijn verantwoordelijk voor de efficiënte toewijzing en het beheer van systeemresources zoals CPU-tijd, hoofdgeheugen en invoer-/uitvoerapparaten. Ze spelen een beslissende rol bij het garanderen van de systeemprestaties en -stabiliteit.

:::quiz{src="01-07-konzepte.quiz.json"}:::