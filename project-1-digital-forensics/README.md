# 01 | Digital Forensics — Initial Disk-Image Examination

[← Portfolio overview](../README.md)

**Context:** Introductory practical work in a Kali Linux environment. Reconstructed from supplied coursework screenshots dated 10 November 2025.

## Objective

Examine the supplied archive and disk-image structure, identify the partition layout, and inspect filesystem entries.

## Work shown

1. Listed the contents of the `~/Forensics` working directory.
2. Extracted `able2.tar.gz` with `tar xzvf able2.tar.gz`.
3. Used `mmls able2.dd` to display the partition layout.
4. Used `fls -o 10260 able2.dd` to list filesystem entries at the selected offset.

## Evidence and observations

### 1. Partition-table examination

The screenshot below records the output from `mmls able2.dd`. It shows a DOS partition table, 512-byte sector units, and entries described as Linux and Linux Swap / Solaris x86.

![Partition-table output from mmls](forensic-partition-table-indexed.png)

*Figure 1. Partition layout reported by The Sleuth Kit's `mmls` command.*

### 2. Filesystem-entry listing

The screenshot below records the output from `fls -o 10260 able2.dd`. The listing includes entries such as `home`, `lost+found`, `boot`, `usr`, `etc`, `var`, `root` and `$OrphanFiles`.

![Filesystem listing from fls](forensic-filesystem-listing-indexed.png)

*Figure 2. Filesystem entries listed using the selected partition offset.*

## Interpretation

Together, these outputs demonstrate an introductory workflow: unpack supplied forensic material, inspect the disk-image partition table, select the offset shown in the practical, and list filesystem metadata. They provide an initial view of the image's structure and directory entries.

For the detailed command explanation, observed partition offsets and interpretation, see [Methodology and interpretation](METHODOLOGY.md).

## Tools and concepts

- Kali Linux terminal
- `tar`, `mmls` and `fls`
- Disk-image partition layout
- Filesystem entry listing
- Partition offset

## Scope and limitations

The available screenshots do not show deleted-file recovery, file-content extraction, independent hash verification, chain-of-custody documentation, timeline analysis or a complete forensic case. This is therefore described as **initial disk-image examination**, not a full forensic investigation.
