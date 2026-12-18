---
title: Het filosofenprobleem
chapter: 03-synchronisation
lesson: 03-02-das-philosophenproblem
order: 2
machine_translated: true
---
### Het filosofenprobleem

Het filosofenprobleem, voor het eerst geformuleerd door Edsger Dijkstra, is een klassiek voorbeeld van synchronisatieproblemen in de informatica. Het veranschaulijkt de uitdagingen bij resource-toewijzing en het vermijden van deadlocks.

Het probleem beschrijft een situatie waarin $n$ filosofen aan een ronde tafel zitten. Elke filosof heeft een bord met spaghetti voor zich en een vork tussen zich en zijn buurman. Om te kunnen eten heeft een filosof twee vorken nodig. De filosofen wisselen tussen denken en eten, waarbij ze voor het eten beide aangrenzende vorken moeten opnemen.

De uitdaging bestaat erin een algoritme te ontwikkelen dat alle filosofen in de gelegenheid stelt om om en om te eten, zonder dat er problemen ontstaan (bijv. als alle gelijktijdig de rechtervork opnemen en op de linkervork wachten) of dat individuele filosofen verhongeren (d.w.z. nooit de kans krijgen te eten).

*[in uitvoering]*

### Eisen aan oplossingen voor wederzijdse uitsluiting

Effectieve oplossingen voor wederzijdse uitsluiting moeten aan de volgende criteria voldoen:

1. *Wederzijdse uitsluiting*: Er mag op geen enkel moment meer dan één proces in de kritieke sectie bevinden.
2. *Vordering*: Processen buiten de kritieke sectie mogen andere processen niet beletten de kritieke sectie te betreden.
3. *Begrensde wachttijd*: Geen proces mag oneindig lang hoeven wachten op betreding van de kritieke sectie.
4. *Prestaties*: De oplossing mag de systeemprestaties niet overmatig schaden.
5. *Fairness*: Alle processen moeten gelijke kans hebben de kritieke sectie te betreden.
6. *Schaalbaarheid*: De oplossing moet ook bij een groot aantal processen efficiënt functioneren.