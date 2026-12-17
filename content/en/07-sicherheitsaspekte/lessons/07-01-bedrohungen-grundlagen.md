---
title: Threats and Fundamentals of Operating System Security
machine_translated: true
chapter: 07-sicherheitsaspekte
lesson: 07-01-bedrohungen-grundlagen
order: 1
---
## Overview

In the networked and digitalized world, security aspects of operating systems play a central role. They form the foundation for the protection of data, the integrity of systems, and the availability of services. This chapter is devoted to the topic of operating system security.

We begin with an overview of the threat landscape and the motivation of various attacker types. This examination leads us to the fundamental question of whether it is at all possible to construct completely secure systems. In this context, the concept of the Trusted Computing Base is introduced.

A focus of the chapter lies on the mechanisms for access control and resource management. We examine the concepts of protection domains, access control lists, and capabilities, which enable operating systems to control and monitor access to critical resources precisely.

The authentication of users represents another component of system security. We analyze various authentication methods, from classic password procedures via techniques such as one-time passwords and challenge-response procedures to biometric approaches and modern standards like WebAuthn.

Finally, we devote ourselves to the examination of specific security vulnerabilities and attack techniques. We consider buffer overflow attacks, code-reuse attacks, and subtler methods such as format string attacks. In doing so, we also discuss countermeasures such as data execution prevention and address space layout randomization, which are implemented by modern operating systems to make such attacks more difficult.

The security of operating systems is of great importance for the integrity and reliability of modern IT systems. Operating systems form the basis for all applications and services built upon them, which makes their security play a central role for the overall security of a system. The motivation to deal intensively with operating system security arises from the manifold threats to which IT systems are exposed.

These threats can be divided into three main categories that correspond directly to the fundamental protection goals of IT security: confidentiality, integrity, and availability. The danger of the disclosure of confidential data threatens confidentiality, while the possibility of data manipulation endangers integrity. Attacks that aim at denial of service threaten the availability of systems and services.

To counter these threats effectively, it is essential to implement robust protection mechanisms in operating systems. These mechanisms must be able to control access to resources precisely and to ensure reliable authentication of users. In addition, it is of great importance to avoid typical software errors that can lead to security vulnerabilities and weaknesses in system-level software.

:::quiz{src="07-01-bedrohungen-grundlagen.quiz.json"}:::