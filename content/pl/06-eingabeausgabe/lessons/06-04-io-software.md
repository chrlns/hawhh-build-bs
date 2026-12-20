---
title: Podstawy oprogramowania I/O
chapter: 06-eingabeausgabe
lesson: 06-04-io-software
order: 4
machine_translated: true
---
Oprogramowanie wejścia-wyjścia stanowi interfejs między sprzętem a programami aplikacyjnymi w systemie operacyjnym. Abstrahuje złożoność leżącego u podstaw sprzętu i oferuje jednolity interfejs dla programów aplikacyjnych, jednocześnie zapewniając wydajne wykorzystanie zasobów.

### Cele i warstwy oprogramowania wejścia-wyjścia

Główne cele oprogramowania wejścia-wyjścia obejmują:

- Zapewnienie jednolitego interfejsu do sprzętu, aby uprościć programowanie
- Wydajne zarządzanie zasobami i umożliwienie równoległych dostępów
- Zapewnienie aspektów bezpieczeństwa
- Optymalizacja wykorzystania urządzeń przy jednoczesnym zminimalizowaniu obciążenia centralnych zasobów, takich jak CPU i pamięć

Oprogramowanie wejścia-wyjścia jest podzielone na kilka warstw, z których każda pełni określone zadania i opiera się na warstwach znajdujących się poniżej. Typowa architektura warstwowa może wyglądać następująco:

Od dołu do góry:
1. Warstwa sprzętowa (urządzenia fizyczne i kontrolery)
2. Obsługa przerwań (Interrupt-Handler)
3. Sterowniki urządzeń
4. Urządzenie-niezależne oprogramowanie I/O
5. Procesy użytkownika i aplikacje

:::image{src="../media/io-schichten.svg" alt="Model warstwowy oprogramowania E/A: aplikacja, warstwa niezależna od urządzenia, sterownik urządzenia, kontroler, urządzenie fizyczne" caption="Warstwy oprogramowania wejścia-wyjścia od góry do dołu"}:::

### Przerwania i ich obsługa

Przerwania są asynchronicznymi przerwaniami normalnego przebiegu programu CPU i odgrywają centralną rolę w wydajnym zarządzaniu operacjami I/O. Przebieg obsługi przerwania obejmuje typowo następujące kroki:

1. Urządzenie sygnalizuje przerwanie za pośrednictwem programowalnego kontrolera przerwań (PIC).
2. CPU przerywa swoje bieżące wykonywanie i zabezpiecza swój stan.
3. Wykonywany jest odpowiedni obsługujący przerwanie (Interrupt-Handler).
4. Po zakończeniu obsługi stan CPU jest przywracany.
5. Normalne wykonywanie jest kontynuowane.

Przerwania umożliwiają systemowi operacyjnemu szybką reakcję na zdarzenia, bez konieczności ciągłego zapyrywania stanu urządzeń (polling).

### Sterowniki urządzeń

Sterowniki urządzeń są specjalnymi komponentami programowymi, które pełnią rolę interfejsu między systemem operacyjnym a konkretnymi urządzeniami sprzętowymi. Mają następujące główne zadania:

- Inicjalizacja urządzenia E/A przy starcie systemu
- Przygotowanie i aktywacja operacji E/A
- Reakcja na przerwania urządzenia
- Obsługa błędów

Sterowniki urządzeń mogą być implementowane jako własne procesy lub jako funkcje wewnętrzne systemu operacyjnego. Ich integracja z systemem operacyjnym może odbywać się poprzez włączenie do jądra, ładowanie przy starcie systemu lub dynamiczne ładowanie w czasie działania.

W systemie Linux sterowniki urządzeń są często implementowane jako moduły jądra. Takie moduły mogą być ładowane do działającego jądra za pomocą poleceń `insmod` lub `modprobe`.

### Koncepcja E/A systemu UNIX

Koncepcja E/A systemu UNIX wyróżnia się względną prostotą i spójnością. Istotne cechy to:

- Integracja wszystkich urządzeń w system plików jako *special files* (w katalogu `/dev/`)
- Wykorzystanie standardowych funkcji, takich jak `open()`, `close()`, `read()`, `write()` do dostępu do urządzeń
- Dodatkowa funkcja `ioctl()` do operacji specyficznych dla urządzenia
- Dostęp za pośrednictwem specjalnych i-węzłów z głównymi i pobocznymi numerami urządzenia do identyfikacji typu urządzenia i jego instancji

:::quiz{src="06-04-io-software.quiz.json"}:::
