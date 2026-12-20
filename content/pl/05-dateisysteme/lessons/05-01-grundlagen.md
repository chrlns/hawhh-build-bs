---
title: Podstawy
chapter: 05-dateisysteme
lesson: 05-01-grundlagen
order: 1
machine_translated: true
---
## Przegląd

Systemy plików stanowią interfejs między abstrakcyjną koncepcją danych w programach aplikacyjnych a fizycznym zapisem na nośnikach danych. Umożliwiają efektywną organizację, przechowywanie i dostęp do danych, jednocześnie ukrywając przed użytkownikiem i aplikacjami złożoność leżących u podstaw struktur sprzętowych.

W tym rozdziale dogłębnie zbadamy podstawowe pojęcia i techniki implementacji systemów plików. Zaczniemy od omówienia elementarnych składowych – plików i katalogów – oraz operacji, które można na nich wykonywać. Następnie przejdziemy do różnych metod organizacji danych na nośnikach pamięci, w tym koncepcji alokacji ciągłej, list połączonych i struktur indeksowanych, takich jak i-węzły.

Szczególny nacisk położony jest na implementację (prostych) systemów plików, na których przykładach badamy podstawowe zasady i właściwości, na przykład układ typowych systemów plików, znaczenie rozmiaru bloku oraz rolę głównego rekordu startowego i partycji.

Aby zilustrować pojęcia teoretyczne, szczegółowo omówimy dwa konkretne przykłady systemów plików: historycznie znaczący system plików UNIX-V7 oraz nieco nowocześniejszy (choć już również stary) linuksowy system plików ext2. Przykłady te pomogą nam zrozumieć praktyczną realizację omawianych zasad.

Na koniec zajmiemy się kwestią niezawodności systemów plików. Zbadamy metody sprawdzania spójności i odzyskiwania, w szczególności narzędzie fsck, oraz omówimy, jak systemy plików radzą sobie z potencjalnymi niespójnościami, które mogą powstać wskutek awarii systemu lub błędów sprzętowych.

### Pliki i katalogi

Systemy plików stanowią podstawę trwałego przechowywania danych we współczesnych systemach operacyjnych. Organizują informacje w postaci plików, które można postrzegać jako logiczne jednostki danych. Pliki służą zarówno jako źródło danych dla aplikacji, jak i jako długoterminowy magazyn danych aplikacyjnych. Aby umożliwić efektywne zarządzanie, pliki są organizowane w katalogach, które tworzą strukturę hierarchiczną.

Katalog, nazywany również »Directory« lub folderem, pełni kilka ważnych funkcji. Stanowi odwzorowanie między nazwami plików a odpowiadającymi im plikami i zawiera listę wszystkich nazw plików oraz powiązane informacje zarządcze. Do tych informacji należą typowo atrybuty: rozmiar, data zapisu, status, ewentualnie typ pliku, a także uprawnienia właściciela i dostępu. Same katalogi są również specjalnymi plikami, które w większości systemów plików są częścią hierarchicznej struktury drzewa.

Nazewnictwo plików zazwyczaj podąża za schematem, w którym nazwa pliku składa się z nazwy i rozszerzenia, choć nie jest to warunkiem koniecznym. Dla dokładniejszej identyfikacji typu pliku często stosuje się typy MIME. Pliki mogą mieć różne typy, przy czym najbardziej podstawową formą jest strumień bajtów.

W systemach operacyjnych UNIX specjalne pliki urządzeń są również rozpowszechnioną formą udostępniania sprzętu w trybie użytkownika; na przykład nośniki danych, takie jak dyski twarde, są dostępne także jako *jeden* plik. Rozdział [Wejście/Wyjście](../../pages/06-eingabeausgabe/06-01-io-hardware.html) szerzej omawia ten aspekt.

:::quiz{src="05-01-grundlagen.quiz.json"}:::
