---
title: Zarządzanie wątkami i planowanie
chapter: 02-prozesse
lesson: 02-06-threadverwaltung-und-scheduling
order: 6
machine_translated: true
---
### Zarządzanie wątkami i planowanie

Zarządzanie wątkami i ich planowanie może odbywać się na dwóch podstawowych poziomach: na poziomie systemu operacyjnego (wątki jądra, Kernel-Level Threads) lub na poziomie aplikacji (wątki użytkownika, User-Level Threads). Przy wątkach jądra system operacyjny przejmuje pełne zarządzanie. Jest to standardowy przypadek we współczesnych systemach operacyjnych. Umożliwia to systemowi operacyjnemu bezpośrednie planowanie i zarządzanie wątkami, co jest przydatne, gdy jeden wątek zostanie zablokowany, ponieważ od razu inny wątek tego samego procesu może użyć CPU.

Wątki użytkownika są natomiast zarządzane samodzielnie przez proces aplikacji, bez wiedzy jądra. Może to być przydatne w systemach, które nie oferują natywnego wsparcia dla wątków, ma jednak tę wadę, że zablokowany wątek może zablokować cały proces.

Planowanie wątków podąża za podobnymi zasadami co planowanie procesów, z algorytmami takimi jak Round-Robin lub planowanie oparte na priorytetach. W systemach wieloprocesorowych stosuje się specjalne techniki, takie jak *Gang*-Scheduling, w którym powiązane wątki są wykonywane jako grupa na różnych CPU jednocześnie. Zapobiega to sytuacji, w której procesy z wieloma wątkami otrzymują więcej zasobów niż procesy z tylko jednym wątkiem.

### Problemy przy wielowątkowości

*[w przygotowaniu]*

### Wątki w Java

Język programowania Java oferuje zintegrowane wsparcie dla wątków. Główne pojęcia programowania wątków w Java obejmują:

- Klasę `Thread` i interfejs `Runnable`
- Metody tworzenia, sterowania i synchronizacji wątków
- Słowo kluczowe `synchronized` dla bezpieczeństwa wątków

Istnieją również inne koncepcje wielowątkowości (np. pule wątków, ThreadPools) i mechanizmy synchronizacji w Java, które pomijamy w tym miejscu.

Wątek Javy można utworzyć przez rozszerzenie klasy `Thread` lub implementację interfejsu `Runnable`. Metoda `run()` definiuje kod wykonywany w wątku. Wątki są uruchamiane metodą `start()`, która wewnętrznie wywołuje metodę `run()`. Typowo wątki Javy są odwzorowywane na wątki systemu operacyjnego, nie jest to jednak obowiązkowe. Możliwe jest (i JVM-y dla systemów wbudowanych tak robią) implementowanie wątków Javy jako wątków użytkownika (»Green«-Threads).

### Wątki POSIX

Wątki POSIX, często nazywane `pthreads`, są znormalizowanym interfejsem programowania w C do tworzenia i zarządzania wątkami w C/C++ i kompatybilnych z nim językach programowania. Oferują one międzyplatformowy API do programowania wątków w systemach operacyjnych podobnych do Unix. Ważne funkcje API pthreads obejmują:

- `pthread_create()` do tworzenia nowych wątków
- `pthread_join()` do oczekiwania na zakończenie wątku
- `pthread_mutex_lock()` i `pthread_mutex_unlock()` do synchronizacji wątków
