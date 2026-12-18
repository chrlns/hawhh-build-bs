---
title: Master Boot Record en partities
chapter: 05-dateisysteme
lesson: 05-05-master-boot-record-und-partitionen
order: 5
machine_translated: true
---
### Master Boot Record en partities

De Master Boot Record (MBR) is een speciaal gebied aan het begin van een gegevensdrager dat basisinformatie bevat over de partitie-indeling en het opstartproces (bootproces). Het bestaat typischerwijs uit:

- Een bootloader-code: uitvoerbare code waarmee óf de kern óf (vaak) krachtigere systeemloaders zoals GRUB opgestart wordt.
- Een partitietabel
- Een signatuur voor de identificatie van de MBR

Partities maken de onderverdeling van een fysieke gegevensdrager in logische eenheden mogelijk die elk een eigen bestandssysteem kunnen bevatten. Dit laat het bestaan van verschillende besturingssystemen naast elkaar op een gegevensdrager toe en een flexibelere organisatie van de opslagruimte.

:::image{src="../media/plattenlayout.svg" alt="Opbouw van een blokgeoriënteerde gegevensdrager: MBR met bootloader en partitietabel, daarachter partities en vrije gebieden" caption="Blokgeoriënteerde gegevensdrager: MBR, partitietabel en partities"}:::

Het klassieke opstartproces (Legacy Boot) begint met het BIOS, dat de MBR inleest en de bootcode ervan uitvoert. De MBR-code identificeert de actieve partitie, laadt het bootblok ervan en draagt de controle over aan het daar opgeslagen besturingssysteem. Moderne systemen gebruiken UEFI: dit boot doorgaans niet via de MBR, maar via de GUID Partition Table (GPT) en het EFI-systeempartitie; om compatibiliteitsredenen kan UEFI echter ook van MBR-disks booten (CSM/«Legacy Support»).

Modernere bestandssystemen zoals ext4 of NTFS bouwen voort op de hier besproken basisprincipes en zetten ze uit met geavanceerde functies zoals journaling, versleuteling en dynamische I-Node-toewijzing.

:::quiz{src="05-05-master-boot-record-und-partitionen.quiz.json"}:::