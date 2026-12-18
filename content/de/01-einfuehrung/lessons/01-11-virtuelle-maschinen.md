---
title: Virtuelle Maschinen
chapter: 01-einfuehrung
lesson: 01-11-virtuelle-maschinen
order: 11
---
### Virtuelle Maschinen

Virtuelle Maschinen bieten eine Abstraktionsebene über der physischen Hardware und ermöglichen das gleichzeitige Ausführen mehrerer Betriebssysteme auf einem physischen Host. Ein Hypervisor (oder Virtual Machine Monitor) verwaltet die Ressourcenzuteilung zwischen den verschiedenen virtuellen Maschinen.

Dieser Ansatz bietet erhebliche Vorteile in Bezug auf Isolation und Ressourcennutzung. Verschiedene Betriebssysteme können nebeneinander auf derselben Hardware laufen, ohne sich gegenseitig zu beeinflussen. Dies ist besonders nützlich in Serverumgebungen, wo es eine effiziente Konsolidierung von Ressourcen ermöglicht.

Die Herausforderungen bei virtuellen Maschinen liegen im Overhead durch die zusätzliche Abstraktionsschicht und in der komplexen Ressourcenverwaltung und dem Scheduling durch den Hypervisor. Wir werden uns dem Thema Virtualisierung in [Kapitel 8: Virtualisierung](../../pages/08-virtualisierung/08-01-vorteile.html) widmen.

### Hybride Ansätze

In der Praxis verwenden viele moderne Betriebssysteme hybride Ansätze, die Eigenschaften verschiedener Strukturen kombinieren. Der Linux-Kernel beispielsweise, obwohl ursprünglich monolithisch konzipiert, hat durch die Einführung von ladbaren Kernelmodulen einige Eigenschaften eines modularen Systems übernommen.

Windows NT und macOS (Darwin) sind weitere Beispiele für hybride Kernel, die versuchen, die Vorteile verschiedener Ansätze zu nutzen. Sie kombinieren einen kleinen Kernel mit zusätzlichen Diensten, die teilweise im Kernelmodus und teilweise im Benutzermodus laufen.

Diese hybriden Ansätze streben einen Kompromiss zwischen Leistung, Flexibilität und Wartbarkeit an. Sie erlauben es, die Vorteile verschiedener Strukturen zu nutzen und gleichzeitig ihre jeweiligen Nachteile zu minimieren.

Die Wahl der Betriebssystem-Struktur hängt von verschiedenen Faktoren ab, einschließlich der Zielplattform, der Leistungsanforderungen und der gewünschten Flexibilität. Jeder Ansatz hat seine spezifischen Stärken und Schwächen.

Ein Betriebssystem für ein fest definiertes Computersystem, z. B. ein embedded design, vielleicht mit geringen Ressourcen, wird mit einem fest definierten monolithischen Kern möglicherweise sinnvoller betrieben als mit einem flexiblen, aber komplexeren Microkernel.

:::quiz{src="01-11-virtuelle-maschinen.quiz.json"}:::
