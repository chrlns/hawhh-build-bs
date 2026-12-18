---
title: Aanvallertypen en hun motieven
chapter: 07-sicherheitsaspekte
lesson: 07-02-angreifertypen-und-ihre-motive
order: 2
machine_translated: true
---
### Aanvallertypen en hun motieven

De verscheidenheid aan potentiële aanvallers en hun motivaties vormt een bijzondere uitdaging voor de besturingssysteembeveiliging. Tot de mogelijke aanvallers behoren:

- Misdaadgerichte actoren
- Regeringsorganisaties (o.a. leger of inlichtingendiensten)
- Bedrijven
- Hackers (in de zin van de hackerethiek)

Financiële belangen drijven vaak misdaadgerichte actoren en in sommige gevallen ook bedrijven aan. Strategische belangen staan vaak voorop bij activiteiten van regeringsorganisaties en concurrentiebedrijven. Hackers in de traditionele zin van de hackerethiek kunnen gemotiveerd worden door intellectuele uitdagingen of het verlangen om zwakke punten bloot te leggen.

### Uitdagingen bij het bouwen van veilige systemen

De ontwikkeling van werkelijk veilige computersystemen vormt een enorme uitdaging. Theoretisch is het weliswaar mogelijk om software-systemen op correctheid te verifiëren, maar in de praktijk blijkt dit uiterst inspannend en vaak niet uitvoerbaar te zijn.

De complexiteit van moderne computersystemen leidt tot niet-deterministisch gedrag, wat de voorspelling en controle van alle mogelijke systeemtoestanden bemoeilijkt. Bovendien eisen abwärtscompatibiliteiten vaak het behoud van oudere, mogelijk minder veilige componenten. De immense inspanning die voor een volledige verificatie nodig zou zijn, overstijgt in de meeste gevallen de beschikbare bronnen.

Als oplossingsbenadering voor deze uitdagingen heeft het concept van de Trusted Computing Base (TCB) zich doorgezet. Dit concept is erop gericht het veiligheidskritieke deel van een systeem te minimaliseren en het bijzonder zorgvuldig te implementeren en te verifiëren.

### Concept van de Trusted Computing Base

De Trusted Computing Base omvat alle componenten van een computersysteem die essentieel zijn voor de veiligheid daarvan. Zij bevat zowel hardware- als software-elementen die samen de basis vormen voor de afdwinging van het veiligheidsbeleid van het systeem.

Het doel bij het implementeren van een TCB is de omvang van de veiligheidskritieke componenten zo klein mogelijk te houden. Dit vergemakkelijkt de grondige controle en zekerstelling van deze componenten. De TCB omvat typischerwijze de kern van het besturingssysteem, veiligheidsrelevante delen van de hardware (zoals bijvoorbeeld mechanismen voor geheugenbeheer) en fundamentele veiligheidsdiensten.

Een wezenlijk aspect van de TCB is dat alle veiligheidsbeslissingen door haar componenten genomen of afgedwongen moeten worden. Elk deel van het systeem buiten de TCB wordt als potentieel onveilig beschouwd en mag geen invloed hebben op veiligheidskritieke beslissingen.

De implementatie van een effectieve TCB vereist zorgvuldige planning en ontwerp. Er moeten duidelijke interfaces tussen de TCB en de rest van het systeem gedefinieerd worden, en de integriteit van de TCB moet op elk moment gewaarborgd zijn. In moderne systemen worden vaak hardwaregebaseerde veiligheidsmechanismen zoals Trusted Platform Modules (TPM) ingezet om de integriteit van de TCB te beschermen en te verifiëren.

:::quiz{src="07-02-angreifertypen-und-ihre-motive.quiz.json"}:::