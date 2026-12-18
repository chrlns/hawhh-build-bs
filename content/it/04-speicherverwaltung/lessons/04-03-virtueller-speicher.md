---
title: Memoria virtuale
chapter: 04-speicherverwaltung
lesson: 04-03-virtueller-speicher
order: 3
machine_translated: true
---
La memoria virtuale è un importante concetto dei sistemi operativi moderni, che offre un'astrazione della memoria principale fisica. Essa consente di eseguire programmi più grandi della memoria principale fisica disponibile disaccoppiando lo spazio di indirizzi di un processo dalla memoria fisica. Il principio di base consiste nel mantenere nella memoria principale solo le parti attualmente necessarie di un programma e conservare il resto su un supporto di memoria secondario, tipicamente l'SSD/il disco rigido.

I principali vantaggi della memoria virtuale sono:

- Spazi di indirizzi più grandi: i programmi possono utilizzare uno spazio di indirizzi più grande di quello fisicamente disponibile.
- Programmazione semplificata: gli sviluppatori non devono occuparsi della gestione della memoria fisica limitata.
- Multitasking migliorato: possono essere mantenuti in memoria più processi contemporaneamente.
- Protezione: ogni processo riceve un proprio spazio di indirizzi virtuale, il che migliora l'isolamento e quindi la sicurezza.

L'implementazione della memoria virtuale si basa sulla suddivisione della memoria in piccole unità che possono essere scambiate tra memoria principale e memoria secondaria. I due principali approcci a questo scopo sono il paging e la segmentazione, ma è il paging a dominare nei sistemi moderni grazie alla sua flessibilità e alla sua efficienza.

### Paging

Il paging è un metodo di gestione della memoria in cui la memoria virtuale e quella fisica vengono suddivise in blocchi della stessa dimensione. Questi blocchi vengono denominati «pagine» (pages) nella memoria virtuale e «page frame» (page frames) nella memoria fisica. Le dimensioni tipiche di pagina sono 4 KiB, 8 KiB o 16 KiB, anche se i sistemi moderni possono supportare pagine anche più grandi.

Il sistema di paging gestisce l'associazione tra pagine virtuali e page frame fisici. Quando un processo accede a un indirizzo virtuale che non si trova nella memoria principale, si verifica un errore di pagina (page fault). Il sistema operativo carica quindi la pagina necessaria dal disco rigido nella memoria principale, eventualmente scacciando (evicting) un'altra pagina da essa.

#### Mappatura dagli indirizzi virtuali a quelli reali

La mappatura dagli indirizzi virtuali a quelli fisici è un aspetto essenziale del sistema di paging. Un indirizzo virtuale è composto da due parti:

- Numero di pagina: identifica la pagina virtuale
- Offset: posizione all'interno della pagina

La conversione avviene in più passaggi:

1. Estrazione del numero di pagina dall'indirizzo virtuale
2. Ricerca del numero di page frame corrispondente nella tabella delle pagine
3. Combinazione del numero di page frame con l'offset per formare l'indirizzo fisico

:::image{src="../media/paging-adressuebersetzung.svg" alt="Schema della traduzione degli indirizzi nel paging: indirizzo virtuale in numero di pagina e offset, ricerca nella tabella delle pagine, combinazione per l'indirizzo fisico" caption="Traduzione degli indirizzi nel paging: numero di pagina tramite la tabella delle pagine, offset ereditato invariato"}:::

*[in lavorazione]*