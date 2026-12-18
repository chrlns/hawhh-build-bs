---
title: Monitor
chapter: 03-synchronisation
lesson: 03-10-monitore
order: 10
machine_translated: true
---
I monitor sono un concetto di sincronizzazione introdotto in modo indipendente da Per Brinch Hansen (1973) e C.A.R. Hoare (1974). Un monitor incapsula in un modulo dati condivisi e le operazioni che accedono a tali dati. Il concetto fondamentale di un monitor consiste nel fatto che a ogni momento all'interno del monitor può essere attivo al solo un thread, per cui la mutua esclusione viene garantita automaticamente.

I principali vantaggi dei monitor sono:

- Semplificazione della programmazione di sincronizzazione tramite l'incapsulamento della logica di sincronizzazione
- Garanzia automatica della mutua esclusione
- Maggiore astrazione rispetto a meccanismi di sincronizzazione di livello inferiore come i semafori

Oltre ai metodi sincronizzati, i monitor offrono anche variabili di condizione, che permettono ai thread di attendere determinate condizioni e di avvisare altri thread quando tali condizioni sono soddisfatte.

### Monitor in Java

In Java il concetto di monitor è integrato direttamente nel linguaggio. Ogni oggetto Java possiede implicitamente un monitor, che può essere attivato tramite la parola chiave «synchronized». L'uso dei monitor in Java avviene in due modi:

1. Metodi sincronizzati: anteponendo la parola chiave «synchronized» a una dichiarazione di metodo, l'intero corpo del metodo (insieme a tutti gli altri corrispondenti metodi sincronizzati della classe) diventa una sezione critica.
2. Blocchi sincronizzati: mediante l'uso del blocco «synchronized» all'interno di un metodo, si può definire un determinato segmento di codice come area critica.

Esempio di un metodo sincronizzato:

```java
public synchronized void criticalSection() {
    // Kritischer Abschnitt
}
```

Esempio di un blocco sincronizzato:

```java
public void someMethod() {
    synchronized(this) {
        // Kritischer Abschnitt
    }
}
```

Nella grandissima dei casi è preferibile, per motivi di prestazioni, la seconda variante con blocchi sincronizzati.

### Mutua esclusione con i monitor

La mutua esclusione viene imposta automaticamente nei monitor. Quando un thread entra in un metodo o in un blocco sincronizzato, acquisisce il lock del monitor dell'oggetto corrispondente. Gli altri thread che cercano di entrare in metodi o blocchi sincronizzati dello stesso oggetto vengono bloccati e inseriti nella coda di attesa del monitor, finché il primo thread non lascia il monitor.

### Condizioni di sequenza nei monitor

Per scenari di sincronizzazione più complessi, in cui i thread devono attendere determinate condizioni, i monitor in Java offrono i metodi `wait()`, `notify()` e `notifyAll()`. Questi metodi permettono ai thread di attendere all'interno di un monitor e di avvisare altri thread:

- `wait()`: un thread rilascia il monitor e attende, finché non viene avvisato da un altro thread.
- `notify()`: sveglia un singolo thread in attesa.
- `notifyAll()`: sveglia tutti i thread in attesa.

Questi metodi devono essere sempre chiamati all'interno di un contesto sincronizzato.

Inoltre, il pacchetto `java.util.concurrent` offre meccanismi di sincronizzazione avanzati come `ReentrantLock` e `Condition`, che consentono un controllo più fine sulla sincronizzazione.

:::quiz{src="03-10-monitore.quiz.json"}:::