---
title: Kurzeinführung C
chapter: 99-anhang
lesson: 99-01-kurseinfuehrung-c
order: 1
---
## Überblick

Trotz Bemühen die Programmiersprache Rust für die Systemprogrammierung tauglich zu machen, ist die ältere Sprache C nach wie vor die wichtigste Programmiersprache für die Systemprogrammierung. C hat vergleichsweise wenige Schlüsselworte und einen geringen Sprachumfang, ist aber vielleicht gerade dadurch sehr mächtig und vielseitig. Die syntaktische Eleganz modernerer Sprachen fehlt ihr allerdings.

Ein C-Programm besteht aus mindestens einer .c-Datei plus eventuellen Header-Dateien, die mittels Include-Anweisung eingebunden werden. Die Standard-Bibliothek stellt Funktionsdeklarationen und Konstanten in entsprechenden Header-Dateien bereit.

Mit

```c
#include <stdio.h>
```

kann beispielsweise die Header-Datei für Funktionen der Standard-Ein-/Ausgabe eingebunden werden. Die Include-Anweisungen stehen am Anfang der .c-Datei.

Anschließend folgen ggfls. Deklarationen und Definitionen von globalen oder externen Variablen, mindestens folgt jedoch die Definition einer main-Funktion, die als Einsprungpunkt in das Programm dient.

Ein HelloWorld-Programm:

```c
#include <stdio.h>

int main() {
    printf("Hello World\n");
    return 0;
}
```

## Datentypen

C kennt Datentypen für Ganzzahlen und Gleitkommazahlen sowie für Zeichen und mit einer Erweiterung (C99) bzw. seit C23 auch Wahrheitswerte.

### Ganzzahlen

Grundsätzlich kennt C den Integer-Typ (kurz `int`) für ganze Zahlen.

Wie lang ein `int` ist, hängt vom verwendeten Compiler bzw. der Prozessorarchitektur ab. Mindestens umfasst `int` 16 Bit, meistens 32 Bit oder manchmal sogar 64 Bit. Die tatsächliche Länge ist in der Konstante `INT_MAX` (definiert in `limits.h`) festgehalten.

### Gleitkommazahlen

C kennt Gleitkommazahlen mit einfacher (`float` mit 32 Bit) und doppelter Genauigkeit (`double` mit 64 Bit) nach dem IEEE-754-Standard.

Im Code können die Literale für beide Typen verwendet werden:

```c
float f = 3.14f;   // Einfache Genauigkeit
double d = 3.1415; // Doppelte Genauigkeit
```

### Zeichen und Zeichenketten

Als Zeichentyp wird `char` verwendet, der meistens 8 Bit groß ist, manchmal auch 16 Bit. Die char-Literale werden in einfache Hochkommas gesetzt.

Beispiel:

```c
	char c = 'A';
```

Einen eigenen String-Datentyp für Zeichentypen kennt C leider nicht, es muss daher ein Array von char verwendet werden, für das zumindest ein String als Literal verwendet werden kann.

Beispiel:

```c
const char* str = "Hallo Welt";
```

### Wahrheitswerte

Lange Zeit hatte C keinen booleschen Typen, man behalf sich, indem man einem Zahlenwert 0 (false) oder 1 (true) zuwies. Das konnte man selbst in Verzweigungen benutzen:

Beispiel:

```c
	int wahr = 1;
	if (wahr) { 
	//..
	}
```

Dies ist jedoch fehlerträchtig, sodass mit dem C99-Standard eine Header-Datei
`stdbool.h` bereitgestellt wurde, die einen Datentyp `bool` mit den beiden möglichen Werten `true` oder `false` einführt.

Seit dem C23-Standard ist diese Header-Datei nicht mehr nötig, da der Typ `bool` nun fest eingebaut ist.

### Arrays

*[in Arbeit]*

### Benutzerdefinierte Typen

*[in Arbeit]*

## Anweisungen

*[in Arbeit]*

### Verzweigung

*[in Arbeit]*

### Wiederholung

*[in Arbeit]*

## Funktionen

*[in Arbeit]*
