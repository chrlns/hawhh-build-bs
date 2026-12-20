---
title: Gang-Scheduling
chapter: 02-prozesse
lesson: 02-11-gang-scheduling
order: 11
machine_translated: true
---
### Gang-Scheduling

Gang-Scheduling jest techniką opracowaną specjalnie do optymalizacji wątków, które często ze sobą komunikują. W tej metodzie powiązane wątki są postrzegane jako grupa (»Gang«) i planowane wspólnie.

Głównym celem gang-schedulingu jest jednoczesne uruchomienie wszystkich członków grupy na różnych CPU, o ile dostępna jest wystarczająca liczba CPU. Oznacza to, że wszystkie wątki na wszystkich uczestniczących CPU rozpoczynają i kończą swoje kwanty czasu synchronicznie.

Dużą zaletą tego podejścia jest redukcja czasów oczekiwania przy komunikacji między wątkami. Ponieważ wszystkie wątki grupy są jednocześnie aktywne, nie muszą czekać, aż inne wątki ich grupy otrzymają czas CPU. Może to znacznie zwiększyć efektywność aplikacji, które silnie polegają na komunikacji wątków.

Gang-Scheduling może być szczególnie przydatne w środowiskach intensywnego przetwarzania równoległego, takich jak obliczenia naukowe lub niektóre operacje bazodanowe. Z punktu widzenia efektywności pamięci podręcznej ta metoda może być suboptymalna, gdy procesy nie posiadają (dużej) wspólnej pamięci podręcznej i współdzielone dane wątków muszą być utrzymywane w synchronizacji w różnych pamięciach podręcznych procesora.

:::quiz{src="02-11-gang-scheduling.quiz.json"}:::
