---
title: Supporto hardware: il comando Test-and-Set
chapter: 03-synchronisation
lesson: 03-06-hardwareunterstuetzung-test-and-set-befehl
order: 6
machine_translated: true
---
### Supporto hardware: il comando Test-and-Set

Per migliorare l'efficienza dell'attesa attiva e consentire operazioni atomiche, i processori moderni offrono comandi hardware specifici come il comando «Test-and-Set». Questo comando consente di verificare e impostare una variabile in un unico passaggio non interrompibile.

Il comando «Test-and-Set» può essere rappresentato in pseudocodice come segue (cioè l'hardware lo implementa approssimativamente in questo modo):

```
boolean TestAndSet(int* i) {
    if (*i == 0) {
        *i = 1;
        return true;
    } else {
        return false;
    }
}
```

Con l'aiuto di questo comando può essere implementato un semplice meccanismo di blocco:

```
while (TestAndSet(&lock) == FALSE) {}; 
// Kritischer Abschnitt
lock = 0; // Freigabe
```

Questa implementazione garantisce che solo un processo possa entrare nella sezione critica alla volta.

:::quiz{src="03-06-hardwareunterstuetzung-test-and-set-befehl.quiz.json"}:::