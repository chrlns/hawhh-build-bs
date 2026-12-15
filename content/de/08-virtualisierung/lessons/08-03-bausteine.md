---
title: Technische Bausteine der Virtualisierung
chapter: 08-virtualisierung
lesson: 08-03-bausteine
order: 3
---
### Virtuelle CPU

Eine virtuelle CPU (VCPU) stellt einen CPU-Status für eine VM dar. Der VMM wechselt beim Context-Switch von VM-Prozess auf einen VCPU-Zustand. Eine VCPU pro VM bedeutet, dass ein VM-Prozess auf dem Host pro VM läuft.

### Trap-and-Emulate

Trap-and-Emulate ist ein Mechanismus, der es ermöglicht, dass eine VM Kernel-Mode-Code für ihr Gast-Betriebssystem ausführt. Der VM-Prozess läuft typischerweise im User-Mode des Hosts. Wenn die VM privilegierten Code ausführt, der den physischen Kernel-Mode erfordert, führt dies auf dem Host zu einem Fehler, der über einen Trap im VMM abgefangen wird. Der VMM emuliert dann den privilegierten Befehl und aktualisiert die VCPU.

### Binary Translation

Binary Translation ist eine Methode, bei der der VMM privilegierte Befehle des Gast-Systems durch unprivilegierte Befehle ersetzt, die den VCPU-Status wie gewünscht modifizieren. Der VMM muss dazu der Ausführung der VCPU vorgreifen. Caching kann hier die Performance verbessern.

### Nested Page Tables (NPTs)

Nested Page Tables, auch bekannt als Second Level Address Translation (SLAT), sind eine Methode, bei der die CPU eine weitere für Gast-Betriebssysteme transparente Paging-Ebene unterstützt. Ohne CPU-Unterstützung werden sie als Shadow Page Tables bezeichnet. Mit CPU-Unterstützung werden sie als Extended Page Tables (EPT) bezeichnet.

:::quiz{src="08-03-bausteine.quiz.json"}:::
