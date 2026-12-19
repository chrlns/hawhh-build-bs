---
title: Ćwiczenia i zadania
chapter: 02-prozesse
lesson: 02-15-uebungen
order: 15
machine_translated: true
---
Zadania na temat procesów:

1. Jaka jest różnica między programem a procesem?
2. Proszę podać trzy główne stany procesu.
3. Co to jest blok kontrolny procesu (PCB) i jakie informacje zawiera?
4. Proszę wyjaśnić różnicę między wątkiem a procesem.
5. Co rozumie się przez »pseudo-równoległość« procesów?
6. Proszę opisać typowy układ procesu w pamięci głównej.
7. Proszę wyjaśnić działanie wywołania systemowego `fork()` w Unix/Linux.
8. Jaki jest cel wywołania systemowego `exec()` i dlaczego samo `fork()` nie wystarcza do utworzenia procesu?
9. Jakie zalety oferują wątki w porównaniu z procesami?
10. Proszę wyjaśnić różnicę między wątkami jądra (Kernel-Level) a wątkami użytkownika (User-Level).
11. Proszę porównać tworzenie procesów w Unix/Linux z tym w Windows.
12. Proszę wyjaśnić koncepcję wielopoziomowego kolejkowania ze sprzężeniem zwrotnym (Multilevel-Feedback-Queueing) w planowaniu.
13. Proszę opisać działanie algorytmu planowania Round-Robin i omówić jego zalety i wady.
14. Jak działa planowanie oparte na priorytetach w Windows? Proszę wyjaśnić różne klasy priorytetów.
15. Proszę wyjaśnić koncepcję gang-schedulingu w systemach wieloprocesorowych.
16. Proszę zaimplementować w Java program, który tworzy kilka wątków i koordynuje ich wykonanie. Proszę przy tym użyć metod `sleep()`, `interrupt()` i `join()`.
17. Proszę wyjaśnić działanie Completely Fair Scheduler (CFS) w Linux. W jaki sposób zapewniana jest przy tym sprawiedliwość między procesami?
18. Proszę porównać różne algorytmy planowania (FCFS, SJF, SRTF, Round-Robin, oparty na priorytetach) pod względem ich przydatności do różnych scenariuszy zastosowań (przetwarzanie wsadowe, systemy interaktywne, systemy czasu rzeczywistego).
19. Proszę zaprojektować metodę planowania dla systemu wieloprocesorowego, która zapewnia zarówno dobre rozłożenie obciążenia, jak i efektywne wykorzystanie zawartości pamięci podręcznej.
20. Proszę przeanalizować wpływ różnych rozmiarów kwantów czasu przy planowaniu Round-Robin na wydajność systemu. Proszę przy tym uwzględnić kompromis (trade-off) między czasem odpowiedzi a narzutem przez zmiany kontekstu.

:::quiz{src="02-15-uebungen.quiz.json"}:::
