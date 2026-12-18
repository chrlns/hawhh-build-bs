---
title: Message passing
chapter: 03-synchronisation
lesson: 03-12-message-passing
order: 12
machine_translated: true
---
Message passing is een communicatieparadigma waarbij processen of threads gegevens met elkaar delen door uitwisseling van berichten. In tegenstelling tot shared-memory-aanpakken (komt later) maakt message passing een duidelijke scheiding van de adresruimten mogelijk en leent het zich bijzonder goed voor verdeelde systemen.

De basisoperaties bij message passing zijn:

- `send(destination, &message)`: zendt een bericht naar een bepaalde ontvanger
- `receive(source, &message)`: ontvangt een bericht van een bepaalde zender

Message passing is voordelig, omdat de communicatie wordt teruggebracht tot het duidelijke verzenden en ontvangen van berichten en ook goed schaalt met vele communicatie-deelnemers.

### Gedrag van synchronisatie

Het synchronisatiegedrag bij message passing kan in vier categorieën worden ingedeeld:

1. Blokkerend verzenden: de zender wordt geblokkeerd tot het bericht door de ontvanger is bevestigd.
2. Niet-blokkerend verzenden: de zender zet zijn uitvoering voort zodra het bericht is verzonden.
3. Blokkerend ontvangen: de ontvanger wordt geblokkeerd tot er een bericht binnenkomt.
4. Niet-blokkerend ontvangen: de ontvanger controleert op inkomende berichten en zet zijn uitvoering voort, onafhankelijk daarvan of een bericht beschikbaar is.

De keuze van het synchronisatiegedrag hangt af van de specifieke eisen van de toepassing en beïnvloedt de prestaties en het gedrag van het systeem.

### Adressering

Bij de adressering bij message passing maakt men onderscheid tussen directe en indirecte adressering:

- Directe adressering: de zender specificeert expliciet de ontvanger van het bericht. Dit vereist dat de zender de identiteit van de ontvanger kent.
- Indirecte adressering: berichten worden naar een tussenstation (bijv. een mailbox of een poort) verzonden, waar zij door de ontvanger opgehaald kunnen worden. Dit maakt een ontkoppeling van zender en ontvanger mogelijk.

Indirecte adressering kan verschillende vormen aannemen:

- n:m-relatie: algemene mailbox met willekeurige toegang
- n:1-relatie: poort (slechts één ontvanger mag toegang hebben)
- 1:m-relatie: broadcast-communicatie
- 1:1-relatie: pipe (bericht als bytestroom)

Message passing kan op verscheidene manieren geïmplementeerd worden; in Java zou dit bijvoorbeeld via pipes gerealiseerd kunnen worden, die we in het volgende deel nader zullen bekijken.

:::quiz{src="03-12-message-passing.quiz.json"}:::