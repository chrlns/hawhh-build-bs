---
title: Typy napastników i ich motywy
chapter: 07-sicherheitsaspekte
lesson: 07-02-angreifertypen-und-ihre-motive
order: 2
machine_translated: true
---
### Typy napastników i ich motywy

Różnorodność potencjalnych napastników i ich motywacji stanowi szczególne wyzwanie dla bezpieczeństwa systemów operacyjnych. Do możliwych napastników należą:

- osoby działające w celach przestępczych
- organizacje rządowe (np. wojsko lub służby specjalne)
- przedsiębiorstwa
- hakerzy (w rozumieniu etyki hackerskiej)

Interesy finansowe często napędzają osoby działające w celach przestępczych, a w niektórych przypadkach również przedsiębiorstwa. Interesy strategiczne często znajdują się na pierwszym planie w działalności organizacji rządowych i konkurencyjnych przedsiębiorstw. Hakerzy w tradycyjnym rozumieniu etyki hackerskiej mogą być motywowani intelektualnymi wyzwaniami lub chęcią ujawnienia podatności.

### Wyzwania przy budowie bezpiecznych systemów

Opracowanie naprawdę bezpiecznych systemów komputerowych stanowi ogromne wyzwanie. Teoretycznie możliwa jest wprawdzie weryfikacja systemów programowych pod kątem poprawności, jednak w praktyce okazuje się to niezwykle pracochłonne i często niewykonalne.

Złożoność nowoczesnych systemów komputerowych prowadzi do niedeterministycznego zachowania, co utrudnia przewidywanie i kontrolowanie wszystkich możliwych stanów systemu. Ponadto zgodność wsteczna często wymaga zachowania starszych, potencjalnie mniej bezpiecznych komponentów. Ogromny wysiłek potrzebny do pełnej weryfikacji w większości przypadków przekracza dostępne zasoby.

Jako podejście rozwiązujące te wyzwania ugruntowało się pojęcie Trusted Computing Base (TCB). Koncepcja ta ma na celu zminimalizowanie części systemu krytycznej dla bezpieczeństwa i zaimplementowanie oraz sprawdzenie jej ze szczególną starannością.

### Koncepcja Trusted Computing Base

Trusted Computing Base obejmuje wszystkie komponenty systemu komputerowego, które są niezbędne dla jego bezpieczeństwa. Zawiera zarówno elementy sprzętowe, jak i programowe, które razem tworzą podstawę egzekwowania polityki bezpieczeństwa systemu.

Celem przy implementacji TCB jest utrzymanie zakresu komponentów krytycznych dla bezpieczeństwa tak małym, jak to tylko możliwe. Ułatwia to dokładne sprawdzenie i zabezpieczenie tych komponentów. TCB obejmuje typowo jądro systemu operacyjnego, istotne dla bezpieczeństwa części sprzętu (jak na przykład mechanizmy zarządzania pamięcią) oraz podstawowe usługi bezpieczeństwa.

Istotnym aspektem TCB jest to, że wszystkie decyzje dotyczące bezpieczeństwa muszą być podejmowane lub egzekwowane przez jej komponenty. Każda część systemu znajdująca się poza TCB jest uważana za potencjalnie niebezpieczną i nie może mieć wpływu na decyzje krytyczne dla bezpieczeństwa.

Implementacja skutecznej TCB wymaga starannego planowania i projektu. Muszą zostać zdefiniowane jasne interfejsy między TCB a resztą systemu, a integralność TCB musi być zapewniona w każdej chwili. W nowoczesnych systemach często stosuje się sprzętowe mechanizmy bezpieczeństwa, takie jak Trusted Platform Modules (TPM), aby chronić i weryfikować integralność TCB.

:::quiz{src="07-02-angreifertypen-und-ihre-motive.quiz.json"}:::
