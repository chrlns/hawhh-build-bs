---
title: Shared Files
chapter: 05-dateisysteme
lesson: 05-06-geteilte-dateien
order: 6
machine_translated: true
---
The joint use of files by multiple users or processes is an important aspect of file system functionality. This is enabled by various mechanisms such as *hard links* and *soft links* as well as virtual file systems.

### Hard Links and Soft Links

Links are a concept in Unix-based file systems that makes it possible to access a file under different names or from different places in the file system. There are two main types of links: hard links and soft links (also known as symbolic links).

Hard links represent direct references to the physical data of a file. Technically, a hard link is an additional directory entry that points to the same I-node as the original file. This means that several file names can actually represent the same file. Hard links have some important properties:

- They can only be created within the same file system.
- The original file remains in existence as long as at least one hard link refers to it.
- Changes to the file via a hard link are immediately visible to all other hard links.
- Hard links cannot refer to directories.

Soft links, on the other hand, are standalone files that merely contain the path to another file or directory. In their functioning they are similar to shortcuts in Windows systems. Soft links offer more flexibility:

- They can be created across file system boundaries.
- They can refer to directories.
- If the target file is deleted, the soft link becomes invalid ("dangling link").

Links are created in Unix systems via the `ln` command. A hard link is created with `ln datei1 linkdateiname1`, while a soft link is created with `ln -s datei1 linkdateiname1`.

The use of links offers several advantages:

- Efficient use of storage, since multiple references to the same data are possible.
- Flexibility in the organization of files and directories.
- The possibility of making files available at several places in the file system without duplicating them.

:::quiz{src="05-06-geteilte-dateien.quiz.json"}:::