---
title: Virtual Memory
chapter: 04-speicherverwaltung
lesson: 04-03-virtueller-speicher
order: 3
machine_translated: true
---
Virtual memory is an important concept of modern operating systems that provides an abstraction of the physical main memory. It makes it possible to run programs that are larger than the available physical main memory by decoupling the address space of a process from the physical memory. The basic principle is to keep only the parts of a program that are currently needed in main memory and to store the rest on a secondary storage medium, typically the SSD/hard disk.

The main advantages of virtual memory are:

- Larger address spaces: Programs can use a larger address space than is physically available.
- Simplified programming: Developers do not have to worry about managing the limited physical memory.
- Improved multitasking: More processes can be kept in memory at the same time.
- Protection: Each process receives its own virtual address space, which improves isolation and thus security.

The implementation of virtual memory is based on dividing the memory into small units that can be exchanged between main memory and secondary storage. The two main approaches for this are paging and segmentation, whereby paging dominates in modern systems due to its flexibility and efficiency.

### Paging

Paging is a method of memory management in which the virtual and physical memory are divided into blocks of equal size. These blocks are referred to as "pages" in the virtual memory and as "page frames" in the physical memory. Typical page sizes are 4 KiB, 8 KiB, or 16 KiB, whereby modern systems can also support larger pages.

The paging system manages the mapping of virtual pages to physical page frames. When a process accesses a virtual address that is not in main memory, a page fault occurs. The operating system then loads the required page from the disk into main memory, possibly by evicting another page from it.

#### Mapping Virtual to Real Addresses

The mapping of virtual to physical addresses is an essential aspect of the paging system. A virtual address consists of two parts:

- Page number: Identifies the virtual page
- Offset: Position within the page

The conversion takes place in several steps:

1. Extraction of the page number from the virtual address
2. Looking up the corresponding page frame number in the page table
3. Combining the page frame number with the offset to form the physical address

:::image{src="../media/paging-adressuebersetzung.svg" alt="Diagram of paging address translation: virtual address into page number and offset, lookup in the page table, combination to the physical address" caption="Address translation with paging: page number via the page table, offset carried over unchanged"}:::

*[in work]*