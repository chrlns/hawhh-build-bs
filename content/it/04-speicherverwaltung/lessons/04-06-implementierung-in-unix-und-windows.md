---
title: Implementazione in Unix e Windows
chapter: 04-speicherverwaltung
lesson: 04-06-implementierung-in-unix-und-windows
order: 6
machine_translated: true
---
### Implementazione in Unix e Windows

L'implementazione della memoria virtuale varia da sistema operativo a sistema operativo; di seguito, a titolo di esempio, le differenze tra Unix e Windows, che seguono approcci differenti.

Nei sistemi basati su Unix:

- utilizzo di una strategia di sostituzione globale
- impiego di un «Page Daemon», che verifica periodicamente lo stato della memoria ed espelle le pagine quando necessario
- utilizzo di un algoritmo Clock modificato per la sostituzione delle pagine
- implementazione di un processo «Swapper», che carica ed espelle interi processi per regolare la pressione di memoria

In Windows:

- utilizzo di una strategia di sostituzione locale basata sul modello *Working Set*
- ogni processo ha un Working Set minimo e massimo
- impiego di un «Balance Set Manager», che verifica periodicamente lo stato del sistema
- implementazione di un «Working Set Manager», che adatta la dimensione dei Working Set dei processi
- combinazione delle strategie Working Set e Page Fault Frequency per un'assegnazione adattiva della memoria

:::quiz{src="04-06-implementierung-in-unix-und-windows.quiz.json"}:::