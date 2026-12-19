---
title: Planowanie procesów
chapter: 02-prozesse
lesson: 02-08-prozess-scheduling
order: 8
machine_translated: true
---
Planowanie procesów (Process-Scheduling) jest ważnym zadaniem systemów operacyjnych, którego celem jest efektywny podział dostępnych zasobów, w szczególności czasu CPU, między konkurujące procesy. Planer procesów jest komponentem systemu operacyjnego, który decyduje, który proces kiedy i na jak długo otrzymuje CPU. Decyzje te mają duży wpływ na ogólną wydajność i efektywność systemu.

Cele planowania procesów różnią się w zależności od rodzaju systemu:

- Dla wszystkich systemów: sprawiedliwość (fairness), egzekwowanie polityki i równowaga
- Dla systemów wsadowych: maksymalizacja przepustowości i minimalizacja czasu realizacji (turnaround)
- Dla systemów interaktywnych: minimalizacja czasu odpowiedzi i zapewnienie proporcjonalności
- Dla systemów czasu rzeczywistego: dotrzymywanie terminów (deadlines) i przewidywalność

Ważne jest, aby zauważyć, że zgodnie z »No Free Lunch Theorem« (Wolpert/Macready 1997) nie istnieje uniwersalnie optymalny algorytm planowania, który nadawałby się jednakowo do wszystkich przypadków zastosowań. Dlatego strategie planowania muszą być dostosowane do specyficznych wymagań danego systemu.

### Algorytmy planowania

W tej sekcji omawiamy kilka prostych (a nawet historycznych) algorytmów planowania, aby poczuć, jak działają algorytmy i jakie podstawowe problemy muszą rozwiązywać.

#### First-Come First-Served (FCFS)

Algorytm FCFS jest prostym, nieprzerywanym algorytmem planowania. Procesy są po prostu obrabiane w kolejności ich przybycia do kolejki gotowych (Ready-Queue, kolejka procesów gotowych do obliczeń). Ludzie znają ten algorytm z codziennego życia, np. przy oczekiwaniu w kolejce do kasy w supermarkecie. Chociaż FCFS jest łatwy w implementacji, ma tę wadę, że nawet krótko działające procesy mogą długo czekać na swoje wykonanie, jeśli stoją w kolejce za długim procesem. Może to prowadzić do nieefektywnego wykorzystania CPU, zwłaszcza gdy procesy intensywne pod względem we/wy następują po procesach intensywnych obliczeniowo, ponieważ w czasie, gdy proces intensywny pod względem we/wy czeka na sprzęt, inny proces mógłby obliczać. Nie tylko ogólna przepustowość obliczeniowa jest zatem suboptymalna, ale także inne zasoby sprzętowe nie są optymalnie obciążone.

#### Shortest Job First (SJF)

SJF jest nieprzerywanym algorytmem, który jako następny wybiera proces o najkrótszym oczekiwanym czasie wykonania. To podejście minimalizuje średni czas oczekiwania dla danego zbioru procesów. SJF zakłada jednak, że czasy wykonania procesów są z góry znane, co w praktyce często nie ma miejsca (zwykle tylko w systemach przetwarzania wsadowego, takich jak komputery główne; w systemach czasu rzeczywistego stosuje się zamiast tego przerywalną wersję Shortest Remaining Time Next, patrz następna lekcja). Istnieje ponadto niebezpieczeństwo, że procesy o długim czasie wykonania zagłodzą, jeśli stale napływają krótsze zadania. SJF sam w sobie jest zatem prawie nigdy praktyczny, chyba że reguły np. ograniczają maksymalny czas oczekiwania.

:::image{src="../media/scheduling-gantt.svg" alt="Wykres Gantta: FCFS z długim czasem oczekiwania w konwoju wobec SJF z krótkimi zadaniami najpierw" caption="Dlaczego SJF daje mniejszy średni czas oczekiwania niż FCFS (wartości przykładowe)"}:::

:::quiz{src="02-08-prozess-scheduling.quiz.json"}:::
