---
title: Exploiting Security Vulnerabilities
machine_translated: true
chapter: 07-sicherheitsaspekte
lesson: 07-08-sicherheitsluecken
order: 8
---
Exploiting security vulnerabilities in operating systems and applications poses a serious threat to the integrity and security of computer systems. This section discusses various techniques for exploiting vulnerabilities as well as countermeasures that are implemented in modern operating systems.

### Buffer Overflow Attacks

Buffer overflow attacks are among the classic techniques for exploiting security vulnerabilities in software systems. In this type of attack, more data is written into a buffer than it can hold, causing adjacent memory areas to be overwritten. This can allow an attacker to manipulate the control flow of the program and execute their own code.

A typical example of a buffer overflow is the use of unsafe functions such as `strcpy` in C, which perform no check of the buffer size. By deliberately overwriting the return address on the stack, an attacker can redirect program execution to an arbitrary address, typically to smuggled malicious code.

### Data Execution Prevention and Return-to-libc

In response to buffer overflow attacks, Data Execution Prevention (DEP) was introduced. Modern CPUs support this through the NX bit (No-eXecute), which prevents data in non-code segments from being executed. This makes it harder for attackers to directly execute smuggled code.

As a response to this protection measure, attackers developed the "Return-to-libc" technique. Instead of smuggling in their own code, the return address is manipulated so that it points to a library function already present in memory. A common target is the `system()` function in the C standard library, which allows arbitrary shell commands to be executed.

### Code Reuse Attacks

Code reuse attacks, such as Return-Oriented Programming (ROP), represent a further development of the return-to-libc approach. With this technique, the attacker searches the existing program code for short code sequences (so-called *gadgets*) that end with a return instruction. By cleverly chaining these gadgets together, complex behaviour can be produced without smuggling in any code of one's own.

This type of attack is particularly effective against systems with data execution prevention enabled, since only already existing, executable code is used.

### Address Space Layout Randomization (ASLR)

To make code reuse attacks harder, Address Space Layout Randomization (ASLR) was introduced. ASLR randomises the memory addresses of program segments and libraries at every program start. This makes it harder for attackers to predict the exact addresses of functions or gadgets.

While ASLR significantly improves security, it is not insurmountable. Attackers have developed techniques to bypass ASLR, for example by exploiting memory leaks or by repeated attacks that rely on statistical probabilities.

### Attacks Without Control Flow Modification

Not all attacks aim to change the control flow of a program. Instead, some attacks manipulate data values in order to influence the program's behaviour or to extract sensitive information. This type of attack, often referred to as "Data-Only Attacks", is particularly difficult to detect and prevent, since it causes no obvious anomalies in the program's execution.

:::quiz{src="07-08-sicherheitsluecken.quiz.json"}:::