---
title: Wątki
chapter: 02-prozesse
lesson: 02-05-threads
order: 5
machine_translated: true
---
Wątki, nazywane również »lekkimi procesami«, stanowią kolejną abstrakcję we współczesnych systemach operacyjnych. Wątek można zdefiniować jako niezależny proces potomny, który przebiega wewnątrz normalnego procesu (programu). W przeciwieństwie do kompletnych procesów, wszystkie wątki procesu dzielą tę samą przestrzeń adresową, co umożliwia im dostęp do wspólnych zmiennych i zasobów. Każdy wątek dysponuje własnym licznikiem programu, stosem oraz informacjami o stanie, co nazywa się własnym »wątkiem wykonania« (stąd pojęcie *Thread*).

### Różnice między procesami a wątkami

Wątki mają w porównaniu z procesami pewne zalety:

- Uproszczone programowanie równoległych działań wewnątrz programu aplikacyjnego: w wielu językach programowania łatwiej jest wewnątrz procesu uruchamiać nowe wątki i współpracować z nimi (np. klasa `Thread` w Java).
- Efektywna współpraca przez wspólną pamięć procesu: ponieważ wszystkie wątki dzielą przestrzeń adresową procesu nadrzędnego, można np. wspólnie używać zmiennych. Choć trzeba tu stosować struktury synchronizacyjne, ten rodzaj kooperacji jest dla wielu problemów efektywniejszy niż na poziomie procesów (np. przez potoki).
- Przyspieszona realizacja równoległych działań dzięki szybszemu tworzeniu i kończeniu wątków w porównaniu z procesami: ponieważ przy tworzeniu wątków trzeba rezerwować mniej obszarów pamięci (tylko stos), tworzenie wątków jest często szybsze niż tworzenie nowych procesów.
- Szybsze przełączanie między wątkami jednego procesu niż między różnymi procesami: zmiana kontekstu między wątkami procesu udaje się nieco szybciej, ponieważ w procesorze trzeba zasadniczo zmienić tylko licznik programu, wskaźnik stosu i pozostałe rejestry.

Chociaż wątki i procesy stanowią obie jednostki wykonania, należy wziąć pod uwagę te aspekty:

- Wykorzystanie zasobów: proces jest kontenerem zasobów i może zawierać wiele wątków. Wątki wewnątrz procesu dzielą te zasoby, w tym przestrzeń adresową, otwarte pliki i zasoby systemowe.
- Izolacja: procesy oferują silniejszą izolację, ponieważ błąd w jednym procesie zwykle nie wpływa bezpośrednio na inne procesy. W przypadku wątków błąd w jednym wątku może wpłynąć na cały proces.

Pomocną analogią do zilustrowania relacji między procesami a wątkami jest porównanie z domem (proces) i jego mieszkańcami (wątki). Dom zapewnia mieszkańcom udogodnienia (zasoby), podczas gdy mieszkańcy wspólnie z nich korzystają i działają wewnątrz domu.

:::quiz{src="02-05-threads.quiz.json"}:::
