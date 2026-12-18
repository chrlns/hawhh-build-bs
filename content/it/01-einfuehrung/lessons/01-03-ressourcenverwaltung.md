---
title: Gestione delle risorse
chapter: 01-einfuehrung
lesson: 01-03-ressourcenverwaltung
order: 3
machine_translated: true
---
### Gestione delle risorse

Un ulteriore aspetto centrale di un sistema operativo è la gestione efficiente delle risorse hardware disponibili (risorse di esercizio) (Tanenbaum 1995, p. 7). Ciò comprende:

- Pianificazione del tempo CPU (scheduling)
- Gestione della memoria (memoria principale e memoria di massa)
- Gestione di dispositivi di input/output (in generale: hardware)
- Coordinamento di processi e thread concorrenti

Il sistema operativo deve garantire che le risorse limitate del sistema informatico vengano utilizzate in modo efficiente. Esso decide quale programma può accedere a quali risorse e quando, e si assicura che vi sia una distribuzione equa delle risorse tra i programmi in esecuzione.

Un esempio intuitivo della gestione delle risorse è l'esecuzione di più programmi simultaneamente. Il sistema operativo deve decidere come viene ripartito il tempo CPU tra i programmi, come viene assegnata la memoria principale disponibile e come vengono risolti i conflitti in caso di accessi simultanei a componenti hardware.

Grazie a questa ampia gestione delle risorse, il sistema operativo consente l'esercizio efficiente e parallelo di più programmi su un singolo sistema informatico, il che costituisce la base per i sistemi di multitasking moderni (Silberschatz et al. 2018). Il perfezionamento dei sistemi operativi è avvenuto quindi a partire dalla semplice necessità, perché altrimenti l'hardware sempre più complesso non poteva essere utilizzato in modo sensato. Un buon motivo per dare un'occhiata alla storia dei sistemi operativi.

:::quiz{src="01-03-ressourcenverwaltung.quiz.json"}:::