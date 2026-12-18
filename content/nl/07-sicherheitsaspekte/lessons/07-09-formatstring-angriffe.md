---
title: Formatstring-aanvallen
chapter: 07-sicherheitsaspekte
lesson: 07-09-formatstring-angriffe
order: 9
machine_translated: true
---
### Formatstring-aanvallen

Formatstring-aanvallen maken misbruik van zwakke punten in de implementatie van functies zoals `printf`. Wanneer een door de gebruiker beheerde formatstring direct aan een dergelijke functie wordt overgedragen, kan een aanvaller specifieke formatspecificatoren zoals `%n` gebruiken om willekeurige geheugenlocaties te overschrijven.

Deze soort aanval is bijzonder listen, omdat het zonder bufferoverflow uitkomt en vaak moeilijker is te herkennen. Een zorgvuldige omgang met formatstrings en het gebruik van veilige alternatieven zoals `snprintf` zijn belangrijke tegenmaatregelen.

### Hangende pointers (Dangling Pointers)

Hangende pointers ontstaan wanneer een pointer naar een geheugengebied verwijst dat al is vrijgegeven. Wanneer dit geheugengebied later opnieuw wordt toegewezen en met gegevens wordt gevuld, kan de hangende pointer worden gebruikt om op deze nieuwe gegevens toegang te verkrijgen of zij te manipuleren.

Deze soort zwakke punt kan leiden tot subtiel en moeilijk te vinden fouten, die door aanvallers kunnen worden uitgebuit. Zorgvuldig geheugenbeheer en het gebruik van technieken zoals het «nulstellen» van pointers na het vrijgeven kunnen helpen om dergelijke problemen te vermijden.

### Aanvallen door opdracht-injectie

Opdracht-injectie-aanvallen treden op wanneer onbetrouwbare invoer direct in systeemopdrachten wordt ingebed. Een klassiek voorbeeld is het gebruik van de `system()`-functie in C met door de gebruiker gedefinieerde invoer.

Bijvoorbeeld zou een programma dat bestanden kopieert als volgt geïmplementeerd kunnen zijn:

```c
system("cp file1 file2");
```

Wanneer een aanvaller controle over de invoer verkrijgt, zou hij boosaardige opdrachten kunnen invoegen:

```c
system("cp file1 file2; rm -rf /");
```

Dit zou niet alleen de beoogde kopieerfunctie uitvoeren, maar ook proberen het hele bestandssysteem te wissen.

Om dergelijke aanvallen te voorkomen, zouden ontwikkelaars nooit ongecontroleerde gebruikersinvoer direct in systeemopdrachten moeten inbedden. In plaats daarvan zouden veilige API's moeten worden gebruikt die een duidelijke scheiding tussen opdrachten en gegevens mogelijk maken.

Samenvattend kan gesteld worden dat het uitbuiten van beveiligingslekken een complex en zich voortdurend ontwikkelend veld is. Moderne besturingssystemen implementeren een verscheidenheid aan beschermingsmechanismen om deze aanvallen te bemoeilijken. Niettemin blijft de waakzaamheid van ontwikkelaars en systeembeheerders beslissend om systemen te beschermen tegen nieuwe en verder ontwikkelde aanvalstechnieken.

:::quiz{src="07-09-formatstring-angriffe.quiz.json"}:::