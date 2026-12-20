---
title: Semafor
chapter: 03-synchronisation
lesson: 03-07-semaphore
order: 7
machine_translated: true
---
Semafory są pojęciem synchronizacji procesów, które zostało wprowadzone w 1965 roku przez Edsgera W. Dijkstrę. Semafor jest mechanizmem blokady, który blokuje procesy na określonych warunkach lub ponownie je zwalnia. Podstawowa struktura semafora składa się z całkowitej zmiennej zliczającej $S \geq 0$, kolejki dla procesów oraz dwóch atomowych funkcji dostępu:

- P(S) (»przejście«): Próbuje uzyskać zezwolenie na przejście. Przy S == 0 proces jest wpisywany do kolejki, w przeciwnym razie S jest dekrementowane, a proces może wejść.
- V(S) (»wyjście«): Sygnalizuje wyjście z sekcji krytycznej, inkrementuje S i w razie potrzeby budzi oczekujący proces.

Implementacja semaforów odbywa się typowo przez system operacyjny, przy czym nieprzerywalność operacji jest zapewniana przez wsparcie sprzętowe (np. przez rozkaz »TestAndSet«).

### Semafory ogólne

Semafory ogólne są inicjalizowane wartością n > 0 i mogą być używane do zarządzania kilkoma zasobami. Operacje P(S) i V(S) są zdefiniowane następująco:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S--;

V(S): S++;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Semafory ogólne nadają się szczególnie dobrze do zarządzania buforami oraz do przestrzegania warunków kolejności, jak w problemie »producent-konsument«.

### Semafory binarne (mutex)

Semafor binarny, czasem również nazywany mutexem (mutual exclusion), jest specjalnym przypadkiem semafora ogólnego, w którym S może przyjmować tylko wartości 0 i 1. Typowo jest on używany do wzajemnego wykluczania przy dostępie do współdzielonych zasobów. Operacje są podobne jak przy semaforach ogólnych, jednak przy operacji V S jest bezpośrednio ustawiane na 1:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S = 0;

V(S): S = 1;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Mutexy są często implementowane w językach programowania lub w bibliotekach wątków, takich jak pthreads.

Chociaż mutex jest uważany za specjalny przypadek semafora, w bibliotekach takich jak pthreads występuje jednak w praktyce decydująca różnica: semafory można zwykle używać bez ograniczeń przez każdy proces. Każdy proces może wywołać P lub V. Mutex można zwykle odblokować tylko tym procesem, który go również zablokował.

:::quiz{src="03-07-semaphore.quiz.json"}:::
