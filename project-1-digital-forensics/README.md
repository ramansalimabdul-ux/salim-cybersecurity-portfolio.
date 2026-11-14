# Digital Forensics: Initial Disk-Image Examination

**Context:** Introductory practical work in a Kali Linux environment. Reconstructed from supplied coursework screenshots dated 10 November 2025.

## Objective
Examine the supplied archive and disk-image structure, identify the partition layout, and inspect filesystem entries.

## Work shown
1. Listed the contents of the `~/Forensics` working directory.
2. Extracted `able2.tar.gz` with `tar xzvf able2.tar.gz`.
3. Used `mmls able2.dd` to display the partition layout.
4. Used `fls -o 10260 able2.dd` to list filesystem entries at the selected offset.

## Observed result
The `mmls` output displayed a DOS partition table and entries described as Linux and Linux Swap / Solaris x86. The `fls` command returned filesystem entries including directories such as `home`, `boot`, `usr`, `etc`, `var` and `root`.

## Tools and concepts
- Kali Linux terminal
- `tar`, `mmls` and `fls`
- Disk-image partition layout
- Filesystem entry listing
- Partition offset

## What this demonstrates
An introductory, hands-on workflow for unpacking forensic material, inspecting a disk-image partition table and listing filesystem entries from an image.

## Scope and limitations
The available screenshots do not show deleted-file recovery, file-content extraction, hash verification, chain-of-custody documentation, timeline analysis or a complete forensic case. This is therefore described as **initial disk-image examination**, not a full forensic investigation.

## Evidence
Evidence screenshots will be added after checking them for personal usernames, local paths, host/network details and institutional information.
