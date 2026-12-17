---
title: Reliability of File Systems
chapter: 05-dateisysteme
lesson: 05-09-zuverlaessigkeit
order: 9
machine_translated: true
---
The reliability of file systems is an important aspect, since data loss or corruption can have serious consequences for users and applications. In particular, unexpected system crashes or power failures can lead to inconsistencies in the file system if data in the cache has not yet been written to the storage device. To meet these challenges, various mechanisms for consistency checking and recovery have been developed.

### Consistency Checking and Recovery

The basic idea of consistency checking is to compare the current state of the file system with the expected consistent state and to intervene in a correcting manner in the event of deviations. This is typically done by special tools that are tailored to the respective file system structure. Examples include `scandisk` for FAT file systems, `chkdsk` for NTFS, and `fsck` for Unix-based systems.

These tools perform a number of checks in order to detect and fix various types of inconsistencies. The most common problems include:

- Lost blocks that are marked neither as allocated nor as free
- Doubly allocated blocks that are erroneously assigned to several files
- Inconsistencies in directory structures
- Faulty file attributes or metadata

Some tools also check the data blocks by forming checksums and comparing them with checksums stored in the metadata. This is quite sensible, since the platters in mechanical hard disks develop surface defects over time. These defects ensure that individual blocks of the hard disk can no longer be read. Since the payload data (i.e. the data blocks) make up a much larger proportion of the total data than the metadata of the file system, it is more likely that these errors occur first in the payload data, which would not be noticed during the consistency checking described above.
Solid state disks (SSDs) also age over time, so that data blocks become increasingly difficult to read over time. Current file systems such as ZFS or btrfs therefore fundamentally store checksums for all data blocks, so that these errors are at least detected (even if not yet fixed).

:::quiz{src="05-09-zuverlaessigkeit.quiz.json"}:::