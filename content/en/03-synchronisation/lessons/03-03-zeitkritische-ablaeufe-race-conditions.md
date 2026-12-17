---
title: Time-Critical Execution (Race Conditions)
chapter: 03-synchronisation
lesson: 03-03-zeitkritische-ablaeufe-race-conditions
order: 3
machine_translated: true
---
### Time-Critical Execution (Race Conditions)

A *race condition* occurs when the result of an operation depends on the temporal sequence or the timing of other, uncontrollable events. In multiprocessor or multithreading environments, race conditions can lead to unpredictable behavior and data inconsistencies.

A typical example of a race condition is the simultaneous incrementing of a shared variable by multiple threads. If the operation is not atomic, incorrect results can occur.

An example:
Let us assume that we have a bank account with a balance of 100 euros. Two people (processes), Alice and Bob, both of whom have access to the account, simultaneously try to withdraw 50 euros.

The withdrawal takes place in two steps:

1. Checking the balance: If the balance is sufficient, the withdrawal is approved.
2. Updating the balance: The balance is reduced by the withdrawn amount.

Now the following happens:

- Alice checks the balance and sees that 100 euros are available. She approves the withdrawal of 50 euros.
- Before Alice can update the balance, Bob checks the balance and also sees 100 euros. He likewise approves the withdrawal of 50 euros.
- Alice updates the balance to 50 euros ($100 - 50 = 50$).
- Bob updates the balance to 50 euros ($100 - 50 = 50$), without knowing that Alice has already withdrawn 50 euros.

The result is that the balance is now 50 euros, even though a total of 100 euros was withdrawn. This is a classic example of a race condition in which two processes (Alice and Bob) access a shared resource (the bank account) simultaneously and the results are inconsistent.

To avoid race conditions, synchronization mechanisms such as mutex locks, semaphores, or atomic operations must be used, which we will look at in more detail later. These ensure that critical sections of the code are executed in a controlled, predictable order.

The detection and correction of race conditions is one of the greatest challenges in the development of concurrent systems. Modern development tools and static code analysis can help identify potential race conditions early.

:::quiz{src="03-03-zeitkritische-ablaeufe-race-conditions.quiz.json"}:::