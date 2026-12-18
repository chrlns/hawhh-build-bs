---
title: Monitoren
chapter: 03-synchronisation
lesson: 03-10-monitore
order: 10
machine_translated: true
---
Monitoren zijn een synchronisatieconcept dat onafhankelijk van elkaar door Per Brinch Hansen (1973) en C.A.R. Hoare (1974) werd geïntroduceerd. Een monitor kapselt gedeelde gegevens en de operaties die toegang krijgen tot deze gegevens in een module. Het basisconcept van een monitor bestaat erin dat op elk tijdstip slechts één thread actief kan zijn binnen de monitor, waardoor wederzijdse uitsluiting automatisch gewaarborgd wordt.

De belangrijkste voordelen van monitoren zijn:

- Vereenvoudiging van de synchronisatie-programmatie door inkapseling van de synchronisatielogica
- Automatische waarborging van wederzijdse uitsluiting
- Hogere abstractie in vergelijking met lagere synchronisatiemechanismen zoals semaphores

Monitoren bieden naast gesynchroniseerde methoden ook conditionele variabelen, die threads in staat stellen te wachten op bepaalde voorwaarden en andere threads op de hoogte te brengen wanneer deze voorwaarden vervuld zijn.

### Monitoren in Java

In Java is het monitor-concept rechtstreeks in de taal geïntegreerd. Elk Java-object bezit impliciet een monitor, die door het trefwoord «synchronized» kan worden geactiveerd. Het gebruik van monitoren in Java gebeurt op twee manieren:

1. Gesynchroniseerde methoden: door het trefwoord «synchronized» voor een methodedeklaratie te plaatsen, wordt de volledige body van de methode (samen met alle andere overeenkomstige gesynchroniseerde methoden van de klasse) een kritieke sectie.
2. Gesynchroniseerde blokken: door gebruik van het «synchronized»-blok binnen een methode kan een bepaald codegedeelte als kritiek gebied worden gedefinieerd.

Voorbeeld van een gesynchroniseerde methode:

```java
public synchronized void criticalSection() {
    // Kritischer Abschnitt
}
```

Voorbeeld van een gesynchroniseerd blok:

```java
public void someMethod() {
    synchronized(this) {
        // Kritischer Abschnitt
    }
}
```

In de overgrote meerderheid van de gevallen is om prestatiegronden de tweede variatie met gesynchroniseerde blokken te verkiezen.

### Wederzijdse uitsluiting met monitoren

De wederzijdse uitsluiting wordt in monitoren automatisch afgedwongen. Wanneer een thread een gesynchroniseerde methode of een gesynchroniseerd blok betreedt, verwerft hij de monitor-lock van het overeenkomstige object. Andere threads die proberen gesynchroniseerde methoden of blokken van hetzelfde object te betreden, worden geblokkeerd en in de monitor-wachtrij gerangschikt tot de eerste thread de monitor verlaat.

### Volgordevoorwaarden in monitoren

Voor complexere synchronisatiescenario's, waarin threads op bepaalde voorwaarden moeten wachten, bieden monitoren in Java de methoden `wait()`, `notify()` en `notifyAll()`. Deze methoden stellen threads in staat binnen een monitor te wachten en andere threads op de hoogte te stellen:

- `wait()`: een thread geeft de monitor vrij en wacht tot hij van een andere thread een kennisgeving ontvangt.
- `notify()`: wekt één afzonderlijke wachtende thread op.
- `notifyAll()`: wekt alle wachtende threads op.

Deze methoden moeten altijd binnen een gesynchroniseerde context worden aangeroepen.

Bovendien biedt het `java.util.concurrent`-pakket uitgebreidere synchronisatiemechanismen zoals `ReentrantLock` en `Condition`, die een fijnere controle over de synchronisatie mogelijk maken.

:::quiz{src="03-10-monitore.quiz.json"}:::