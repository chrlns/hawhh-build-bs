---
title: Virtueel geheugen
chapter: 04-speicherverwaltung
lesson: 04-03-virtueller-speicher
order: 3
machine_translated: true
---
Het virtuele geheugen is een belangrijk concept van moderne besturingssystemen dat een abstractie biedt van het fysische hoofdgeheugen. Het maakt het mogelijk programma's uit te voeren die groter zijn dan het beschikbare fysische hoofdgeheugen, doordat het de adresruimte van een proces van het fysische geheugen ontkoppelt. Het basisprincipe bestaat erin alleen de momenteel benodigde delen van een programma in het hoofdgeheugen te houden en de rest op te slaan op een secundair opslagmedium, typisch de ssd/schijf.

De belangrijkste voordelen van het virtuele geheugen zijn:

- Grotere adressruimtes: Programma's kunnen een grotere adresruimte gebruiken dan er fysisch aanwezig is.
- Vereenvoudigde programmering: Ontwikkelaars hoeven zich niet bezig te houden met het beheer van het beperkte fysische geheugen.
- Verbeterde multitasking: Er kunnen meer processen tegelijk in het geheugen worden gehouden.
- Beveiliging: Elk proces krijgt een eigen virtuele adresruimte, wat de isolatie en daarmee de veiligheid verbetert.

De implementatie van het virtuele geheugen is gebaseerd op het verdelen van het geheugen in kleine eenheden die tussen hoofdgeheugen en secundair geheugen kunnen worden uitgewisseld. De twee belangrijkste aanpakken hiervoor zijn paging en segmentatie, waarbij paging vanwege zijn flexibiliteit en efficiëntie in moderne systemen de boventoon voert.

### Paging

Paging is een methode van geheugenbeheer waarbij het virtuele en het fysische geheugen in even grote blokken worden verdeeld. Deze blokken worden aangeduid als «pagina's» (pages) in het virtuele geheugen en als «page frames» in het fysische geheugen. Typische paginagroottes zijn 4 KiB, 8 KiB of 16 KiB, waarbij moderne systemen ook grotere pagina's kunnen ondersteunen.

Het paging-systeem beheert de toewijzing van virtuele pagina's aan fysische page frames. Wanneer een proces naar een virtueel adres toegaat dat niet in het hoofdgeheugen bevindt, treedt een paginafout (page fault) op. Het besturingssysteem laadt dan de benodigde pagina van de schijf in het hoofdgeheugen, mogelijk waarbij het een andere pagina daaruit verwijdert.

#### Afbeelding van virtuele naar echte adressen

De afbeelding van virtuele naar fysische adressen is een wezenlijk aspect van het paging-systeem. Een virtueel adres bestaat uit twee delen:

- Paginanummer: identificeert de virtuele pagina
- Offset: positie binnen de pagina

De omzetting gebeurt in meerdere stappen:

1. Extractie van het paginanummer uit het virtuele adres
2. Opzoeken van het overeenkomstige page framenummer in de paginatabel
3. Combinatie van het page framenummer met de offset tot het vormen van het fysische adres

:::image{src="../media/paging-adressuebersetzung.svg" alt="Schema van de paging-adresomzetting: virtueel adres in paginanummer en offset, opzoeken in de paginatabel, combineren tot het fysische adres" caption="Adresomzetting bij paging: paginanummer via de paginatabel, offset ongewijzigd overgenomen"}:::

*[in uitvoering]*