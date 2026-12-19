---
title: Planowanie i optymalizacja I/O
chapter: 06-eingabeausgabe
lesson: 06-07-io-scheduling
order: 7
machine_translated: true
---
Wydajne zarządzanie operacjami wejścia-wyjścia jest kolejnym aspektem systemów operacyjnych. Planowanie i optymalizacja I/O mają na celu poprawę wydajności systemu jako całości poprzez minimalizację latencji, maksymalizację przepustowości i optymalizację wykorzystania zasobów.

### Podstawy planowania I/O

Planowanie I/O odnosi się do kolejności, w jakiej są przetwarzane żądania wejścia-wyjścia. Efektywny planista I/O musi uwzględniać różne, często konkurencyjne cele:

- Minimalizacja czasu poszukiwania (przy mechanicznych dyskach twardych)
- Priorytetyzacja żądań krytycznych czasowo
- Sprawiedliwość między różnymi procesami
- Maksymalizacja całkowitej przepustowości
- Dotrzymywanie warunków czasowych

### Algorytmy planowania I/O

Istnieje różne algorytmy planowania I/O, które są stosowane w zależności od przypadku użycia i właściwości sprzętu. Klasyczne podejścia to:

#### First-Come, First-Served (FCFS)

Najprostsze podejście przetwarza żądania w kolejności ich napływania. Chociaż jest sprawiedliwe, FCFS może prowadzić do suboptymalnej wydajności, szczególnie przy mechanicznych dyskach twardych, ponieważ nie uwzględnia lokalności przestrzennej.

#### Shortest Seek Time First (SSTF)

Ten algorytm wybiera żądanie, które wymaga najkrótszego czasu poszukiwania od aktualnej pozycji głowicy odczytu. SSTF może zwiększyć przepustowość, ale niesie ze sobą ryzyko zagłodzenia żądań dla odległych sektorów.

#### SCAN (Elevator Algorithm)

Algorytm SCAN porusza głowicę odczytu w jednym kierunku po dysku i obsługuje przy tym wszystkie żądania, zanim zmieni kierunek. To redukuje średni czas oczekiwania i zapobiega zagłodzeniu.

#### C-SCAN (Circular SCAN)

Wariacja SCAN, w której głowica odczytu po osiągnięciu zewnętrznego tracka bezpośrednio wraca na początek, nie obsługując żądań w drodze powrotnej. Prowadzi to do bardziej jednolitego czasu oczekiwania dla wszystkich tracków.

### Techniki optymalizacji

Oprócz planowania istnieją dalsze techniki optymalizacji wydajności I/O:

#### Buforowanie pamięci podręcznej (Caching) i buforowanie (Buffering)

Poprzez tymczasowe przechowywanie często dostępnych danych w pamięci głównej można uniknąć powtarzających się dostępów do wolniejszych nośników pamięci. Na przykład jądro Linux używa pamięci podręcznej (Cache), aby przechowywać treści plików i metadane w RAM.

#### Read-Ahead i Write-Back

Techniki Read-Ahead przewidują przyszłe operacje odczytu i proaktywnie ładują dane do pamięci podręcznej. Write-Back opóźnia zapis na dysku twardym, aby połączyć kilka operacji zapisu i zredukować liczbę fizycznych operacji I/O.

#### Łączenie i sortowanie I/O (I/O-Merging und Sorting)

Sąsiednie lub nakładające się żądania I/O mogą być łączone, aby zredukować liczbę fizycznych dostępów. Sortowanie porządkuje żądania według ich fizycznej pozycji na nośniku pamięci, aby zminimalizować czas poszukiwania.

### Planisty I/O systemu Linux

Jądro Linux oferuje kilka planistów I/O, które mogą być wybierane w zależności od obciążenia i właściwości sprzętu:

- CFQ (Completely Fair Queuing): Dzieli dostępną przepustowość I/O sprawiedliwie między wszystkie procesy.
- Deadline: Gwarantuje maksymalną latencję dla żądań odczytu i zapisu.
- NOOP: Prosty planista FIFO, który jest używany głównie dla dysków półprzewodnikowych (SSD).

Wybór optymalnego planisty zależy od czynników takich jak rodzaj nośnika pamięci, charakterystyka obciążenia i wymagania aplikacji.

:::quiz{src="06-07-io-scheduling.quiz.json"}:::
