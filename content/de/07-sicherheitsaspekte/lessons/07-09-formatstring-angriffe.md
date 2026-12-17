---
title: Formatstring-Angriffe
chapter: 07-sicherheitsaspekte
lesson: 07-09-formatstring-angriffe
order: 9
---
### Formatstring-Angriffe

Formatstring-Angriffe nutzen Schwachstellen in der Implementierung von Funktionen wie `printf` aus. Wenn ein vom Benutzer kontrollierter Formatstring direkt an eine solche Funktion übergeben wird, kann ein Angreifer spezielle Formatspezifikatoren wie `\%n` verwenden, um beliebige Speicherstellen zu überschreiben.

Diese Art von Angriff ist besonders tückisch, da sie ohne Pufferüberlauf auskommt und oft schwieriger zu erkennen ist. Ein sorgfältiger Umgang mit Formatstrings und die Verwendung von sicheren Alternativen wie `snprintf` sind wichtige Gegenmaßnahmen.

### Hängende Zeiger (Dangling Pointers)

Hängende Zeiger entstehen, wenn ein Pointer auf einen Speicherbereich verweist, der bereits freigegeben wurde. Wenn dieser Speicherbereich später neu allokiert und mit Daten gefüllt wird, kann der hängende Zeiger verwendet werden, um auf diese neuen Daten zuzugreifen oder sie zu manipulieren.

Diese Art von Schwachstelle kann zu subtilen und schwer zu findenden Fehlern führen, die von Angreifern ausgenutzt werden können. Sorgfältiges Speichermanagement und die Verwendung von Techniken wie „Null-Setzen“ von Zeigern nach der Freigabe können helfen, solche Probleme zu vermeiden.

### Angriffe durch Kommando-Injektion

Kommando-Injektions-Angriffe treten auf, wenn nicht vertrauenswürdige Eingaben direkt in Systemkommandos eingebettet werden. Ein klassisches Beispiel ist die Verwendung der `system()`-Funktion in C mit benutzerdefinierten Eingaben.

Beispielsweise könnte ein Programm, das Dateien kopiert, wie folgt implementiert sein:

```c
system("cp file1 file2");
```

Wenn ein Angreifer Kontrolle über die Eingabe erlangt, könnte er bösartige Befehle einfügen:

```c
system("cp file1 file2; rm -rf /");
```

Dies würde nicht nur die beabsichtigte Kopierfunktion ausführen, sondern auch versuchen, das gesamte Dateisystem zu löschen.

Um solche Angriffe zu verhindern, sollten Entwickler niemals ungeprüfte Benutzereingaben direkt in Systemkommandos einbetten. Stattdessen sollten sichere APIs verwendet werden, die eine klare Trennung zwischen Kommandos und Daten ermöglichen.

Zusammenfassend lässt sich sagen, dass das Ausnutzen von Sicherheitslücken ein komplexes und sich ständig weiterentwickelndes Feld ist. Moderne Betriebssysteme implementieren eine Vielzahl von Schutzmechanismen, um diese Angriffe zu erschweren. Dennoch bleibt die Wachsamkeit von Entwicklern und Systemadministratoren entscheidend, um Systeme vor neuen und weiterentwickelten Angriffstechniken zu schützen.

:::quiz{src="07-09-formatstring-angriffe.quiz.json"}:::
