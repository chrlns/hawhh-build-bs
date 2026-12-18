---
title: Fondamenti dell'hardware di I/O
chapter: 06-eingabeausgabe
lesson: 06-01-io-hardware
order: 1
machine_translated: true
---
## Panoramica

Le operazioni di input e output rappresentano l'interfaccia tra il mondo astratto delle applicazioni software e la realtà fisica dei componenti hardware. Questo capitolo si occupa dell'interazione complessa tra sistema operativo, software applicativo e le svariate periferiche di input e output di un sistema informatico.

Iniziamo con una disamina dell'hardware di I/O fondamentale. A tal fine distinguiamo tra dispositivi orientati a blocchi e dispositivi orientati ai caratteri, e studiamo il ruolo dei controller come intermediari tra il sistema operativo e le periferiche. Un'attenzione particolare viene dedicata alle diverse tecniche di accesso, tra cui l'accesso basato su porte, il Memory-Mapped I/O e il Direct Memory Access (DMA).

In seguito ci dedichiamo agli aspetti software della gestione dell'input e dell'output. Analizziamo gli obiettivi e l'architettura a strati del software di I/O e consideriamo diverse strategie di implementazione, come l'input/output programmato e l'input/output controllato da interrupt. Anche il ruolo centrale dei driver e il concetto UNIX di I/O vengono discussi in dettaglio.

Poi esaminiamo alcuni componenti hardware di particolare rilevanza per l'input e l'output. Tra questi rientrano le memorie di massa, sia nella forma di dischi rigidi meccanici sia di moderne unità a stato solido (Solid-State-Drives), nonché orologi e timer, indispensabili per il controllo temporale del sistema operativo. Nell'ambito dei dispositivi di output consideriamo sia l'output tradizionale in modalità testuale sia le moderne interfacce grafiche e l'architettura complessa delle moderne schede grafiche.

Infine ci dedichiamo alle sfide della pianificazione (scheduling) dell'I/O e alle strategie di ottimizzazione adottate dai sistemi operativi moderni per garantire un uso efficiente ed equo delle risorse di input e output.

L'input e l'output (I/O) è un elemento fondamentale di ogni sistema informatico e consente l'interazione tra il calcolatore e il suo ambiente. Il sistema operativo riveste in questo un ruolo centrale di gestore dell'hardware: lo inizializza, controlla gli accessi e garantisce una distribuzione sicura ed equa delle risorse.

### Dispositivi di input e output

I dispositivi di input e output possono essere suddivisi, dal punto di vista della programmazione, in diverse classi. Tra i dispositivi di input troviamo, ad esempio, periferiche come tastiere, mouse e sensori, mentre schermi, stampanti e bracci robotici rappresentano tipici dispositivi di output (ok, i bracci robotici forse non sono ancora così tipici). Le unità di memorizzazione come dischi rigidi o DVD possono essere utilizzate sia per l'input sia per l'output. Una classazione approssimativa distingue tra dispositivi orientati a blocchi (Block Devices) e dispositivi orientati ai caratteri (Character Devices), sebbene esistano anche dispositivi che non è possibile assegnare in modo univoco.

:::quiz{src="06-01-io-hardware.quiz.json"}:::