# Methodology and interpretation

## 1. Prepare the supplied material

The coursework screenshot shows the archive `able2.tar.gz` in a working directory and extraction with:

```bash
tar xzvf able2.tar.gz
```

The output lists `able2.dd`, `able2.log`, `md5.dd` and `md5.hdd`. The screenshot does not establish that the hash files were independently verified, so no integrity-verification result is claimed.

## 2. Inspect the partition layout

The image was examined with:

```bash
mmls able2.dd
```

The displayed output identifies a DOS partition table and reports sector units of 512 bytes. It includes Linux partition entries (type 0x83) and a Linux Swap / Solaris x86 entry (type 0x82).

Selected offsets visible in the output:

| Start sector | Description |
|---:|---|
| 57 | Linux |
| 10,260 | Linux |
| 112,860 | Linux Swap / Solaris x86 |
| 178,695 | Linux |

These are observations from the screenshot, not a claim that every partition was separately mounted or analysed.

## 3. List filesystem entries

The screenshot shows:

```bash
fls -o 10260 able2.dd
```

The `-o 10260` option supplies the partition offset in sectors for the filesystem listing. The output includes directory entries such as `home`, `lost+found`, `boot`, `usr`, `proc`, `var`, `tmp`, `dev`, `etc`, `bin`, `lib`, `mnt`, `opt`, `root` and `sbin`. It also shows entries named `.bash_history`, `.001` and `$OrphanFiles`.

## 4. Interpretation

The practical work demonstrates an initial sequence: unpack supplied forensic material, inspect the partition table, select the shown partition offset, and list filesystem metadata. It gives an initial view of the disk image's structure and directory entries.

## 5. Limits and next investigative steps

The screenshots do not show:
- independent hash verification or a documented chain of custody;
- recovery or validation of deleted file contents;
- examination of file contents;
- a timeline or event reconstruction;
- a written forensic conclusion about user activity.

Those would be separate steps in a more complete investigation. They are not claimed as completed in this portfolio.
