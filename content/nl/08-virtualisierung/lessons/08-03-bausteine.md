---
title: Technische bouwstenen van virtualisatie
chapter: 08-virtualisierung
lesson: 08-03-bausteine
order: 3
machine_translated: true
---
### Virtuele CPU

Een virtuele CPU (VCPU) vertegenwoordigt een CPU-status voor een VM. De VMM wisselt bij een contextswitch van VM-proces naar een VCPU-status. Een VCPU per VM betekent dat er per VM één VM-proces op de host draait.

### Trap-and-Emulate

Trap-and-Emulate is een mechanisme dat het mogelijk maakt dat een VM kernel-moduscode voor zijn gastbesturingssysteem uitvoert. Het VM-proces draait doorgaans in de user-mode van de host. Wanneer de VM geprivilegieerde code uitvoert die de fysieke kernel-modus vereist, leidt dit op de host tot een fout die via een trap in de VMM wordt afgevangen. De VMM emuleert dan de geprivilegieerde opdracht en werkt de VCPU bij.

### Binary Translation

Binary Translation is een methode waarbij de VMM geprivilegieerde opdrachten van het gastsysteem vervangt door niet-geprivilegieerde opdrachten die de VCPU-status zoals gewenst wijzigen. De VMM moet daarvoor bij de uitvoering van de VCPU ingrijpen. Caching kan hier de prestaties verbeteren.

### Nested Page Tables (NPTs)

Nested Page Tables, ook bekend als Second Level Address Translation (SLAT), zijn een methode waarbij de CPU een additionele, voor gastbesturingssystemen transparante paging-laag ondersteunt. Zonder CPU-ondersteuning worden ze aangeduid als Shadow Page Tables. Met CPU-ondersteuning worden ze Extended Page Tables (EPT) genoemd.

:::quiz{src="08-03-bausteine.quiz.json"}:::