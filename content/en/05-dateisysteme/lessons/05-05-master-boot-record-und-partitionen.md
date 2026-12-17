---
title: Master Boot Record and Partitions
chapter: 05-dateisysteme
lesson: 05-05-master-boot-record-und-partitionen
order: 5
machine_translated: true
---
### Master Boot Record and Partitions

The Master Boot Record (MBR) is a special area at the beginning of a storage device that contains basic information about the partitioning and the boot process. It typically consists of:

- A bootloader code: executable code with which either the kernel or (more frequently) more powerful system loaders such as GRUB is started.
- A partition table
- A signature for the identification of the MBR

Partitions enable the subdivision of a physical storage device into logical units that can each contain their own file system. This allows the coexistence of different operating systems on one storage device and a more flexible organization of the storage space.

:::image{src="../media/plattenlayout.svg" alt="Structure of a block-oriented storage device: MBR with bootloader and partition table, followed by partitions and free areas" caption="Block-oriented storage device: MBR, partition table, and partitions"}:::

The classic boot process (legacy boot) begins with the BIOS, which reads in the MBR and executes its boot code. The MBR code identifies the active partition, loads its boot block, and hands over control to the operating system stored there. Modern systems use UEFI: this typically does not boot via the MBR but via the GUID Partition Table (GPT) and the EFI system partition; for compatibility reasons, however, UEFI can also boot from MBR disks (CSM/"Legacy Support").

More modern file systems such as ext4 or NTFS build on the basic principles discussed here and extend them with advanced functions such as journaling, encryption, and dynamic I-node allocation.

:::quiz{src="05-05-master-boot-record-und-partitionen.quiz.json"}:::