---
title: Zugriffstechniken
chapter: 06-eingabeausgabe
lesson: 06-03-zugriffstechniken
order: 3
---
### Zugriffstechniken

Für den Zugriff auf I/O-Geräte und deren Controller existieren verschiedene Techniken, die sich in ihrer Effizienz und Komplexität unterscheiden. Die drei Hauptmethoden sind der port-basierte Zugriff, Memory-Mapped I/O und Direct Memory Access (DMA).

#### Port-basierter Zugriff

Beim port-basierten Zugriff, auch als Programmed I/O bekannt, verwendet die CPU spezielle Befehle, um auf die Register des Controllers zuzugreifen. Diese Methode nutzt einen separaten I/O-Adressraum, der sich vom Hauptspeicher-Adressraum unterscheidet. Typische Befehle sind `in` zum Lesen und `out` zum Schreiben von Daten.

Ein Beispiel in x86-Assembler könnte wie folgt aussehen:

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

Dieser Code liest 12 Bytes (4 x 32 Bit) von einem I/O-Port. Der port-basierte Zugriff ist relativ einfach zu implementieren, benötigt aber viel Arbeit der CPU.

#### Memory-Mapped I/O

Bei Memory-Mapped I/O werden die Register und der Speicher des Controllers in den Adressraum des virtuellen Speichers eingeblendet. Dies ermöglicht den Zugriff auf I/O-Geräte mit denselben Befehlen, die auch für normale Speicherzugriffe verwendet werden. Der Vorteil liegt in der einheitlichen Behandlung von Speicher- und I/O-Operationen, was die Programmierung vereinfacht und potenziell die Leistung verbessert.

Gerade bei Geräten, die selbst über eigene Speicherbereiche verfügen, bspw. Grafikkarten mit ihrem Videospeicher, werden per MMIO angesprochen.

#### Direct Memory Access (DMA)

DMA ist eine fortgeschrittene Technik, die es ermöglicht, große Datenmengen direkt zwischen I/O-Geräten und dem Hauptspeicher zu übertragen, ohne die CPU für jeden Datentransfer zu beanspruchen. Bei dieser Methode übergibt das Betriebssystem dem DMA-Controller die Anfangsadresse und Größe des betreffenden Hauptspeicherbereichs. Der DMA-Controller steuert dann selbstständig den Datentransfer zwischen dem Gerätecontroller und dem Hauptspeicher.

Nach Abschluss der Operation informiert der DMA-Controller das Betriebssystem mittels eines Interrupts über das Ende des Transfers. DMA ist besonders effizient für die Übertragung großer Datenmengen, da es die CPU entlastet und parallele Verarbeitung ermöglicht.

Die Wahl der geeigneten Zugriffstechnik hängt von verschiedenen Faktoren ab, wie der Art des Gerätes, der benötigten Übertragungsgeschwindigkeit und der Systemarchitektur. Moderne Betriebssysteme implementieren oft eine Kombination dieser Techniken, um die Effizienz der I/O-Operationen zu optimieren und die Systemressourcen bestmöglich zu nutzen.

:::quiz{src="06-03-zugriffstechniken.quiz.json"}:::
