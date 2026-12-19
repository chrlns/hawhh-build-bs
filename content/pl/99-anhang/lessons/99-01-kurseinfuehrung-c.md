---
title: Krótki wstęp do języka C
chapter: 99-anhang
lesson: 99-01-kurseinfuehrung-c
order: 1
machine_translated: true
---
## Przegląd

Mimo starań, aby uczynić język programowania Rust odpowiednim do programowania systemowego, starszy język C nadal pozostaje najważniejszym językiem programowania systemowego. C ma stosunkowo niewiele słów kluczowych i niewielki zakres języka, ale może właśnie dlatego jest bardzo potężny i wszechstronny. Brakuje mu jednak elegancji składni nowocześniejszych języków.

Program w języku C składa się z co najmniej jednego pliku .c oraz ewentualnych plików nagłówkowych, które są dołączane za pomocą dyrektywy include. Biblioteka standardowa udostępnia deklaracje funkcji i stałe w odpowiednich plikach nagłówkowych.

Dzięki

```c
#include <stdio.h>
```

można na przykład dołączyć plik nagłówkowy dla funkcji standardowego wejścia/wyjścia. Dyrektywy include znajdują się na początku pliku .c.

Następnie ewentualnie następują deklaracje i definicje zmiennych globalnych lub zewnętrznych, a przynajmniej definicja funkcji main, która służy jako punkt wejścia do programu.

Przykładowy program HelloWorld:

```c
#include <stdio.h>

int main() {
    printf("Hello World\n");
    return 0;
}
```

## Typy danych

Język C zna typy danych dla liczb całkowitych i zmiennoprzecinkowych oraz dla znaków, a dzięki rozszerzeniu (C99), a od standardu C23 również dla wartości logicznych.

### Liczby całkowite

Zasadniczo język C zna typ całkowity (w skrócie `int`) dla liczb całkowitych.

Długość typu `int` zależy od używanego kompilatora oraz architektury procesora. Minimalnie `int` obejmuje 16 bitów, najczęściej 32 bity, a czasem nawet 64 bity. Rzeczywista długość jest określona w stałej `INT_MAX` (zdefiniowanej w `limits.h`).

### Liczby zmiennoprzecinkowe

Język C zna liczby zmiennoprzecinkowe o pojedynczej (`float` z 32 bitami) i podwójnej precyzji (`double` z 64 bitami) zgodnie ze standardem IEEE-754.

W kodzie można używać literałów dla obu typów:

```c
float f = 3.14f;   // Einfache Genauigkeit
double d = 3.1415; // Doppelte Genauigkeit
```

### Znaki i łańcuchy znaków

Jako typ znaku używany jest `char`, który najczęściej ma 8 bitów, a czasem także 16 bitów. Literały typu char umieszcza się w pojedynczych cudzysłowach.

Przykład:

```c
	char c = 'A';
```

Niestety język C nie zna własnego typu danych łańcuchowego dla typów znakowych, dlatego należy użyć tablicy `char`, dla której co najmniej łańcuch może być użyty jako literał.

Przykład:

```c
const char* str = "Hallo Welt";
```

### Wartości logiczne

Przez długi czas język C nie miał typu logicznego; radzono sobie, przypisując wartość liczbową 0 (false) lub 1 (true). Można było tego używać nawet w instrukcjach warunkowych:

Przykład:

```c
	int wahr = 1;
	if (wahr) { 
	//..
	}
```

Jednak podejście to jest podatne na błędy, dlatego wraz ze standardem C99 udostępniono plik nagłówkowy `stdbool.h`, który wprowadza typ danych `bool` z dwiema możliwymi wartościami `true` lub `false`.

Od standardu C23 ten plik nagłówkowy nie jest już potrzebny, ponieważ typ `bool` jest teraz wbudowany na stałe.

### Tablice

*[w przygotowaniu]*

### Typy zdefiniowane przez użytkownika

*[w przygotowaniu]*

## Instrukcje

*[w przygotowaniu]*

### Rozgałęzienia

*[w przygotowaniu]*

### Powtórzenia

*[w przygotowaniu]*

## Funkcje

*[w przygotowaniu]*
