---
title: Procestoestanden en -beheer
chapter: 02-prozesse
lesson: 02-03-prozessverwaltung
order: 3
machine_translated: true
---
### Pseudo-paralleliteit

In moderne besturingssystemen wordt de illusie van paralleliteit opgewekt door een concept dat pseudo-paralleliteit of multiprogrammering wordt genoemd. Dit concept stelt in staat om meerdere processen schijnbaar tegelijkertijd uit te voeren, ook wanneer slechts één enkele processor beschikbaar is. Hoewel er vandaag doorgaans altijd meerdere CPU-kernen beschikbaar zijn, is het aantal processen typischerwijze veel groter dan het aantal CPU-kernen. Er bevinden sich dus meerdere processen tegelijkertijd in het hoofdgeheugen en concurreren zij om de beschikbare hulpmiddelen, in het bijzonder de CPU-tijd. Het besturingssysteem voert een regelmatige wissel van het actieve proces uit, waarbij bij elke wissel de registerinhouden, dus de procescontext, worden vastgelegd. Dit proces wordt aangeduid als contextwissel. De toewijzing van de CPU aan een proces geschiedt door een speciale component van het besturingssysteem, de zogenoemde scheduler. De pseudo-paralleliteit wordt bereikt door de snelle wissel tussen de processen, die voor de gebruiker doorgaans niet waarneembaar is ($< 50$ ms). Dit verbetert de waargenomen systeemprestaties ten koste van de totale efficiëntie, omdat er CPU-tijd in de scheduler nodig is.

### Toestanden van processen

Gedurende zijn levensduur doorloopt een proces verschillende toestanden.

De fundamentele toestanden die een proces kan aannemen zijn:

- Gereed (Ready): het proces is uitvoeringsklaar en wacht erop door de scheduler aan de CPU toegewezen te worden.
- Actief (Running): het proces wordt momenteel door de CPU uitgevoerd.
- Geblokkeerd (Waiting): het proces wacht op een gebeurtenis, bijvoorbeeld de afronding van een I/O-operatie.

Naast deze hoofdtoestanden zijn er nog de toestanden «Aangemaakt» (bij de procescreatie) en «Beëindigd» (bij het einde van het proces). De overgang tussen deze toestanden wordt door het besturingssysteem gestuurd en is gebaseerd op planningsbeslissingen en systeemgebeurtenissen. Een proces in de toestand «Gereed» kan door de scheduler geselecteerd en in de toestand «Actief» gebracht worden. Een actief proces kan ofwel door een tijdsleuf-afloop (Preemption) weer in de toestand «Gereed» gebracht worden ofwel via een blokkerende operatie in de toestand «Geblokkeerd» overgaan. Zodra de verwachte gebeurtenis optreedt, keert een geblokkeerd proces terug in de toestand «Gereed».

:::image{src="../media/prozess-zustandsdiagramm.svg" alt="Toestandsdiagram: Nieuw, Gereed, Actief, Geblokkeerd, Beëindigd met transities" caption="Het toestandsmodel van een proces in het overzicht"}:::

### Procescreatie

De creatie van nieuwe processen gebeurt in besturingssystemen voortdurend en om verschillende redenen. Tot de hoofdmotieven behoren de systeeminitialisatie bij het opstarten (booten), waarbij initiële processen zoals voorgrondprocessen voor gebruikersinteracties en achtergrondprocessen (Daemons of Services) worden gestart. Verdere aanleidingen zijn systeemoproepen door lopende processen, gebruikersverzoeken door het starten van programma's en het initiëren van batchjobs in batchverwerkingssystemen. De implementatie van de procescreatie gebeurt doorgaans via een systeemoproep.

:::quiz{src="02-03-prozessverwaltung.quiz.json"}:::