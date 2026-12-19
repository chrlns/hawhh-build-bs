---
title: Shortest Remaining Time Next
chapter: 02-prozesse
lesson: 02-09-shortest-remaining-time-next
order: 9
machine_translated: true
---
#### Shortest Remaining Time Next

Jest to przerywana wersja algorytmu SJF. Tutaj wybiera się proces o najkrótszym pozostałym czasie wykonania. Gdy przybywa nowy proces, porównuje się jego czas wykonania z pozostałym czasem aktualnie działającego procesu. Jeśli czas nowego procesu jest krótszy, działający proces zostaje przerwany. Ten algorytm optymalizuje czas odpowiedzi dla krótkich procesów, ale może również prowadzić do zagłodzenia dłuższych procesów.

#### Round-Robin

Round-Robin jest rozpowszechnionym algorytmem dla systemów interaktywnych. Każdemu procesowi przydziela się stały kwant czasu (Quantum). Gdy ten upływa, proces zostaje przerwany i przesunięty na koniec kolejki gotowych. To podejście zapewnia sprawiedliwość i zapobiega monopolizacji CPU przez pojedyncze procesy. Optymalny wybór rozmiaru kwantu jest ważny: zbyt krótkie kwanty prowadzą do nadmiernego narzutu przez częste zmiany kontekstu, podczas gdy zbyt długie kwanty pogarszają czas odpowiedzi (interaktywność) dla krótkich procesów.

Round-Robin jest często stosowany w tej czy innej wersji, często w połączeniu z klasami priorytetów.

:::info{title="Przerywanie działających procesów"}
Jak system operacyjny przerywa działający proces?
Jest to możliwe za pomocą przerwania od licznika (timer interrupt): jądro programuje licznik na długość kwantu, a obsługa przerwania licznika zapewnia wywołanie planera. Planer może następnie wybrać następny proces.

Oczywiście trzeba zapewnić, że działający proces nie może dezaktywować ani zmieniać przerwań. W trybie użytkownika (User Mode) nie jest to możliwe.
:::

#### Planowanie oparte na priorytetach

W tym podejściu każdemu procesowi przypisuje się priorytet. Planer zawsze wybiera proces o najwyższym priorytecie. Priorytety mogą być statyczne (przypisane na stałe) lub dynamiczne (dostosowywane w trakcie działania) albo kombinacją obu (stały priorytet bazowy z dynamicznym składnikiem). Często w ramach jednej klasy priorytetów stosuje się metodę Round-Robin. Rozszerzeniem tego pojęcia jest Multilevel Feedback Queueing, w którym procesy mogą przechodzić między różnymi klasami priorytetów w zależności od swojego zachowania.

### Tradycyjne planowanie UNIX

Tradycyjne planowanie UNIX opiera się na algorytmie wielopoziomowego sprzężenia zwrotnego z Round-Robin wewnątrz poszczególnych klas priorytetów. Priorytety są regularnie (zwykle raz na sekundę) przeliczane, przy czym uwzględnia się zużycie CPU, wartość »Nice« i priorytet bazowy. Ten system faworyzuje procesy interaktywne i pozwala użytkownikom wpływać na priorytet swoich procesów poprzez dostosowanie wartości nice.

### Planowanie w Windows

Windows NT używa również systemu wielopoziomowego sprzężenia zwrotnego z 32 klasami priorytetów, podzielonymi na dwie kategorie: »Czas rzeczywisty« (16-31) i »Zmienna« (0-15). System planuje wątki zamiast procesów. W kategorii zmiennej priorytety są dynamicznie dostosowywane, przy czym priorytet wątku rośnie, gdy czeka on na zdarzenie, i maleje, gdy zużywa cały kwant czasu. Windows oferuje ponadto API, które umożliwiają programistom sterowanie priorytetami procesów i wątków.

:::quiz{src="02-09-shortest-remaining-time-next.quiz.json"}:::
