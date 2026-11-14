# Script explanation

This is a cleaned-up, readable version of the interactive script shown in the original coursework screenshot. It preserves the exercise's demonstrated purpose and behaviour; it is not represented as a byte-for-byte copy of the original file.

## How it works

- `#!/usr/bin/env bash` selects Bash through the environment.
- `read -r` accepts user input without interpreting backslashes.
- `name` and `chapter` store the two answers.
- `printf` displays the result, with quoted variables to keep input handling predictable.

## Run it

From this directory:

```bash
chmod 755 welcomeScript.sh
./welcomeScript.sh
```

Example interaction:

```text
What is your name? learner
What chapter are you on in Linux Basics for Hackers? 6
Welcome learner to Chapter 6 of Linux Basics for Hackers!
```

## What the original screenshot shows

The original practical screenshot shows an initial permission-denied attempt, a subsequent `chmod 755 welcomeScript`, and a run that displayed the intended welcome message. It also shows a `v: command not found` error before the prompts. The corrected example here avoids that stray command but does not hide the original troubleshooting evidence.

## Permission note

`chmod 755` gives the file owner read, write and execute permissions, and gives group and other users read and execute permissions. Use the least-permissive mode appropriate to the task; executable scripts do not always need to be world-readable or executable.
