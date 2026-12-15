---
title: Bedrohungen und Grundlagen der Betriebssystemsicherheit
chapter: 07-sicherheitsaspekte
lesson: 07-01-bedrohungen-grundlagen
order: 1
---
## Überblick

In der vernetzten und digitalisierten Welt nehmen Sicherheitsaspekte von Betriebssystemen eine zentrale Rolle ein. Sie bilden das Fundament für den Schutz von Daten, die Integrität von Systemen und die Verfügbarkeit von Diensten. Dieses Kapitel widmet sich der Thematik der Betriebssystemsicherheit

Wir beginnen mit einer Übersicht der Bedrohungslandschaft und der Motivation verschiedener Angreifertypen. Diese Betrachtung führt uns zur fundamentalen Frage, ob es überhaupt möglich ist, vollständig sichere Systeme zu konstruieren. In diesem Kontext wird das Konzept der Trusted Computing Base eingeführt.

Ein Schwerpunkt des Kapitels liegt auf den Mechanismen zur Zugriffskontrolle und Ressourcenverwaltung. Wir untersuchen die Konzepte der Schutzdomänen, Zugriffskontrolllisten und Capabilities, die es Betriebssystemen ermöglichen, den Zugriff auf kritische Ressourcen präzise zu steuern und zu überwachen.

Die Authentifizierung von Benutzern stellt eine weitere Komponente der Systemsicherheit dar. Wir analysieren verschiedene Authentifizierungsmethoden, von klassischen Passwortverfahren über Techniken wie Einmalpasswörter und Challenge-Response-Verfahren bis hin zu biometrischen Ansätzen und modernen Standards wie WebAuthn.

Abschließend widmen wir uns der Untersuchung spezifischer Sicherheitslücken und Angriffstechniken. Wir betrachten Pufferüberlaufangriffe, Code-Reuse-Attacken und subtilere Methoden wie Formatstring-Angriffe. Dabei diskutieren wir auch Gegenmaßnahmen wie Datenausführungsschutz und Address Space Layout Randomization, die von modernen Betriebssystemen implementiert werden, um solche Angriffe zu erschweren.

Die Sicherheit von Betriebssystemen ist von großer Bedeutung für die Integrität und Zuverlässigkeit moderner IT-Systeme. Betriebssysteme bilden die Grundlage für alle darauf aufbauenden Anwendungen und Dienste, wodurch ihre Sicherheit eine zentrale Rolle für die Gesamtsicherheit eines Systems spielt. Die Motivation, sich intensiv mit Betriebssystemsicherheit zu befassen, ergibt sich aus den vielfältigen Bedrohungen, denen IT-Systeme ausgesetzt sind.

Diese Bedrohungen lassen sich in drei Hauptkategorien einteilen, die direkt mit den grundlegenden Schutzzielen der IT-Sicherheit korrespondieren: Vertraulichkeit, Integrität und Verfügbarkeit. Die Gefahr der Enthüllung vertraulicher Daten bedroht die Vertraulichkeit, während die Möglichkeit der Datenmanipulation die Integrität gefährdet. Angriffe, die auf eine Dienstverweigung (Denial of Service) abzielen, bedrohen die Verfügbarkeit von Systemen und Diensten.

Um diesen Bedrohungen effektiv zu begegnen, ist es essentiell, robuste Schutzmechanismen in Betriebssystemen zu implementieren. Diese Mechanismen müssen in der Lage sein, den Zugriff auf Ressourcen präzise zu steuern und eine zuverlässige Authentifizierung von Benutzern zu gewährleisten. Darüber hinaus ist es von großer Bedeutung, typische Softwarefehler zu vermeiden, die zu Sicherheitslücken und Schwachstellen in systemnaher Software führen können.

### Angreifertypen und ihre Motive

Die Vielfalt der potentiellen Angreifer und ihrer Motivationen stellt eine besondere Herausforderung für die Betriebssystemsicherheit dar. Zu den möglichen Angreifern zählen:

- Kriminelle Akteure
- Regierungsorganisationen (z. B. Militär oder Geheimdienste)
- Unternehmen
- Hacker (im Sinne der Hackerethik)

Finanzielle Interessen treiben oft kriminelle Akteure und in manchen Fällen auch Unternehmen an. Strategische Interessen stehen häufig im Vordergrund bei Aktivitäten von Regierungsorganisationen und konkurrierenden Unternehmen. Hacker im traditionellen Sinne der Hackerethik können durch intellektuelle Herausforderungen oder den Wunsch, Schwachstellen aufzudecken, motiviert sein.

### Herausforderungen beim Bau sicherer Systeme

Die Entwicklung wirklich sicherer Computersysteme stellt eine enorme Herausforderung dar. Theoretisch ist es zwar möglich, Software-Systeme auf Korrektheit zu verifizieren, doch in der Praxis erweist sich dies als äußerst aufwändig und oft nicht durchführbar.

Die Komplexität moderner Computersysteme führt zu nicht-deterministischem Verhalten, was die Vorhersage und Kontrolle aller möglichen Systemzustände erschwert. Zudem erfordern Abwärtskompatibilitäten oft die Beibehaltung älterer, möglicherweise weniger sicherer Komponenten. Der immense Aufwand, der für eine vollständige Verifikation nötig wäre, übersteigt in den meisten Fällen die verfügbaren Ressourcen.

Als Lösungsansatz für diese Herausforderungen hat sich das Konzept der Trusted Computing Base (TCB) etabliert. Dieses Konzept zielt darauf ab, den sicherheitskritischen Teil eines Systems zu minimieren und besonders sorgfältig zu implementieren und zu überprüfen.

### Konzept der Trusted Computing Base

Die Trusted Computing Base umfasst alle Komponenten eines Computersystems, die für dessen Sicherheit essentiell sind. Sie beinhaltet sowohl Hardware- als auch Software-Elemente, die zusammen die Grundlage für die Durchsetzung der Sicherheitspolitik des Systems bilden.

Das Ziel bei der Implementierung einer TCB ist es, den Umfang der sicherheitskritischen Komponenten so gering wie möglich zu halten. Dies erleichtert die gründliche Überprüfung und Absicherung dieser Komponenten. Die TCB umfasst typischerweise den Kernel des Betriebssystems, sicherheitsrelevante Teile der Hardware (wie beispielsweise Mechanismen zur Speicherverwaltung) und grundlegende Sicherheitsdienste.

Ein wesentlicher Aspekt der TCB ist, dass alle Sicherheitsentscheidungen durch ihre Komponenten getroffen oder durchgesetzt werden müssen. Jeder Teil des Systems außerhalb der TCB wird als potentiell unsicher betrachtet und darf keinen Einfluss auf sicherheitskritische Entscheidungen haben.

Die Implementierung einer effektiven TCB erfordert sorgfältige Planung und Design. Es müssen klare Schnittstellen zwischen der TCB und dem Rest des Systems definiert werden, und die Integrität der TCB muss jederzeit gewährleistet sein. In modernen Systemen werden oft hardwarebasierte Sicherheitsmechanismen wie Trusted Platform Modules (TPM) eingesetzt, um die Integrität der TCB zu schützen und zu verifizieren.