---
title: Sistema operativo come interfaccia verso l'hardware
chapter: 01-einfuehrung
lesson: 01-02-betriebssystem-als-schnittstelle-zur-hardware
order: 2
machine_translated: true
---
### Sistema operativo come interfaccia verso l'hardware

Il sistema operativo funge da livello intermediario tra l'hardware fisico e il software applicativo. Esso adempie alle seguenti funzioni:

- Astrazione dei complessi dettagli hardware
- Fornitura di un'interfaccia di programmazione standardizzata (API) per le applicazioni
- Gestione dell'accesso alle risorse hardware
- Coordinamento di requisiti concorrenti di diverse applicazioni
- Semplificazione dell'uso dell'hardware per i programmi applicativi
- Fornitura di un'interfaccia uniforme per diverse componenti hardware
- Resa possibile la portabilità del software tra diverse piattaforme hardware

Nella struttura di un sistema informatico il sistema operativo si trova tra l'hardware (inclusi BIOS/firmware) e i programmi applicativi. Esso costituisce quindi un livello intermedio essenziale, che nasconde alle applicazioni e agli utenti la complessità dell'hardware sottostante.

:::image{src="../media/rechner-schichten.svg" alt="Modello a strati: i programmi applicativi sopra il sistema operativo sopra l'hardware, accesso solo tramite chiamate di sistema" caption="Il sistema operativo come livello intermediario tra hardware e applicazioni"}:::
I programmi applicativi devono essere in grado di utilizzare l'hardware del sistema informatico, altrimenti non potrebbero proprio essere eseguiti. Perché questi programmi applicativi non debbano essere adattati con grande sforzo all'hardware più svariato, il sistema operativo offre interfacce standardizzate per i programmi applicativi.

Un esempio: un editor di testo vuole caricare un file e chiama quindi la funzione di sistema `open` seguita da `read`. Il file desiderato viene aperto e il contenuto viene restituito all'editor di testo.

Senza queste due funzioni di sistema un editor di testo dovrebbe fare almeno quanto segue: identificare il supporto dati fisico in base al percorso del file (ad es. un SSD), poi comunicare al controller SSD che deve essere letto il primo blocco del file system, attendere che il blocco sia stato caricato, cercare il blocco dopo il blocco della directory, sottodirectory, ecc., scoprire quali blocchi di dati appartengono al file, istruire il controller SSD a leggere questi blocchi, ecc.

In parallelo dovrebbe essere garantito che il puntatore del mouse si muova mentre l'utente impaziente attende il caricamento del file, e molto altro.

Come vedete: il sistema operativo toglie alle applicazioni un'intera quantità di lavoro noioso! Esso funge da una sorta di «macchina estesa» (Tanenbaum 1995, p. 5), che fa apparire il computer alle applicazioni e agli utenti come un'unità astratta, più facile da maneggiare. Esso nasconde la complessità e l'individualità delle interfacce hardware dietro interfacce di sistema operativo semplificate e unificate. Ciò rende il computer una «black box», la cui complessità interna resta in gran parte invisibile per l'utente e per i programmi applicativi.

I programmi applicativi possono quindi essere portati in modo relativamente semplice da un sistema operativo a un altro, purché le interfacce (in gran parte) restino uguali. L'API POSIX è una tale interfaccia di sistema operativo standardizzata, utilizzata soprattutto nei sistemi simili a Unix. Essa definisce in particolare chiamate di sistema e funzioni della shell.

:::quiz{src="01-02-betriebssystem-als-schnittstelle-zur-hardware.quiz.json"}:::