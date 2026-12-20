---
title: Koncepcje systemów operacyjnych
chapter: 01-einfuehrung
lesson: 01-07-konzepte
order: 7
machine_translated: true
---
Nowoczesne systemy operacyjne opierają się na szeregu fundamentalnych koncepcji, które rozwinęły się w czasie. Stanowią one podstawę złożonych systemów programowych, których używamy dzisiaj. W tej sekcji przyjrzymy się bliżej najważniejszym składnikom systemu operacyjnego i ich funkcjom.

### Składniki systemu operacyjnego

Nowoczesny system operacyjny składa się z kilku komponentów, które współpracują, aby zarządzać sprzętem i udostępniać interfejs dla programów aplikacyjnych. Główne komponenty obejmują jądro (kernel), powłokę, sterowniki oraz różne planery (schedulery) i menedżery.

**Jądro** stanowi serce systemu operacyjnego i działa w uprzywilejowanym trybie jądra z bezpośrednim dostępem do sprzętu. Odpowiada za podstawowe zadania, takie jak zarządzanie procesami, zarządzanie pamięcią i koordynacja operacji wejścia-wyjścia. Jądro zapewnia, że różne części systemu współpracują płynnie i że zasoby są wykorzystywane efektywnie.

:::info{title="Tryb jądra i tryb użytkownika"}
Przełączanie między trybem jądra a trybem użytkownika należy do zadań jądra. W trybie jądra wykonywany kod ma w zasadzie pełny dostęp do sprzętu i może wpływać na wszystkie aspekty wykonywania programu i zarządzania pamięcią. Łatwo zrozumieć, że tryb ten nie jest przeznaczony do wykonywania programów aplikacyjnych. Do tego służy tryb użytkownika.

Na procesorach x86 (oraz na innych architekturach) dostępne są różne poziomy ochrony od Ring 0 (najbardziej uprzywilejowany) do Ring 3 (najmniej uprzywilejowany). Teoretycznie system operacyjny mógłby wykorzystać te cztery poziomy, aby zdefiniować dla procesów różne klasy ochrony. W praktyce wszystkie nowoczesne systemy operacyjne wykorzystują tylko Ring 0 (dla jądra) i Ring 3 (dla programów aplikacyjnych). Przełączanie między tymi poziomami wiąże się w eksploatacji z pewnym narzutem obliczeniowym.
:::

**Powłoka** służy jako interfejs użytkownika i może być graficzna (GUI) lub wierszowa (interpreter poleceń, konsola, patrz rysunek fish-shell). Przyjmuje polecenia użytkownika, interpretuje je i odpowiednio uruchamia lub zatrzymuje procesy. Powłoka odgrywa kluczową rolę w interakcji między użytkownikiem a systemem i często oferuje narzędzia do zarządzania systemem i automatyzacji zadań.

:::image{src="images/fish-shell" alt="Powłoka tekstowa" caption="Powłoka tekstowa"}:::

**Sterowniki** to specjalne komponenty programowe, które umożliwiają komunikację między systemem operacyjnym a konkretnym sprzętem. Abstrahują złożoność interfejsów sprzętowych i udostępniają systemowi operacyjnemu jednolity interfejs. Jeśli producent sprzętu dostarcza sterownik, system operacyjny nie musi troszczyć się o poszczególne szczegóły konkretnego sprzętu, lecz może korzystać ze wspólnego interfejsu, np. USB lub PCI.

**Planery (schedulery)** i różne **menedżery** są odpowiedzialne za efektywny przydział i zarządzanie zasobami systemowymi, takimi jak czas CPU, pamięć operacyjna i urządzenia wejścia-wyjścia. Odegrywają kluczową rolę w zapewnianiu wydajności i stabilności systemu.

:::quiz{src="01-07-konzepte.quiz.json"}:::
