---
title: Potoki (Pipes)
chapter: 03-synchronisation
lesson: 03-14-pipes
order: 14
machine_translated: true
---
### Potoki (Pipes)

Potoki są klasycznym mechanizmem UNIX do komunikacji między procesami, który umożliwia jednokierunkowy strumień danych między procesami. Działają zgodnie z zasadą FIFO (first in, first out) i oferują prostą, ale skuteczną metodę wymiany danych.

Potoki mają stałą pojemność (bufor wewnętrzny), co najmniej 512 bajtów (według standardu POSIX), typowo wielokrotność rozmiaru strony. Linux używa domyślnie 16 stron jako bufora (patrz `PIPE_DEF_BUFFERS` w `include/linux/pipe_fs_i.h`), czyli w zależności od rozmiaru strony np. 64 KiB. Rozmiar można odczytać i zmienić za pomocą funkcji `fcntl`.

Obsługują blokujące operacje odczytu i zapisu. UNIX zapewnia przy tym wzajemne wykluczanie przy dostępie do potoków.

Istnieją dwa rodzaje potoków w UNIX:

1. Potoki nienazwane: Można ich używać tylko między pokrewnymi procesami i tworzy się je za pomocą wywołania systemowego »pipe«.
2. Potoki nazwane (FIFOs): Pozwalają na komunikację między niepokrewnymi procesami i są widoczne w systemie plików.

Działanie potoków można opisać następująco:

- Proces zapisujący jest wykonywany natychmiast, jeśli w potoku jest jeszcze wystarczająco dużo miejsca. W przeciwnym razie jest blokowany.
- Proces odczytujący jest blokowany, gdy chce odczytać więcej bajtów, niż aktualnie znajduje się w potoku.

Potoki są szczególnie przydatne do implementacji potoków (pipelines) w skryptach powłoki (shell) oraz do prostych form komunikacji między procesami w systemach UNIX.

**Potoki w Java**

W Java potoki są implementowane przez klasy `PipedInputStream` i `PipedOutputStream`. Oferują one prostą możliwość jednokierunkowej komunikacji między wątkami wewnątrz tego samego procesu.

Przykład użycia potoków w Java:

```java
PipedOutputStream pout = new PipedOutputStream();
PipedInputStream pin = new PipedInputStream(pout);

// Schreiben in die Pipe
pout.write(data);

// Lesen aus der Pipe
int byteData = pin.read();
```

Potoki w Java są blokujące: `write()` blokuje, gdy potok jest pełny, a `read()` blokuje, gdy potok jest pusty. Odpowiada to zachowaniu ograniczonego bufora w problemie producent-konsument.

Przekazywanie komunikatów, w szczególności w postaci potoków, oferuje elastyczną i efektywną możliwość komunikacji między procesami, którą można stosować zarówno w systemach lokalnych, jak i rozproszonych.

:::quiz{src="03-14-pipes.quiz.json"}:::
