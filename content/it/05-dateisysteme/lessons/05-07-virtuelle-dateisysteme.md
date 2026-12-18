---
title: File system virtuali
chapter: 05-dateisysteme
lesson: 05-07-virtuelle-dateisysteme
order: 7
machine_translated: true
---
### File system virtuali

I file system virtuali (VFS) rappresentano uno strato di astrazione tra il software applicativo e le diverse implementazioni di file system. Essi offrono un'interfaccia unificata per l'accesso a tipi diversi di file system, sia locali sia basati su rete.

Il concetto di VFS consente ai sistemi operativi di supportare più tipi di file system contemporaneamente, senza che le applicazioni debbano essere sviluppate in modo specifico per ciascun file system. Ciò viene ottenuto attraverso la definizione di un livello di astrazione comune, che standardizza le operazioni fondamentali come l'apertura, la lettura, la scrittura e la chiusura dei file.

Ad esempio, in Linux il VFS implementa una serie di strutture dati e funzioni che devono essere implementate da tutti i file system specifici. Queste comprendono:

- Operazioni sul superblock: gestione dell'intero file system
- Operazioni sulle I-Nodes: gestione dei singoli file
- Operazioni sui file: gestione dei file aperti
- Operazioni sulle dentry: gestione delle voci di directory

Il VFS consente di integrare senza soluzione di continuità diversi file system nel sistema operativo. Quando un file system viene montato («mounted»), registra le proprie implementazioni specifiche delle operazioni VFS. Le applicazioni possono poi accedere ai file tramite l'interfaccia VFS unificata, indipendentemente dal fatto che si tratti di un file system locale ext4, di un file system di rete come NFS o di un file system speciale come procfs.

I vantaggi del concetto VFS sono molteplici:

- Trattamento coerente di file e directory attraverso tipi diversi di file system
- Possibilità di implementare file system speciali per scopi specifici (ad es. procfs per informazioni sui processi)
- Sviluppo agevole di nuovi file system
- Integrazione semplificata di file system di rete

:::quiz{src="05-07-virtuelle-dateisysteme.quiz.json"}:::