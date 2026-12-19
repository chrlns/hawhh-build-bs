---
title: Wsparcie sprzętowe: rozkaz test-and-set
chapter: 03-synchronisation
lesson: 03-06-hardwareunterstuetzung-test-and-set-befehl
order: 6
machine_translated: true
---
### Wsparcie sprzętowe: rozkaz test-and-set

Aby poprawić efektywność oczekiwania aktywnego i umożliwić operacje atomowe, nowoczesne procesory oferują specjalne rozkazy sprzętowe, takie jak rozkaz »test-and-set«. Ten rozkaz pozwala na sprawdzenie i ustawienie zmiennej w jednym, nieprzerywalnym kroku.

Rozkaz »test-and-set« można przedstawić następująco w postaci pseudokodu (czyli mniej więcej tak implementuje to sprzęt):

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

Za pomocą tego rozkazu można zaimplementować prosty mechanizm blokady:

```
while (TestAndSet(&lock) == FALSE) {}; 
// Kritischer Abschnitt
lock = 0; // Freigabe
```

Ta implementacja zapewnia, że tylko jeden proces w danej chwili może wejść do sekcji krytycznej.

:::quiz{src="03-06-hardwareunterstuetzung-test-and-set-befehl.quiz.json"}:::
