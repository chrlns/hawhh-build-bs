---
title: Zagrożenia i podstawy bezpieczeństwa systemów operacyjnych
chapter: 07-sicherheitsaspekte
lesson: 07-01-bedrohungen-grundlagen
order: 1
machine_translated: true
---
## Przegląd

W zsieciowanym i zdigitalizowanym świecie aspekty bezpieczeństwa systemów operacyjnych odgrywają centralną rolę. Stanowią one fundament ochrony danych, integralności systemów i dostępności usług. Ten rozdział poświęcony jest tematyce bezpieczeństwa systemów operacyjnych.

Zaczynamy od przeglądu krajobrazu zagrożeń oraz motywacji różnych typów napastników. To rozważanie prowadzi nas do fundamentalnego pytania, czy w ogóle możliwe jest skonstruowanie w pełni bezpiecznych systemów. W tym kontekście wprowadzane jest pojęcie Trusted Computing Base.

Głównym punktem rozdziału są mechanizmy kontroli dostępu i zarządzania zasobami. Badamy koncepcje domen ochrony, list kontroli dostępu i możliwości (capabilities), które pozwalają systemom operacyjnym precyzyjnie sterować dostępem do krytycznych zasobów i go nadzorować.

Uwierzytelnianie użytkowników stanowi kolejny element bezpieczeństwa systemu. Analizujemy różne metody uwierzytelniania — od klasycznych metod haseł, przez techniki takie jak hasła jednorazowe i protokoły wyzwanie-odpowiedź, aż po podejścia biometryczne i nowoczesne standardy takie jak WebAuthn.

Na koniec zajmujemy się badaniem konkretnych luk bezpieczeństwa i technik ataków. Rozważamy ataki przez przepełnienie bufora, ataki typu code reuse oraz subtelniejsze metody, takie jak ataki na łańcuch formatu. Dyskutujemy również o środkach zaradczych, takich jak ochrona wykonania danych i losowanie układu przestrzeni adresowej (Address Space Layout Randomization), które są implementowane w nowoczesnych systemach operacyjnych, aby utrudnić takie ataki.

Bezpieczeństwo systemów operacyjnych ma ogromne znaczenie dla integralności i niezawodności nowoczesnych systemów IT. Systemy operacyjne stanowią podstawę wszystkich działających na nich aplikacji i usług, dzięki czemu ich bezpieczeństwo odgrywa centralną rolę w ogólnym bezpieczeństwie systemu. Motywacja do intensywnego zajmowania się bezpieczeństwem systemów operacyjnych wynika z różnorodnych zagrożeń, na które narażone są systemy IT.

Te zagrożenia można podzielić na trzy główne kategorie, które bezpośrednio odpowiadają podstawowym celom ochrony bezpieczeństwa IT: poufności, integralności i dostępności. Niebezpieczeństwo ujawnienia poufnych danych zagraża poufności, podczas gdy możliwość manipulacji danymi zagraża integralności. Ataki wymierzone w odmowę usługi (Denial of Service) zagrażają dostępności systemów i usług.

Aby skutecznie przeciwdziałać tym zagrożeniom, niezbędne jest wdrożenie solidnych mechanizmów ochronnych w systemach operacyjnych. Mechanizmy te muszą być w stanie precyzyjnie sterować dostępem do zasobów i zapewniać niezawodne uwierzytelnianie użytkowników. Ponadto niezwykle ważne jest unikanie typowych błędów oprogramowania, które mogą prowadzić do luk i podatności w oprogramowaniu bliskim systemowi.

:::quiz{src="07-01-bedrohungen-grundlagen.quiz.json"}:::
