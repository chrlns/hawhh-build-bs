---
title: Implementacja w Unixie i Windows
chapter: 04-speicherverwaltung
lesson: 04-06-implementierung-in-unix-und-windows
order: 6
machine_translated: true
---
### Implementacja w Unixie i Windows

Implementacja pamięci wirtualnej różni się między różnymi systemami operacyjnymi — poniżej przykładowo różnice między Unixem a Windows, które realizują różne podejścia.

W systemach opartych na Unix:

- Wykorzystanie globalnej strategii wymiany
- Użycie »demona stron« (page daemon), który okresowo sprawdza stan pamięci i w razie potrzeby wyłącza strony
- Wykorzystanie zmodyfikowanego algorytmu zegara do wymiany stron
- Implementacja procesu »wymieniacza« (swapper), który wczytuje całe procesy do pamięci i wyłącza je na dysk, aby regulować nacisk na pamięć

W Windows:

- Wykorzystanie lokalnej strategii wymiany opartej na modelu *zestawu roboczego* (Working Set)
- Każdy proces ma minimalny i maksymalny zestaw roboczy
- Użycie »menedżera zestawu równoważącego« (Balance Set Manager), który okresowo sprawdza stan systemu
- Implementacja »menedżera zestawu roboczego« (Working Set Manager), który dostosowuje rozmiar zestawów roboczych procesów
- Połączenie strategii zestawu roboczego i częstości błędów stron dla adaptacyjnego przydziału pamięci

:::quiz{src="04-06-implementierung-in-unix-und-windows.quiz.json"}:::
