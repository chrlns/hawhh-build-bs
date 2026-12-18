---
title: Adresberekening
chapter: 04-speicherverwaltung
lesson: 04-02-adressberechnung
order: 2
machine_translated: true
---
### Adresberekening

Bij de adresberekening maakt men onderscheid tussen logische (virtuele) en fysische adressen. Logische adressen zijn referenties naar geheugenplaatsen, zonder dat hun echte hoofdgeheugenadres bekend is. Een vertaling naar fysische adressen moet door het systeem (besturingssysteem of hardware) worden uitgevoerd. Fysische adressen daarentegen zijn de absolute adressen van geheugenplaatsen in het echte hoofdgeheugen.

De dynamische adresomzetting tijdens runtime is een centrale taak van de Memory Management Unit (MMU). De MMU is bij de meeste computersystemen inmiddels onderdeel van de CPU. Zij beeldt logische adressen af op echte hoofdgeheugenadressen.

Een *historische* methode voor adresomzetting gebruikte basis- en limietregisters. Het basisregister bevat het startadres van het procesgeheugengebied. Het echte adres wordt berekend door het logische adres op te tellen bij de waarde van het basisregister. Het limietregister definieert het eindadres van het procesgeheugengebied en dient ter controle op schendingen van de beveiliging.

Het proces van het compileren, linken en laden van een programma in het hoofdgeheugen verduidelijkt de verschillende stadia van de adresberekening. De compiler genereert eerst logische adressen voor de afzonderlijke programmamodules. De linker voegt deze modules samen en genereert een uniforme logische adresruimte. Pas bij het laden van het programma worden de logische adressen door het instellen van het basisregister afgebeeld op echte hoofdgeheugenadressen.

Deze betrekkelijk eenvoudige methoden zijn vervangen door het concept van het virtuele geheugen.

### Eenvoudige toewijzings- en vrijgavemethoden

Er bestaan verschillende (deels historische) methoden voor de toewijzing en vrijgave van hoofdgeheugen. Bij de vaste partitionering wordt het hoofdgeheugen verdeeld in een vaste hoeveelheid partities. Elk proces belegt precies één partitie. Dit maakt eenvoudig beheer mogelijk, maar leidt vaak tot inefficiënt geheugengebruik door interne fragmentatie. Er zijn varianten met een uniforme of een verschillende partitieomvang.

De dynamische partitionering is flexibeler. Hier worden partities in een variabele hoeveelheid en grootte aangepast aan de processen. Dit maakt efficiënter geheugengebruik mogelijk, maar vergt wel complexere beheeralgoritmen. Belangrijke placeerstrategieën zijn First-Fit (eerste passende partitie), Next-Fit (volgende passende partitie vanaf de laatste toewijzing) en Best-Fit (partitie met de minste fragmentatie).

*[in uitvoering]*

### Implementatieaspecten

Bij de implementatie van geheugenbeheer worden verschillende technieken toegepast. Een mogelijkheid is het gebruik van bitmaps, waarbij aan elke geheugeneenheid één bit is toegewezen die de bezetstatus aangeeft. Dit maakt een compacte weergave mogelijk, maar bemoeilijkt het zoeken naar aaneengesloten vrije gebieden.

Een alternatieve implementatie gebruikt gekoppelde lijsten («lijsten van vrije gebieden»). Hierbij wordt in een dubbel gekoppelde lijst voor elk vrij geheugengebied het beginadres en de lengte opgeslagen. Dit vergemakkelijkt het beheer van aaneengesloten vrije gebieden, maar vergt wel meer beheerinspanning bij wijzigingen.

*[in uitvoering]*

Een belangrijk aspect van geheugenbeheer is het uitwisselen van processen. Als niet alle processen tegelijk in het hoofdgeheugen kunnen worden gehouden, moeten mechanismen voor tijdelijke uitwisseling naar secundair geheugen worden geïmplementeerd (swapping).

De meest geavanceerde (en tegenwoordig meest gebruikte) methode is het virtuele geheugen, dat een automatische, voor de programmeur transparante verdeling en uitwisseling van delen van processen mogelijk maakt.