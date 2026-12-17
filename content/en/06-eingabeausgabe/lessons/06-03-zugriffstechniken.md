---
title: Access Techniques
chapter: 06-eingabeausgabe
lesson: 06-03-zugriffstechniken
order: 3
machine_translated: true
---
### Access Techniques

There exist various techniques for accessing I/O devices and their controllers, which differ in their efficiency and complexity. The three main methods are port-based access, memory-mapped I/O, and Direct Memory Access (DMA).

#### Port-Based Access

In port-based access, also known as programmed I/O, the CPU uses special instructions to access the registers of the controller. This method uses a separate I/O address space, which is distinct from the main memory address space. Typical instructions are `in` for reading and `out` for writing data.

An example in x86 assembly could look as follows:

```
mov ecx, 4
loop: jz end
  in eax, 0x10  # Lese 32 Bit von Port 16 (0x10)
  mov [ebx], eax
  add ebx, 1
  sub ecx, 1
  jmp loop
end:
```

This code reads 12 bytes (4 x 32 bits) from an I/O port. Port-based access is relatively easy to implement, but requires a lot of work from the CPU.

#### Memory-Mapped I/O

With memory-mapped I/O, the registers and the memory of the controller are mapped into the address space of the virtual memory. This enables access to I/O devices with the same instructions that are also used for normal memory accesses. The advantage lies in the uniform treatment of memory and I/O operations, which simplifies programming and potentially improves performance.
Especially for devices that have their own memory areas, e.g. graphics cards with their video memory, these are addressed via MMIO.

#### Direct Memory Access (DMA)

DMA is an advanced technique that makes it possible to transfer large amounts of data directly between I/O devices and the main memory, without tying up the CPU for every data transfer. With this method, the operating system passes the DMA controller the starting address and the size of the main memory area in question. The DMA controller then independently controls the data transfer between the device controller and the main memory.

After completion of the operation, the DMA controller informs the operating system about the end of the transfer by means of an interrupt. DMA is particularly efficient for the transfer of large amounts of data, since it relieves the CPU and enables parallel processing.

The choice of the suitable access technique depends on various factors, such as the type of the device, the required transfer speed, and the system architecture. Modern operating systems often implement a combination of these techniques in order to optimize the efficiency of the I/O operations and to use the system resources as best as possible.

:::quiz{src="06-03-zugriffstechniken.quiz.json"}:::