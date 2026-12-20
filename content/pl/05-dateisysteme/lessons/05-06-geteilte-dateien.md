---
title: Współdzielone pliki
chapter: 05-dateisysteme
lesson: 05-06-geteilte-dateien
order: 6
machine_translated: true
---
Wspólne korzystanie z plików przez wielu użytkowników lub procesy jest ważnym aspektem funkcjonalności systemu plików. Umożliwiają to różne mechanizmy, takie jak *twarde linki* i *miękkie linki (symboliczne)* oraz wirtualne systemy plików.

### Twarde linki i miękkie linki (symboliczne)

Linki są koncepcją w systemach plików opartych na Uniksie, która umożliwia dostęp do pliku pod różnymi nazwami lub z różnych miejsc w systemie plików. Istnieją dwa główne rodzaje linków: twarde linki i miękkie linki (znane również jako linki symboliczne).

Twarde linki stanowią bezpośrednie odwołania do fizycznych danych pliku. Technicznie rzecz biorąc, twardy link jest dodatkowym wpisem katalogu, który wskazuje na ten sam i-węzeł co plik oryginalny. Oznacza to, że kilka nazw plików może faktycznie reprezentować ten sam plik. Twarde linki mają kilka ważnych właściwości:

- Mogą być tworzone tylko w obrębie tego samego systemu plików.
- Plik oryginalny pozostaje, dopóki co najmniej jeden twardy link do niego się odwołuje.
- Zmiany pliku dokonane przez twardy link są natychmiast widoczne dla wszystkich innych twardych linków.
- Twarde linki nie mogą wskazywać na katalogi.

Miękkie linki są natomiast samodzielnymi plikami, które zawierają jedynie ścieżkę do innego pliku lub katalogu. Pod względem działania przypominają skróty w systemach Windows. Miękkie linki oferują większą elastyczność:

- Mogą być tworzone ponad granicami systemów plików.
- Mogą wskazywać na katalogi.
- Jeśli plik docelowy zostanie usunięty, miękki link staje się nieprawidłowy (»dangling link«).

Tworzenie linków w systemach Uniks odbywa się za pomocą polecenia `ln`. Twardy link tworzy się za pomocą `ln datei1 linkdateiname1`, a miękki link za pomocą `ln -s datei1 linkdateiname1`.

Wykorzystanie linków oferuje kilka zalet:

- Efektywne wykorzystanie pamięci, ponieważ możliwe są liczne odwołania do tych samych danych.
- Elastyczność w organizacji plików i katalogów.
- Możliwość udostępniania plików w kilku miejscach w systemie plików bez ich duplikowania.

:::quiz{src="05-06-geteilte-dateien.quiz.json"}:::
