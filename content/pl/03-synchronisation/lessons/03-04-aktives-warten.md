---
title: Oczekiwanie aktywne
chapter: 03-synchronisation
lesson: 03-04-aktives-warten
order: 4
machine_translated: true
---
Oczekiwanie aktywne, nazywane również »busy waiting«, jest techniką synchronizacji, w której proces nieustannie sprawdza stan warunku, aż zostanie on spełniony. Podczas oczekiwania aktywnego proces zużywa czas procesora, nie wykonując produktywnej pracy. Ta metoda jest typowo stosowana w sytuacjach, w których oczekuje się, że czas oczekiwania będzie bardzo krótki, lub gdy nie ma do dyspozycji innych mechanizmów synchronizacji.

Zasada oczekiwania aktywnego może być zilustrowana prostą pętlą:

```
while (!condition) {
    // Kontinuierliches Überprüfen der Bedingung
}
// Bedingung ist erfüllt, Fortfahren mit der Ausführung
// Verhindern, dass andere Prozesse die while-Schleife verlassen
condition = false;

.. // Anweisungen im kritischen Abschnitt

// Kritischen Abschnitt verlassen
condition = true;
```

Problematyczne w powyższym kodzie jest to, że sprawdzanie warunku w pętli while oraz wejście do sekcji krytycznej przez ustawienie zmiennej `condition` nie są atomowe. Nie możemy mieć pewności, czy między tymi dwiema instrukcjami nie nastąpi zmiana zadania, ani że drugi proces w tej samej chwili nie wykonuje tych samych instrukcji.

Albo potrzebujemy do tego wsparcia sprzętu (patrz sekcja Wsparcie sprzętowe: rozkaz test-and-set), albo musimy znaleźć dla tego inteligentniejsze rozwiązanie programowe (patrz sekcja Rozwiązania programowe dla oczekiwania aktywnego).

Chociaż oczekiwanie aktywne w określonych scenariuszach może być użyteczne, jest często nieefektywne, ponieważ aktywnie wykorzystuje zasoby procesora. W Linux oczekiwanie aktywne jest w jądrze stosowane w nielicznych miejscach, gdy bardziej zaawansowana technika synchronizacji generowałaby zbyt duży narzut, np. gdy jądro musi poczekać tylko kilka taktów procesora na zmianę warunku.

:::quiz{src="03-04-aktives-warten.quiz.json"}:::
