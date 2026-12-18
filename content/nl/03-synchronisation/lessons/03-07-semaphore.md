---
title: Semaphores
chapter: 03-synchronisation
lesson: 03-07-semaphore
order: 7
machine_translated: true
---
Semaphores zijn een concept voor proces-synchronisatie dat in 1965 door Edsger W. Dijkstra werd geïntroduceerd. Een semaphore is een vergrendelingsmechanisme dat processen onder bepaalde voorwaarden blokkeert of weer vrijgeeft. De basisstructuur van een semaphore bestaat uit een integer-telvariabele $S \geq 0$, een wachtrij voor processen en twee atomaire toegangsfuncties:

- P(S) («passeren»): probeert de toestemming om te passeren te verkrijgen. Bij S == 0 wordt het proces in de wachtrij gerangschikt, anders wordt S met 1 verminderd en kan het proces toetreden.
- V(S) («verlaten»): signaleert het verlaten van de kritieke sectie, incrementeert S en wekt zo nodig een wachtend proces op.

De implementatie van semaphores gebeurt typischerwijze door het besturingssysteem, waarbij de niet-onderbreekbaarheid van de operaties door hardware-ondersteuning (bijv. door de «TestAndSet»-instructie) gewaarborgd wordt.

### Algemene semaphores

Algemene semaphores worden geïnitieerd met een waarde n > 0 en kunnen worden gebruikt voor het beheer van meerdere resources. De operaties P(S) en V(S) zijn als volgt gedefinieerd:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S--;

V(S): S++;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Algemene semaphores zijn bijzonder geschikt voor het beheer van buffers en het in acht nemen van volgordevoorwaarden, zoals bij het «producent-consumentprobleem».

### Binaire semaphores (mutex)

Een binaire semaphore, soms ook aangeduid als mutex (Mutual Exclusion), is een speciaal geval van de algemene semaphore, waarbij S alleen de waarden 0 en 1 kan aannemen. Ze wordt typischerwijze gebruikt voor wederzijdse uitsluiting bij toegang tot gedeelde resources. De operaties zijn vergelijkbaar met die van algemene semaphores, maar bij de V-operatie wordt S direct op 1 gezet:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S = 0;

V(S): S = 1;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Mutexen zijn vaak geïmplementeerd in programmeertalen of in threading-bibliotheken zoals pthreads.

Hoewel een mutex wordt beschouwd als een speciaal geval van een semaphore, is er in bibliotheken zoals pthreads een verschil dat in de praktijk beslissend is: semaphores kunnen gewoonlijk door elk proces zonder beperkingen worden gebruikt. Elk proces mag P of V aanroepen. Een mutex mag gewoonlijk alleen door het proces worden ontgrendeld dat hem ook vergrendeld heeft.

:::quiz{src="03-07-semaphore.quiz.json"}:::