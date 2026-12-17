---
title: Hardware Support: Test-and-Set Instruction
chapter: 03-synchronisation
lesson: 03-06-hardwareunterstuetzung-test-and-set-befehl
order: 6
machine_translated: true
---
### Hardware Support: Test-and-Set Instruction

To improve the efficiency of busy waiting and to enable atomic operations, modern processors offer special hardware instructions such as the "test-and-set" instruction. This instruction makes it possible to check and set a variable in a single, uninterruptible step.

The "test-and-set" instruction can be expressed in pseudocode as follows (i.e. this is roughly how the hardware implements it):

```
boolean TestAndSet(int* i) {
    if (*i == 0) {
        *i = 1;
        return true;
    } else {
        return false;
    }
}
```

With the help of this instruction, a simple locking mechanism can be implemented:

```
while (TestAndSet(&lock) == FALSE) {}; 
// Kritischer Abschnitt
lock = 0; // Freigabe
```

This implementation guarantees that only one process can enter the critical section at a time.

:::quiz{src="03-06-hardwareunterstuetzung-test-and-set-befehl.quiz.json"}:::