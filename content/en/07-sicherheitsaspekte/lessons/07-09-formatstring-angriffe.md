---
title: Format String Attacks
machine_translated: true
chapter: 07-sicherheitsaspekte
lesson: 07-09-formatstring-angriffe
order: 9
---
### Format String Attacks

Format string attacks exploit vulnerabilities in the implementation of functions such as `printf`. When a user-controlled format string is passed directly to such a function, an attacker can use special format specifiers like `\%n` to overwrite arbitrary memory locations.

This type of attack is particularly insidious because it works without a buffer overflow and is often harder to detect. Careful handling of format strings and the use of secure alternatives such as `snprintf` are important countermeasures.

### Dangling Pointers

Dangling pointers arise when a pointer refers to a memory area that has already been freed. If this memory area is later reallocated and filled with data, the dangling pointer can be used to access or manipulate this new data.

This type of vulnerability can lead to subtle and hard-to-find bugs that attackers can exploit. Careful memory management and the use of techniques such as "nulling out" pointers after freeing can help avoid such problems.

### Command Injection Attacks

Command injection attacks occur when untrusted input is embedded directly into system commands. A classic example is the use of the `system()` function in C with user-supplied input.

For example, a program that copies files could be implemented as follows:

```c
system("cp file1 file2");
```

If an attacker gains control over the input, they could insert malicious commands:

```c
system("cp file1 file2; rm -rf /");
```

This would not only execute the intended copy function, but also try to delete the entire file system.

To prevent such attacks, developers should never embed unchecked user input directly into system commands. Instead, secure APIs should be used that allow a clear separation between commands and data.

In summary, exploiting security vulnerabilities is a complex and constantly evolving field. Modern operating systems implement a wide variety of protection mechanisms to make these attacks harder. Nevertheless, vigilance on the part of developers and system administrators remains crucial in order to protect systems against new and evolving attack techniques.

:::quiz{src="07-09-formatstring-angriffe.quiz.json"}:::