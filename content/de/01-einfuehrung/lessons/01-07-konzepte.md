---
title: Betriebssystem-Konzepte
chapter: 01-einfuehrung
lesson: 01-07-konzepte
order: 7
---
Moderne Betriebssysteme basieren auf einer Reihe fundamentaler Konzepte, die sich im Laufe der Zeit entwickelt haben. Sie bilden die Grundlage für die komplexen Softwaresysteme, die wir heute verwenden. In diesem Abschnitt werden wir die wichtigsten Bestandteile eines Betriebssystems und ihre Funktionen näher betrachten.

### Bestandteile des Betriebssystems

Ein modernes Betriebssystem besteht aus mehreren Komponenten, die zusammenarbeiten, um die Hardware zu verwalten und eine Schnittstelle für Anwendungsprogramme bereitzustellen. Die Hauptkomponenten umfassen den Kernel, die Shell, Treiber und verschiedene Scheduler bzw. Manager.

Der **Kernel** bildet das Herzstück des Betriebssystems und operiert im privilegierten Kernelmodus mit direktem Zugriff auf die Hardware. Er ist verantwortlich für grundlegende Aufgaben wie Prozessverwaltung, Speicherverwaltung und die Koordination von Ein- und Ausgabeoperationen. Der Kernel stellt sicher, dass die verschiedenen Teile des Systems reibungslos zusammenarbeiten und die Ressourcen effizient genutzt werden.

:::info{title="Kernel-Modus und User-Modus"}
Das Umschalten zwischen Kernel-Modus und User-Modus ist Aufgabe des Kerns. Im Kernel-Modus hat der ausgeführte Code im Prinzip Vollzugriff auf die Hardware und kann alle Aspekte der Programmausführung und Speicherverwaltung beeinflussen. Es ist leicht verständlich, dass dieser Modus nicht für die Ausführung von Anwendungsprogrammen gedacht ist. Dafür ist der User-Mode gedacht.

Auf x86-CPUs (und auch auf anderen Architekturen) stehen unterschiedliche Schutzstufen von Ring 0 (am höchsten privilegiert) bis Ring 3 (am wenigsten privilegiert) zur Verfügung. Theoretisch könnte das Betriebssystem diese vier Stufen nutzen, um für die Prozesse unterschiedliche Schutzklassen zu definieren. Praktisch nutzen alle modernen Betriebssysteme nur Ring 0 (für den Kernel) und Ring 3 (für Anwendungsprogramme). Das Umschalten zwischen diesen Stufen kostet im Betrieb etwas Rechenaufwand.
:::

Die **Shell** dient als Benutzerschnittstelle und kann entweder grafisch (GUI) oder zeilenbasiert (Kommandozeileninterpreter, Konsole, siehe Abbildung fish-shell) sein. Sie nimmt Befehle des Benutzers entgegen, interpretiert diese und startet oder stoppt Prozesse entsprechend. Die Shell spielt eine entscheidende Rolle in der Interaktion zwischen Benutzer und System und bietet oft Werkzeuge zur Systemverwaltung und Automatisierung von Aufgaben.

:::image{src="images/fish-shell" alt="Eine textbasierte Shell" caption="Eine textbasierte Shell"}:::

**Treiber** sind spezielle Softwarekomponenten, die die Kommunikation zwischen dem Betriebssystem und spezifischer Hardware ermöglichen. Sie abstrahieren die Komplexität der Hardwareschnittstellen und stellen dem Betriebssystem eine einheitliche Schnittstelle zur Verfügung. Wenn der Hersteller der Hardware den Treiber bereitstellt, muss sich das Betriebssystem nicht um die einzelnen Details der spezifischen Hardware kümmern, sondern kann eine gemeinsame Schnittstelle verwenden, bspw. USB oder PCI.

**Scheduler** und verschiedene **Manager** sind für die effiziente Zuteilung und Verwaltung von Systemressourcen wie CPU-Zeit, Arbeitsspeicher und Ein-/Ausgabegeräten verantwortlich. Sie spielen eine entscheidende Rolle bei der Gewährleistung der Systemleistung und -stabilität.

:::quiz{src="01-07-konzepte.quiz.json"}:::
