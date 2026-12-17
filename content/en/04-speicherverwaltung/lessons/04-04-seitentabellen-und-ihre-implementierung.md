---
title: Page Tables and Their Implementation
chapter: 04-speicherverwaltung
lesson: 04-04-seitentabellen-und-ihre-implementierung
order: 4
machine_translated: true
---
#### Page Tables and Their Implementation

Page tables are central data structures in the paging system. They store the mapping of virtual page numbers to physical page frame numbers. Each process has its *own* page table, which is managed by the operating system. An entry in the page table typically contains:

- Page frame number
- Valid bit: Indicates whether the page is in main memory
- Access rights (read, write, execute)
- Reference bit: Is set when the page is accessed
- Dirty bit: Indicates whether the page has been modified

The implementation of page tables is not entirely straightforward, since they can become very large for large address spaces. Various techniques are used to address this problem:

- Multilevel page tables
- Inverted page tables
- Hashing techniques

#### Multilevel Page Tables

Multilevel page tables are a solution to the problem of large page tables for extensive virtual address spaces. Instead of a single large table, several smaller tables are used, which are organized hierarchically.

In a two-level system, for example:

- The virtual address is divided into three parts: outer index, inner index, and offset.
- The outer index refers to an entry in the first-level page table.
- This entry points to a second-level page table.
- The inner index selects an entry in this table, which refers to the actual page frame.

This approach saves memory space, since not all of the second-level tables have to be kept in memory all the time. However, it increases the complexity and potentially the time for address translation.

#### Inverted Page Tables

Inverted page tables offer an alternative approach to managing the page mappings, especially for very large virtual address spaces. In contrast to conventional page tables, which have an entry for each virtual page, an inverted page table contains an entry for each physical page frame.

Each entry in an inverted page table stores:

- The virtual page number
- The process ID of the owner
- Additional management information

The advantage of this approach is that the size of the table is proportional to the physical memory and not to the virtual address space. The challenge, however, lies in finding the correct entry, since the table can no longer be indexed directly via the virtual address. Typically, hashing techniques are used to improve the efficiency of the search.

:::quiz{src="04-04-seitentabellen-und-ihre-implementierung.quiz.json"}:::