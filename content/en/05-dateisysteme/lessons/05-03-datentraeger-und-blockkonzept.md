---
title: Storage Devices and the Block Concept
chapter: 05-dateisysteme
lesson: 05-03-datentraeger-und-blockkonzept
order: 3
machine_translated: true
---
### Storage Devices and the Block Concept

File systems are implemented on physical storage devices such as hard disks, SSDs, USB sticks, or memory cards. These storage devices typically provide a linear storage area that is divided into blocks. A block (sometimes also called a sector) is the smallest addressable unit and typically has a size of 512 bytes or 4 kilobytes. The addressing is done linearly via block numbers.

File systems frequently also use blocks as the smallest unit of organization, which correspond to one or a multiple of a physical block on the storage device. These blocks are also referred to as *logical* blocks.
The choice of the logical block size is an important aspect in the implementation of a file system. A block size that is too large can lead to wasted space for small files, while a block size that is too small causes a high management overhead, in particular for large files. Typical block sizes range from 1 KiB (classic UNIX) up to 64 KiB (MS-DOS/Windows), with 4 KiB being a frequently used standard size.

To organize files efficiently on the storage devices, file systems use various allocation methods. These include contiguous allocation, allocation by means of a linked list, and the use of File Allocation Tables (FAT) or I-nodes. These methods enable the operating system to map the logical structure of files and directories onto the physical structure of the storage device blocks.

The implementation of a file system also includes special structures such as the Master Boot Record (MBR), partitions, and the superblock. The MBR contains important information about booting the system and about the partitioning of the storage device. Each partition can host its own file system, which enables flexibility in data organization. The superblock of a file system contains critical information about its structure and properties. File systems often store copies of the superblock at various places in the file system in order to be able to reconstitute the file system in the event of hardware defects such as surface errors on hard disks.

:::quiz{src="05-03-datentraeger-und-blockkonzept.quiz.json"}:::