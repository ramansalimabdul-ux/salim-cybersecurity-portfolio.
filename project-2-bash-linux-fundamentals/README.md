# 02 | Linux — Command-Line and Bash Scripting Fundamentals

[← Portfolio overview](../README.md)

**Context:** Introductory practical work in Kali Linux. Reconstructed from supplied screenshots dated October 2025.

## Objective
Practise basic shell navigation and file inspection, create a Bash script, accept user input, and explore process-priority commands.

## Work shown
1. Used `pwd`, `ls` and `ls -l` to inspect the working directory and file details.
2. Created a script file using a shell here-document and added a Bash shebang.
3. Edited an interactive script in `nano`.
4. Used `read` to collect a name and chapter number, then used variables in an `echo` statement.
5. Initially encountered a permission-denied message when trying to execute the script.
6. Changed its permissions with `chmod 755 welcomeScript`.
7. Ran the script and entered `salim` and `6`; the terminal displayed: `Welcome salim to Chapter 6 of Linux Basics for Hackers!`
8. A separate screenshot shows attempts to use `nice` to adjust process priority. The commands shown return errors, so no successful priority change is claimed.

## Observed result
The interactive script accepted two pieces of input and produced a personalised welcome message. The screenshots also show basic file inspection and introductory attempts to work with process priority.

## Tools and concepts
- Kali Linux and Bash
- `pwd`, `ls`, `ls -l`
- `nano`
- `read`, variables and `echo`
- `chmod`
- `nice` (command-line exploration; successful adjustment not demonstrated)

## Troubleshooting captured
The first script execution attempt returned `permission denied`, after which `chmod 755` was used. The later run produced the intended personalised message, although the terminal also displayed `v: command not found`. The separate `nice` attempts also show errors, including invalid arguments and a missing executable. These are retained as learning and troubleshooting context, not described as successful outcomes.

## What this demonstrates
Introductory Linux command-line use, basic script creation, interactive input, variables, file permissions and early exploration of process-priority commands.

## Evidence
The original screenshots are not currently published here. The [cleaned-up script example](welcomeScript.sh) and [script explanation](EXPLANATION.md) are supporting teaching material, not substitutes for the original screenshots.
