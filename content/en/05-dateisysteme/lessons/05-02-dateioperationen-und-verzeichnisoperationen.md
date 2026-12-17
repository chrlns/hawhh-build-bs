---
title: File Operations and Directory Operations
chapter: 05-dateisysteme
lesson: 05-02-dateioperationen-und-verzeichnisoperationen
order: 2
machine_translated: true
---
### File Operations and Directory Operations

Operating systems provide a number of operations for interacting with files and directories.
The basic file operations include creating (`create`), deleting (`remove`), opening (`open`), closing (`close`), reading (`read`), writing (`write`), appending (`append`), and setting the read/write position (`seek`). In addition, attributes can be read and set, files can be renamed, and symbolic or direct references (links) can be created. These operations are typically available as system calls.

POSIX-compatible systems offer standardised functions such as `open()`, `close()`, `read()`, `write()`, and `fcntl()`. These functions typically work synchronously (blocking), but in extended implementations they can also be executed asynchronously.
A special form of file access is represented by memory mapped files, in which files are mapped directly into virtual memory, which enables parallel and random access by multiple processes. In addition, very large files that would otherwise not fit in main memory can be opened and edited in this way.

Directory operations include creating (`mkdir`), deleting (`rmdir`), opening (`opendir`), closing (`closedir`), and reading (`readdir`) of directories. These special operations complement the general file operations, since directories can ultimately also be regarded as special files.

:::quiz{src="05-02-dateioperationen-und-verzeichnisoperationen.quiz.json"}:::