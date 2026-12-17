---
title: Master Boot Record und Partitionen
chapter: 05-dateisysteme
lesson: 05-05-master-boot-record-und-partitionen
order: 5
---
### Master Boot Record und Partitionen

Der Master Boot Record (MBR) ist ein spezieller Bereich am Anfang eines Datenträgers, der grundlegende Informationen über die Partitionierung und den Bootvorgang enthält. Er besteht typischerweise aus:

- Einem Bootloader-Code: ausführbarer Code, mit dem entweder der Kernel oder (häufiger) leistungsfähigere Systemloader wie GRUB gestartet wird.
- Einer Partitionstabelle
- Einer Signatur zur Identifikation des MBR

Partitionen ermöglichen die Unterteilung eines physischen Datenträgers in logische Einheiten, die jeweils ein eigenes Dateisystem enthalten können. Dies erlaubt die Koexistenz verschiedener Betriebssysteme auf einem Datenträger und eine flexiblere Organisation des Speicherplatzes.

:::image{src="../media/plattenlayout.svg" alt="Aufbau eines blockorientierten Datenträgers: MBR mit Bootloader und Partitionstabelle, dahinter Partitionen und freie Bereiche" caption="Blockorientierter Datenträger: MBR, Partitionstabelle und Partitionen"}:::

Der klassische Bootvorgang (Legacy Boot) beginnt mit dem BIOS, das den MBR einliest und dessen Boot-Code ausführt. Der MBR-Code identifiziert die aktive Partition, lädt deren Bootblock und übergibt die Kontrolle an das dort gespeicherte Betriebssystem. Moderne Systeme nutzen UEFI: Dieses bootet üblicherweise nicht über den MBR, sondern über die GUID Partition Table (GPT) und die EFI-Systempartition; aus Kompatibilitätsgründen kann UEFI aber auch von MBR-Disks booten (CSM/„Legacy Support“).

Modernere Dateisysteme wie ext4 oder NTFS bauen auf den hier diskutierten Grundprinzipien auf und erweitern sie um fortgeschrittene Funktionen wie Journaling, Verschlüsselung und dynamische I-Node-Allokation.

:::quiz{src="05-05-master-boot-record-und-partitionen.quiz.json"}:::
