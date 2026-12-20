---
title: Model procesu
chapter: 02-prozesse
lesson: 02-01-prozessmodell
order: 1
machine_translated: true
---
## Przegląd

Procesy są fundamentalnym pojęciem we współczesnych systemach operacyjnych i stanowią podstawę wykonywania programów, co ostatecznie jest głównym zadaniem systemów komputerowych.

Zaczynamy od omówienia modelu procesu, który stanowi abstrakcję działającego programu. Następnie badamy różne stany, przez które proces może przejść w trakcie swojego cyklu życia, oraz mechanizmy tworzenia procesów.

Nacisk kładziony jest na pojęcie wątków, które jako lekkie procesy umożliwiają efektywną paralelizację wewnątrz procesu.

Omówiona zostanie również implementacja procesów i wątków w różnych systemach operacyjnych, w szczególności w Unix/Linux i Windows. Daje nam to wgląd w praktyczne aspekty zarządzania procesami w rzeczywistych systemach.

Na koniec zajmujemy się tematem planowania procesów. Przedstawimy różne algorytmy planowania i ocenimy ich przydatność do różnych scenariuszy. Szczególna uwaga poświęcona jest Completely Fair Scheduler (CFS), stosowanemu we współczesnych systemach Linux.

### Proces jako abstrakcja

Proces stanowi abstrakcję we współczesnych systemach operacyjnych. Można go zdefiniować jako program w trakcie wykonywania, czyli aktywną instancję programu działającego na komputerze. Ten sam program może zatem być aktywny w wielu procesach. Proces jest ponadto jednostką, której można przydzielić czas procesora i która jest wykonywana przez procesor.

Tę jednostkę aktywności można scharakteryzować za pomocą kilku komponentów:

- wątek wykonania, reprezentowany przez licznik rozkazów (Program Counter), który wskazuje na obecnie (lub następnie) wykonywany rozkaz,
- stan, wynikający z zawartości rejestrów procesora i różnych tablic systemowych,
- oraz przydzielone zasoby, takie jak czas CPU, pamięć operacyjna i otwarte pliki (zasoby).

Abstrakcja procesu umożliwia systemowi operacyjnemu wykonywanie wielu programów quasi-równolegle poprzez dynamiczny podział dostępnych zasobów (w szczególności CPU) między aktywne procesy. Jest to podstawa pojęcia wieloprogramowości.

:::quiz{src="02-01-prozessmodell.quiz.json"}:::
