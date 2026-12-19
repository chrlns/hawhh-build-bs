---
title: Problem filozofów
chapter: 03-synchronisation
lesson: 03-02-das-philosophenproblem
order: 2
machine_translated: true
---
### Problem filozofów

Problem filozofów, sformułowany po raz pierwszy przez Edsgera Dijkstrę, jest klasycznym przykładem problemów synchronizacji w informatyce. Ilustruje wyzwania związane z przydziałem zasobów i unikaniem zakleszczeń.

Problem opisuje sytuację, w której $n$ filozofów siedzi przy okrągłym stole. Każdy filozof ma przed sobą talerz ze spaghetti i widelec między sobą a sąsiadem. Aby móc jeść, filozof potrzebuje dwóch widelców. Filozofowie przełączają się między myśleniem a jedzeniem, przy czym do jedzenia muszą podnieść oba sąsiednie widelce.

Wyzwaniem jest opracowanie algorytmu, który pozwoli wszystkim filozofom jeść na zmianę, bez występowania problemów (np. gdy wszyscy jednocześnie podnoszą prawy widelec i czekają na lewy) lub gdy poszczególni filozofowie umierają z głodu (tzn. nigdy nie dostają szansy na jedzenie).

*[w przygotowaniu]*

### Wymagania wobec rozwiązań wzajemnego wykluczania

Efektywne rozwiązania wzajemnego wykluczania muszą spełniać następujące kryteria:

1. *Wzajemne wykluczanie*: W żadnej chwili nie może znajdować się więcej niż jeden proces w sekcji krytycznej.
2. *Postęp*: Procesy znajdujące się poza sekcją krytyczną nie mogą przeszkadzać innym procesom w wejściu do sekcji krytycznej.
3. *Ograniczony czas oczekiwania*: Żaden proces nie może być zmuszony do nieskończenie długiego oczekiwania na wejście do sekcji krytycznej.
4. *Wydajność*: Rozwiązanie nie powinno nadmiernie obciążać wydajności systemu.
5. *Sprawiedliwość*: Wszystkie procesy powinny mieć równe szanse na wejście do sekcji krytycznej.
6. *Skalowalność*: Rozwiązanie powinno działać efektywnie również przy dużej liczbie procesów.
