---
title: Hardwareunterstützung: Test-and-Set-Befehl
chapter: 03-synchronisation
lesson: 03-06-hardwareunterstuetzung-test-and-set-befehl
order: 6
---
### Hardwareunterstützung: Test-and-Set-Befehl

Um die Effizienz des aktiven Wartens zu verbessern und atomare Operationen zu ermöglichen, bieten moderne Prozessoren spezielle Hardwarebefehle wie den „Test-and-Set“-Befehl. Dieser Befehl ermöglicht es, eine Variable in einem einzigen, nicht unterbrechbaren Schritt zu überprüfen und zu setzen.

Der „Test-and-Set“-Befehl kann wie folgt in Pseudocode dargestellt werden (also die Hardware implementiert dies ungefähr so):

```
boolean TestAndSet(int* i) {
    if (*i == 0) {
        *i = 1;
        return true;
    } else {
        return false;
    }
}
```

Mit Hilfe dieses Befehls kann ein einfacher Sperrmechanismus implementiert werden:

```
while (TestAndSet(&lock) == FALSE) {}; 
// Kritischer Abschnitt
lock = 0; // Freigabe
```

Diese Implementierung gewährleistet, dass nur ein Prozess zur Zeit den kritischen Abschnitt betreten kann.

:::quiz{src="03-06-hardwareunterstuetzung-test-and-set-befehl.quiz.json"}:::
