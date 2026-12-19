---
title: Monitory
chapter: 03-synchronisation
lesson: 03-10-monitore
order: 10
machine_translated: true
---
Monitory są koncepcją synchronizacji, która została wprowadzona niezależnie od siebie przez Per Brinch Hansena (1973) i C.A.R. Hoare'a (1974). Monitor enkapsuluje współdzielone dane oraz operacje, które mają dostęp do tych danych, w module. Podstawowa koncepcja monitora polega na tym, że w każdej chwili tylko jeden wątek może być aktywny wewnątrz monitora, co automatycznie zapewnia wzajemne wykluczanie.

Główne zalety monitorów to:

- Uproszczenie programowania synchronizacji dzięki enkapsulacji logiki synchronizacji
- Automatyczne zapewnienie wzajemnego wykluczania
- Wyższy poziom abstrakcji w porównaniu z niższymi mechanizmami synchronizacji, takimi jak semafory

Monitory oferują dodatkowo do zsynchronizowanych metod także zmienne warunkowe, które pozwalają wątkom czekać na określone warunki i powiadamiać inne wątki, gdy te warunki zostaną spełnione.

### Monitory w Java

W Java koncepcja monitora jest bezpośrednio zintegrowana z językiem. Każdy obiekt Java posiada implisitnie monitor, który można aktywować za pomocą słowa kluczowego »synchronized«. Użycie monitorów w Java odbywa się na dwa sposoby:

1. Zsynchronizowane metody: Poprzez postawienie słowa kluczowego »synchronized« przed deklaracją metody cały korpus metody (wraz ze wszystkimi innymi odpowiednimi zsynchronizowanymi metodami klasy) staje się sekcją krytyczną.
2. Zsynchronizowane bloki: Poprzez użycie bloku »synchronized« wewnątrz metody można zdefiniować określony fragment kodu jako obszar krytyczny.

Przykład zsynchronizowanej metody:

```java
public synchronized void criticalSection() {
    // Kritischer Abschnitt
}
```

Przykład zsynchronizowanego bloku:

```java
public void someMethod() {
    synchronized(this) {
        // Kritischer Abschnitt
    }
}
```

W większości przypadków z powodów wydajnościowych należy preferować drugą wersję z zsynchronizowanymi blokami.

### Wzajemne wykluczanie z monitorami

Wzajemne wykluczanie jest w monitorach egzekwowane automatycznie. Gdy wątek wchodzi do zsynchronizowanej metody lub zsynchronizowanego bloku, przejmuje blokadę monitora (monitor lock) odpowiedniego obiektu. Inne wątki, które próbują wejść do zsynchronizowanych metod lub bloków tego samego obiektu, są blokowane i wpisywane do kolejki monitora, aż pierwszy wątek opuści monitor.

### Warunki kolejności w monitorach

Do bardziej złożonych scenariuszy synchronizacji, w których wątki muszą czekać na określone warunki, monitory w Java oferują metody `wait()`, `notify()` i `notifyAll()`. Metody te pozwalają wątkom czekać wewnątrz monitora i powiadamiać inne wątki:

- `wait()`: Wątek zwalnia monitor i czeka, aż zostanie powiadomiony przez inny wątek.
- `notify()`: Budzi pojedynczy oczekujący wątek.
- `notifyAll()`: Budzi wszystkie oczekujące wątki.

Metody te należy zawsze wywoływać wewnątrz zsynchronizowanego kontekstu.

Dodatkowo pakiet `java.util.concurrent` oferuje rozszerzone mechanizmy synchronizacji, takie jak `ReentrantLock` i `Condition`, które umożliwiają bardziej precyzyjną kontrolę nad synchronizacją.

:::quiz{src="03-10-monitore.quiz.json"}:::
