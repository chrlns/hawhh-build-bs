---
title: Czym jest system operacyjny?
chapter: 01-einfuehrung
lesson: 01-01-was-ist-ein-betriebssystem
order: 1
machine_translated: true
---
## Przegląd

Systemy operacyjne stanowią fundament nowoczesnych systemów komputerowych i odgrywają tym samym centralną rolę w technologii informacyjnej. Pełnią często niewidoczną rolę pośredników, jako interfejs między sprzętem komputera a programami aplikacyjnymi, które na nim działają. W tym wprowadzającym rozdziale poznamy podstawowe koncepcje, funkcje i struktury systemów operacyjnych, w szczególności jąder systemowych (kernel).

Zaczynamy od przyjrzenia się pytaniu *Czym jest system operacyjny?*, aby zrozumieć zadania i znaczenie tego złożonego oprogramowania. Następnie rzucimy okiem na całkiem fascynującą historię systemów operacyjnych, ściśle powiązaną z rozwojem technologii komputerowej.

Poznamy także różne struktury (lub architektury) jąder systemowych — od systemów monolitycznych po mikrojądra.

Na koniec w tym rozdziale zajmiemy się podstawami Linuksa, jednego z najważniejszych i najbardziej rozpowszechnionych jąder systemowych współczesności. Pogłębi to nie tylko nasze zrozumienie praktycznego stosowania koncepcji systemów operacyjnych, ale także stworzy podstawę dla zadań laboratoryjnych.

W dalszej części tego dokumentu zajmiemy się podstawowymi koncepcjami, które leżą u podstaw wszystkich nowoczesnych systemów operacyjnych. Należą do nich tematy takie jak zarządzanie procesami, zarządzanie pamięcią, systemy plików, aspekty bezpieczeństwa i wirtualizacja.

:::info{title="Wskazówki dotyczące implementacji systemów operacyjnych"}
Niniejszy dokument nie jest przewodnikiem implementacji nowego systemu operacyjnego. Niemniej jednak z pewnością interesujące jest zajrzeć do wnętrza systemów operacyjnych. Będziemy to robić w dalszej części dokumentu w dosłownym znaczeniu tych ramki tekstowych, jeśli będzie to tematycznie odpowiednie.
:::

:::try{title="Wskazówki dotyczące stosowania"}
W trakcie dokumentu w różnych miejscach znajdują się praktyczne rzeczy, które można od razu wypróbować. Przedstawiam je w tych ramkach tekstowych.

Jeśli podane są polecenia powłoki, zwróćcie uwagę na pierwszy znak:
`# Dies ist ein Befehl, der root-Rechte erfordert` i
`$ dies ist ein Befehl, der nur normale Benutzerrechte erfordert`.
:::

Prawdopodobnie każda osoba, która korzystała z nietrywialnego urządzenia technicznego, miała już kontakt z systemem operacyjnym i być może także pewne o nim wyobrażenie. To wystarczający powód, by przyjrzeć się bliżej definicji i obszarom zadań systemów operacyjnych.

### Definicja i zadania

System operacyjny to złożone oprogramowanie, które pełni rolę interfejsu między sprzętem komputera a programami aplikacyjnymi (Tanenbaum/Woodhull 2006, s. 4 ff.; Tanenbaum 1995, s. 5 ff.). Złożoność nie jest koniecznym warunkiem systemu operacyjnego, lecz wynika z centralnych zadań, które musi on realizować:

- Inicjalizacja i zarządzanie ewentualnie organizacja zasobów sprzętowych
- Udostępnianie jednolitego interfejsu dla programów aplikacyjnych
- Koordynacja jednocześnie działających procesów (aplikacji)
- Zapewnienie bezpieczeństwa systemu i ochrony danych

System operacyjny stanowi zatem podstawową warstwę oprogramowania, która umożliwia działanie komputera i steruje wykonywaniem aplikacji i zadań.

:::quiz{src="01-01-was-ist-ein-betriebssystem.quiz.json"}:::
