---
title: Tablice stron i ich implementacja
chapter: 04-speicherverwaltung
lesson: 04-04-seitentabellen-und-ihre-implementierung
order: 4
machine_translated: true
---
#### Tablice stron i ich implementacja

Tablice stron są centralnymi strukturami danych w systemie stronicowania. Przechowują odwzorowanie wirtualnych numerów stron na numery ramek fizycznych. Każdy proces posiada *własną* tablicę stron, zarządzaną przez system operacyjny. Wpis w tablicy stron zawiera typowo:

- Numer ramki strony
- Bit ważności (valid bit): wskazuje, czy strona znajduje się w pamięci głównej
- Prawa dostępu (read, write, execute)
- Bit referencji: ustawiany, gdy następuje odwołanie do strony
- Bit modyfikacji (dirty bit): wskazuje, czy strona została zmieniona

Implementacja tablic stron nie jest prosta, ponieważ przy dużych przestrzeniach adresowych mogą stawać się bardzo obszerne. Aby rozwiązać ten problem, stosuje się różne techniki:

- Wielopoziomowe tablice stron
- Odwrócone tablice stron
- Techniki haszowania

#### Wielopoziomowe tablice stron

Wielopoziomowe tablice stron są rozwiązaniem problemu dużych tablic stron przy rozległych wirtualnych przestrzeniach adresowych. Zamiast jednej dużej tablicy wykorzystuje się kilka mniejszych tablic zorganizowanych hierarchicznie.

W systemie dwupoziomowym, na przykład:

- Adres wirtualny dzielony jest na trzy części: indeks zewnętrzny, indeks wewnętrzny i offset.
- Indeks zewnętrzny wskazuje na wpis w tablicy stron pierwszego poziomu.
- Ten wpis wskazuje na tablicę stron drugiego poziomu.
- Indeks wewnętrzny wybiera wpis w tej tablicy, który wskazuje na właściwą ramkę strony.

To podejście oszczędza miejsce w pamięci, ponieważ nie wszystkie tablice drugiego poziomu muszą być stale utrzymywane w pamięci. Zwiększa jednak złożoność i potencjalnie czas translacji adresów.

#### Odwrócone tablice stron

Odwrócone tablice stron oferują alternatywne podejście do zarządzania odwzorowaniami stron, w szczególności dla bardzo dużych wirtualnych przestrzeni adresowych. W przeciwieństwie do konwencjonalnych tablic stron, które mają wpis dla każdej strony wirtualnej, odwrócona tablica stron zawiera jeden wpis dla każdej fizycznej ramki strony.

Każdy wpis w odwróconej tablicy stron przechowuje:

- Wirtualny numer strony
- Identyfikator procesu (PID) właściciela
- Dodatkowe informacje zarządcze

Zaletą tego podejścia jest to, że rozmiar tablicy jest proporcjonalny do pamięci fizycznej, a nie do wirtualnej przestrzeni adresowej. Wyzwaniem jest jednak wyszukiwanie właściwego wpisu, ponieważ tablicy nie można już indeksować bezpośrednio przez adres wirtualny. Typowo stosuje się techniki haszowania, aby poprawić efektywność wyszukiwania.

:::quiz{src="04-04-seitentabellen-und-ihre-implementierung.quiz.json"}:::
