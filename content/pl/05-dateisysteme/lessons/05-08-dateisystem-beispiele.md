---
title: Przykłady systemów plików
chapter: 05-dateisysteme
lesson: 05-08-dateisystem-beispiele
order: 8
machine_translated: true
---
Rozwój systemów plików w ciągu czasu doprowadził do powstania różnych implementacji, z których każda ma specyficzne zalety i wady. Dwa przykłady, które położyły podstawy nowoczesnych systemów plików, to system plików UNIX-V7 i linuksowy system plików ext2.

### System plików UNIX-V7

System plików UNIX-V7, wprowadzony w roku 1979, zdefiniował podstawowe zasady, które są stosowane do dziś w wielu nowoczesnych systemach plików. Wyróżnia się następującymi głównymi cechami:

- Pliki zorientowane bajtowo (strumienie), zarządzane za pomocą i-węzłów
- Struktura partycji z blokiem startowym, superblokiem, tablicą i-węzłów i obszarem bloków danych
- Wykorzystanie i-węzłów do przechowywania informacji o plikach

Centralnym pojęciem systemu plików UNIX-V7 jest wykorzystanie i-węzłów. Każdy i-węzeł zawiera atrybuty pliku oraz wskaźniki na odpowiadające mu bloki danych. W przypadku małych plików pierwsze m bloków dysku (typowo 10 lub 12) jest bezpośrednio referencjonowanych w i-węźle. Przy większych plikach stosuje się bloki pośrednie, które wskazują na dalsze tablice wskaźników, umożliwiając tym samym zarządzanie obszerniejszymi plikami.

*[w przygotowaniu]*

Godną uwagi cechą systemu plików UNIX-V7 jest możliwość dołączania każdej partycji (każdego systemu plików) w dowolnym miejscu hierarchii katalogów (»mount«). Umożliwia to elastyczną organizację całego systemu plików w obrębie kilku fizycznych nośników danych.

Wyszukiwanie pliku, na przykład `/usr/ast/mbox`, odbywa się krok po kroku poprzez przeszukiwanie struktury katalogów, przy czym każdy krok wymaga dostępu do i-węzła i ewentualnie kilku dostępu do bloków danych.

### Linuksowy system plików ext2

Second Extended Filesystem (ext2) został opracowany jako następca Extended Filesystem (ext) dla Linuksa i przez długi czas był standardowym systemem plików wielu dystrybucji Linuksa. Oparty jest na zasadach systemu plików UNIX-V7, wprowadza jednak ulepszenia, aby zwiększyć skalowalność i obsługiwać większe systemy plików oraz pliki.

Ext2 organizuje nośnik danych w grupy bloków, co ułatwia zarządzanie dużymi systemami plików i poprawia wydajność, ponieważ powiązane dane i metadane są zapisywane bliżej siebie.

*[w przygotowaniu]*

Każda grupa bloków zawiera kopię superbloku i deskryptorów grupy, a następnie bitmapę bloków, bitmapę i-węzłów, tablicę i-węzłów i bloki danych.

Ext2 rozszerza koncepcję i-węzła, wprowadzając dodatkowe pola dla atrybutów rozszerzonych i list kontroli dostępu (ACLs). Umożliwia to dokładniejszą kontrolę uprawnień dostępu do plików i obsługuje nowoczesne wymagania bezpieczeństwa.

Kolejną zaletą ext2 jest jego odporność na awarie systemu. Chociaż nie implementuje dziennikowania (zostało ono wprowadzone dopiero z następcą, ext3), oferuje narzędzia takie jak `e2fsck` do sprawdzania i naprawy systemu plików po nieoczekiwanych awariach systemu.

### System plików Zettabyte (ZFS)

*[w przygotowaniu]*
