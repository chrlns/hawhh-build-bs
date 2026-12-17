---
title: Fundamentals
chapter: 05-dateisysteme
lesson: 05-01-grundlagen
order: 1
machine_translated: true
---
## Overview

File systems represent the interface between the abstract conception of data in application programs and the physical storage on storage devices. They enable the efficient organization, storage, and access of data, while at the same time hiding the complexity of the underlying hardware structures from the user and the applications.

In this chapter, we will examine in detail the fundamental concepts and implementation techniques of file systems. We begin with a look at the elementary building blocks - files and directories - and the operations that can be performed on them. Subsequently, we will devote ourselves to the various methods for organizing data on storage media, including the concepts of contiguous allocation, linked lists, and index-based structures such as I-nodes.

A particular focus lies on the implementation of (simple) file systems, on which we examine basic principles and properties, for example the layout of typical file systems, the significance of the block size, and the role of the Master Boot Record and of partitions.

To illustrate the theoretical concepts, we will examine two concrete examples of file systems in detail: the historically significant UNIX-V7 file system and the somewhat more modern (though by now also old) Linux ext2 file system. These examples will help us understand the practical implementation of the discussed principles.

Finally, we address the question of the reliability of file systems. We examine methods for consistency checking and recovery, in particular the fsck tool, and discuss how file systems deal with potential inconsistencies that can arise from system crashes or hardware errors.

### Files and Directories

File systems form the basis for the persistent storage of data in modern operating systems. They organize information in the form of files, which can be regarded as logical units of data. Files serve both as a data source for applications and as long-term storage for application data. To enable efficient management, files are organized in directories, which form a hierarchical structure.

A directory, also referred to as a "Directory" or folder, fulfills several important functions. It establishes a mapping between file names and the corresponding files and contains a list of all file names along with associated management information. This information typically includes the attributes size, storage date, status, possibly file type, as well as ownership and access rights. Directories themselves are also special files that in most file systems are part of a hierarchical tree structure.

The naming of files generally follows a scheme in which a file name consists of a name and an extension, although this is not strictly required. To more precisely identify the file type, MIME types are often used. Files can have different types, whereby the most fundamental form is a stream of bytes.

In UNIX operating systems, special device files are also a common form of making hardware available in user mode; for example, storage devices such as hard disks are also accessible as *a* file. In the [Input/Output](../../pages/06-eingabeausgabe/06-01-io-hardware.html) chapter, this aspect is discussed in more detail.

:::quiz{src="05-01-grundlagen.quiz.json"}:::