---
title: Gang-Scheduling
chapter: 02-prozesse
lesson: 02-11-gang-scheduling
order: 11
machine_translated: true
---
### Gang-Scheduling

Gang-Scheduling is een techniek die speciaal is ontwikkeld voor de optimalisatie van threads die vaak met elkaar communiceren. Bij deze methode worden samenbehorende threads als één groep («gang») beschouwd en gezamenlijk gescheduld.

Het hoofddoel van Gang-Scheduling is om alle leden van een groep tegelijkertijd op verschillende CPU's te laten lopen, mits voldoende CPU's beschikbaar zijn. Dit betekent dat alle threads op alle betrokken CPU's hun tijdsleuven synchroon beginnen en beëindigen.

Het grote voordeel van deze aanpak ligt in de reductie van wachttijden bij inter-threadcommunicatie. Omdat alle threads van een groep tegelijkertijd actief zijn, hoeven zij niet te wachten tot andere threads van hun groep CPU-tijd ontvangen. Dit kan de efficiëntie van applicaties die sterk afhankelijk zijn van threadcommunicatie aanzienlijk vergroten.

Gang-Scheduling kan bijzonder nuttig zijn in omgevingen met intensieve parallelverwerking, zoals wetenschappelijke berekeningen of bepaalde databaseoperaties. Vanuit het oogpunt van cache-efficiëntie kan deze methode suboptimaal zijn wanneer de processen geen (grote) gemeenschappelijke cache bezitten en gezamenlijk gebruikte gegevens van threads in verschillende processor-caches synchroon gehouden moeten worden.

:::quiz{src="02-11-gang-scheduling.quiz.json"}:::