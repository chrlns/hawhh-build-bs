---
title: Ćwiczenia i zadania
chapter: 03-synchronisation
lesson: 03-19-uebungen
order: 19
machine_translated: true
---
Ćwiczenia i zadania na temat synchronizacji:

1. Co rozumie się przez sekcję krytyczną?
2. Podaj sześć kryteriów, które muszą spełniać rozwiązania wzajemnego wykluczania.
3. Wyjaśnij różnicę między semaforem a mutexem.
4. Jakie są podstawowe operacje semafora?

5. Wyjaśnij koncepcję spinlocka i omów jego zalety i wady.
6. Opisz działanie rozkazu TestAndSet i jego znaczenie dla synchronizacji.
7. Jak działa monitor i jakie zalety oferuje w porównaniu z semaforami?
8. Wyjaśnij różnicę między blokującym a nieblokującym wysyłaniem przy przekazywaniu komunikatów.
9. Jaka jest różnica między adresowaniem bezpośrednim a pośrednim przy przekazywaniu komunikatów?

10. Zaimplementuj rozwiązanie problemu producent-konsument za pomocą semaforów w pseudokodzie.
11. Wyjaśnij działanie barier i zaimplementuj barierę z mutexem w pseudokodzie.
12. Porównaj mechanizmy synchronizacji w UNIX i Windows. Jakie są podobieństwa i różnice?
13. Wyjaśnij cztery niezbędne warunki zakleszczenia i podaj dla każdego warunku przykład.
14. Opisz algorytm bankiera do unikania zakleszczeń i omów jego praktyczne zastosowanie.

15. Zaprojektuj rozwiązanie problemu filozofów z wykorzystaniem monitorów w Java. Wyjaśnij, jak Twoje rozwiązanie zapobiega zakleszczeniom.
16. Zaimplementuj własną klasę semafora w Java z wykorzystaniem niższych prymitywów synchronizacji (np. `wait()` i `notify()`).
17. Porównaj różne strategie postępowania z zakleszczeniami (zapobieganie, unikanie, wykrywanie i usuwanie) pod względem ich zalet i wad w rzeczywistych systemach.
18. Zaprojektuj protokół synchronizacji rozproszonej w sieci komputerów, który unika zakleszczeń i efektywnie radzi sobie z opóźnieniami sieciowymi i awariami.
19. Przeanalizuj wpływ różnych mechanizmów synchronizacji na wydajność i skalowalność systemów wieloprocesorowych (multicore). Zaproponuj optymalizacje dla częstych scenariuszy synchronizacji.

:::quiz{src="03-19-uebungen.quiz.json"}:::
