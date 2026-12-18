---
title: Drukwachten
chapter: 03-synchronisation
lesson: 03-04-aktives-warten
order: 4
machine_translated: true
---
Drukwachten, ook aangeduid als «busy waiting» («drukwachten»), is een synchronisatietechniek waarbij een proces continu de toestand van een voorwaarde controleert tot deze vervuld is. Tijdens het drukwachten verbruikt het proces CPU-tijd zonder productief werk uit te voeren. Deze methode wordt typischerwijze ingezet in situaties waarin verwacht wordt dat de wachttijd zeer kort is, of wanneer geen andere synchronisatiemechanismen beschikbaar zijn.

Het basisprincipe van drukwachten kan worden geïllustreerd met een eenvoudige lus:

```
while (!condition) {
    // Kontinuierliches Überprüfen der Bedingung
}
// Bedingung ist erfüllt, Fortfahren mit der Ausführung
// Verhindern, dass andere Prozesse die while-Schleife verlassen
condition = false;

.. // Anweisungen im kritischen Abschnitt

// Kritischen Abschnitt verlassen
condition = true;
```

Problematisch aan de bovenstaande code is dat het controleren van de voorwaarde in de while-lus en het betreden van de kritieke sectie door het instellen van de variabele `condition` niet atomair zijn. We kunnen er niet van verzekerd zijn dat er tussen beide instructies geen taakwissel plaatsvindt, of dat een tweede proces op datzelfde moment niet dezelfde instructies uitvoert.

Hiervoor hebben we ofwel ondersteuning van de hardware nodig (zie het deel Hardwareondersteuning: test-and-set-instructie), ofwel moeten we een slimmere softwareoplossing vinden (zie het deel Softwareoplossingen voor drukwachten).

Hoewel drukwachten in bepaalde scenario's nuttig kan zijn, is het vaak inefficiënt, omdat het actief CPU-resources gebruikt. In Linux wordt drukwachten in de kern op enkele plaatsen ingezet wanneer een gevorderdere synchronisatietechniek te veel overhead zou veroorzaken, bijvoorbeeld wanneer de kernel slechts enkele CPU-cycles hoeft te wachten op de verandering van de voorwaarde.

:::quiz{src="03-04-aktives-warten.quiz.json"}:::