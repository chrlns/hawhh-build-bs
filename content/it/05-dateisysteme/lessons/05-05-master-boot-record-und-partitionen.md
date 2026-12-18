---
title: Master Boot Record e partizioni
chapter: 05-dateisysteme
lesson: 05-05-master-boot-record-und-partitionen
order: 5
machine_translated: true
---
### Master Boot Record e partizioni

Il Master Boot Record (MBR) è un'area speciale all'inizio di un supporto, che contiene informazioni di base sulla partizione e sul processo di avvio. Consiste tipicamente in:

- Un codice del bootloader: codice eseguibile con cui viene avviato il kernel o (più frequentemente) un system loader più performante come GRUB.
- Una tabella delle partizioni
- Una firma per l'identificazione del MBR

Le partizioni consentono di suddividere un supporto fisico in unità logiche, che possono contenere ciascuna un proprio file system. Ciò permette la coesistenza di diversi sistemi operativi su un unico supporto e un'organizzazione più flessibile dello spazio di memoria.

:::image{src="../media/plattenlayout.svg" alt="Struttura di un supporto orientato ai blocchi: MBR con bootloader e tabella delle partizioni, dietro le partizioni e le aree libere" caption="Supporto orientato ai blocchi: MBR, tabella delle partizioni e partizioni"}:::

Il classico processo di avvio (Legacy Boot) inizia con il BIOS, che legge il MBR ed esegue il suo codice di boot. Il codice del MBR identifica la partizione attiva, ne carica il blocco di boot e passa il controllo al sistema operativo ivi memorizzato. I sistemi moderni utilizzano UEFI: questo di norma non effettua il boot tramite il MBR, bensì tramite la GUID Partition Table (GPT) e la partizione di sistema EFI; per motivi di compatibilità però UEFI può effettuare il boot anche da dischi MBR (CSM/«Legacy Support»).

I file system più moderni come ext4 o NTFS si basano sui principi fondamentali qui discussi e li ampliano con funzioni avanzate come il journaling, la crittografia e l'allocazione dinamica degli I-Nodes.

:::quiz{src="05-05-master-boot-record-und-partitionen.quiz.json"}:::