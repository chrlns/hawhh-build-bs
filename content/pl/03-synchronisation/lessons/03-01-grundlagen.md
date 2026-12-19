---
title: Wprowadzenie i podstawy
chapter: 03-synchronisation
lesson: 03-01-grundlagen
order: 1
machine_translated: true
---
## Przegląd

W nowoczesnych systemach operacyjnych wiele procesów wykonuje się jednocześnie i konkuruje o wspólne zasoby. Ta współbieżność niesie ze sobą poważne wyzwania: Jak regulować dostęp do współdzielonych zasobów? Jak unikać problemów, które mogą powstać wskutek jednoczesnego dostępu? I co robić, gdy dojdzie do konfliktów?

Ten rozdział zajmuje się podstawowymi pojęciami i mechanizmami synchronizacji procesów i wątków oraz problemem zakleszczeń (deadlocków). Zaczynamy od wprowadzenia w problematykę i przyglądamy się podstawowym pojęciom, takim jak sekcje krytyczne i race conditions. Następnie badamy różne podejścia do rozwiązań, zaczynając od prostych technik, takich jak oczekiwanie aktywne, aż po zaawansowane koncepcje, takie jak semafory, bariery i monitory.

Szczególny nacisk kładziony jest na praktyczną implementację tych koncepcji w rzeczywistych systemach operacyjnych. Omówimy zarówno mechanizmy synchronizacji systemów bazujących na UNIX, jak i tych bazujących na Windows. Przyjrzymy się przy tym konkretnym implementacjom, takim jak sygnały, potoki, współdzielona pamięć i kolejki komunikatów.

Na koniec zajmujemy się tematem zakleszczeń. Zbadamy, jak powstają zakleszczenia, jakie warunki muszą być spełnione i jakie istnieją strategie, aby zakleszczeniom zapobiegać, ich unikać lub je usuwać.

W nowoczesnych systemach operacyjnych zarządzanie konkurującymi procesami i wątkami stanowi centralne wyzwanie. Potrzeba synchronizacji wynika z faktu, że kilka procesów lub wątków jednocześnie konkuruje o wspólne zasoby lub musi współpracować w skoordynowany sposób. Prowadzi to do złożonych scenariuszy, w których trzeba zapewnić prawidłową kolejność operacji oraz wyłączny dostęp do dzielonych danych.

Główne problemy, które adresują mechanizmy synchronizacji, to:

- Wzajemne wykluczanie (mutual exclusion): Zapewnienie, że w danej chwili do wspólnego zasobu ma dostęp tylko jeden proces lub wątek.
- Sterowanie kolejnością przy zależnościach: Zapewnienie, że określone operacje są wykonywane w z góry ustalonej kolejności.
- Komunikacja między procesami: Umożliwienie kontrolowanej wymiany danych między procesami lub wątkami.

Wyzwaniem jest rozwiązanie tych problemów w sposób efektywny, bez pogarszania wydajności systemu lub powodowania niepożądanych skutków ubocznych, takich jak zakleszczenia czy livelocki.

### Sekcje krytyczne

Sekcja krytyczna (critical section) to fragment kodu, w którym proces lub wątek ma dostęp do współdzielonych zasobów. Aby zachować integralność danych i unikać niespójności, trzeba zapewnić, że w każdej chwili w sekcji krytycznej znajduje się najwyżej jeden proces.

:::image{src="../media/kritischer-abschnitt.svg" alt="Trzy procesy uzyskują dostęp do sekcji krytycznej przez miejsce synchronizacji" caption="Sekcja krytyczna: synchronizacja zapewnia, że w danej chwili ma dostęp tylko jeden proces"}:::

:::quiz{src="03-01-grundlagen.quiz.json"}:::
