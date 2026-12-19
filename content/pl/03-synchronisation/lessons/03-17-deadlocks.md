---
title: Zakleszczenia (Deadlocks)
chapter: 03-synchronisation
lesson: 03-17-deadlocks
order: 17
machine_translated: true
---
Zakleszczenie (deadlock), nazywane również blokadą wzajemną, jest stanem w systemie z kilkoma procesami, w którym zbiór procesów (co najmniej dwa) jest zablokowany, a każdy proces czeka na zdarzenie, które może wywołać tylko inny proces z tego zbioru. Ten stan prowadzi do zablokowania systemu, ponieważ żaden z uczestniczących procesów nie może posunąć się naprzód.

Klasycznym przykładem zakleszczenia jest już wspomniany »problem filozofów«.

Kolejnym przykładem jest »zakleszczenie zasobów« w systemach operacyjnych:

```
Prozess P1:              Prozess P2:
Drucker.P                Scanner.P
Scanner.P                Drucker.P
Aufgabe bearbeiten       Aufgabe bearbeiten
Drucker.V                Scanner.V
Scanner.V                Drucker.V
```

Gdy P1 zajmuje drukarkę, a P2 skaner, oba procesy czekają na odpowiednio drugi zasób i nie mogą kontynuować.

### Niezbędne warunki zakleszczeń

Aby wystąpiło zakleszczenie, muszą być jednocześnie spełnione cztery warunki (Coffman/Elphick/Shoshani 1971):

1. **Wzajemne wykluczanie (mutual exclusion):** Przynajmniej jeden zasób musi być używany wyłącznie przez każdy uczestniczący proces.
2. **Posiadanie i oczekiwanie (hold and wait):** Procesy posiadają już zasoby, podczas gdy czekają na dalsze.
3. **Brak wywłaszczenia (no preemption):** Zasobów nie można siłą odebrać procesowi.
4. **Oczekiwanie cykliczne (circular wait):** Istnieje cykliczny łańcuch procesów, w którym każdy czeka na zasób, który jest posiadany przez następny proces w łańcuchu.

Te warunki, znane również jako warunki Coffmana, są konieczne, ale niewystarczające do wystąpienia zakleszczenia. Oznacza to, że zakleszczenie może wystąpić tylko wtedy, gdy spełnione są wszystkie cztery warunki, ale nie musi wystąpić koniecznie, nawet jeśli wszystkie warunki są spełnione.

:::image{src="../media/deadlock-bedingungen.svg" alt="Cztery warunki Coffmana: wzajemne wykluczanie, posiadanie i oczekiwanie, brak wywłaszczenia, oczekiwanie cykliczne" caption="Cztery warunki Coffmana — zakleszczenie wymaga, aby wszystkie występowały jednocześnie"}:::

:::quiz{src="03-17-deadlocks.quiz.json"}:::
