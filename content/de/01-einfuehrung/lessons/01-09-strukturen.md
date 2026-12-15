---
title: Betriebssystem-Strukturen
chapter: 01-einfuehrung
lesson: 01-09-strukturen
order: 9
---
Die Struktur eines Betriebssystems bestimmt maßgeblich seine Leistungsfähigkeit, Flexibilität, Sicherheit und Wartbarkeit. Im Laufe der Entwicklung von Betriebssystemen haben sich verschiedene Ansätze herausgebildet, jeder mit spezifischen Vor- und Nachteilen. In diesem Abschnitt werden wir die wichtigsten Betriebssystem-Strukturen untersuchen und ihre Eigenschaften vergleichen.

### Monolithische Systeme

Monolithische Systeme stellen den traditionellen Ansatz der Betriebssystem-Architektur dar. In dieser Struktur läuft das gesamte Betriebssystem als „ein Programm“ im Kernelmodus. Alle Funktionen des Betriebssystems sind eng miteinander verwoben und teilen sich einen gemeinsamen Adressraum. Dies führt zu einer sehr effizienten Kommunikation zwischen den verschiedenen Teilen des Systems, da Funktionsaufrufe direkt und ohne Overhead erfolgen können. Technisch sind alle Teile des Kernels in ein Programm gelinkt.

Frühe Versionen von Unix und der Linux-Kernel (obwohl der moderne Linux-Kernel als hybrider Kernel betrachtet werden kann) sind Beispiele für monolithische Systeme. Der Hauptvorteil dieser Struktur liegt in ihrer Leistungsfähigkeit, da der direkte Zugriff auf Hardwareressourcen und die enge Integration aller Komponenten eine schnelle Ausführung ermöglichen.

Allerdings bringt diese Struktur auch erhebliche Nachteile mit sich. Die Komplexität und die vielfältigen Abhängigkeiten zwischen den Funktionen machen monolithische Systeme schwer zu warten und zu erweitern. Ein Fehler in einem Teil des Systems kann potenziell das gesamte System zum Absturz bringen, was die Stabilität und Zuverlässigkeit beeinträchtigt.

:::quiz{src="01-09-strukturen.quiz.json"}:::
