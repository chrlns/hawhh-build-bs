---
title: Typy wirtualizacji
chapter: 08-virtualisierung
lesson: 08-02-typen
order: 2
machine_translated: true
---
### Hiperwizor typu 0

Hiperwizor typu 0 to implementacja oparta na sprzęcie, osadzona bezpośrednio we firmware i niezrealizowana jako oprogramowanie. Ten typ hiperwizora umożliwia podział systemu na kilka systemów wirtualnych z dedykowanymi procesorami CPU, osobną pamięcią operacyjną i własnymi urządzeniami I/O.

### Hiperwizor typu 1 (bare metal)

Hiperwizor typu 1 działa bezpośrednio na sprzęcie w trybie jądra i implementuje własne sterowniki urządzeń. Oferuje planowanie CPU, zarządzanie pamięcią i zarządzanie I/O oraz umożliwia uruchamianie kilku systemów operacyjnych gości, które nie zauważają, że są zwirtualizowane.

### Hiperwizor typu 2 (hosted)

Hiperwizor typu 2 działa jako proces aplikacji w systemie operacyjnym gospodarza. Ani system operacyjny gospodarza, ani system gościa nie wiedzą, że odbywa się wirtualizacja. Ten typ hiperwizora ma tendencję do osiągania gorszej ogólnej wydajności w porównaniu z hiperwizorami typu 0 lub typu 1 i wymaga uprawnień administracyjnych do korzystania z funkcji wspomagania sprzętowego.

:::image{src="../media/vmm-typen.svg" alt="Porównanie stosów: typ 1 (bare metal) z hiperwizorem bezpośrednio na sprzęcie, typ 2 (hosted) z hiperwizorem jako aplikacją nad systemem operacyjnym gospodarza" caption="Hiperwizory typu 1 (bare metal) i typu 2 (hosted) w porównaniu"}:::

### Parawirtualizacja

Parawirtualizacja przedstawia systemom operacyjnym gości podobny, ale nieidentyczny system sprzętowy. Systemy operacyjne gości muszą zostać specjalnie dostosowane, aby działać na sprzęcie wirtualnym. Metoda ta wykorzystuje proste, wydajne abstrakcje urządzeń i współdzielone bufory pamięci między gościem a VMM.

### Wirtualizacja środowiska programistycznego

Języki programowania, takie jak Java, są projektowane tak, aby działały w dopasowanym środowisku wirtualnym. Java Virtual Machine (JVM) oferuje konkretne metody zarządzania bezpieczeństwem i zarządzania pamięcią oraz umożliwia niezależne od platformy wykonywanie programów.

### Emulacja

Emulacja to metoda wykonywania programów na innej architekturze sprzętowej niż pierwotnie przewidziana. Każda instrukcja systemu gościa jest tłumaczona na język docelowego sprzętu. Metoda ta jest powolna i może być około 10 razy wolniejsza niż wykonanie natywne.

### Kontenery aplikacji

Kontenery to metoda izolacji aplikacji wewnątrz systemu gospodarza. Są lżejsze niż inne metody wirtualizacji i wymagają mniej zasobów systemowych. Kontenery można szybko uruchamiać i zatrzymywać, podobnie jak procesy. Przykładami są FreeBSD Jails, Solaris Zones i Linux LXC.

Podobne, jeszcze lżejsze rozwiązania kontenerowe, takie jak Docker czy Podman, wykorzystują podobne metody wirtualizacji i pozwalają np. skutecznie oddzielić usługi sieciowe, takie jak serwery WWW, od systemu gospodarza.

:::quiz{src="08-02-typen.quiz.json"}:::
