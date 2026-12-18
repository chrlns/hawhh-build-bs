---
title: Tabelle delle pagine e loro implementazione
chapter: 04-speicherverwaltung
lesson: 04-04-seitentabellen-und-ihre-implementierung
order: 4
machine_translated: true
---
#### Tabelle delle pagine e loro implementazione

Le tabelle delle pagine sono strutture dati centrali del sistema di paging. Esse memorizzano l'associazione dai numeri di pagina virtuali ai numeri di page frame fisici. Ogni processo possiede una tabella delle pagine *propria*, gestita dal sistema operativo. Una voce della tabella delle pagine contiene tipicamente:

- Numero di page frame
- Bit di validità (valid bit): indica se la pagina si trova nella memoria principale
- Diritti di accesso (read, write, execute)
- Bit di riferimento: viene impostato quando si accede alla pagina
- Bit di modifica (dirty bit): indica se la pagina è stata modificata

L'implementazione delle tabelle delle pagine non è del tutto semplice, poiché con spazi di indirizzi grandi possono diventare molto ampie. Vengono impiegate diverse tecniche per affrontare questo problema:

- Tabelle delle pagine multilivello
- Tabelle delle pagine invertite
- Tecniche di hashing

#### Tabelle delle pagine multilivello

Le tabelle delle pagine multilivello sono una soluzione al problema delle grandi tabelle delle pagine con spazi di indirizzi virtuali estesi. Invece di un'unica tabella grande, si utilizzano più tabelle più piccole, organizzate gerarchicamente.

Ad esempio in un sistema a due livelli:

- L'indirizzo virtuale viene suddiviso in tre parti: indice esterno, indice interno e offset.
- L'indice esterno fa riferimento a una voce della tabella delle pagine di primo livello.
- Questa voce punta a una tabella delle pagine di secondo livello.
- L'indice interno seleziona una voce in questa tabella, che fa riferimento al page frame effettivo.

Questo approccio salva spazio in memoria, poiché non tutte le tabelle di secondo livello devono essere mantenute costantemente in memoria. Esso aumenta però la complessità e potenzialmente anche il tempo per la traduzione degli indirizzi.

#### Tabelle delle pagine invertite

Le tabelle delle pagine invertite offrono un approccio alternativo alla gestione delle assegnazioni di pagina, in particolare per spazi di indirizzi virtuali molto grandi. A differenza delle tabelle delle pagine convenzionali, che hanno una voce per ogni pagina virtuale, una tabella delle pagine invertita contiene una voce per ogni page frame fisico.

Ogni voce di una tabella delle pagine invertite memorizza:

- Il numero di pagina virtuale
- L'ID del processo proprietario
- Informazioni di gestione aggiuntive

Il vantaggio di questo approccio è che la dimensione della tabella è proporzionale alla memoria fisica e non allo spazio di indirizzi virtuale. La sfida risiede però nella ricerca della voce corretta, poiché la tabella non può più essere indicizzata direttamente tramite l'indirizzo virtuale. Tipicamente si utilizzano tecniche di hashing per migliorare l'efficienza della ricerca.

:::quiz{src="04-04-seitentabellen-und-ihre-implementierung.quiz.json"}:::