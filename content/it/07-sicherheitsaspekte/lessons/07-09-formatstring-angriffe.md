---
title: Attacchi di format string
chapter: 07-sicherheitsaspekte
lesson: 07-09-formatstring-angriffe
order: 9
machine_translated: true
---
### Attacchi di format string

Gli attacchi di format string sfruttano vulnerabilità nell'implementazione di funzioni come `printf`. Se una stringa di formato controllata dall'utente viene passata direttamente a una funzione di questo tipo, un attaccante può usare specifici specificatori di formato come `%n` per sovrascrivere posizioni di memoria arbitrarily.

Questo tipo di attacco è particolarmente insidioso, poiché fa a meno del buffer overflow ed è spesso più difficile da rilevare. Un trattamento accurato delle stringhe di formato e l'uso di alternative sicure come `snprintf` sono importanti contromisure.

### Puntatori pendenti (Dangling Pointers)

I puntatori pendenti si verificano quando un puntatore riferisce a un'area di memoria che è già stata liberata. Se quest'area di memoria viene successivamente riallocata e riempita con dati, il puntatore pendente può essere usato per accedere a questi nuovi dati o per manipolarli.

Questo tipo di vulnerabilità può portare a errori subtili e difficili da trovare, che possono essere sfruttati dagli attaccanti. Una gestione attenta della memoria e l'uso di tecniche come l'«azzeramento» dei puntatori dopo la liberazione possono aiutare a evitare questi problemi.

### Attacchi mediante iniezione di comandi

Gli attacchi con iniezione di comandi si verificano quando input non attendibile viene incorporato direttamente in comandi di sistema. Un esempio classico è l'uso della funzione `system()` in C con input personalizzati.

Per esempio, un programma che copia file potrebbe essere implementato nel modo seguente:

```c
system("cp file1 file2");
```

Se un attaccante ottiene il controllo dell'input, potrebbe inserire comandi dannosi:

```c
system("cp file1 file2; rm -rf /");
```

Ciò non solo eseguirebbe la funzione di copia prevista, ma cercherebbe anche di cancellare l'intero file system.

Per impedire tali attacchi, gli sviluppatori non dovrebbero mai incorporare direttamente input non controllati dell'utente nei comandi di sistema. Dovrebbero invece utilizzare API sicure, che consentano una chiara separazione tra comandi e dati.

In sintesi si può dire che lo sfruttamento delle vulnerabilità è un ambito complesso e in continua evoluzione. I sistemi operativi moderni implementano una varietà di meccanismi di protezione per rendere questi attacchi più difficili. Ciononostante, la vigilanza di sviluppatori e amministratori di sistema rimane determinante per proteggere i sistemi da nuove tecniche di attacco in continua evoluzione.

:::quiz{src="07-09-formatstring-angriffe.quiz.json"}:::