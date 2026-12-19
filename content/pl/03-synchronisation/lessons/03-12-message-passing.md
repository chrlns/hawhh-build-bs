---
title: Przekazywanie komunikatów (Message Passing)
chapter: 03-synchronisation
lesson: 03-12-message-passing
order: 12
machine_translated: true
---
Przekazywanie komunikatów (message passing) jest paradygmatem komunikacji, w którym procesy lub wątki dzielą się danymi poprzez wymianę komunikatów. W przeciwieństwie do podejść ze współdzieloną pamięcią (patrz później) przekazywanie komunikatów umożliwia wyraźne rozdzielenie przestrzeni adresowych i nadaje się szczególnie dobrze do systemów rozproszonych.

Podstawowe operacje przy przekazywaniu komunikatów to:

- `send(destination, &message)`: Wysyła komunikat do określonego odbiorcy
- `receive(source, &message)`: Odbiera komunikat od określonego nadawcy

Przekazywanie komunikatów jest korzystne, ponieważ komunikacja jest zredukowana do jasnego wysyłania i odbierania komunikatów i dobrze skaluje się również przy dużej liczbie uczestników komunikacji.

### Zachowanie synchronizacyjne

Zachowanie synchronizacyjne przy przekazywaniu komunikatów można podzielić na cztery kategorie:

1. Blokujące wysyłanie: Nadawca jest blokowany, aż komunikat zostanie potwierdzony przez odbiorcę.
2. Nieblokujące wysyłanie: Nadawca kontynuuje swoje wykonanie, jak tylko komunikat zostanie wysłany.
3. Blokujące odbieranie: Odbiorca jest blokowany, aż komunikat przybędzie.
4. Nieblokujące odbieranie: Odbiorca sprawdza przychodzące komunikaty i kontynuuje swoje wykonanie, niezależnie od tego, czy komunikat jest dostępny.

Wybór zachowania synchronizacyjnego zależy od konkretnych wymagań aplikacji i wpływa na wydajność i zachowanie systemu.

### Adresowanie

Przy adresowaniu w przekazywaniu komunikatów rozróżnia się adresowanie bezpośrednie i pośrednie:

- Adresowanie bezpośrednie: Nadawca explicite określa odbiorcę komunikatu. Wymaga to, aby nadawca znał tożsamość odbiorcy.
- Adresowanie pośrednie: Komunikaty są wysyłane do stacji pośredniej (np. skrzynki pocztowej lub portu), skąd mogą być odebrane przez odbiorcę. Umożliwia to odsprzężenie nadawcy i odbiorcy.

Adresowanie pośrednie może przyjmować różne formy:

- Relacja n:m: Ogólna skrzynka pocztowa z dowolnym dostępem
- Relacja n:1: Port (tylko jeden odbiorca może mieć dostęp)
- Relacja 1:m: Komunikacja rozgłoszeniowa (broadcast)
- Relacja 1:1: Potok (komunikat jako strumień bajtów)

Przekazywanie komunikatów można zaimplementować na różne sposoby; w Java można by to zrealizować na przykład za pomocą potoków, które przyjrzymy się dokładniej w następnym rozdziale.

:::quiz{src="03-12-message-passing.quiz.json"}:::
