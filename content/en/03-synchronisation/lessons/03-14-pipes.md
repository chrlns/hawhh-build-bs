---
title: Pipes
chapter: 03-synchronisation
lesson: 03-14-pipes
order: 14
machine_translated: true
---
### Pipes

Pipes are a classic UNIX mechanism for interprocess communication that enables a unidirectional data stream between processes. They work according to the FIFO principle (First In, First Out) and offer a simple but effective method for data exchange.

Pipes have a fixed capacity (internal buffer), at least 512 bytes (according to the POSIX standard), typically a multiple of the page size. Linux uses 16 pages as the buffer by default (see `PIPE_DEF_BUFFERS` in `include/linux/pipe_fs_i.h`), i.e. e.g. 64 KiB depending on the page size. The size can be queried and changed with the `fcntl` function.

They support blocking operations for reading and writing. UNIX guarantees mutual exclusion when accessing pipes.

There are two types of pipes in UNIX:

1. Unnamed pipes: These can only be used between related processes and are created with the "pipe" system call.
2. Named pipes (FIFOs): These allow communication between unrelated processes and are visible in the file system.

The functioning of pipes can be described as follows:

- A writing process is executed immediately if there is still enough space in the pipe. Otherwise it is blocked.
- A reading process is blocked if it wants to read more bytes than are currently available in the pipe.

Pipes are particularly useful for implementing pipelines in shell scripts and for simple forms of interprocess communication in UNIX systems.

**Pipes in Java**

In Java, pipes are implemented by the classes `PipedInputStream` and `PipedOutputStream`. These offer a simple way for unidirectional communication between threads within the same process.

Example of using pipes in Java:

```java
PipedOutputStream pout = new PipedOutputStream();
PipedInputStream pin = new PipedInputStream(pout);

// Schreiben in die Pipe
pout.write(data);

// Lesen aus der Pipe
int byteData = pin.read();
```

Pipes in Java are blocking: `write()` blocks when the pipe is full, and `read()` blocks when the pipe is empty. This corresponds to the behavior of a bounded buffer in the producer-consumer problem.

Message passing, in particular in the form of pipes, offers a flexible and efficient way of interprocess communication that can be used in both local and distributed systems.

:::quiz{src="03-14-pipes.quiz.json"}:::