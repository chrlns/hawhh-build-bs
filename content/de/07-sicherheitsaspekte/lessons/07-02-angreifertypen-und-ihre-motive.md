---
title: Angreifertypen und ihre Motive
chapter: 07-sicherheitsaspekte
lesson: 07-02-angreifertypen-und-ihre-motive
order: 2
---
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

:::quiz{src="07-02-angreifertypen-und-ihre-motive.quiz.json"}:::
