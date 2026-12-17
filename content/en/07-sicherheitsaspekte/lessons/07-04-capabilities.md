---
title: Capabilities
machine_translated: true
chapter: 07-sicherheitsaspekte
lesson: 07-04-capabilities
order: 4
---
### Capabilities

Capabilities represent an alternative approach to access control that differs from ACLs. With this concept, the access rights are not stored per object but per subject (process or user). Each process has a list of capabilities that defines its allowed operations on specific objects.

A significant advantage of capabilities lies in their efficiency during execution. Since a process carries its access rights directly with it, no time-consuming searching of ACLs is required. This can lead to considerable performance improvements, particularly in systems with frequent access checks.

In addition, capabilities support the principle of encapsulating processes very well. A process can only access the objects for which it explicitly possesses capabilities. This facilitates the implementation of the principle of least privilege and can increase the security of the overall system.

However, the capability approach also brings challenges. A significant disadvantage is the difficulty of revoking or modifying access rights to a specific object. Since the rights are stored in a decentralized manner at the processes, such a change potentially requires searching and updating all processes in the system.

Despite these challenges, capabilities are used in various modern operating systems and security architectures, often in combination with other access control mechanisms. They offer, in particular in distributed systems and microkernel architectures, interesting possibilities for implementing fine-grained access control.

The choice between ACLs and capabilities — or a combination of both approaches — depends on the specific requirements and characteristics of the respective system. Modern operating systems tend to implement flexible frameworks that support various access control mechanisms and thus enable optimal adaptation to different security requirements.

:::quiz{src="07-04-capabilities.quiz.json"}:::