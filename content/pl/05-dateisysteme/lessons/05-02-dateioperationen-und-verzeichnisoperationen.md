---
title: Operacje na plikach i katalogach
chapter: 05-dateisysteme
lesson: 05-02-dateioperationen-und-verzeichnisoperationen
order: 2
machine_translated: true
---
### Operacje na plikach i katalogach

Systemy operacyjne udostępniają szereg operacji umożliwiających interakcję z plikami i katalogami.

Do podstawowych operacji na plikach należą tworzenie (`create`), usuwanie (`remove`), otwieranie (`open`), zamykanie (`close`), odczyt (`read`), zapis (`write`), dopisywanie (`append`) oraz ustawianie pozycji odczytu/zapisu (`seek`). Ponadto można odczytywać i ustawiać atrybuty, zmieniać nazwy plików oraz tworzyć odwołania symboliczne lub bezpośrednie (linki). Operacje te są typowo dostępne jako wywołania systemowe.

Systemy zgodne z POSIX udostępniają znormalizowane funkcje, takie jak `open()`, `close()`, `read()`, `write()` i `fcntl()`. Funkcje te działają typowo synchronicznie (blokująco), ale w rozszerzonych implementacjach mogą być również wykonywane asynchronicznie.

Szczególną formą dostępu do plików są pliki mapowane w pamięci (Memory Mapped Files), w których pliki są bezpośrednio odwzorowywane w pamięć wirtualną, co umożliwia równoległy i swobodny dostęp wielu procesów. W ten sposób można również otwierać i przetwarzać bardzo duże pliki, które w przeciwnym razie nie zmieściłyby się w pamięci operacyjnej.

Operacje na katalogach obejmują tworzenie (`mkdir`), usuwanie (`rmdir`), otwieranie (`opendir`), zamykanie (`closedir`) i odczyt (`readdir`) katalogów. Te specjalne operacje uzupełniają ogólne operacje na plikach, ponieważ katalogi ostatecznie również można traktować jako specjalne pliki.

:::quiz{src="05-02-dateioperationen-und-verzeichnisoperationen.quiz.json"}:::
