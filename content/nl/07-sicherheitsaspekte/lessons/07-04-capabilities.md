---
title: Capabilities
chapter: 07-sicherheitsaspekte
lesson: 07-04-capabilities
order: 4
machine_translated: true
---
### Capabilities

Capabilities stellen een alternatieve benadering voor toegangscontrole voor die verschilt van ACL's. Bij dit concept worden de toegangsrechten niet per object, maar per subject (proces of gebruiker) opgeslagen. Elk proces beschikt over een lijst van capabilities die de toegestane operaties op bepaalde objecten definieert.

Een wezenlijk voordeel van capabilities ligt in hun efficiëntie bij de uitvoering. Omdat een proces zijn toegangsrechten direct bij zich draagt, is geen tijdrovende doorzoeking van ACL's nodig. Dit kan vooral in systemen met frequente toegangscontroles leiden tot aanzienlijke verbeteringen van de performance.

Daarnaast ondersteunen capabilities het principe van de inkapseling van processen zeer goed. Een proces kan alleen toegang verkrijgen tot die objecten waarvoor het expliciet capabilities bezit. Dit vergemakkelijkt de implementatie van het principe van de minste privileges en kan de veiligheid van het totale systeem verhogen.

De capability-benadering brengt echter ook uitdagingen met zich mee. Een wezenlijk nadeel is de moeilijkheid om toegangsrechten op een bepaald object te ontnemen of te wijzigen. Omdat de rechten gedecentraliseerd bij de processen worden opgeslagen, vereist een dergelijke wijziging potentieel het doorzoeken en bijwerken van alle processen in het systeem.

Ondanks deze uitdagingen vinden capabilities toepassing in verschillende moderne besturingssystemen en veiligheidsarchitecturen, vaak in combinatie met andere toegangscontrole-mechanismen. Zij bieden vooral in verdeelde systemen en mikrokernel-architecturen interessante mogelijkheden voor de implementatie van fijngranulaire toegangscontrole.

De keuze tussen ACL's en capabilities - of een combinatie van beide benaderingen - hangt af van de specifieke eisen en karaktereigenschappen van het respectievelijke systeem. Moderne besturingssystemen hebben de neiging om flexibele frameworks te implementeren die verschillende toegangscontrole-mechanismen ondersteunen en zo een optimale aanpassing aan verschillende veiligheidsvereisten mogelijk maken.

:::quiz{src="07-04-capabilities.quiz.json"}:::