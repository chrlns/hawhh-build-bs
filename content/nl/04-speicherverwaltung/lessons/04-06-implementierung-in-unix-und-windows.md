---
title: Implementatie in Unix en Windows
chapter: 04-speicherverwaltung
lesson: 04-06-implementierung-in-unix-und-windows
order: 6
machine_translated: true
---
### Implementatie in Unix en Windows

De implementatie van het virtuele geheugen verschilt per besturingssysteem; hier als voorbeeld de verschillen tussen Unix en Windows, die elk een andere aanpak volgen.

In Unix-gebaseerde systemen:

- Gebruik van een globale vervangingsstrategie
- Inzet van een «page daemon», die periodiek de geheugentoestand controleert en indien nodig pagina's uitwisselt
- Gebruik van een aangepast clock-algoritme voor de paginavervanging
- Implementatie van een «swapper»-proces dat hele processen in- en uitwisselt om de geheugendruk te regelen

In Windows:

- Gebruik van een lokale vervangingsstrategie gebaseerd op het *working set*-model
- Elk proces heeft een minimale en een maximale working set
- Inzet van een «balance set manager», die periodiek de systeemtoestand controleert
- Implementatie van een «working set manager», die de grootte van de working sets van de processen aanpast
- Combinatie van working-set- en page-fault-frequency-strategieën voor een adaptieve geheugentoewijzing

:::quiz{src="04-06-implementierung-in-unix-und-windows.quiz.json"}:::