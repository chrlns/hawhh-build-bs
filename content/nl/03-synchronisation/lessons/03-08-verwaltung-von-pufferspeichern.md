---
title: Beheer van buffers
chapter: 03-synchronisation
lesson: 03-08-verwaltung-von-pufferspeichern
order: 8
machine_translated: true
---
### Beheer van buffers

Semaphores zijn uitermate geschikt voor het beheer van buffers, in het bijzonder bij het producent-consumentprobleem. Hierbij worden typischerwijze drie semaphores gebruikt:

- Een mutex S voor synchronisatie van de buffer-toegang
- Een algemene semaphore B voor het tellen van de bezette bufferplaatsen
- Een algemene semaphore F voor het tellen van de vrije bufferplaatsen

Deze combinatie maakt een efficiënt en veilig beheer van de buffer mogelijk, doordat producenten en consumenten gecoördineerd worden en overflow- of underflow-fouten vermeden worden.

**Producent-consumentprobleem**

Het producent-consumentprobleem is een klassiek voorbeeld van de toepassing van semaphores. Het beschrijft een situatie waarin een of meerdere producentprocessen gegevens in een gedeelde buffer leggen, terwijl een of meerdere consumentenprocessen deze gegevens uit de buffer nemen. De uitdaging bestaat erin om de toegang tot de buffer te synchroniseren en ervoor te zorgen dat noch overflow (dus te veel elementen voor de buffer) noch underflow optreedt.

De oplossing met semaphores ziet er typischerwijze als volgt uit:

```
// Initialisierung
mutex = 1; // Mutex für den Pufferzugriff
full = 0;  // Zähler für belegte Plätze
empty = n; // Zähler für freie Plätze, n = Puffergröße

// Erzeuger-Prozess
while (true) {
    item = produce_item();
    P(empty);
    P(mutex);
    insert_item(item);
    V(mutex);
    V(full);
}

// Verbraucher-Prozess
while (true) {
    P(full);
    P(mutex);
    item = remove_item();
    V(mutex);
    V(empty);
    consume_item(item);
}
```

Deze implementatie garandeert dat producenten en consumenten gecoördineerd toegang tot de buffer krijgen zonder dat het tot conflicten of dataverlies komt.

:::quiz{src="03-08-verwaltung-von-pufferspeichern.quiz.json"}:::