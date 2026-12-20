---
title: Struktury systemów operacyjnych
chapter: 01-einfuehrung
lesson: 01-09-strukturen
order: 9
machine_translated: true
---
Struktura systemu operacyjnego w znaczący sposób determinuje jego wydajność, elastyczność, bezpieczeństwo i łatwość konserwacji. W toku rozwoju systemów operacyjnych wykształciło się różne podejścia, z których każde ma specyficzne zalety i wady. W tej sekcji zbadamy najważniejsze struktury systemów operacyjnych i porównamy ich właściwości.

### Systemy monolityczne

Systemy monolityczne stanowią tradycyjne podejście do architektury systemów operacyjnych. W tej strukturze cały system operacyjny działa jako »jeden program« w trybie jądra. Wszystkie funkcje systemu operacyjnego są ściśle ze sobą powiązane i współdzielą wspólną przestrzeń adresową. Prowadzi to do bardzo efektywnej komunikacji między różnymi częściami systemu, ponieważ wywołania funkcji mogą odbywać się bezpośrednio i bez narzutu. Technicznie wszystkie części jądra są zlinkowane w jeden program.

Wczesne wersje Uniksa i jądro Linuksa (chociaż nowoczesne jądro Linuksa można uznać za jądro hybrydowe) są przykładami systemów monolitycznych. Główną zaletą tej struktury jest jej wydajność, ponieważ bezpośredni dostęp do zasobów sprzętowych i ścisła integracja wszystkich komponentów umożliwiają szybkie wykonywanie.

Niemniej jednak struktura ta niesie ze sobą również znaczne wady. Złożoność i liczne zależności między funkcjami sprawiają, że systemy monolityczne są trudne w konserwacji i rozbudowie. Błąd w jednej części systemu może potencjalnie spowodować awarię całego systemu, co wpływa na stabilność i niezawodność.

:::quiz{src="01-09-strukturen.quiz.json"}:::
