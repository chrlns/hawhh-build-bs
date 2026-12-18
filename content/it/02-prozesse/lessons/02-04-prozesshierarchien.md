---
title: Gerarchie di processi
chapter: 02-prozesse
lesson: 02-04-prozesshierarchien
order: 4
machine_translated: true
---
### Gerarchie di processi

Nei sistemi Unix i processi formano una struttura gerarchica. Ogni processo ha un ID del processo (PID) univoco ed è, ad eccezione del processo init (PID 1 o 0), il figlio di un altro processo. Questa relazione genitore-figlio persiste per l'intera durata dei processi. La gerarchia dei processi in Unix inizia con il processo init, che viene avviato come primo processo durante l'inizializzazione del sistema. Tutti gli altri processi sono discendenti diretti o indiretti di questo processo init. Questa gerarchia consente una gestione strutturata dei processi e supporta concetti come i gruppi di processi.

Ma che cosa succede ai processi figli quando un processo genitore viene terminato? Questo non è un problema: quando un processo genitore viene terminato, i suoi processi figli vengono di regola assegnati al processo init.

### Terminazione dei processi

L'interruzione di un processo, denominata anche terminazione del processo, può avvenire per vari motivi. In linea di principio si distingue tra terminazione volontaria e involontaria. Una terminazione volontaria si verifica quando un processo ha completato con successo il proprio compito oppure quando ha esso stesso rilevato un errore e si termina successivamente. La terminazione involontaria può essere innescata dal sistema operativo a causa di errori gravi (ad es. violazioni di accesso alla memoria) oppure da altri processi mediante speciali chiamate di sistema (come `kill`[^fn1] in UNIX o `TerminateProcess`[^fn2] in Windows). Alla terminazione di un processo, tutte le risorse occupate dal processo vengono liberate, incluse la memoria principale, i file aperti e i buffer di I/O. Il sistema operativo assicura che tutti i processi figli del processo terminato vengano terminati o assegnati a un altro processo (tipicamente al processo init), per evitare processi orfani.


[^fn1]: https://man7.org/linux/man-pages/man2/kill.2.html
[^fn2]: https://learn.microsoft.com/de-de/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess

:::quiz{src="02-04-prozesshierarchien.quiz.json"}:::