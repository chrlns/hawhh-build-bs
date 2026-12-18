---
title: Attesa attiva
chapter: 03-synchronisation
lesson: 03-04-aktives-warten
order: 4
machine_translated: true
---
L'attesa attiva, chiamata anche «busy waiting», è una tecnica di sincronizzazione in cui un processo controlla continuamente lo stato di una condizione, finché questa non è soddisfatta. Durante l'attesa attiva il processo consuma tempo CPU senza svolgere lavoro produttivo. Questo metodo viene tipicamente utilizzato in situazioni in cui si prevede che il tempo di attesa sia molto breve, oppure quando non sono disponibili altri meccanismi di sincronizzazione.

Il principio di base dell'attesa attiva si può illustrare con un semplice ciclo:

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

Il problema del codice riportato sopra è che la verifica della condizione nel ciclo while e l'ingresso nella sezione critica mediante l'impostazione della variabile `condition` non sono atomiche. Non possiamo essere sicuri che tra le due istruzioni non avvenga un cambio di task, oppure che un secondo processo non esegua anch'esso in questo momento le stesse istruzioni.

A tale scopo, o abbiamo bisogno del supporto dell'hardware (vedi la sezione Supporto hardware: il comando Test-and-Set) oppure dobbiamo trovare una soluzione software più intelligente (vedi la sezione Soluzioni software per l'attesa attiva).

Sebbene l'attesa attiva possa essere utile in determinati scenari, essa è spesso inefficiente, poiché impiega attivamente risorse CPU. In Linux l'attesa attiva nel kernel è utilizzata in pochi punti, quando una tecnica di sincronizzazione più avanzata causerebbe troppo overhead, ad esempio quando il kernel deve attendere la modifica della condizione solo pochi cicli di CPU.

:::quiz{src="03-04-aktives-warten.quiz.json"}:::