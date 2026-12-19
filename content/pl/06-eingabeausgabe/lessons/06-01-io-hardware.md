---
title: Podstawy sprzętu wejścia-wyjścia
chapter: 06-eingabeausgabe
lesson: 06-01-io-hardware
order: 1
machine_translated: true
---
## Przegląd

Operacje wejścia-wyjścia stanowią interfejs między abstrakcyjnym światem aplikacji programistycznych a fizyczną rzeczywistością komponentów sprzętowych. Ten rozdział poświęcony jest złożonej interakcji między systemem operacyjnym, oprogramowaniem aplikacyjnym a różnorodnymi urządzeniami wejścia-wyjścia systemu komputerowego.

Zaczynamy od omówienia podstawowego sprzętu wejścia-wyjścia. Rozróżniamy przy tym urządzenia zorientowane na bloki i zorientowane na znaki oraz badamy rolę kontrolerów jako pośredników między systemem operacyjnym a urządzeniami peryferyjnymi. Szczególną uwagę poświęcamy różnym technikom dostępu, w tym dostępowi portowemu, Memory-Mapped I/O i bezpośredniemu dostępowi do pamięci (DMA).

Następnie zajmiemy się aspektami programowymi zarządzania wejściem-wyjściem. Analizujemy cele i architekturę warstwową oprogramowania I/O oraz rozpatrujemy różne strategie implementacji, takie jak programowane wejście-wyjście i wejście-wyjście sterowane przerwaniami. Centralną rolę sterowników urządzeń oraz koncepcję E/A systemu UNIX również omawiamy szczegółowo.

Następnie przyjrzymy się jeszcze kilku komponentom sprzętowym, które mają szczególne znaczenie dla wejścia-wyjścia. Należą do nich pamięci masowe, zarówno w postaci mechanicznych dysków twardych, jak i nowoczesnych dysków półprzewodnikowych (SSD), oraz zegary i timery, które są niezbędne do sterowania systemem operacyjnym w oparciu o czas. W obszarze urządzeń wyjściowych rozpatrujemy zarówno tradycyjny tryb tekstowy, jak i nowoczesne graficzne interfejsy użytkownika oraz złożoną architekturę nowoczesnych kart graficznych.

Na koniec poświęcamy się wyzwaniom planowania I/O oraz strategiom optymalizacji, które nowoczesne systemy operacyjne stosują, aby zapewnić wydajne i sprawiedliwe wykorzystanie zasobów wejścia-wyjścia.

Wejście-wyjście (I/O) jest podstawowym elementem każdego systemu komputerowego i umożliwia interakcję między komputerem a jego otoczeniem. System operacyjny odgrywa przy tym centralną rolę jako zarządca sprzętu, inicjalizując go, sterując dostępami i dbając o bezpieczny oraz sprawiedliwy podział zasobów.

### Urządzenia wejścia-wyjścia

Urządzenia wejścia-wyjścia można z punktu widzenia programowania podzielić na różne klasy. Do urządzeń wejściowych należą na przykład urządzenia peryferyjne, takie jak klawiatury, myszy i czujniki, podczas gdy monitory, drukarki i ramiona robotów są typowymi urządzeniami wyjściowymi (no, ramiona robotów mogą jeszcze nie być tak typowe). Urządzenia pamiętające, takie jak dyski twarde czy płyty DVD, mogą być wykorzystywane zarówno do wejścia, jak i wyjścia. Ogólnego podziału dokonuje się między urządzeniami zorientowanymi na bloki (Block Devices) a urządzeniami zorientowanymi na znaki (Character Devices), przy czym istnieją również urządzenia, których nie można jednoznacznie przyporządkować.

:::quiz{src="06-01-io-hardware.quiz.json"}:::
