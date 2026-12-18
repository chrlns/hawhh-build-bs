---
title: Bedrohungen und Grundlagen der Betriebssystemsicherheit
chapter: 07-sicherheitsaspekte
lesson: 07-01-bedrohungen-grundlagen
order: 1
---
## Überblick

In der vernetzten und digitalisierten Welt nehmen Sicherheitsaspekte von Betriebssystemen eine zentrale Rolle ein. Sie bilden das Fundament für den Schutz von Daten, die Integrität von Systemen und die Verfügbarkeit von Diensten. Dieses Kapitel widmet sich der Thematik der Betriebssystemsicherheit.

Wir beginnen mit einer Übersicht der Bedrohungslandschaft und der Motivation verschiedener Angreifertypen. Diese Betrachtung führt uns zur fundamentalen Frage, ob es überhaupt möglich ist, vollständig sichere Systeme zu konstruieren. In diesem Kontext wird das Konzept der Trusted Computing Base eingeführt.

Ein Schwerpunkt des Kapitels liegt auf den Mechanismen zur Zugriffskontrolle und Ressourcenverwaltung. Wir untersuchen die Konzepte der Schutzdomänen, Zugriffskontrolllisten und Capabilities, die es Betriebssystemen ermöglichen, den Zugriff auf kritische Ressourcen präzise zu steuern und zu überwachen.

Die Authentifizierung von Benutzern stellt eine weitere Komponente der Systemsicherheit dar. Wir analysieren verschiedene Authentifizierungsmethoden, von klassischen Passwortverfahren über Techniken wie Einmalpasswörter und Challenge-Response-Verfahren bis hin zu biometrischen Ansätzen und modernen Standards wie WebAuthn.

Abschließend widmen wir uns der Untersuchung spezifischer Sicherheitslücken und Angriffstechniken. Wir betrachten Pufferüberlaufangriffe, Code-Reuse-Attacken und subtilere Methoden wie Formatstring-Angriffe. Dabei diskutieren wir auch Gegenmaßnahmen wie Datenausführungsschutz und Address Space Layout Randomization, die von modernen Betriebssystemen implementiert werden, um solche Angriffe zu erschweren.

Die Sicherheit von Betriebssystemen ist von großer Bedeutung für die Integrität und Zuverlässigkeit moderner IT-Systeme. Betriebssysteme bilden die Grundlage für alle darauf aufbauenden Anwendungen und Dienste, wodurch ihre Sicherheit eine zentrale Rolle für die Gesamtsicherheit eines Systems spielt. Die Motivation, sich intensiv mit Betriebssystemsicherheit zu befassen, ergibt sich aus den vielfältigen Bedrohungen, denen IT-Systeme ausgesetzt sind.

Diese Bedrohungen lassen sich in drei Hauptkategorien einteilen, die direkt mit den grundlegenden Schutzzielen der IT-Sicherheit korrespondieren: Vertraulichkeit, Integrität und Verfügbarkeit. Die Gefahr der Enthüllung vertraulicher Daten bedroht die Vertraulichkeit, während die Möglichkeit der Datenmanipulation die Integrität gefährdet. Angriffe, die auf eine Dienstverweigung (Denial of Service) abzielen, bedrohen die Verfügbarkeit von Systemen und Diensten.

Um diesen Bedrohungen effektiv zu begegnen, ist es essentiell, robuste Schutzmechanismen in Betriebssystemen zu implementieren. Diese Mechanismen müssen in der Lage sein, den Zugriff auf Ressourcen präzise zu steuern und eine zuverlässige Authentifizierung von Benutzern zu gewährleisten. Darüber hinaus ist es von großer Bedeutung, typische Softwarefehler zu vermeiden, die zu Sicherheitslücken und Schwachstellen in systemnaher Software führen können.

:::quiz{src="07-01-bedrohungen-grundlagen.quiz.json"}:::
