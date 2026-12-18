---
title: Esercizi e compiti
chapter: 03-synchronisation
lesson: 03-19-uebungen
order: 19
machine_translated: true
---
Esercizi e compiti sul tema della sincronizzazione:

1. Che cosa si intende per sezione critica?
2. Indicate i sei criteri che le soluzioni per la mutua esclusione devono soddisfare.
3. Spiegate la differenza tra un semaforo e un mutex.
4. Quali sono le operazioni fondamentali di un semaforo?

5. Illustrate il concetto di spinlock e discutetene i pro e i contro.
6. Descrivete il funzionamento del comando TestAndSet e la sua importanza per la sincronizzazione.
7. Come funziona un monitor e quali vantaggi offre rispetto ai semafori?
8. Spiegate la differenza tra invio bloccante e invio non bloccante nel message passing.
9. Qual è la differenza tra indirizzamento diretto e indiretto nel message passing?

10. Implementate una soluzione per il problema produttore-consumatore con semafori in pseudocodice.
11. Spiegate il funzionamento delle barriere e implementate una barriera con mutex in pseudocodice.
12. Confrontate i meccanismi di sincronizzazione in UNIX e in Windows. Quali punti in comune e differenze esistono?
13. Illustrate le quattro condizioni necessarie per un deadlock e fornite un esempio per ciascuna condizione.
14. Descrivete l'algoritmo del banchiere per l'evitamento del deadlock e discuterne l'applicabilità pratica.

15. Progettate una soluzione per il problema dei filosofi utilizzando monitor in Java. Spiegate in che modo la vostra soluzione previene i deadlock.
16. Implementate una vostra classe di semafori in Java utilizzando primitive di sincronizzazione di livello inferiore (ad es. `wait()` e `notify()`).
17. Confrontate le diverse strategie per il trattamento dei deadlock (prevenzione, evitamento, rilevamento e risoluzione) rispetto ai loro pro e contro nei sistemi reali.
18. Progettate un protocollo per la sincronizzazione distribuita in una rete di computer, che eviti i deadlock e gestisca in modo efficiente la latenza di rete e i guasti.
19. Analizzate gli effetti dei diversi meccanismi di sincronizzazione sulle prestazioni e sulla scalabilità dei sistemi multicore. Proponete ottimizzazioni per scenari di sincronizzazione frequenti.

:::quiz{src="03-19-uebungen.quiz.json"}:::