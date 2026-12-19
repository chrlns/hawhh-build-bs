---
title: Zarządzanie buforami
chapter: 03-synchronisation
lesson: 03-08-verwaltung-von-pufferspeichern
order: 8
machine_translated: true
---
### Zarządzanie buforami

Semafory nadają się doskonale do zarządzania buforami, w szczególności w problemie producent-konsument. Typowo używa się tu trzech semaforów:

- Mutex S do synchronizacji dostępu do bufora
- Semafor ogólny B do zliczania zajętych miejsc w buforze
- Semafor ogólny F do zliczania wolnych miejsc w buforze

Ta kombinacja umożliwia efektywne i bezpieczne zarządzanie buforem, poprzez skoordynowanie producentów i konsumentów oraz uniknięcie błędów przepełnienia lub niedopelnienia.

**Problem producent-konsument**

Problem producent-konsument jest klasycznym przykładem zastosowania semaforów. Opisuje sytuację, w której jeden lub kilka procesów-producentów umieszcza dane we wspólnym buforze, podczas gdy jeden lub kilka procesów-konsumentów pobiera te dane z bufora. Wyzwaniem jest synchronizacja dostępu do bufora i zapewnienie, że nie wystąpi ani przepełnienie (tzn. zbyt wiele elementów dla bufora), ani niedopelnienie.

Rozwiązanie za pomocą semaforów wygląda typowo następująco:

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

Ta implementacja zapewnia, że producenci i konsumenci mają skoordynowany dostęp do bufora, bez występowania konfliktów lub utraty danych.

:::quiz{src="03-08-verwaltung-von-pufferspeichern.quiz.json"}:::
