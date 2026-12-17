---
title: fsck - Functionality and Algorithms
chapter: 05-dateisysteme
lesson: 05-10-fsck-funktionsweise-und-algorithmen
order: 10
machine_translated: true
---
### fsck - Functionality and Algorithms

The Unix tool "fsck" (File System Consistency Check) is a particularly mature example of a consistency checking tool. Its functioning can be divided into several phases:

1. Superblock check: First, the superblock is checked for validity and consistency. In the event of serious errors, fsck can fall back on a backup copy of the superblock.

2. Free blocks and I-nodes: fsck creates two separate tables - one for used blocks based on the I-node information and one for free blocks based on the current free list. Each block should appear exactly once in one of the two tables.

3. Directory structure: The directory hierarchy is traversed to ensure that all directory entries are valid and refer to existing I-nodes.

4. Link counters: The number of hard links for each file is checked and compared with the value stored in the I-node.

5. Data blocks: It is ensured that all data blocks that are assigned to files are marked as allocated and do not appear in the free list.

When performing these checks, various inconsistencies can occur:

- Missing blocks: If a block is marked neither as allocated nor as free, fsck adds it to the free list or creates a new file in the "Lost+Found" directory.
- Doubly present blocks in the free list: fsck cleans up the free list by removing duplicates.
- Blocks that are assigned to several files: In this case, fsck copies the content into a new free block and adjusts one of the affected I-nodes accordingly.

It is important to note that fsck and similar tools can indeed fix many inconsistencies, but offer no guarantee for the complete recovery of all data. In some cases data can be lost irrevocably, in particular if critical structures of the file system have been damaged.

File systems such as ext4 or ZFS implement additional techniques such as journaling or copy-on-write in order to reduce the probability of inconsistencies and to speed up recovery. Journaling file systems log changes before they are actually carried out, which enables faster recovery after a system crash.

:::quiz{src="05-10-fsck-funktionsweise-und-algorithmen.quiz.json"}:::