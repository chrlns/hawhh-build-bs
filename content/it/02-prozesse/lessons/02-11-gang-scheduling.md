---
title: Gang-Scheduling
chapter: 02-prozesse
lesson: 02-11-gang-scheduling
order: 11
machine_translated: true
---
### Gang-Scheduling

Il Gang-Scheduling è una tecnica sviluppata appositamente per ottimizzare i thread che comunicano frequentemente tra loro. Con questo metodo i thread appartenenti allo stesso insieme vengono considerati come un gruppo («gang») e pianificati (schedulati) insieme.

L'obiettivo principale del Gang-Scheduling è quello di far funzionare tutti i membri di un gruppo contemporaneamente su CPU diverse, purché siano disponibili sufficienti CPU. Ciò significa che tutti i thread su tutte le CPU coinvolte iniziano e terminano le loro porzioni di tempo in modo sincrono.

Il grande vantaggio di questo approccio consiste nella riduzione dei tempi di attesa nella comunicazione tra thread. Poiché tutti i thread di un gruppo sono attivi contemporaneamente, non devono attendere che altri thread del loro gruppo ricevano tempo di CPU. Ciò può aumentare notevolmente l'efficienza delle applicazioni che dipendono fortemente dalla comunicazione tra thread.

Il Gang-Scheduling può essere particolarmente utile in ambienti con elaborazione parallela intensiva, come i calcoli scientifici o determinate operazioni di database. Dal punto di vista dell'efficienza della cache questo metodo può essere subottimale se i processi non possiedono una cache comune (grande) e i dati condivisi dei thread devono essere mantenuti sincroni in cache di processore diverse.

:::quiz{src="02-11-gang-scheduling.quiz.json"}:::