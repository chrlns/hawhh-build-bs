---
title: Uwagi do poszczególnych komponentów sprzętowych
chapter: 06-eingabeausgabe
lesson: 06-05-hardware-komponenten
order: 5
machine_translated: true
---
Rozpatrywanie konkretnych komponentów sprzętowych jest ważne dla zrozumienia nowoczesnych systemów operacyjnych, ponieważ komponenty te w znacznym stopniu wpływają na wydajność i funkcjonalność systemu jako całości. W tej sekcji zajmiemy się pamięciami masowymi, zegarami i timerami oraz urządzeniami wyjściowymi i omówimy ich znaczenie dla systemów operacyjnych.

### Pamięci masowe

Pamięci masowe stanowią kręgosłup trwałego przechowywania danych w systemach komputerowych. Można je ogólnie podzielić na dwie kategorie: mechaniczne dyski twarde i dyski półprzewodnikowe (SSD).

#### Mechaniczne dyski twarde

Mechaniczne dyski twarde, znane również jako dyski twarde (HDD), opierają się na obracających się talerzach magnetycznych. Dostęp do danych odbywa się za pośrednictwem ruchomych głowic odczytu/zapisu, co prowadzi do charakterystycznych czasów dostępu i szybkości transmisji, ograniczonych przez mechanikę.

Dostęp do dysków twardych wymaga złożonych algorytmów, które muszą uwzględniać czynniki takie jak pozycja ścieżki, numer sektora i ruchy głowic. Systemy operacyjne często implementują algorytmy planowania, takie jak SCAN lub C-SCAN, aby zoptymalizować wydajność dostępu do dysków twardych.

#### Dyski półprzewodnikowe (SSD)

Dyski półprzewodnikowe reprezentują nowszą generację nośników pamięci, które opierają się na technologii pamięci flash. W przeciwieństwie do dysków HDD, dyski SSD nie mają ruchomych części, co prowadzi do znacznie krótszych czasów dostępu i wyższych szybkości transmisji.

Dyski SSD oferują swobodny dostęp do danych, co upraszcza implementację mechanizmów dostępu. Jednak stawiają one nowe wyzwania dla systemu operacyjnego, szczególnie w obszarze wyrównywania zużycia (Wear-Leveling). Ponieważ komórki pamięci w dyskach SSD mają ograniczoną liczbę cykli zapisu, algorytmy kontrolera muszą zapewnić jednolite rozłożenie operacji zapisu, aby zmaksymalizować żywotność nośnika.

### Zegary i timery

Zegary i timery mają kluczowe znaczenie dla następujących aspektów systemu operacyjnego:

- Planowanie procesów: przydziały czasu dla procesów są kontrolowane przez timery.
- Zarządzanie czasami oczekiwania na zasoby sprzętowe
- Sterowanie częstotliwością odświeżania przy wyjściu graficznym
- Synchronizacja procesów i wątków
- Równoważenie kolejek w systemie

Systemy operacyjne rozróżniają przy tym czas absolutny (czas systemowy) i czas względny (przedziały czasu dla konkretnych operacji).

#### Implementacja w systemie Linux

W jądrze Linux czas jest mierzone przede wszystkim za pomocą systemowego przerwania timera. To przerwanie jest wyzwalane z stałą częstotliwością, która jest nazywana *częstotliwością tików* (Tick-Rate) i jest zdefiniowana przez stałą HZ. Typowe wartości HZ mieszczą się w przedziale od 100 do 1000 Hz, w zależności od architektury i konfiguracji systemu.

Przerwanie timera spełnia kilka ważnych zadań:

- Aktualizacja czasu pracy systemu (Uptime) i zegara systemowego
- Równoważenie kolejek wykonania (Run-Queues) w systemach wieloprocesorowych
- Sprawdzanie przydziałów czasu procesów i inicjowanie zmiany zadań
- Uruchamianie innych, programowych timerów
- Aktualizacja statystyk systemowych

Wybór optymalnej częstotliwości tików jest kompromisem między dokładnością pomiaru czasu a narzutem systemu spowodowanym częstymi przerwaniami. Przy wysokiej częstotliwości tików timery działają dokładniej, system reaguje bardziej interaktywnie na zewnętrzne dane wejściowe; jednak całkowita przepustowość będzie niższa ze względu na wyższy narzut przerwań. Przy niskiej częstotliwości tików timery działają coraz mniej dokładnie, a system nie reaguje już tak interaktywnie. Z kolei całkowita przepustowość przy procesach intensywnie obliczeniowych będzie wyższa.

:::quiz{src="06-05-hardware-komponenten.quiz.json"}:::
