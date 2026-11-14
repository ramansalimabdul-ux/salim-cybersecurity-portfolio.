# Linux Command-Line and Bash Scripting Fundamentals

**Context:** Introductory practical work in Kali Linux. Reconstructed from supplied screenshots dated October 2025.

## Objective
Practise basic shell navigation and file inspection, create a Bash script, accept user input, and inspect running processes.

## Work shown
1. Used `pwd`, `ls` and `ls -l` to inspect the working directory and file details.
2. Created a script file using a shell here-document and added a Bash shebang.
3. Edited an interactive script in `nano`.
4. Used `read` to collect a name and chapter number, then used variables in an `echo` statement.
5. Initially encountered a permission-denied message when trying to execute the script.
6. Changed its permissions with `chmod 755 welcomeScript`.
7. Ran the script and entered `salim` and `6`; the terminal displayed: `Welcome salim to Chapter 6 of Linux Basics for Hackers!`
8. A separate screenshot shows process inspection with `top` and a `ps aux`-related terminal workflow.

## Observed result
The interactive script accepted two pieces of input and produced a personalised welcome message. The screenshots also show basic file inspection and process-monitoring practice.

## Tools and concepts
- Kali Linux and Bash
- `pwd`, `ls`, `ls -l`
- `nano`
- `read`, variables and `echo`
- `chmod`
- `top` and `ps aux`

## Troubleshooting captured
The first execution attempt returned `permission denied`, after which `chmod 755` was used. The later run produced the intended personalised message, although the terminal also displayed `v: command not found`. This is retained as part of the original learning evidence and is not described as a completely error-free run.

## What this demonstrates
Introductory Linux command-line use, basic script creation, interactive input, variables, file permissions and process inspection.

## Evidence
Evidence screenshots will be added after checking them for personal usernames, local paths, host/network details and institutional information.
