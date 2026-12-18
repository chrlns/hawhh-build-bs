---
title: Toegangscontrole en bronnenbeheer
chapter: 07-sicherheitsaspekte
lesson: 07-03-zugriffskontrolle
order: 3
machine_translated: true
---
De effectieve controle van de toegang tot bronnen en hun beheer zijn fundamentele aspecten van de besturingssysteembeveiliging. In dit deel worden drie centrale concepten behandeld: beveiligingsdomeinen, access control lists en capabilities. Deze mechanismen vormen de basis voor de implementatie van veiligheidsbeleid in moderne besturingssystemen.

### Beveiligingsdomeinen

Beveiligingsdomeinen stellen een concept voor voor de structurering en controle van toegangsrechten in besturingssystemen. Een domein kan gedefinieerd worden als een verzameling van (object, rechten)-paren, waarbij elk paar een specifiek object en een deelverzameling van operaties specificeert die op dat object mogen worden uitgevoerd.

In de praktijk wordt vaak voor elke gebruiker een eigen beveiligingsdomein ingericht, dat vastlegt welke acties deze gebruiker mag uitvoeren. Een wezenlijk kenmerk van beveiligingsdomeinen is dat een proces altijd binnen een bepaald beveiligingsdomein wordt uitgevoerd. Dit maakt een granulaire controle van de toegangsrechten op systeemniveau mogelijk.

Een inzichtelijk voorbeeld van de implementatie van beveiligingsdomeinen vindt men in UNIX-gebaseerde systemen (met inbegrip van Linux). Hier wordt een domein gedefinieerd door de combinatie van User ID (UID) en Group ID (GID). Bij het aanmeldproces worden deze ID's toegewezen aan de gebruiker respectievelijk aan de gebruikersshell. Processen erven deze waarden, die vervolgens worden gebruikt voor de controle van toegangsrechten.

Het gebruik van beveiligingsdomeinen maakt het voor besturingssystemen mogelijk om het principe van de minste privileges (Principle of Least Privilege) uit te voeren. Dit principe zegt dat elk proces alleen moet zijn uitgerust met de minimaal noodzakelijke rechten om zijn taken te vervullen. Daardoor wordt de potentiële omvang van de schade in het geval van compromittering aanzienlijk beperkt.

### Access control lists (ACL's)

Access control lists (ACL's) stellen een flexibel mechanisme voor voor de implementatie van fijngranulaire toegangscontroles. Bij deze benadering wordt voor elk te beschermen object een lijst bijgehouden die vastlegt welke subjecten (processen of gebruikers die toegang zoeken) welke rechten op het object hebben.

Een wezenlijk voordeel van ACL's ligt in hun flexibiliteit. Zij maken het definiëren van zeer specifieke toegangsrechten mogelijk, die verder kunnen gaan dan de klassieke lees-, schrijf- en uitvoeringsrechten (RWX). Dit maakt een precieze aanpassing van de toegangsrechten aan de eisen van complexe systemen en applicaties mogelijk.

Daarnaast ondersteunen ACL's het concept van op rollen gebaseerde toegangscontrole (Role-Based Access Control, RBAC). Hierbij kunnen toegangsrechten niet alleen aan afzonderlijke gebruikers, maar ook aan groepen of rollen worden toegewezen. Dit vereenvoudigt het beheer van toegangsrechten in grote organisaties aanzienlijk, omdat gebruikers eenvoudig rollen kunnen worden toegewezen in plaats van dat individuele rechten voor elke gebruiker en elk object gedefinieerd hoeven te worden.

*[in uitvoering]*

Ondanks hun flexibiliteit hebben ACL's ook nadelen. Het beheer van ACL's kan bij een groot aantal objecten en gebruikers complex worden. Bovendien kan de controle van toegangsrechten bij omvangrijke ACL's tot prestatieverlies leiden, omdat voor elke toegang de betreffende lijst doorzocht moet worden.