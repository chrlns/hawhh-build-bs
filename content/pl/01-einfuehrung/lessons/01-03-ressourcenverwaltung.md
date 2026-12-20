---
title: Zarządzanie zasobami
chapter: 01-einfuehrung
lesson: 01-03-ressourcenverwaltung
order: 3
machine_translated: true
---
### Zarządzanie zasobami

Kolejnym centralnym aspektem systemu operacyjnego jest efektywne zarządzanie dostępnymi zasobami sprzętowymi (środkami eksploatacyjnymi) (Tanenbaum 1995, s. 7). Obejmuje to:

- Planowanie czasu CPU (scheduling)
- Zarządzanie pamięcią (pamięć operacyjna i pamięć masowa)
- Zarządzanie urządzeniami wejścia-wyjścia (ogólnie: sprzęt)
- Koordynacja konkurencyjnych procesów i wątków

System operacyjny musi zapewnić, aby ograniczone zasoby systemu komputerowego były wykorzystywane efektywnie. Decyduje, który program kiedy może uzyskać dostęp do których zasobów, i dba o sprawiedliwy podział zasobów między działającymi programami.

Poglądowym przykładem zarządzania zasobami jest wykonywanie wielu programów jednocześnie. System operacyjny musi zdecydować, jak dzielony jest czas CPU między programami, jak przydzielana jest dostępna pamięć operacyjna i jak rozwiązywane są konflikty przy jednoczesnym dostępie do komponentów sprzętowych.

Dzięki temu kompleksowemu zarządzaniu zasobami system operacyjny umożliwia efektywną i równoległą pracę wielu programów na jednym systemie komputerowym, co stanowi podstawę nowoczesnych systemów multitaskingowych (Silberschatz et al. 2018). Dalszy rozwój systemów operacyjnych nastąpił zatem z prostej konieczności, ponieważ w przeciwnym razie coraz bardziej złożonego sprzętu nie można by było sensownie wykorzystać. To powód, by na chwilę przyjrzeć się historii systemów operacyjnych.

:::quiz{src="01-03-ressourcenverwaltung.quiz.json"}:::
