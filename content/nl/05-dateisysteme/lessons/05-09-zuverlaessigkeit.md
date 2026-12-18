---
title: Betrouwbaarheid van bestandssystemen
chapter: 05-dateisysteme
lesson: 05-09-zuverlaessigkeit
order: 9
machine_translated: true
---
De betrouwbaarheid van bestandssystemen is een belangrijk aspect, omdat gegevensverlies of -corruptie ernstige gevolgen voor gebruikers en toepassingen kan hebben. Met name onverwachte systeemcrashes of stroomstoringen kunnen leiden tot inconsistenties in het bestandssysteem wanneer gegevens in de cache nog niet naar de gegevensdrager geschreven zijn. Om deze uitdagingen het hoofd te bieden zijn verschillende mechanismen voor consistentiecontrole en -herstel ontwikkeld.

### Consistentiecontrole en -herstel

Het basisidee van de consistentiecontrole bestaat erin de actuele toestand van het bestandssysteem te vergelijken met de verwachte consistente toestand en bij afwijkingen corrigerend in te grijpen. Dit gebeurt typischerwijs via speciale hulpmiddelen die op de desbetreffende bestandssysteemstructuur zijn afgestemd. Voorbeelden hiervan zijn `scandisk` voor FAT-bestandssystemen, `chkdsk` voor NTFS en `fsck` voor op Unix gebaseerde systemen.

Deze hulpmiddelen voeren een reeks controles uit om verschillende soorten inconsistenties te detecteren en te verhelpen. Tot de meest voorkomende problemen behoren:

- Verloren blokken die noch als bezet noch als vrij gemarkeerd zijn
- Dubbel toegewezen blokken die per abuis aan meerdere bestanden zijn toegewezen
- Inconsistenties in mapstructuren
- Foutieve bestandsattributen of metadata

Sommige hulpmiddelen controleren ook de gegevensblokken door checksummen te vormen en te vergelijken met in de metadata bewaarde checksummen. Dit is best zinvol, omdat de schijven in mechanische harde schijven in de loop der tijd oppervlakte-defecten ontwikkelen. Deze defecten zorgen ervoor dat afzonderlijke blokken van de harde schijf niet meer gelezen kunnen worden. Omdat de nutsgegevens (dus de gegevensblokken) een veel groter deel uitmaken van de totale gegevens dan de metadata van het bestandssysteem, is het waarschijnlijker dat deze fouten eerst in de nutsgegevens optreden, die bij de hierboven beschreven consistentiecontrole niet zouden opvallen.

Ook Solid State Disks (SSD's) verouderen in de loop der tijd, waardoor gegevensblokken naarmate de tijd verstrijkt steeds moeilijker leesbaar worden. Actuele bestandssystemen zoals ZFS of btrfs bewaren daarom in principe checksummen voor alle gegevensblokken, zodat deze fouten in elk geval gedetecteerd worden (ook al worden ze nog niet verholpen).

:::quiz{src="05-09-zuverlaessigkeit.quiz.json"}:::