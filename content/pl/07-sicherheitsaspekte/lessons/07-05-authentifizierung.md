---
title: Mechanizmy uwierzytelniania
chapter: 07-sicherheitsaspekte
lesson: 07-05-authentifizierung
order: 5
machine_translated: true
---
Uwierzytelnianie użytkowników zapewnia, że tylko upoważnione osoby uzyskują dostęp do systemów i zasobów. W tej sekcji przedstawiane są różne mechanizmy uwierzytelniania, które opierają się na różnych zasadach: coś, co użytkownik wie, posiada lub kim jest.

:::image{src="../media/authentifizierung-faktoren.svg" alt="Trzy kategorie uwierzytelniania: coś, co się wie (hasło, PIN), coś, co się posiada (karta chipowa, token, smartphone), kim się jest (biometryczne)" caption="Trzy kategorie uwierzytelniania i typowe metody"}:::

### Ochrona hasłem

Ochrona hasłem jest nadal jedną z najbardziej rozpowszechnionych metod uwierzytelniania. Użytkownicy identyfikują się tutaj poprzez wprowadzenie nazwy użytkownika i odpowiadającego jej hasła. Pomimo swojej prostoty i rozpowszechnienia to podejście ma kilka wrodzonych słabości.

Głównym problemem ochrony hasłem jest ludzka tendencja do wybierania słabych lub łatwych do odgadnięcia haseł. Ponadto użytkownicy mają tendencję do wielokrotnego wykorzystywania haseł w różnych systemach, co dodatkowo kompromituje bezpieczeństwo. Zapominalstwo użytkowników stanowi kolejne wyzwanie, które często prowadzi do niebezpiecznych praktyk, takich jak zapisywanie haseł na papierze.

Aby przeciwdziałać tym problemom, nowoczesne systemy często stawiają na polityki haseł, które stawiają minimalne wymagania dotyczące złożoności i długości haseł. Dodatkowo implementuje się mechanizmy takie jak uwierzytelnianie dwuskładnikowe, aby zwiększyć bezpieczeństwo.

### Hasła jednorazowe (One-Time-Passwords)

Hasła jednorazowe (OTP) stanowią ulepszenie w porównaniu do statycznych haseł, ponieważ wykorzystują przy każdym uwierzytelnianiu nowe, jednorazowe hasło. Klasycznym podejściem jest tutaj metoda Lamport, która opiera się na jednokierunkowym łańcuchu funkcji skrótu.

W metodzie Lamport najpierw wybiera się tajne hasło »s« i ustala liczbę $n$ pożądanych haseł jednorazowych. Hasła jednorazowe są następnie generowane przez wielokrotne stosowanie kryptograficznej funkcji skrótu $f$:

- $P_n = f(f(f(f(s))))$
- $P_{n-1} = f(f(f(s)))$
- $P_{n-2} = f(f(s))$
- ...

Przy każdym uwierzytelnianiu wykorzystywane jest kolejne hasło w łańcuchu, a następnie jest ono odrzucane. Ta metoda oferuje wyższe bezpieczeństwo niż statyczne hasła, ponieważ nawet w przypadku przechwycenia hasła nie jest możliwe wyciągnięcie wniosków na temat przyszłych haseł.

Przyjrzyjmy się tej metodzie na prostym przykładzie: zamiast tekstowego hasła używamy po prostu tylko cyfr, a nasza funkcja skrótu jest bardzo prosta (i zdecydowanie nie jest kryptograficznie bezpieczna). Wybieramy $f(x) = (3 x^2 + 5) \mod 11$ i chcemy wygenerować trzy hasła ($n=3$). Jako tajne hasło wyjściowe bierzemy liczbę $13$.

Obliczamy zatem trzy hasła jednorazowe:

- $P_1 = f(13) = (3\cdot 13^2 + 5) \mod 11 = 6$
- $P_2 = f(f(13)) = f(P_1) = f(6) = 3$
- $P_3 = f(P_2) = 10$

Do uwierzytelniania wykorzystywane jest teraz hasło z największym numerem. Gdy zostanie ono pomyślnie użyte, jest odrzucane. Dla napastnika przechwycenie hasła nie pomaga, ponieważ musiałby złamać (kryptograficzną) funkcję skrótu. (W naszym przykładzie byłoby to trywialne)

:::quiz{src="07-05-authentifizierung.quiz.json"}:::
