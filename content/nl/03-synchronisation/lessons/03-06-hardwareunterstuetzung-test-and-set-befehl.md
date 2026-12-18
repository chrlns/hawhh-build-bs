---
title: 'Hardwareondersteuning: test-and-set-instructie'
chapter: 03-synchronisation
lesson: 03-06-hardwareunterstuetzung-test-and-set-befehl
order: 6
machine_translated: true
---
### Hardwareondersteuning: test-and-set-instructie

Om de efficiëntie van drukwachten te verbeteren en atomaire operaties mogelijk te maken, bieden moderne processoren speciale hardware-instructies zoals de «test-and-set»-instructie. Deze instructie stelt in staat een variabele in één enkele, niet-onderbreekbare stap te controleren en te zetten.

De «test-and-set»-instructie kan als volgt in pseudocode worden weergegeven (dus de hardware implementeert dit ongeveer zo):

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

Met behulp van deze instructie kan een eenvoudig vergrendelingsmechanisme worden geïmplementeerd:

```
while (TestAndSet(&lock) == FALSE) {}; 
// Kritischer Abschnitt
lock = 0; // Freigabe
```

Deze implementatie garandeert dat slechts één proces op dat moment de kritieke sectie kan betreden.

:::quiz{src="03-06-hardwareunterstuetzung-test-and-set-befehl.quiz.json"}:::