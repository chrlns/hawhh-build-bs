---
title: Typische procesindeling in het hoofdgeheugen
chapter: 02-prozesse
lesson: 02-02-typisches-prozesslayout-im-hauptspeicher
order: 2
machine_translated: true
---
### Typische procesindeling in het hoofdgeheugen

Aan elk proces wordt een adresruimte in het hoofdgeheugen toegewezen. Typischerwijze is dit een *virtuele adresruimte* (zie de sectie Virtueel geheugen), die voor elk proces een eigen en volledige adresruimte voorziet. De indeling van een proces in het hoofdgeheugen volgt doorgaans een bepaalde structuur die verschillende segmenten omvat.

Deze segmentering dient voor het efficiënte beheer van het procesgeheugen en ondersteunt belangrijke concepten zoals gegevensbescherming en geheugenisolatie tussen verschillende processen. We komen op het geheugenbeheer in het hoofdstuk Geheugenbeheer nader op terug.

Een typische procesindeling bestaat uit de volgende segmenten:

- Programmacode (Text/Code Segment): bevat de uitvoerbare instructies van het programma, schrijfbeschermd, maar uitvoerbaar geheugen
- Gegevens (Data Segment): bevat globale variabelen en statische gegevens, geïnitialiseerd en niet-geïnitialiseerd (BSS Segment)
- Heap (Heap Segment): gebied voor dynamisch tijdens de looptijd gealloceerd geheugen (`malloc()` en `free()`)
- Stack (Stack Segment): bewaart lokale variabelen, aanroep- en functieparameters en retouradressen evenals programmargumenten en omgevingsvariabelen
- Memory-mapped Regions: gebieden waarin bijvoorbeeld grote bestanden of bibliotheksfuncties in kaart gebracht kunnen worden

Het programmacode-gedeelte is doorgaans schrijfbeschermd, terwijl de andere segmenten zowel leesbaar als beschrijfbaar zijn. Bovendien kunnen segmenten afhankelijk van de processorarchitectuur als uitvoerbaar of niet-uitvoerbaar gemarkeerd zijn. Dit kan de veiligheid verhogen, omdat bijvoorbeeld in de stack gesmokkelde code niet kan worden uitgevoerd (zie het hoofdstuk [Beveiligingsaspecten](../../pages/07-sicherheitsaspekte/07-01-bedrohungen-grundlagen.html)).

De heap groeit op sommige architecturen van lage naar hoge adressen, terwijl de stack in de tegenovergestelde richting groeit (zie afbeelding Typische geheugenindeling voor C-programma's).

:::image{src="../media/prozesslayout.svg" alt="Vereenvoudigde procesindeling: stack boven, heap, gegevens, programmacode onderaan" caption="Vereenvoudigd overzichtsbeeld van de procesindeling"}:::

:::image{src="images/Memory-Layout-of-C-Program.png" alt="Typische geheugenindeling voor C-programma's (Bron: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)" caption="Typische geheugenindeling voor C-programma's (Bron: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)"}:::

### Implementatie van processen: procestabel / procescontroleblok (PCB)

Het beheer van processen door het besturingssysteem gebeurt via speciale gegevensstructuren, in het bijzonder de procestabel en het procescontroleblok (PCB). De procestabel bevat voor elk actief proces een vermelding die naar het behorende PCB verwijst. Het procescontroleblok is een complexe gegevensstructuur die alle relevante informatie over een proces bewaart.

In een typisch Unix-systeem bevat het PCB onder meer de volgende velden:

- Proces-ID (PID), ouder-PID (PPID), gebruikers-ID (UID), groeps-ID (GID)
- Procestoestand (Running, Ready, Blocked, etc.) en prioriteit
- Geheugenbeheer (wijzers naar Text-, Data- en Stack-segmenten, Page Tables)
- Bestandsbeheer (File Descriptor Table, werkmap, root-map)
- Contextinformatie (registerinhouden van de laatste contextwissel, programteller, stackpointer, FPU-status)
- Planningsinformatie (tijdquantum, laatste uitvoeringstijd, CPU-tijd)
- Signalafhandeling (signaal-masks, uitstaande signalen)
- Procesgroep-ID
- Accountinginformatie (CPU-tijd, reële tijd, kindproces-tijden)

:::quiz{src="02-02-typisches-prozesslayout-im-hauptspeicher.quiz.json"}:::