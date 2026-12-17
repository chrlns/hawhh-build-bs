---
title: Aktives Warten
chapter: 03-synchronisation
lesson: 03-04-aktives-warten
order: 4
---
Aktives Warten, auch als „Busy Waiting“ bezeichnet, ist eine Synchronisationstechnik, bei der ein Prozess kontinuierlich den Zustand einer Bedingung überprüft, bis diese erfüllt ist. Während des aktiven Wartens verbraucht der Prozess CPU-Zeit, ohne produktive Arbeit zu verrichten. Diese Methode wird typischerweise in Situationen eingesetzt, in denen erwartet wird, dass die Wartezeit sehr kurz ist oder wenn keine anderen Synchronisationsmechanismen zur Verfügung stehen.

Das Grundprinzip des aktiven Wartens lässt sich durch eine einfache Schleife veranschaulichen:

```
while (!condition) {
    // Kontinuierliches Überprüfen der Bedingung
}
// Bedingung ist erfüllt, Fortfahren mit der Ausführung
// Verhindern, dass andere Prozesse die while-Schleife verlassen
condition = false;

.. // Anweisungen im kritischen Abschnitt

// Kritischen Abschnitt verlassen
condition = true;
```

Problematisch am oben stehenden Code ist, dass die Prüfung der Bedingung in der While-Schleife und das Betreten des kritischen Abschnitts durch Setzen der Variable `condition` nicht atomar sind. Wir können uns nicht sicher sein, dass nicht zwischen den beiden Anweisungen ein Taskwechsel stattfindet oder ein zweiter Prozess nicht ebenfalls in diesem Moment die gleichen Anweisungen ausführt.

Entweder benötigen wir dafür Unterstützung der Hardware (siehe Abschnitt Hardwareunterstützung: Test-and-Set-Befehl) oder wir müssen eine intelligentere Software-Lösung (siehe Abschnitt Softwarelösungen für aktives Warten) dafür finden.

Obwohl aktives Warten in bestimmten Szenarien nützlich sein kann, ist es oft ineffizient, da es aktiv CPU-Ressourcen verwendet. In Linux wird aktives Warten im Kern an wenigen Stellen eingesetzt, wenn eine fortgeschrittenere Synchronisationstechnik zu viel Overhead verursachen würde, bspw. wenn der Kernel nur wenige CPU-Takte auf die Änderung der Bedingung warten muss.

:::quiz{src="03-04-aktives-warten.quiz.json"}:::
