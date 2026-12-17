---
title: Translation Lookaside Buffer (TLB)
chapter: 04-speicherverwaltung
lesson: 04-05-translation-lookaside-buffer-tlb
order: 5
machine_translated: true
---
#### Translation Lookaside Buffer (TLB)

The translation lookaside buffer (TLB) is a special cache in the memory management unit (MMU) that stores recently used translations from virtual to physical addresses. The TLB speeds up the address translation process considerably, since it can provide frequently used translations without accessing the page table in main memory.

The TLB works according to the following principle:

1. In an address translation, the TLB is consulted first.
2. On a TLB hit, the physical address is returned directly.
3. On a TLB miss, the page table is consulted and the TLB is updated.

The efficiency of the TLB is based on the principle of locality, since programs tend to access a relatively small number of pages over short periods of time.

:::image{src="../media/tlb-ablauf.svg" alt="Flow diagram: virtual address, TLB hit returns the physical address directly, on a miss the page table is consulted and the TLB is updated" caption="TLB translation in the hit and miss case"}:::

### Paging Strategies

#### Replacement Strategies

Replacement strategies determine which page should be removed from main memory when space for a new page is needed. The goal is to minimize the page fault rate. Some important strategies are:

- FIFO (first-in-first-out): The oldest page is replaced. Simple to implement, but often not optimal.
- LRU (least recently used): The page that has not been used for the longest time is replaced. Theoretically very effective, but costly to implement.
- Clock algorithm: An approximation of LRU that is easier to implement. Uses a "reference bit" for each page and simulates a clock hand that moves over the pages.
- Random: Random selection of the page to be replaced. Surprisingly effective in practice and easy to implement.

The choice of replacement strategy has a considerable influence on system performance and must be carefully adapted to the requirements and characteristics of the system.

#### Memory Allocation Strategies

Memory allocation strategies deal with the question of how many page frames should be assigned to each process. This is a balancing act between maximizing multiprogramming and minimizing the page fault rate. Important approaches are:

- Fixed allocation: Each process is assigned a fixed number of page frames. Simple, but inflexible.
- Proportional allocation: The allocation is based on the size of the process. Fairer, but possibly not optimal for the actual requirements.
- Working set model: Based on the idea that a process can work efficiently if its "working set" (the set of pages currently needed) is in main memory. The allocation adapts dynamically to the process's needs.
- Page fault frequency (PFF): Adjusts the allocation based on the page fault rate of the process. If the rate is too high, more page frames are assigned; if it is too low, page frames are taken away.

These strategies aim to find an optimal balance between system resources and process requirements in order to maximize the overall performance of the system.

:::quiz{src="04-05-translation-lookaside-buffer-tlb.quiz.json"}:::