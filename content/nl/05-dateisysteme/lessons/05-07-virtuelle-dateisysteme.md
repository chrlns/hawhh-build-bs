---
title: Virtuele bestandssystemen
chapter: 05-dateisysteme
lesson: 05-07-virtuelle-dateisysteme
order: 7
machine_translated: true
---
### Virtuele bestandssystemen

Virtuele bestandssystemen (VFS) stellen een abstractielaag voor tussen de applicatiesoftware en de verschillende implementaties van bestandssystemen. Ze bieden een uniforme interface voor de toegang tot verschillende bestandssystemetypen, zowel lokale als op netwerk gebaseerde.

Het concept van het VFS stelt besturingssystemen in staat meerdere bestandssystemetypen tegelijkertijd te ondersteunen, zonder dat toepassingen specifiek voor elk bestandssysteem ontwikkeld hoeven te worden. Dit wordt bereikt door de definitie van een gemeenschappelijke abstractielaag die basisbewerkingen zoals het openen, lezen, schrijven en sluiten van bestanden standaardiseert.

In Linux implementeert het VFS bijvoorbeeld een reeks gegevensstructuren en functies die door alle specifieke bestandssystemen geïmplementeerd moeten worden. Daartoe behoren:

- Superblock-operaties: beheer van het volledige bestandssysteem
- I-Node-operaties: beheer van afzonderlijke bestanden
- Bestandsoperaties: afhandeling van geopende bestanden
- Dentry-operaties: beheer van map-entries

Het VFS maakt het mogelijk verschillende bestandssystemen naadloos in het besturingssysteem te integreren. Wanneer een bestandssysteem wordt gekoppeld («gemount»), registreert het zijn specifieke implementaties van de VFS-operaties. Toepassingen kunnen dan via de uniforme VFS-interface op bestanden toegreifen, onafhankelijk davon of het om een lokaal ext4-bestandssysteem, een netwerk-bestandssysteem zoals NFS of een specifiek bestandssysteem zoals procfs gaat.

De voordelen van het VFS-concept zijn veelvoudig:

- Consistente behandeling van bestanden en mappen over verschillende bestandssystemetypen heen
- Mogelijkheid om speciale bestandssystemen voor bepaalde doeleinden te implementeren (bijv. procfs voor procesinformatie)
- Vergemakkelijkte ontwikkeling van nieuwe bestandssystemen
- Vereenvoudigde integratie van netwerk-bestandssystemen

:::quiz{src="05-07-virtuelle-dateisysteme.quiz.json"}:::