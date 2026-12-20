---
title: Urządzenia blokowe i znakowe
chapter: 06-eingabeausgabe
lesson: 06-02-block-devices-und-character-devices
order: 2
machine_translated: true
---
### Urządzenia blokowe i znakowe

*Urządzenia blokowe* (*Block Devices*) przesyłają dane zawsze blokami, typowo o rozmiarach od 512 do 32768 bajtów. Istotną cechą jest swobodny dostęp do tych bloków danych, ponieważ każdy blok jest bezpośrednio adresowalny. Dyski twarde i dyski SSD są klasycznymi przykładami urządzeń blokowych.

*Urządzenia znakowe* (*Character Devices*) natomiast wysyłają lub odbierają ciągły strumień znaków, przy czym nie są one indywidualnie adresowalne. Typowymi przedstawicielami są myszy, klawiatury i urządzenia sieciowe. Dostęp do urządzenia znakowego, na przykład odczyt z gniazda sieciowego (socket), odbywa się znak po znaku, przy czym w wielu miejscach naturalnie stosuje się bufory, które pozwalają nam również na przetwarzanie danych blokami. Te bloki nie są jednak adresowalne i zawsze otrzymujemy tylko następny blok.

Warto zauważyć, że ten podział nie zawsze jest jednoznaczny. Niektóre urządzenia, takie jak pamięci USB, w zależności od kontekstu mogą pełnić funkcję zarówno urządzenia blokowego, jak i znakowego.

### Kontrolery i ich działanie

Kontrolery są niezbędnymi komponentami architektury I/O, pełniącymi rolę pośredników między głównym procesorem a urządzeniami wejścia-wyjścia. Mogą być zintegrowane na płycie głównej, jako osobna karta rozszerzeń lub bezpośrednio w samym urządzeniu. Ich główne zadania obejmują sterowanie i nadzorowanie podłączonych urządzeń.

Typowy kontroler posiada co najmniej dwa interfejsy: jeden do komunikacji z procesorem respekcyjnie pamięcią główną i jeden do sterowania konkretnym urządzeniem. Dodatkowo kontrolery posiadają zazwyczaj pamięć wewnętrzną (bufor) oraz specjalne rejestry do sterowania i monitorowania stanu.

Komunikacja między systemem operacyjnym a kontrolerami odbywa się za pomocą różnych mechanizmów, które zostaną bliżej wyjaśnione w następnym rozdziale.

:::quiz{src="06-02-block-devices-und-character-devices.quiz.json"}:::
