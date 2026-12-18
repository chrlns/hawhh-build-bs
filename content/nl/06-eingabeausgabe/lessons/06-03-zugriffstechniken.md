---
title: Toegangstechnieken
chapter: 06-eingabeausgabe
lesson: 06-03-zugriffstechniken
order: 3
machine_translated: true
---
### Toegangstechnieken

Voor de toegang tot I/O-apparaten en hun controllers bestaan er verschillende technieken die in efficiëntie en complexiteit van elkaar verschillen. De drie belangrijkste methoden zijn de poortgebaseerde toegang, Memory-Mapped I/O en Direct Memory Access (DMA).

#### Poortgebaseerde toegang

Bij de poortgebaseerde toegang, ook bekend als Programmed I/O (geprogrammeerde I/O), gebruikt de CPU specifieke instructies om toegang te krijgen tot de registers van de controller. Deze methode maakt gebruik van een afzonderlijke I/O-adresruimte die verschilt van de adresruimte van het hoofdgeheugen. Typische instructies zijn `in` om gegevens te lezen en `out` om gegevens te schrijven.

Een voorbeeld in x86-assembler zou er als volgt kunnen uitzien:

```
mov ecx, 4
loop: jz end
  in eax, 0x10  # Lese 32 Bit von Port 16 (0x10)
  mov [ebx], eax
  add ebx, 1
  sub ecx, 1
  jmp loop
end:
```

Deze code leest 12 bytes (4 x 32 bit) van een I/O-poort. De poortgebaseerde toegang is relatief eenvoudig te implementeren, maar vergt veel werk van de CPU.

#### Memory-Mapped I/O

Bij Memory-Mapped I/O worden de registers en het geheugen van de controller gemapt in de adresruimte van het virtuele geheugen. Dit maakt toegang tot I/O-apparaten mogelijk met dezelfde instructies die ook voor normale geheugentoegangingen worden gebruikt. Het voordeel ligt in de eenheidsmatige behandeling van geheugen- en I/O-operaties, wat de programmering vereenvoudigt en potentieel de prestaties verbetert.

Vooral bij apparaten die zelf over eigen geheugengebieden beschikken, zoals grafische kaarten met hun videogeheugen, worden deze via MMIO aangesproken.

#### Direct Memory Access (DMA)

DMA is een geavanceerde techniek die het mogelijk maakt grote hoeveelheden gegevens rechtstreeks tussen I/O-apparaten en het hoofdgeheugen over te dragen, zonder de CPU voor elke gegevensoverdracht te belasten. Bij deze methode geeft het besturingssysteem de DMA-controller het beginadres en de grootte van het betreffende hoofdgeheugengebied op. De DMA-controller stuurt daarna zelfstandig de gegevensoverdracht tussen de apparaatcontroller en het hoofdgeheugen.

Na afloop van de operatie informeert de DMA-controller het besturingssysteem via een interrupt over het einde van de transfer. DMA is bijzonder efficiënt voor de overdracht van grote gegevenshoeveelheden, omdat het de CPU ontlast en parallelle verwerking mogelijk maakt.

De keuze van de geschikte toegangstechniek hangt af van verschillende factoren, zoals het type apparaat, de benodigde overdrachtssnelheid en de systeemarchitectuur. Moderne besturingssystemen implementeren vaak een combinatie van deze technieken om de efficiëntie van de I/O-operaties te optimaliseren en de systeembronnen zo goed mogelijk te benutten.

:::quiz{src="06-03-zugriffstechniken.quiz.json"}:::