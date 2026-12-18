---
title: Breve introduzione al C
chapter: 99-anhang
lesson: 99-01-kurseinfuehrung-c
order: 1
machine_translated: true
---
## Panoramica

Nonostante gli sforzi per rendere il linguaggio di programmazione Rust adatto alla programmazione di sistema, il più antico linguaggio C è ancora oggi il linguaggio di programmazione più importante per la programmazione di sistema. C ha un numero relativamente ridotto di parole chiave e un limitato ambito linguistico, ma è forse proprio per questo molto potente e versatile. Gli manca però l'eleganza sintattica dei linguaggi più moderni.

Un programma C è composto da almeno un file .c più eventuali file di intestazione, che vengono inclusi mediante l'istruzione include. La biblioteca standard mette a disposizione dichiarazioni di funzioni e costanti nei corrispondenti file di intestazione.

Con

```c
#include <stdio.h>
```

si può ad esempio includere il file di intestazione per le funzioni di input/output standard. Le istruzioni include si trovano all'inizio del file .c.

Seguono quindi, se del caso, dichiarazioni e definizioni di variabili globali o esterne, ma segue almeno la definizione di una funzione main, che serve come punto di ingresso nel programma.

Un programma HelloWorld:

```c
#include <stdio.h>

int main() {
    printf("Hello World\n");
    return 0;
}
```

## Tipi di dati

C conosce tipi di dati per numeri interi e numeri in virgola mobile, nonché per caratteri e, con un'estensione (C99) oppure a partire da C23, anche valori di verità.

### Numeri interi

In linea di principio C conosce il tipo integer (in breve `int`) per numeri interi.

Quanto sia lungo un `int` dipende dal compilatore utilizzato o dall'architettura del processore. In minimo `int` comprende 16 bit, di solito 32 bit o talvolta anche 64 bit. La lunghezza effettiva è fissata nella costante `INT_MAX` (definita in `limits.h`).

### Numeri in virgola mobile

C conosce numeri in virgola mobile a precisione semplice (`float` con 32 bit) e a precisione doppia (`double` con 64 bit) secondo lo standard IEEE-754.

Nel codice possono essere utilizzati i letterali per entrambi i tipi:

```c
float f = 3.14f;   // Einfache Genauigkeit
double d = 3.1415; // Doppelte Genauigkeit
```

### Caratteri e stringhe

Come tipo di carattere viene utilizzato `char`, che di solito è grande 8 bit, talvolta anche 16 bit. I letterali char vengono racchiusi tra apici semplici.

Esempio:

```c
	char c = 'A';
```

Un tipo di dato stringa proprio per i caratteri sfortunatamente non esiste in C; è quindi necessario utilizzare un array di char, per il quale si può utilizzare almeno una stringa come letterale.

Esempio:

```c
const char* str = "Hallo Welt";
```

### Valori di verità

Per lungo tempo C non ha avuto un tipo booleano; ci si arrangiava assegnando a un valore numerico 0 (false) oppure 1 (true). Questo si poteva utilizzare anche nelle diramazioni:

Esempio:

```c
	int wahr = 1;
	if (wahr) { 
	//..
	}
```

Ciò è però soggetto a errori, per cui con lo standard C99 è stato messo a disposizione un file di intestazione
`stdbool.h`, che introduce un tipo di dato `bool` con i due possibili valori `true` o `false`.

A partire dallo standard C23 questo file di intestazione non è più necessario, poiché il tipo `bool` ora è integrato direttamente nel linguaggio.

### Array

*[in lavorazione]*

### Tipi definiti dall'utente

*[in lavorazione]*

## Istruzioni

*[in lavorazione]*

### Diramazione

*[in lavorazione]*

### Ripetizione

*[in lavorazione]*

## Funzioni

*[in lavorazione]*