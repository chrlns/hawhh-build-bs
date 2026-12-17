---
title: Output Devices
chapter: 06-eingabeausgabe
lesson: 06-06-ausgabegeraete
order: 6
machine_translated: true
---
### Output Devices

Output devices are the primary interface between the computer and the user. Here we consider both text-based and graphical output methods.

#### Text-Mode Output

Text mode is a basic form of output that is still used today in many systems, in particular during the boot process or in console environments. On x86 PCs, VGA Mode 3 is typically used, which offers a resolution of 80x25 characters.

The text-mode screen memory is usually a linear buffer that begins at address 0xB8000 on x86 systems. Each character is represented by two bytes: one byte for the ASCII code and one byte for attributes such as foreground and background color.

#### Graphical User Interfaces

Modern operating systems predominantly use graphical user interfaces (GUIs). These are based on the concept of the framebuffer, a linear memory area in which each pixel is represented by its color values. The framebuffer is mapped into the virtual address space via MMIO and can be written with normal copy operations.

A typical color scheme is RGB, in which each pixel is represented by three bytes (for red, green, and blue). The framebuffer is periodically copied into the graphics memory of the graphics card in order to update the display.

More complex GUI systems such as the X Window System provide additional abstraction layers, which allow multiple applications to draw on the screen at the same time without affecting each other.

#### Graphics Cards and Their Architecture

Modern graphics cards are highly complex systems that go far beyond simple pixel display. They are responsible for:

- Rendering of 2D and 3D graphics
- Executing SIMD computations, in particular for shaders in 3D applications or for training and inference of AI models
- Hardware-accelerated video encoding and decoding

Graphics cards are programmed via specialized APIs such as OpenGL, Vulkan, or DirectX. These interfaces abstract the complex hardware architecture and enable developers to use the capabilities of modern GPUs efficiently. Vulkan, in turn, is only a very thin abstraction layer and enables (and enforces) a very fine-grained access to the hardware.

The integration of graphics cards into the operating system goes far beyond the traditional concept of block or character devices. In addition to the video memory, modern graphics accelerators also have their own auxiliary processors, on which specially adapted operating systems run.

:::quiz{src="06-06-ausgabegeraete.quiz.json"}:::