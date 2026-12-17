---
title: Attacker Types and Their Motives
machine_translated: true
chapter: 07-sicherheitsaspekte
lesson: 07-02-angreifertypen-und-ihre-motive
order: 2
---
### Attacker Types and Their Motives

The variety of potential attackers and their motivations presents a particular challenge for operating system security. The possible attackers include:

- Criminal actors
- Government organizations (e.g. the military or intelligence services)
- Companies
- Hackers (in the sense of hacker ethics)

Financial interests often drive criminal actors and, in some cases, also companies. Strategic interests are often in the foreground for activities of government organizations and competing companies. Hackers in the traditional sense of hacker ethics may be motivated by intellectual challenges or by the desire to expose vulnerabilities.

### Challenges in Building Secure Systems

Developing truly secure computer systems presents an enormous challenge. In theory, it is possible to verify software systems for correctness, but in practice this proves to be extremely laborious and often not feasible.

The complexity of modern computer systems leads to non-deterministic behavior, which makes the prediction and control of all possible system states difficult. In addition, backward compatibility often requires the retention of older, possibly less secure components. The immense effort that would be necessary for a complete verification exceeds the available resources in most cases.

As an approach to solving these challenges, the concept of the Trusted Computing Base (TCB) has become established. This concept aims to minimize the security-critical part of a system and to implement and verify it with particular care.

### Concept of the Trusted Computing Base

The Trusted Computing Base comprises all components of a computer system that are essential for its security. It includes both hardware and software elements that together form the basis for enforcing the security policy of the system.

The goal when implementing a TCB is to keep the number of security-critical components as small as possible. This makes the thorough examination and protection of these components easier. The TCB typically comprises the kernel of the operating system, security-relevant parts of the hardware (such as, for example, mechanisms for memory management), and fundamental security services.

An essential aspect of the TCB is that all security decisions must be made or enforced by its components. Every part of the system outside the TCB is considered potentially insecure and must not have any influence on security-critical decisions.

The implementation of an effective TCB requires careful planning and design. Clear interfaces between the TCB and the rest of the system must be defined, and the integrity of the TCB must be guaranteed at all times. In modern systems, hardware-based security mechanisms such as Trusted Platform Modules (TPM) are often used to protect and verify the integrity of the TCB.

:::quiz{src="07-02-angreifertypen-und-ihre-motive.quiz.json"}:::