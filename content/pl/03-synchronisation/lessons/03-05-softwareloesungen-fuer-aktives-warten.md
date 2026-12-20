---
title: Rozwiązania programowe dla oczekiwania aktywnego
chapter: 03-synchronisation
lesson: 03-05-softwareloesungen-fuer-aktives-warten
order: 5
machine_translated: true
---
### Rozwiązania programowe dla oczekiwania aktywnego

Istnieją różne rozwiązania programowe do implementacji oczekiwania aktywnego, które starają się spełnić podstawowe wymagania wobec wzajemnego wykluczania. Znanym rozwiązaniem jest algorytm Petersona, przedstawiony w 1981 roku przez Gary'ego L. Petersona. Ten algorytm zapewnia wzajemne wykluczanie dla dwóch procesów, bez konieczności korzystania ze wsparcia sprzętowego.

Algorytm Petersona używa dwóch współdzielonych zmiennych:

- `turn`: Zmienna określająca, który proces jako następny może wejść do sekcji krytycznej.
- `interested`: Tablica wartości logicznych (boolean), która wskazuje, czy proces jest zainteresowany wejściem do sekcji krytycznej. Przy dwóch procesach P0 i P1 `interested[0]` reprezentuje P0, a `interested[1]` P1. Zmienna jest czasem nazywana również `flag`.

Oto pseudokod algorytmu Petersona dla dwóch procesów:

```
// Variablen für einen kritischen Abschnitt
int turn;  // Initialisiert mit 0 oder 1
boolean interested[2];  // Beide auf false initialisiert

// Prozedur für Prozess Pi (i = 0 oder 1)
void enter_critical_section(int i) {
	int other = 1 - i;     // Index des anderen Prozesses
	interested[i] = true;  // Zeige Interesse am Betreten des kritischen Abschnitts
	turn = other;  // Setze turn auf den anderen Prozess
	while (turn != i && interested[other]) {  // Aktives Warten
		// Warte, bis entweder turn auf i gesetzt wird oder 
		// der andere Prozess nicht mehr interessiert ist
	}
}

void leave_critical_section(int i) {
	interested[i] = false;  // Zeige kein Interesse mehr
}
```

Dla wyjaśnienia w skrócie (`interested` jest czasem nazywane również `flag`): Proces Pi najpierw zgłasza zainteresowanie (`interested[i] = true`), a następnie ustępuje pierwszeństwa drugiemu procesowi (`turn = 1 - i`). Dopóki `turn != i` **oraz** drugi proces jest zainteresowany, Pi pozostaje w pętli (oczekiwanie aktywne). Gdy tylko jeden z warunków przestanie obowiązywać, Pi wchodzi do sekcji krytycznej; przy wyjściu ustawia `interested[i]` z powrotem na `false`.

Przykład z P0 i P1:

1. P0 wywołuje `enter_critical_section(0)`: `interested[0] = true`, `turn = 1`.
2. P1 wywołuje `enter_critical_section(1)`: `interested[1] = true`, `turn = 0`.
3. P0 sprawdza: `turn` wynosi teraz 0 (P1 ustawiło `turn` na P0), więc warunek pętli `turn != 0` nie jest spełniony — P0 opuszcza pętlę i wchodzi do sekcji krytycznej. P1 sprawdza: `turn != 1` oraz `interested[0]` są oba prawdziwe, P1 oczekuje aktywnie.
4. P0 opuszcza sekcję: `interested[0] = false`. Tym samym warunek oczekiwania P1 jest również spełniony — P1 wchodzi do sekcji krytycznej.

Dzięki częstemu aktywnemu sprawdzaniu warunków algorytm nie jest efektywny pod względem zasobów; jednak w systemach bez wsparcia sprzętowego dla synchronizacji może być całkiem użyteczny.

:::quiz{src="03-05-softwareloesungen-fuer-aktives-warten.quiz.json"}:::
