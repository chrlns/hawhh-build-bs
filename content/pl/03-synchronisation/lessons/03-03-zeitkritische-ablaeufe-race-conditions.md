---
title: Krytyczne przebiegi czasowe (race conditions)
chapter: 03-synchronisation
lesson: 03-03-zeitkritische-ablaeufe-race-conditions
order: 3
machine_translated: true
---
### Krytyczne przebiegi czasowe (race conditions)

Stan *race condition* występuje, gdy wynik operacji zależy od kolejności czasowej lub timingu innych, niekontrolowanych zdarzeń. W środowiskach multiprocesowych lub wielowątkowych race conditions mogą prowadzić do nieprzewidywalnego zachowania i niespójności danych.

Typowym przykładem race condition jest jednoczesne inkrementowanie współdzielonej zmiennej przez kilka wątków. Jeśli operacja nie jest atomowa, mogą pojawić się błędne wyniki.

Przykład:
Załóżmy na chwilę, że mamy konto bankowe z saldem 100 euro. Dwie osoby (procesy), Alice i Bob, które oba mają dostęp do konta, próbują jednocześnie wypłacić 50 euro.

Wypłata odbywa się w dwóch krokach:

1. Sprawdzenie salda: Jeśli saldo jest wystarczające, wypłata jest zatwierdzana.
2. Aktualizacja salda: Saldo jest zmniejszane o wypłaconą kwotę.

Teraz dzieje się następujące:

- Alice sprawdza saldo i widzi, że znajduje się na nim 100 euro. Atenuje wypłatę 50 euro.
- Zanim Alice będzie mogła zaktualizować saldo, Bob sprawdza saldo i również widzi 100 euro. Również atenuje wypłatę 50 euro.
- Alice aktualizuje saldo do 50 euro ($100 - 50 = 50$).
- Bob aktualizuje saldo do 50 euro ($100 - 50 = 50$), nie wiedząc, że Alice już wypłaciła 50 euro.

Wynikiem jest to, że saldo wynosi teraz 50 euro, mimo że łącznie wypłacono 100 euro. To klasyczny przykład race condition, w której dwa procesy (Alice i Bob) jednocześnie mają dostęp do wspólnego zasobu (konta bankowego), a wyniki są niespójne.

Aby unikać race conditions, trzeba stosować mechanizmy synchronizacji, takie jak mutexy, semafory lub operacje atomowe, które omówimy później dokładniej. Zapewniają one, że sekcje krytyczne kodu są wykonywane w kontrolowanej, przewidywalnej kolejności.

Wykrywanie i usuwanie race conditions jest jednym z największych wyzwań przy tworzeniu systemów współbieżnych. Nowoczesne narzędzia programistyczne i statyczne analizy kodu mogą pomóc we wczesnym identyfikowaniu potencjalnych race conditions.

:::quiz{src="03-03-zeitkritische-ablaeufe-race-conditions.quiz.json"}:::
