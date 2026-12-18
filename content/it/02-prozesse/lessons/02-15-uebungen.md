---
title: Esercizi e compiti
chapter: 02-prozesse
lesson: 02-15-uebungen
order: 15
machine_translated: true
---
Compiti sul tema dei processi:

1. Qual è la differenza tra un programma e un processo?
2. Nomini i tre stati principali di un processo.
3. Che cos'è un blocco di controllo del processo (PCB) e quali informazioni contiene?
4. Spieghi la differenza tra un thread e un processo.
5. Che cosa si intende per «pseudo-parallellismo» nei processi?
6. Descriva il layout tipico di un processo nella memoria principale.
7. Spieghi il funzionamento della chiamata di sistema `fork()` in Unix/Linux.
8. Qual è lo scopo della chiamata di sistema `exec()` e perché non basta solo `fork()` per la creazione di un processo?
9. Quali vantaggi offrono i thread rispetto ai processi?
10. Spieghi la differenza tra Kernel-Level-Thread e User-Level-Thread.
11. Confronti la creazione dei processi in Unix/Linux con quella in Windows.
12. Spieghi il concetto del Multilevel-Feedback-Queueing nello scheduling.
13. Descriva il funzionamento dell'algoritmo di scheduling Round-Robin e ne discuta i pro e i contro.
14. Come funziona lo scheduling basato su priorità in Windows? Spieghi le diverse classi di priorità.
15. Spieghi il concetto del Gang-Scheduling nei sistemi multiprocessore.
16. Implementi in Java un programma che crea più thread e ne coordina l'esecuzione. Utilizzi i metodi `sleep()`, `interrupt()` e `join()`.
17. Spieghi il funzionamento del Completely Fair Scheduler (CFS) in Linux. Come viene garantita in ciò l'equità (fairness) tra i processi?
18. Confronti i vari algoritmi di scheduling (FCFS, SJF, SRTF, Round-Robin, basato su priorità) per quanto riguarda la loro idoneità per diversi scenari applicativi (elaborazione batch, sistemi interattivi, sistemi in tempo reale).
19. Progetti un metodo di scheduling per un sistema multiprocessore che garantisca sia una buona distribuzione del carico sia un utilizzo efficiente del contenuto della cache.
20. Analizzi le conseguenze di diverse dimensioni delle porzioni di tempo nello scheduling Round-Robin sulle prestazioni del sistema. Consideri a tal fine il compromesso (trade-off) tra tempo di risposta e overhead dovuto ai cambi di contesto.

:::quiz{src="02-15-uebungen.quiz.json"}:::