---
title: Access Control and Resource Management
machine_translated: true
chapter: 07-sicherheitsaspekte
lesson: 07-03-zugriffskontrolle
order: 3
---
The effective control of access to resources and their management are fundamental aspects of operating system security. This section covers three central concepts: protection domains, access control lists, and capabilities. These mechanisms form the basis for the implementation of security policies in modern operating systems.

### Protection Domains

Protection domains represent a concept for structuring and controlling access rights in operating systems. A domain can be defined as a set of (object, rights) pairs, where each pair specifies a specific object and a subset of operations that may be performed on this object.

In practice, a separate protection domain is often set up for each user, which determines which actions this user is allowed to perform. An essential characteristic of protection domains is that a process is always executed within a specific protection domain. This enables granular control of access rights at the system level.

An illustrative example of the implementation of protection domains can be found in UNIX-based systems (including Linux). Here, a domain is defined by the combination of user ID (UID) and group ID (GID). During the login process, these IDs are assigned to the user or the user shell. Processes inherit these values, which are then used to check access rights.

The use of protection domains enables operating systems to implement the principle of least privilege. This principle states that every process should be equipped with only the minimally necessary rights to fulfill its tasks. This considerably reduces the potential extent of damage in the case of a compromise.

### Access Control Lists (ACLs)

Access control lists (ACLs) represent a flexible mechanism for implementing fine-grained access controls. With this approach, a list is maintained for each object to be protected, which specifies which subjects (accessing processes or users) have which rights on the object.

A significant advantage of ACLs lies in their flexibility. They enable the definition of very specific access rights that can go beyond the classic read, write, and execute rights (RWX). This allows the access rights to be adapted precisely to the requirements of complex systems and applications.

In addition, ACLs support the concept of role-based access control (RBAC). Here, access rights can be assigned not only to individual users but also to groups or roles. This considerably simplifies the administration of access rights in large organizations, since users can simply be assigned roles instead of having to define individual rights for every user and every object.

*[work in progress]*

Despite their flexibility, ACLs also have disadvantages. The administration of ACLs can become complex with a large number of objects and users. In addition, checking access rights with extensive ACLs can lead to performance losses, since the corresponding list must be searched for every access.