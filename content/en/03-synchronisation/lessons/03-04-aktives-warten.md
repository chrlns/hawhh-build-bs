---
title: Busy Waiting
chapter: 03-synchronisation
lesson: 03-04-aktives-warten
order: 4
machine_translated: true
---
Busy waiting, also referred to as "busy waiting", is a synchronization technique in which a process continuously checks the state of a condition until it is fulfilled. During busy waiting, the process consumes CPU time without performing productive work. This method is typically used in situations where the waiting time is expected to be very short, or when no other synchronization mechanisms are available.

The basic principle of busy waiting can be illustrated by a simple loop:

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

The problem with the code above is that checking the condition in the while loop and entering the critical section by setting the variable `condition` are not atomic. We cannot be sure that a context switch does not take place between the two statements, or that a second process does not likewise execute the same statements at this very moment.
Either we need hardware support for this (see the section Hardware Support: Test-and-Set Instruction) or we must find a smarter software solution for it (see the section Software Solutions for Busy Waiting).

Although busy waiting can be useful in certain scenarios, it is often inefficient because it actively uses CPU resources. In Linux, busy waiting is used in the kernel in only a few places, when a more advanced synchronization technique would cause too much overhead, e.g. when the kernel only has to wait a few CPU cycles for the condition to change.

:::quiz{src="03-04-aktives-warten.quiz.json"}:::