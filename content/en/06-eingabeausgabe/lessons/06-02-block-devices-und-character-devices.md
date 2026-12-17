---
title: Block Devices and Character Devices
chapter: 06-eingabeausgabe
lesson: 06-02-block-devices-und-character-devices
order: 2
machine_translated: true
---
### Block Devices and Character Devices

*Block Devices* always transfer data block by block, typically in sizes of 512 to 32768 bytes. An essential feature is the random access to these data blocks, since each block is directly addressable. Hard disks and SSDs are classic examples of Block Devices.

*Character Devices*, on the other hand, send or receive a continuous stream of characters, which are not individually addressable. Typical representatives are mice, keyboards, and network devices. Access to a Character Device, for example reading from a socket, takes place character by character, with buffers being used (or can be used) at many points, which also allow us to process the data in blocks. However, these blocks are not addressable and we always receive only the next block.

It is important to note that this classification is not always unambiguous. Some devices, such as USB flash drives, can act as both a Block Device and a Character Device depending on the context.

### Controllers and Their Functionality

Controllers are essential components in the I/O architecture, which act as intermediaries between the main processor and the input/output devices. They can be integrated on the motherboard, implemented as a separate expansion card, or built directly into the device itself. Their main tasks include the control and monitoring of the connected devices.

A typical controller has at least two interfaces: one for communication with the processor or main memory and one for controlling the specific device. In addition, controllers usually possess an internal memory (buffer) and special registers for control and status monitoring.

The communication between the operating system and the controllers takes place via different mechanisms, which are explained in more detail in the following section.

:::quiz{src="06-02-block-devices-und-character-devices.quiz.json"}:::