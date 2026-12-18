---
title: Linux Kernel Development Community
chapter: 01-einfuehrung
lesson: 01-14-linux-kernel-development-community
order: 14
machine_translated: true
---
### Linux Kernel Development Community

Een van de opmerkelijkste aspecten van Linux destijds is zijn ontwikkelgemeenschap. Het open ontwikkelproces van de Linux-kernel is een voorlopig voorbeeld van geslaagde open-source-ontwikkeling en gedistribueerde samenwerking en heeft in het algemeen de open-source-gemeenschap gestimuleerd. Ook het versiebeheersysteem Git ontstond oorspronkelijk voor de ontwikkeling van de Linux-kernel (Linus Torvalds had hier ook zijn vingers bij).

De actuele Linux-bronnen zijn beschikbaar onder [https://www.kernel.org](https://www.kernel.org) en de communicatie van de community loopt voornamelijk via de Linux Kernel Mailing List (lkml). De codebase is opgesplitst in subsystemen, waarbij elk subsystem een eigen maintainer heeft. Deze structuur is hiërarchisch georganiseerd, met Linus Torvalds bovenaan als de uiteindelijke besluitvormingsinstantie voor wijzigingen aan de kernel.

Deze combinatie van technische kracht en gemeenschappelijke ontwikkeling maakt Linux tot een interessant studie-object voor iedereen die zich met besturingssystemen bezighoudt. Het belichaamt veel van de beginselen en concepten die we hier zullen bespreken en biedt tegelijkertijd praktische inzichten in de uitdagingen en oplossingen van de moderne besturingssysteemontwikkeling. Er is voor ons dus meer dan genoeg reden om Linux in de loop van het document steeds weer als praktisch voorbeeld te betrekken.

:::info{title="Welke programmeertaal?"}
De vraag in welke programmeertaal besturingssysteem-kernen worden gemaakt, kan vrij snel worden beantwoord: vrijwel altijd C, met een beetje assembler.

Er zijn experimentele besturingssystemen die bijvoorbeeld proberen Java in de kernel te integreren, maar de praktische geschiktheid hiervan is twijfelachtig. Interressanter zijn de benaderingen die de relatief nieuwe programmeertaal Rust gebruiken, die vrij goed compatibel is met C-modules. Linus Torvalds heeft aangekondigd Rust-code in de Linux-kernel te accepteren.

Er staat te verwachten dat Rust op lange termijn de taal C zal vervangen als hoofdtaal voor de systeemontwikkeling.
:::

:::quiz{src="01-14-linux-kernel-development-community.quiz.json"}:::