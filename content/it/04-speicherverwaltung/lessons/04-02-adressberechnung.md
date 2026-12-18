---
title: Calcolo degli indirizzi
chapter: 04-speicherverwaltung
lesson: 04-02-adressberechnung
order: 2
machine_translated: true
---
### Calcolo degli indirizzi

Nel calcolo degli indirizzi si distingue tra indirizzi logici (virtuali) e indirizzi fisici. Gli indirizzi logici sono riferimenti a posizioni di memoria, senza che se ne conosca il reale indirizzo nella memoria principale. Una traduzione in indirizzi fisici deve essere effettuata dal sistema (sistema operativo o hardware). Gli indirizzi fisici, invece, sono gli indirizzi assoluti delle posizioni di memoria nella memoria principale reale.

La traduzione dinamica degli indirizzi a runtime è un compito centrale della Memory Management Unit (MMU). La MMU è ormai parte della CPU nella maggior parte dei sistemi informatici. Essa mappa gli indirizzi logici sugli indirizzi reali della memoria principale.

Un metodo *storico* per la traduzione degli indirizzi utilizzava registri di base e di limite. Il registro di base contiene l'indirizzo iniziale dell'area di memoria del processo. L'indirizzo reale viene calcolato sommando l'indirizzo logico al valore del registro di base. Il registro di limite definisce l'indirizzo finale dell'area di memoria del processo e serve a verificare le violazioni della protezione.

Il processo di compilazione, linking e caricamento di un programma nella memoria principale chiarisce i vari livelli del calcolo degli indirizzi. Il compilatore genera innanzitutto indirizzi logici per i singoli moduli del programma. Il linker unisce questi moduli e genera uno spazio di indirizzi logico unitario. Solo al caricamento del programma gli indirizzi logici vengono mappati sugli indirizzi reali della memoria principale mediante l'impostazione del registro di base.

Questi metodi relativamente semplici sono stati sostituiti dal concetto di memoria virtuale.

### Metodi semplici di assegnazione e rilascio

Esistono diversi metodi (in parte storici) per l'assegnazione e il rilascio della memoria principale. Con la partizione fissa, la memoria principale viene suddivisa in un numero fisso di partizioni. Ogni processo occupa esattamente una partizione. Ciò consente una gestione semplice, ma porta spesso a un uso inefficiente della memoria a causa di spreco interno. Esistono varianti con dimensione di partizione uniforme o differenziata.

La partizione dinamica è più flessibile. Qui le partizioni vengono adattate ai processi in numero e dimensione variabile. Ciò consente un uso più efficiente della memoria, ma richiede algoritmi di gestione più complessi. Strategie di posizionamento importanti sono First-Fit (prima partizione adatta), Next-Fit (partizione adatta successiva a partire dall'ultima assegnazione) e Best-Fit (partizione con minor spreco).

*[in lavorazione]*

### Aspetti di implementazione

Nell'implementazione della gestione della memoria vengono impiegate diverse tecniche. Una possibilità è l'uso di bitmap, in cui a ogni unità di memoria è associato un bit che indica lo stato di occupazione. Ciò consente una rappresentazione compatta, ma rende più difficile la ricerca di aree libere contigue.

Un'implementazione alternativa utilizza liste concatenate («liste delle aree libere»). In questo caso, in una lista doppiamente concatenata per ogni area di memoria libera vengono memorizzati l'indirizzo iniziale e la lunghezza. Ciò facilita la gestione delle aree libere contigue, ma richiede però un maggiore effort di gestione in caso di modifiche.

*[in lavorazione]*

Un aspetto importante della gestione della memoria è l'espulsione dei processi. Se non tutti i processi possono essere mantenuti contemporaneamente nella memoria principale, devono essere implementati meccanismi per l'espulsione temporanea su memoria secondaria (swapping).

Il metodo più avanzato (e oggi più diffuso) è la memoria virtuale, che consente una suddivisione e un'espulsione automatiche delle parti di processo, trasparenti per il programmatore.