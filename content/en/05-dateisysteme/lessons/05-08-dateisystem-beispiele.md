---
title: Examples of File Systems
chapter: 05-dateisysteme
lesson: 05-08-dateisystem-beispiele
order: 8
machine_translated: true
---
The development of file systems has led over time to various implementations, each with specific advantages and disadvantages. Two examples that laid the foundations of modern file systems are the UNIX-V7 file system and the Linux ext2 file system.

### UNIX-V7 File System

The UNIX-V7 file system, introduced in 1979, defined basic principles that are still applied today in many modern file systems. It is characterized by the following main features:

- Byte-oriented files (streams) that are managed via I-nodes
- Partition structure with boot block, superblock, I-node table, and data block area
- Use of I-nodes for storing file information

A central concept of the UNIX-V7 file system is the use of I-nodes. Each I-node contains the attributes of a file as well as pointers to the associated data blocks. For small files, the first m disk blocks (typically 10 or 12) are referenced directly in the I-node. For larger files, indirect blocks are used, which refer to further pointer tables and thus enable the management of larger files.

*[in progress]*

A remarkable property of the UNIX-V7 file system is the possibility of mounting every partition (every file system) at any place in the directory hierarchy. This enables a flexible organization of the overall file system across several physical storage devices.

The search for a file, for example `/usr/ast/mbox`, takes place step by step by traversing the directory structure, whereby each step requires an I-node access and possibly several data block accesses.

### Linux ext2 File System

The Second Extended Filesystem (ext2) was developed as a successor to the Extended Filesystem (ext) for Linux and for a long time represented the standard file system for many Linux distributions. It builds on the principles of the UNIX-V7 file system, but introduces improvements in order to increase scalability and to support larger file systems and files.

Ext2 organizes the storage device in block groups, which facilitates the management of large file systems and improves performance by storing related data and metadata closer together.

*[in progress]*

Each block group contains a copy of the superblock and the group descriptors, followed by the block bitmap, the I-node bitmap, the I-node table, and the data blocks.

Ext2 extends the I-node concept by introducing additional fields for extended attributes and access control lists (ACLs). This enables finer control over file access rights and supports modern security requirements.

Another advantage of ext2 is its robustness against system crashes. Although it does not implement journaling (this was only introduced with the successor ext3), it offers tools such as `e2fsck` for checking and repairing the file system after unexpected system failures.

### Zettabyte File System (ZFS)

*[in progress]*