---
title: Protokoły wyzwanie-odpowiedź
chapter: 07-sicherheitsaspekte
lesson: 07-06-challenge-response-verfahren
order: 6
machine_translated: true
---
### Protokoły wyzwanie-odpowiedź

W protokołach wyzwanie-odpowiedź serwer wysyła do klienta wyzwanie (challenge), na które klient musi zareagować odpowiednią odpowiedzią (response).

Prostym przykładem takiego protokołu może być następujący:

1. Klient wybiera tajny algorytm, np. $f(x) = x^2$.
2. Przy logowaniu serwer wybiera losową liczbę, np. $x = 7$, i oblicza $f(7) = 7^2 = 49$.
3. Serwer wysyła wyzwanie $y_1 = 7$ do klienta.
4. Klient, który zna algorytm, oblicza również $f(7) = 7^2 = 49$.
5. Klient wysyła odpowiedź $y_2 = 49$ do serwera.
6. Serwer porównuje odpowiedź $y_2$ z wartością oczekiwaną $f(7) = 49$, obliczoną wcześniej w kroku 2, i przy zgodności przyznaje dostęp.

W praktyce oczywiście stosuje się bardziej złożone funkcje, często kryptograficzne funkcje skrótu, które w zależności od pory dnia lub innych czynników mogą się zmieniać. Ten protokół oferuje tę zaletę, że właściwa tajemnica (algorytm) nigdy nie jest przesyłana przez sieć.

### Uwierzytelnianie przez posiadanie

Przy uwierzytelnianiu przez posiadanie dostęp jest przyznawany, gdy użytkownik znajduje się w posiadaniu fizycznym określonego urządzenia lub tokena. Typowym przykładem są tutaj karty chipowe (smartcards).

Karty chipowe zawierają zintegrowany mikroprocesor, który może wykonywać operacje kryptograficzne. Przy uwierzytelnianiu system komunikuje się z kartą chipową, podobnie jak w protokole wyzwanie-odpowiedź. Zaleta polega na tym, że klucz prywatny nigdy nie opuszcza karty chipowej, co zwiększa bezpieczeństwo.

Implementacje tej koncepcji obejmują również sprzętowe klucze bezpieczeństwa lub wykorzystanie smartphone'ów jako urządzeń uwierzytelniających.

### Uwierzytelnianie biometryczne

Uwierzytelnianie biometryczne wykorzystuje unikalne cechy fizyczne lub zachowania do identyfikacji użytkowników. Do powszechnych cech biometrycznych należą:

- odciski palców
- rozpoznawanie twarzy
- wzór tęczówki
- profile głosu
- geometria dłoni
- analiza chodu

Metody biometryczne oferują tę zaletę, że — w przeciwieństwie do haseł czy tokenów — nie można ich zapomnieć ani zgubić. Jednak niosą one również własne wyzwania, jak konieczność specjalnego sprzętu do rejestrowania cech oraz etyczne obawy dotyczące przechowywania i przetwarzania danych biometrycznych.

Kolejnym ważnym aspektem jest niezmienność cech biometrycznych: podczas gdy skompromitowane hasło można po prostu zmienić, nie jest to możliwe w przypadku odcisku palca. Dlatego systemy biometryczne muszą być szczególnie starannie chronione przed fałszerstwami i atakami typu replay.

:::quiz{src="07-06-challenge-response-verfahren.quiz.json"}:::
