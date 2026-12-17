---
title: Operating System as an Interface to the Hardware
chapter: 01-einfuehrung
lesson: 01-02-betriebssystem-als-schnittstelle-zur-hardware
order: 2
machine_translated: true
---
### Operating System as an Interface to the Hardware

The operating system acts as an intermediary layer between the physical hardware and the application software. In doing so, it fulfills the following functions:

- Abstraction of the complex hardware details
- Provision of a standardized programming interface (API) for applications
- Management of access to hardware resources
- Coordination of competing demands from different applications
- Simplification of hardware usage for application programs
- Provision of a uniform interface for various hardware components
- Enabling the portability of software between different hardware platforms

In the structure of a computer system, the operating system lies between the hardware (including BIOS/firmware) and the application programs. It thus forms an essential intermediate layer that hides the complexity of the underlying hardware from the applications and users.

:::image{src="../media/rechner-schichten.svg" alt="Layer model: application programs above the operating system above the hardware, access only via system calls" caption="The operating system as an intermediary layer between hardware and applications"}:::
Application programs must be able to use the hardware of the computer system; otherwise, they could not be executed at all. So that these application programs do not have to be laboriously adapted to the most widely differing hardware, the operating system offers standardized interfaces for application programs.

An example: a text editor wants to load a file and therefore calls the system function `open` followed by `read`. The desired file is opened and its content is returned to the text editor.
Without these two system functions, a text editor would have to do at least the following: identify the physical storage medium based on the file path (e.g. an SSD), then tell the SSD controller that the first block of the file system should be read, wait until the block has been loaded, search through the block after the block of the directory, subdirectory, etc., find out which data blocks belong to the file, instruct the SSD controller to read these blocks, etc.
In parallel, provision would have to be made so that the mouse pointer moves while the impatient user waits for the file to load, and much more.

You see: the operating system takes a lot of annoying work off the applications' hands! It acts as a kind of "extended machine" (Tanenbaum 1995, p. 5) that makes the computer appear to applications and users as an abstract, easier-to-handle unit. It hides the complexity and individuality of the hardware interfaces behind simplified and unified operating system interfaces. This turns the computer into a "black box" whose internal complexity remains largely invisible to the user and the application programs.

Application programs can thus also be ported comparatively easily from one operating system to another, as long as the interfaces remain (largely) the same. The POSIX API is such a standardized operating system interface, which is used primarily in Unix-like systems. It defines, in particular, system calls and shell functions.

:::quiz{src="01-02-betriebssystem-als-schnittstelle-zur-hardware.quiz.json"}:::